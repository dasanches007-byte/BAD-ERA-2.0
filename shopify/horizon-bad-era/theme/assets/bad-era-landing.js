import { Component } from '@theme/component';

/**
 * BAD ERA landing (sections/bad-era-landing.liquid): the owner's photos and
 * videos, one at a time on a phone and, on a computer, one at a time across
 * the whole screen or three side by side (the section's "On a computer"
 * setting, read from data-per-view-desktop).
 *
 * The slides are a native scroll-snap row, so they swipe without this file.
 * This adds what needs script: the numbers and ticks, the arrows, turning by
 * itself, and videos that load as they come near, start from the beginning
 * each time they come into view, and play only while seen.
 *
 * A photo stays its seconds; a video stays until it has played through once
 * (never more than 30 seconds). Turning holds for a while after any touch,
 * while keyboard focus is inside, while the tab is hidden, while the landing
 * is scrolled away, and while the owner has a slide selected in the theme
 * editor. The pause button stops it, the videos and the logo's flicker until
 * it is pressed again. With reduced motion nothing turns or plays until asked.
 *
 * @typedef {object} Refs
 * @property {HTMLElement} track
 * @property {HTMLElement[]} [slides]
 * @property {HTMLVideoElement[]} [videos]
 * @property {HTMLElement[]} [ticks]
 * @property {HTMLElement} [current]
 * @property {HTMLButtonElement} [toggle]
 * @property {HTMLButtonElement} [previous]
 * @property {HTMLButtonElement} [next]
 *
 * @extends Component<Refs>
 */
class BadEraLandingComponent extends Component {
  requiredRefs = ['track'];

  /** @type {AbortController | undefined} */
  #abort;
  #timer = 0;
  #frame = 0;
  #index = 0;
  #shownAt = 0;
  #quietUntil = 0;
  #paused = false;
  #focusInside = false;
  #inView = true;
  #editing = false;
  #wide = window.matchMedia('(min-width: 750px)');
  #still = window.matchMedia('(prefers-reduced-motion: reduce)');
  /** @type {IntersectionObserver | undefined} */
  #slideObserver;
  /** @type {IntersectionObserver | undefined} */
  #pageObserver;
  /** @type {Set<Element>} */
  #seen = new Set();

  connectedCallback() {
    super.connectedCallback();
    this.#setup();
  }

  updatedCallback() {
    super.updatedCallback();
    this.#teardown();
    this.#setup();
  }

  disconnectedCallback() {
    super.disconnectedCallback();
    this.#teardown();
  }

