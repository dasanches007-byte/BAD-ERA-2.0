# BAD ERA on Shopify: the cement design on Horizon

The owner's Shopify store (`urbadera.myshopify.com`, Basic plan) is the starter
store for made-to-order clothing: most fulfillment companies only connect to
Shopify, so it sells pieces BAD ERA holds no stock of until there is profit to
buy in bulk (owner's decision, 13 November 2026). badera.world and Studio stay
built and saved for that later stage.

This folder is the theme work for that store: Shopify's **Horizon 4.5.0**,
restyled in the cement design. Only the files that differ from stock Horizon
are kept here, in `theme/`, at the paths they have in the theme.

## Where it goes

- **Theme:** `BAD ERA — Entry page`
  (`gid://shopify/OnlineStoreTheme/191422758995`), the live theme since the
  owner said publish on 2 Dec 2026: a copy of `Horizon` made that day,
  holding everything below. The landing and the drop were published on
  10 Dec 2026 at the owner's word; the live files were checked against these
  afterwards (MD5, and the JSON by content). `Horizon` (`…/190577082451`) is kept,
  unpublished, as the backup (`Drive` too). Publishing is the owner's
  decision every time.
- **Images**, already in the store's Files (uploaded 13 Nov 2026 from
  badera.world): `bad-era-primary-white.png`, `bad-era-primary-black.png`,
  `bad-secondary-white.png`, `bad-secondary-black.png`, `bad-era-icon.png`,
  `bad-era-cement.webp`, `bad-era-cement-wide.webp`, `bad-era-pale.webp`,
  `bad-era-pale-wide.webp`. The theme reads them as `shopify://shop_images/…`
  and `images['…']`, so the owner can replace them in Files with no code.
- **Font:** `assets/archivo-variable-latin.woff2`, Archivo with its width axis
  (OFL), uploaded to the theme from Google Fonts by URL:
  `https://fonts.gstatic.com/s/archivo/v25/k3kQo8UDI-1M0wlSfdnoLmvDIaI.woff2`.
- **Collection:** `Shop all` (`shop-all`), a smart collection of every product
  with a price. The home page's buttons and product row point at it, so the
  row never shows Horizon's placeholder "Product title" cards to customers
  once there are products.

## What changed

| File | Change |
|---|---|
| `assets/bad-era.css` | New. Poster voice on every heading preset (condensed Archivo, 800, capitals, widened word spaces), tracked small capitals for menu and labels, pill lettering and the 1.5px outline; the stitched seam on the hero, the products page photo and the statement slab, found by section id (`[id$='__hero_bad_era']`…); the flickering logo; the arrow link (ENTER on the landing and the entry hero, "Shop the 3-pack" in the footer); the footer's turning bag; the drop's flip cards; the landing |
| `snippets/bad-era-styles.liquid` | New. Loads the font and exposes the cement textures from Files as CSS variables, then the stylesheet; hides the footer's 3-pack card and link on the 3-pack's own page. (Until the landing it also hid the footer on the home page.) |
| `layout/theme.liquid` | Two lines: renders `bad-era-styles` last in `<head>`, so its overrides win |
| `config/settings_data.json` | Palette near-black / bone / steel / hairline; BAD logo (white, black inverse); favicon; uppercase headings; pill buttons, variants and badges; square cards and inputs. The `Horizon` preset is kept untouched |
| `sections/header-group.json` | Announcement "Limited drops. Quality over quantity."; uppercase menu; no country/language pickers; header transparent over the home hero |
| `sections/footer-group.json` | White footer (owner's idea 6, 4 Dec 2026) that ends every page but the entry page on the 3-pack: the turning bag, the product's own name and price, "Shop the 3-pack →", then the owner's black BAD ERA lockup; a hairline above the copyright and policies. No email signup. Social links EMPTY (the owner's to give), no "Powered by Shopify" |
| `templates/index.json` | The landing (the owner's photos and videos to swipe through, the flickering lockup and "ENTER →" on top) → the drop, as the products page opens → Featured drops on white, three across on a computer and one per row on a phone → the footer. The entry hero (the owner's photograph, the lockup, ENTER, seam) and the 3-pack slab are kept, switched off |
| `sections/bad-era-landing.liquid` | New. The landing: slides (each a photo, a video, or both) the owner adds, removes and orders in the theme editor; one at a time on a phone and, on a computer, one at a time across the whole screen or three side by side (the "On a computer" setting; full screen is the default); turns by itself, with ticks (no slide numbers), a pause button and, on a computer, arrows. Logo, ENTER label and link, turning, seconds and the computer layout are settings |
| `assets/bad-era-landing.js` | New. The landing's script (Horizon's `Component`): the numbers, arrows and turning; videos load as they come near, restart each time they come into view and play only while seen; pause stops everything that moves |
| `templates/collection.json` | The products page: the drop on white (the rugby and the zip hoodie, each a Flip card, then the email list for new drops and discounts) → the collection title over the owner's video → filters and the grid on white. The owner's black-and-white photo section is kept, switched off |
| `blocks/bad-era-flip.liquid` | New. Flip card: a piece's front photo that turns to its back when tapped, clicked or toggled with the space bar. A checkbox, no script; both photos are image pickers. Its styles are in `bad-era.css` |

The wording is the site's approved wording. "Fast & reliable shipping" was
left out on purpose: made-to-order pieces take days to produce, so it would be
a promise the store cannot keep.

## The rules it keeps

The logos are images, never typeset. No colour in the design. Everything the
owner writes or photographs stays editable in Shopify's own theme editor.

## Status (13 November 2026)

**Uploaded to the unpublished Horizon theme and verified**: the stylesheet,
loader snippet, layout and font match these files byte for byte (MD5); the
four JSON files were accepted by Shopify's validation (it re-formats JSON on
save, so their checksums differ by design). Theme Check: no offenses in these
files (stock Horizon's own 7 remain). The empty sample collection "Women's
Casual Wear example products" was deleted at the owner's request.

**Not yet seen rendered**: the storefront is password protected, so neither a
preview nor a screenshot was possible from the build session. The owner
previews (Online Store → Themes → Horizon → Preview) and publishes.

**Statement slab, 13 Nov 2026 (owner's request): the owner's cement.** It was
pale cement and showed as plain colour: `bad-era.css` made the section's
`.custom-section-background` a positioned box, and Horizon positions the
background image against `.section`, so the image was squeezed into a thin
strip (measured: 69px of a 480px slab). No image chosen in the editor could
show there. The seam now hangs on `.section` and the image fills the slab
(1280×480 and 390×506 measured against Horizon's own rules). The heading is the
owner's "Step in your era.", taken from the theme editor. The portrait the owner
uploaded to Files at 17:30 that day is left in Files, unused.

**Floating logo, 1 Dec 2026 (owner's request, then the owner's choice of
"Tilt in space" from 3D previews).** The BAD ERA lockup on the home hero
floats and turns gently in space over eight seconds: it rises 14px on a
computer (8px on a phone) and turns up to 12° left and right and 5° forward
and back, eased, never a bounce. Turning the logo is the owner's own
exception to "never slant", for this motion only: the artwork gets no depth,
shadow, glow or scale, and anyone who asks their device for reduced motion
sees it still and flat. Measured in a browser from the exact stylesheet.
Shopify's screenshot tool freezes animation, so its pictures show the logo
still. Heading word spaces were widened the same day
(`word-spacing: 0.14em`): on the live store "STEP IN YOUR ERA." read as
"STEPIN YOURERA.". Saved to Horizon as a version awaiting the owner's
publish. The hero's photograph is the owner's own choice, made in the theme
editor; `tools/build_index.py` now writes it, so a rebuild keeps it.
**Taken out 2 Dec 2026 at the owner's request** ("take out the sway"): the
logo now stands still apart from the flicker, and the float keyframes are
gone from `bad-era.css`.

**Entry page and products page, 2 Dec 2026 (owner's design).** The home page
is the entry screen alone: the hero with its photo (video on a phone), the
flickering logo and ENTER, filling the screen; the footer is hidden there
only (`template.name == 'index'` in the loader), and the 3-pack slab and
Featured drops are kept but hidden (`"disabled": true`), so the owner can turn
them back on in the editor. ENTER (Shop all) and the menu's Catalog (all
products) open the collection template: the owner's black-and-white
photograph across the top (an image picker, `hero_collection_bad_era`, with
the stitched seam), then the collection title in the poster voice, filters
and the grid (`tools/build_collection.py`). Behind the title is a picture
the owner chose in the editor (Files: `F8B7E975-….png`, the title section's
Background image). Home still leads to the entry page. Horizon takes the whole header group off a full-screen hero, but the
menu row is see-through over it, so on the entry page only the announcement
bar is taken off; otherwise a strip showed under the hero.

**The 3-pack's turning picture, 2 Dec 2026.** `BAD_Three_Pack_Transparent.webp`
in Files is really an animated GIF of the bag turning all the way round (240
frames, 7.2 seconds, 19.7 MB); Shopify's CDN serves it to browsers as an
animated WebP, animation intact: about 1.1 MB at 240 px wide, 1.7 MB at 352
and 3.7 MB at its full 720 (measured 4 Dec). A client that does not accept
WebP gets the GIF, 3.5 to 19.8 MB. A cement
band for it between the products page photo and the title (float, drop-in,
shade) was built, previewed and set aside at the owner's word ("looks odd"):
the 3-pack is the only product, so the bag showed twice, and a floating cut-out
on an empty slab read as a sticker. It is in git history (`e114a59`) and was
never published. Since 4 Dec it turns in the footer (below). For the
product itself, the owner is choosing between two ways that need no theme
code, mocked up on the real pages: the turning picture as the 3-pack's main
photo (the card under SHOP ALL turns, and it leads the product page), or as
an extra "360°" photo on the product page only. Both are product photos (store
data: Shopify admin, or the Admin API's `fileUpdate` with `referencesToAdd`
and `productReorderMedia`), so they reach the store at once, with no theme
publish.

**The drop, 9 Dec 2026 (owner's choice: mockup 1, "Side by side").** The
owner sent four photos (a striped rugby and a washed zip hoodie, front and
back) and asked for them in place of the photo above the products page title,
fronts first, each turning to its back when tapped, with an email sign-up
under them, on white. Three mockups were made outside the theme (local pages
using the owner's photos over the real header and grid); the owner chose the
first. Built as the `drop_bad_era` section (Horizon's generic Section, white):
a row of two Flip cards (`blocks/bad-era-flip.liquid`), "Tap to see the back",
a hairline, then the list: "Get on the list", "New drops and discounts,
first.", Horizon's email signup with an underline and an arrow (sign-ups
become Shopify customers who accept marketing), and "Unsubscribe anytime."
The flip is a checkbox over the photo, so it needs no script and works in the
theme editor; reduced motion swaps the faces without the turn. Its styles
live in `bad-era.css`: written as the block's own `{% stylesheet %}` they were
not applied in the theme's unsaved preview (fronts and backs stacked, the
checkbox showing). The back view was checked by previewing with the boxes
ticked, then unticked again (MD5). The photos are
in Files as `bad-era-rugby-front.jpg`, `bad-era-rugby-back.jpg`,
`bad-era-zip-hoodie-front.jpg` and `bad-era-zip-hoodie-back.jpg`: the owner's
images with their off-white backgrounds made pure white and the empty space
cropped, uploaded with the Admin API's staged uploads (`stagedUploadsCreate`,
then `fileCreate`), because `upload_file` only opens a picker on the owner's
device. "Rugby" and "Zip hoodie" are stand-in names until the owner names the
pieces; the pieces are not products yet, so no price or button is shown.
`tools/validate.py` needs Horizon plus this block: point `HORIZON` at a folder
that links Horizon's files, `blocks/bad-era-flip.liquid` and
`sections/bad-era-landing.liquid` together.

**The landing, 9 Dec 2026 (owner's choice: mockup 1, "Swipe"; published 10 Dec 2026).** The owner
asked whether to keep the ENTER gate or let the home page scroll, and for the
first screen to flip through lifestyle photos and videos the owner chooses.
Three mockups were made outside the theme; the owner chose the first, and to
choose the photos and videos themselves. Built as `sections/bad-era-landing.liquid`
with `assets/bad-era-landing.js`: the first screen is the owner's slides, one
to a screen on a phone (swiped) and three across on a computer (arrows),
under the flickering lockup and "ENTER →", inside the seam. It turns by itself
every few seconds (5 by default); a video stays until it has played through
once (up to 30 seconds). A touch holds it for 8 seconds, keyboard focus holds
it, and the pause button (shown wherever anything moves by itself, as WCAG
2.2.2 asks) stops the turning, the videos and the logo's flicker. With
reduced motion nothing turns or plays until asked. The row is a native
scroll-snap row, so it swipes before the script loads. ENTER now goes down the
page to the drop (a link can be chosen instead), and the page carries on into
the drop (`drop_bad_era`, the products page's own section, copied), Featured
drops on white, and the footer, which the home page no longer hides. The
slides to start with are the owner's own: the night-street video the entry page
played on a phone, then the five photos of the mockup. The car photo is a copy
trimmed of the black bands baked into the original file,
`bad-era-world-car-dog-night-crop.jpg` (staged upload, 9 Dec 2026); the
original is left in Files. The owner's videos are all horizontal (16:9), so a
phone shows the middle of each; videos filmed upright fill a phone. The script
was driven in a real browser against pages that mirror the section's markup,
with Horizon's own `component.js` (30 checks: turning, video timing, restart,
pause, keyboard hold, reduced motion, few slides); the theme's screenshots
freeze motion. `tools/validate.py` now checks a section's own blocks (the
slides) and `max_blocks`. On 10–11 Dec the owner picked their own photos for
the slides in the theme editor, then asked for four ("6 is too much",
11 Dec 2026): the night-street video and three of the owner's photos. That was
done on the owner's live file, copied byte for byte into the working copy
first, so their choices were kept; the generator carries the four. The same
day the owner asked why a computer did not show the photos full screen: it
showed three side by side, to keep tall phone photos whole. A computer now
shows one slide at a time across the whole screen, the default of a new
setting, "On a computer" (`desktop_layout`: `one` or `three`). A wide screen
shows the middle band of a tall photo, so a focal point set on the photo in
the editor decides what stays in view. The owner then asked for the slide
numbers (01 / 04) to go, and they went; the ticks show the place. The four
slides, full screen on a computer and no numbers were published together on
11 Dec 2026 at the owner's word. Shopify refused the first try
(`changed_on_shopify`): the owner had saved the home page in the editor after
the working copy was made. So it went live in two steps that overwrite nothing
of theirs. First their saved file was published byte for byte, with the
numberless landing. Then the cut to four slides was made on top of it and
published.

**The products page photo, 2 Dec 2026 (owner's request).** Centred, the
tall photograph showed only the chin across the wide slab on a computer. The
face sits about a third of the way down, so `bad-era.css` moves this photo's
crop up (`object-position: 50% 28%`), matched by its file name so another
photo there stays centred. Shopify's Admin API cannot set a photo's focus
point (no field for it), so this is code; a focus point the owner sets in
Shopify admin (Files) is written inline by the image tag and takes over.

**The footer, 4 Dec 2026 (owner's idea 6: "Last look at the 3-pack").** The
owner asked for a white footer without the email list, and chose, from six
ideas for the end of the scroll, to end every page on the 3-pack. The footer
is one centred group, "Last look": a product card (the 3-pack) holding the
turning bag, the product's own title and price, then "Shop the 3-pack →" in
the ENTER arrow style, then the owner's black lockup at 40% of the width on a
computer (the file is 863 px wide; at full width it was upscaled and soft).
The bag is drawn by the card's Custom Liquid block with `loading: 'lazy'`:
Horizon's image block writes no `loading` attribute, so its `sizes="auto"`
falls back to `100vw` and the 3.7 MB animated file would load in full with
every page. Lazily, it loads once, as a visitor nears the end of a page. On
the 3-pack's own page the card and its link step aside (the loader hides the
footer card whose product is the page's), so the footer never points at the
page it is on. The cement and seam came off the footer. The owner's own
editor saves the same day (a video behind the products page title, the
product grid on white, a first try at the white footer) were copied into the
working copy byte for byte before any of this and are in the build scripts.
`theme_screenshot` never scrolls, so a lazy image stays blank in its
full-page captures; to look at one, switch it to `'eager'` in the working
copy, capture, and switch it back (checked by MD5). Saved as a version
awaiting the owner's publish.

**Why a copy, and what was found on the way.** Publishing Horizon was refused
by Shopify (`changed_on_shopify`): the `theme_bash` working copy of Horizon
dated from 17 Nov and held an older home page and settings, and publishing
it would have overwritten the owner's work. A fresh copy of the live theme
starts from the owner's current files, so the work was moved there.
Shopify's `checksumMd5` for JSON files is not the checksum of the file as
`theme_bash` or GraphQL returns it (a minutes-old copy already differed), so
compare JSON by content, never by checksum; CSS and Liquid checksums do match
byte for byte. Stock Horizon's `collection.json` ends its comment and opens
its JSON on one line (`*/{`): a script that looks for a line starting with
`{` appended a second template, and the page rendered empty. Parse a JSON
template whole (`sed '1,/\*\//d' | jq`) before saving.

**Flickering logo, 2 Dec 2026 (owner's choice: "Light up", looping).** The
hero's BAD ERA lockup flickers like a neon sign: BAD holds, ERA flickers on
beside it, holds, flickers off, every five seconds (it was built on top of
the float and tilt, since taken out). It is the approved lockup itself, cut in two by one rectangle: ERA is
everything right of 660px and below 186px of the 863x270 master, and no BAD
pixel is there (measured). The hero's image is clipped to BAD and the same
file, clipped to ERA, is laid over it (`snippets/bad-era-styles.liquid` sets
the file and the two shapes; `assets/bad-era.css` animates them). With ERA
on, the render matches the still lockup except for edge smoothing (157 pixels
at a 50% tolerance, all on edges). At most two darkenings in any second.
Reduced motion: the full lockup, still and flat. Safe by construction: the
cut applies only while the hero's image is the lockup, and only while the
lockup is in Files; otherwise the full logo shows. A first version used a
mask image instead; in a test the mask failed to load and the whole logo
vanished, so masks are not used. Saved to Horizon as a version awaiting the
owner's publish.

**ENTER, 2 Dec 2026 (owner's choice: "Arrow", from four designs).** Shown on
the live entry page beside the solid pill it replaced: a thin outline pill,
"ENTER →", a wide bar in thumb reach on a phone, and a frosted pill. The
owner chose "ENTER →": the word in small tracked capitals, an arrow after it
and one fine line under both, no pill. The hero button is set to Horizon's
Link style (`button-unstyled`, in `tools/build_index.py`) and `bad-era.css`
draws the rest, so the theme editor names the style truthfully, its Link
colour setting still applies, and choosing Primary there brings the pill
back. The tap area stays 44px tall; the arrow steps forward 0.25em on hover
and keyboard focus (not under reduced motion); it is generated content with
empty alt text (`content: '\2192' / ''`), so screen readers hear "enter",
and a browser that cannot read that syntax keeps the first, plain
`content`. On the store only the one `style_class` line of the owner's
`templates/index.json` was changed. The previews were made by adding the four
designs to the working copy behind a `?btn=` switch, screenshotting, and
removing them again (the copy matched the live checksums before anything
was saved). Published with the still logo on 2 Dec 2026 at the owner's word;
the live `bad-era.css` matches the repo byte for byte (`9fdf1bb4…`).

**The working copy can be older than the live theme (found 1 Dec 2026).**
`theme_bash` edits a copy of the theme that is NOT refreshed when the owner
saves in Shopify's editor: the tilt was built while the owner was changing the
home page, so the copy and `theme_screenshot` (which renders the copy) still
showed the old colour photo and "Shop now". What a commit sends to the store
is only the files it changed (`awaitingPublish` listed `assets/bad-era.css`
alone), so the owner's newer home page was never at risk; but previews built
from the copy were. Before showing or committing anything: list the live
theme's files with GraphQL (`theme.files`, `updatedAt` and `checksumMd5`),
compare with the copy, and preview from the live content. Never copy an
owner's file into the copy by hand to "sync" it: a near-copy would join the
commit and overwrite their file on publish.

**When publishing is refused (found 2 Dec 2026).** Publishing ENTER and the
still logo was refused (`changed_on_shopify`, `templates/collection.json`):
the owner had put a picture behind the collection title in the editor after
the copy was made. The live file's content was read with GraphQL, written
into the working copy whole (a quoted heredoc), and checked: its md5 matched
the live content's (`6b15f92d…`, 9,568 bytes). Then commit and publish went
through, and the live file kept its own checksum and timestamp, untouched.
That is the one safe way to bring a single owner file into the copy: exact,
and proven exact. `tools/build_collection.py` now writes the owner's picture
too; the repo copy differs from the live file only by settings Horizon
leaves at their defaults.

The owner's home page as of 1 Dec 2026 (carried into `tools/build_index.py`):
the hero is their black-and-white photograph (`IMG_9779.jpg`) on a computer and
their blurred night-street video on a phone, with the button "enter" (drawn as "ENTER →" since 2 Dec); the statement slab has no heading, their 3-pack photograph
(`BAD_Three_Pack_Transparent.webp`) under a grey gradient, and one button,
"3 pack perfect Tee", to that product.

Two Shopify limits found while uploading, both worked around in
`bad-era.css`: a section's Custom CSS may hold at most 500 characters, and its
validator refuses an empty `content` value. So no section carries Custom CSS;
the slabs' cement and seam are matched by section id in the stylesheet. If a
section key in `templates/index.json` or `sections/footer-group.json` is
renamed, rename it in `bad-era.css` too. `tools/validate.py` checks the
500-character limit.

## Tools

`tools/` regenerates the JSON and checks every setting against Horizon's
schemas. They expect a Horizon 4.5.0 checkout at `$HORIZON`
(`git clone --depth 1 https://github.com/Shopify/horizon`):

```sh
cd shopify/horizon-bad-era/theme
python3 ../tools/build.py          # settings_data, header and footer groups
python3 ../tools/build_index.py    # the home page
python3 ../tools/validate.py sections/header-group.json sections/footer-group.json templates/index.json
```

`build.py` writes the store's original settings in as the `Horizon` preset;
if the store's settings change in the theme editor, fetch the live
`config/settings_data.json` first and carry those changes over.