  get #slides() {
    return this.refs.slides ?? [];
  }

  get #perView() {
    if (!this.#wide.matches) return 1;
    const desktop = Number(this.dataset.perViewDesktop);
    return Math.max(1, Math.min(this.#slides.length, desktop > 0 ? desktop : 1));
  }

  get #last() {
    return Math.max(0, this.#slides.length - this.#perView);
  }

  #setup() {
    this.#abort = new AbortController();
    const { signal } = this.#abort;
    const { track, toggle, previous, next } = this.refs;

    this.#seen = new Set();
    this.#index = this.#measure();
    this.#shownAt = Date.now();

    track.addEventListener('scroll', () => this.#queuePaint(), { passive: true, signal });
    for (const type of ['pointerdown', 'touchstart', 'wheel']) {
      track.addEventListener(type, () => this.#hold(), { passive: true, signal });
    }
    toggle?.addEventListener('click', () => this.togglePlayback(), { signal });
    previous?.addEventListener('click', () => this.previous(), { signal });
    next?.addEventListener('click', () => this.next(), { signal });

    // Keyboard focus inside holds the turning; a mouse click on an arrow does not.
    this.addEventListener(
      'focusin',
      (event) => {
        this.#focusInside = event.target instanceof Element && event.target.matches(':focus-visible');
      },
      { signal }
    );
    this.addEventListener(
      'focusout',
      (event) => {
        if (event.relatedTarget instanceof Node && this.contains(event.relatedTarget)) return;
        this.#focusInside = false;
      },
      { signal }
    );

    document.addEventListener('visibilitychange', () => this.#syncVideos(), { signal });
    this.#wide.addEventListener('change', () => this.#paint(), { signal });
    this.#still.addEventListener('change', () => this.#setPaused(this.#still.matches), { signal });

    // In the theme editor, selecting a slide shows it and holds the turning.
    document.addEventListener('shopify:block:select', (event) => this.#showSelected(event), { signal });
    document.addEventListener(
      'shopify:block:deselect',
      () => {
        this.#editing = false;
        this.#shownAt = Date.now();
        this.#schedule();
      },
      { signal }
    );

    for (const video of this.refs.videos ?? []) {
      video.muted = true;
      video.addEventListener(
        'playing',
        () => {
          video.classList.add('is-playing');
          if (!video.dataset.playingSince) video.dataset.playingSince = String(Date.now());
        },
        { signal }
      );
    }

    this.#slideObserver = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          const video = entry.target.querySelector('video');
          if (entry.intersectionRatio >= 0.5) {
            if (!this.#seen.has(entry.target) && video) video.dataset.restart = 'true';
            this.#seen.add(entry.target);
          } else {
            this.#seen.delete(entry.target);
          }
        }
        this.#syncVideos();
      },
      { root: track, threshold: [0, 0.5, 1] }
    );
    for (const slide of this.#slides) this.#slideObserver.observe(slide);

    this.#pageObserver = new IntersectionObserver(
      ([entry]) => {
        this.#inView = Boolean(entry?.isIntersecting);
        this.#syncVideos();
      },
      { threshold: 0.15 }
    );
    this.#pageObserver.observe(this);

    this.#paint();
    this.#setPaused(this.#still.matches);
  }

  #teardown() {
    this.#abort?.abort();
    this.#slideObserver?.disconnect();
    this.#pageObserver?.disconnect();
    clearTimeout(this.#timer);
    cancelAnimationFrame(this.#frame);
    for (const video of this.refs.videos ?? []) video.pause();
  }

  /** Shows the next slide (after the last, the first). */
  next() {
    this.#hold();
    this.#go(this.#measure() + 1);
  }

  /** Shows the previous slide (before the first, the last). */
  previous() {
    this.#hold();
    this.#go(this.#measure() - 1);
  }

  /** Stops, or starts again, everything that moves on its own. */
  togglePlayback() {
    this.#setPaused(!this.#paused);
  }

  /** @param {boolean} paused */
  #setPaused(paused) {
    this.#paused = paused;
    this.toggleAttribute('data-paused', paused);
    const { toggle } = this.refs;
    if (toggle) {
      const label = paused ? toggle.dataset.labelPlay : toggle.dataset.labelPause;
      if (label) toggle.setAttribute('aria-label', label);
    }
    if (!paused) {
      // A fresh count from now, so nothing turns the moment play is pressed.
      this.#shownAt = Date.now();
      for (const video of this.refs.videos ?? []) delete video.dataset.playingSince;
    }
    this.#syncVideos();
    this.#schedule();
  }

  /** A touch, drag or wheel on the photos: hold the turning for a while. */
  #hold() {
    this.#quietUntil = Date.now() + 8000;
    this.#schedule();
  }

  #step() {
    const [first, second] = this.#slides;
    if (!first) return 1;
    return second ? second.offsetLeft - first.offsetLeft : Math.max(1, first.offsetWidth);
  }

  /** The slide at the start of the row, read from where the row is scrolled. */
  #measure() {
    const index = Math.round(this.refs.track.scrollLeft / this.#step());
    return Math.max(0, Math.min(this.#last, index));
  }

  /** @param {number} index */
  #go(index) {
    const last = this.#last;
    const target = index > last ? 0 : index < 0 ? last : index;
    const slide = this.#slides[target];
    const first = this.#slides[0];
    if (!(slide && first)) return;
    this.refs.track.scrollTo({
      left: slide.offsetLeft - first.offsetLeft,
      behavior: this.#still.matches ? 'instant' : 'smooth',
    });
  }

  #queuePaint() {
    cancelAnimationFrame(this.#frame);
    this.#frame = requestAnimationFrame(() => this.#paint());
  }

  #paint() {
    const index = this.#measure();
    const perView = this.#perView;
    if (index !== this.#index) {
      this.#index = index;
      this.#shownAt = Date.now();
    }
    if (this.refs.current) this.refs.current.textContent = String(index + 1).padStart(2, '0');
    this.refs.ticks?.forEach((tick, k) => tick.classList.toggle('is-on', k >= index && k < index + perView));

    // The slides in view and the one after them start loading their videos now.
    for (let k = index; k <= Math.min(this.#slides.length - 1, index + perView); k++) {
      const video = this.#slides[k]?.querySelector('video');
      if (video) this.#load(video);
    }
  }

  /** @param {HTMLVideoElement} video */
  #load(video) {
    if (video.dataset.loaded) return;
    video.dataset.loaded = 'true';
    for (const source of video.querySelectorAll('source[data-src]')) {
      if (source instanceof HTMLSourceElement && source.dataset.src) source.src = source.dataset.src;
    }
    video.preload = 'auto';
    video.load();
  }

  #syncVideos() {
    const live = !this.#paused && !document.hidden && this.#inView;
    for (const video of this.refs.videos ?? []) {
      const slide = video.closest('.bad-era-landing__slide');
      if (live && slide && this.#seen.has(slide)) {
        this.#load(video);
        if (video.dataset.restart) {
          delete video.dataset.restart;
          delete video.dataset.playingSince;
          if (video.readyState > 0) video.currentTime = 0;
        }
        video.play().catch(() => {});
      } else if (!video.paused) {
        video.pause();
      }
    }
  }

  /** When the slide in front may give way. */
  #due() {
    const seconds = Number(this.dataset.seconds) > 0 ? Number(this.dataset.seconds) : 5;
    const base = this.#shownAt + seconds * 1000;
    // Just after a turn the row is still moving: count the photo's seconds first.
    if (Date.now() - this.#shownAt < 1500) return base;

    const video = this.#slides[this.#index]?.querySelector('video');
    if (!video) return base;

    const since = Number(video.dataset.playingSince);
    if (since && Number.isFinite(video.duration) && video.duration > 0) {
      return Math.max(base, Math.min(since + video.duration * 1000, this.#shownAt + 30000));
    }
    // Still loading: wait for it, a second at a time, for up to 15 seconds.
    return Math.max(base, Math.min(Date.now() + 1000, this.#shownAt + 15000));
  }

  #schedule() {
    clearTimeout(this.#timer);
    if ([this.dataset.autoplay !== 'true', this.#paused, this.#last === 0].some(Boolean)) return;
    const due = Math.max(this.#due(), this.#quietUntil);
    this.#timer = window.setTimeout(() => this.#tick(), Math.max(200, due - Date.now()));
  }

  #tick() {
    if (Date.now() < Math.max(this.#due(), this.#quietUntil) - 50) {
      this.#schedule();
      return;
    }
    const held = [this.#focusInside, this.#editing, document.hidden, !this.#inView].some(Boolean);
    if (!held) this.#go(this.#index + 1);
    this.#shownAt = Date.now();
    this.#schedule();
  }

  /** @param {Event} event */
  #showSelected(event) {
    const target = event.target;
    if (!(target instanceof Node)) return;
    const slide = this.#slides.find((element) => element.contains(target));
    if (!slide) return;
    this.#editing = true;
    clearTimeout(this.#timer);
    const index = Math.min(this.#slides.indexOf(slide), this.#last);
    this.refs.track.scrollTo({ left: index * this.#step(), behavior: 'instant' });
  }
}

if (!customElements.get('bad-era-landing-component')) {
  customElements.define('bad-era-landing-component', BadEraLandingComponent);
}
