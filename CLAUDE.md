# BAD ERA — Project Memory

BAD ERA is a premium dark-luxury / streetwear commerce brand. This repository builds two
things: the **public storefront** and **BAD ERA STUDIO** (the owner's private operating
system for the store).

**Read this file first, every session.** It is the condensed contract. The full authority
lives in the documents listed under "Sources of truth" below.

---

## Sources of truth (precedence order)

| Rank | Document | Authority |
|---|---|---|
| 1 | `docs/source/BAD_ERA_Master_Product_Engineering_Spec_v1.9.docx` (text: `docs/spec/master-spec-v1.9.md`) | Product, UX, visual, workflow and business intent |
| 2 | `docs/source/BAD_ERA_Claude_Build_Kickoff_Package_v0.2.docx` (text: `docs/spec/kickoff-v0.2.md`) | Security model, atomic commerce, fulfillment contract |
| 3 | `architecture/architecture-contract.md`, `architecture/security-contract-v0.2.md` | Runtime shape, dependency direction, security boundary |
| 4 | `supabase/migrations/0001…0009` | Exact table names, migration order |
| 5 | `architecture/application-folder-tree.txt` | Application folder boundaries |

Where v1.9 was intentionally conceptual about table names, migration order or folder
boundaries, the Kickoff v0.2 package wins. For everything else — product behaviour, visual
language, workflow — v1.9 wins.

Kickoff v0.2 supersedes v0.1. Master spec v1.9 supersedes v1.7.

---

## Non-negotiables

These are locked. Do not redesign, simplify away, or "improve" them without the owner
explicitly changing the spec.

### Brand & identity
- **The logos are locked** — owner-approved identity amendment of 5 November 2026
  (`brand/logo/README.md`), superseding the B–E monogram of master spec §0.1/§0.3.
  **PRIMARY** is the full **BAD ERA** lockup (oversized BAD, small italic ERA on its lower
  right): `brand/logo/primary-full-BAD-ERA/`, rendered by `BrandMark` — the homepage hero,
  the footer's signature (the lockup across the slab's full width), sign-in. **SECONDARY** is
  **BAD** alone, exactly the file first approved: `brand/logo/secondary-BAD/`, rendered by
  `SecondaryBrandMark` — the site header (owner's choice, 6 Nov 2026), icons, Studio's nav.
  The header carries the white BAD and the owner's black BAD and shows whichever suits what
  is under it (cement design, 12 Nov 2026). The hero shows the lockup whenever its headline
  is the brand name or empty (`heroShowsBrandMark`); any other words are a headline in the
  poster voice. The brand name is never typeset where the logo can stand.
  **Never** set either in a font, redraw, trace, reshape, slant, stretch, recolor or add
  effects, and never imitate the primary by typing "ERA" after the BAD artwork. Preserve
  aspect ratio and clear space (≥ ¼ of BAD's letter height; the PNGs carry it). ERA is a
  fifth of BAD's height: below ~48px tall use the secondary rather than shrink the primary.
  The retired monogram is kept, unused, in `brand/logo/legacy/`.
- Any logo visible *inside* a concept mockup is reference-only and never overrides the
  official artwork.
- The brand must feel editorial, cinematic, restrained, expensive, intentionally minimal.
  Not a generic Shopify theme. Not a SaaS dashboard.

### Photography
- **Final production photography does not exist yet.** The owner adds it AFTER the site and
  Studio are finished.
- Build every image as a replaceable slot: media asset ID, alt text, desktop focal X/Y,
  mobile focal X/Y, optional per-breakpoint override.
- **Never** bake mockup imagery into component code, CSS backgrounds, or layout assumptions.
- **Never** flatten an approved mockup into a background image. Rebuild every card, field,
  button and status as a real, accessible component.
- Replacing a placeholder with final photography in Studio must require **zero** code
  changes, CSS edits, or redeploys.

### Commerce
- **Stripe is payment truth.** The success page is never payment truth and never performs
  fulfillment. Only verified, idempotent webhooks mark an order paid.
- The checkout invariant, in full:
  `cart → durable checkout snapshot + inventory reservation → Stripe Checkout → verified
  webhook → one atomic order/inventory conversion → fulfillment groups`
- Inventory is **never** decremented because an item entered a cart.
- Sizes for initial apparel are **S / M / L / XL only**. Never seed or infer 2XL. (A concept
  mockup shows 2XL — that label is superseded and invalid.)
- Never fabricate API keys, Stripe price IDs, Supabase secrets, product photos,
  testimonials, stock counts, or shipping promises.

### Security
- The anonymous browser role gets **no** public-table grants. Storefront data is rendered by
  trusted Next.js server code, not by anonymous Data API reads.
- The Supabase service-role key is **server-only** and must never be importable from a
  client bundle.
- Studio authorization comes from the `studio_users` table — **never** from user-editable
  JWT `user_metadata`.
- Every `SECURITY DEFINER` function uses `search_path = ''` and schema-qualified names.
- Supplier costs, provider credentials, internal notes and audit data never reach the
  storefront or the browser.

### Editing guardrails
Studio edits content, not design. The Site Editor must **never** expose: arbitrary CSS,
arbitrary font family or font size, unrestricted color pickers on core brand components,
absolute positioning, raw HTML/JS injection, or any path from page copy to inventory /
payment / order / fulfillment data.

---

## Visual system

**The storefront is the cement design — owner-approved 12 November 2026**, chosen from
mockups and superseding the serif-and-hairline storefront look of master spec §1.1. Studio
keeps the earlier system (the second table). The approved mockup is the reference; see
"Cement design" below for the rules and `brand/texture/README.md` for the material.

| Storefront token | Value |
|---|---|
| Surfaces | The owner's **cement** (dark) and the same cement inverted and calmed (**pale**), plus near-black. Textures in `public/brand/texture/` |
| Text | Bone on dark, near-black on pale. Quiet text: steel on dark, graphite on pale |
| Colour | **None in the design.** The only colour on a page is in the photography |
| Headlines | The **poster voice**: Archivo, very condensed (62%), weight 800, capitals, sized to fill its column |
| Utility & nav | Small uppercase sans-serif, 0.14em tracking |
| Buttons | Pills: 1.5px outline or solid, bone on dark, black on pale |
| Seam | A stitched (dashed) line set in from the edge of a cement slab |
| Motion | Lines rise once; the hero eases back as the page slides over it; the bag slides in. Never bouncy. Respect `prefers-reduced-motion` |

| Studio token | Value |
|---|---|
| Backgrounds | Near-black / charcoal, subtle warm-black variation |
| Text | Bone / ivory / soft white; secondary gray. **No** bright dashboard blues |
| Accent | Restrained metallic / silver / stone |
| Borders | Hairline, low-contrast, deliberate |
| Headlines | Elegant editorial serif / high-fashion display |
| Utility & nav | Small uppercase sans-serif, generous tracking |

Semantic status color is used sparingly and **never alone** — always pair color with a label
or icon. On the storefront, sold out and errors are said in words in the surface's own
lettering.

Mobile is intentionally composed, not a squeezed desktop layout. One design system across
both. Never squeeze a five-card row into an unreadable horizontal strip on small screens:
a line-up is rows on a phone and three across on a computer.

---

## Technical foundation

- **Next.js App Router only** — never introduce the Pages Router
- Node 22 (`engines`, the Codespace and Railway all agree; `@supabase/supabase-js` 2.11x requires it)
- React + TypeScript throughout
- Tailwind CSS with centralized BAD ERA design tokens; component variants over per-page CSS
- Supabase: PostgreSQL + Auth + Storage
- Stripe Checkout + server APIs + verified webhooks
- Resend for transactional email
- Vercel deployment target
- v1 shipping: flat rate + Pirate Ship manual fulfillment (no carrier-rate API, no Rollo)

**Dependency direction — do not violate:**
```
UI  →  domain service  →  repository/query layer  →  Supabase/PostgreSQL
External webhook  →  verifier  →  domain service  →  transaction/idempotency  →  database
Provider adapter  →  normalized BAD ERA fulfillment state
```

Server Components are the default for reads. Client Components are limited to interaction.
Domain services own business rules — UI components never write tables directly. External
webhooks and privileged mutations terminate in Route Handlers that call domain services.

---

## Database — 62 tables

Apply migrations strictly in order `0001 → 0018`. Never hand-recreate the schema in the
Supabase dashboard. `supabase/seed.sql` is **development data only**.

`0010` through `0018` are BAD ERA additions, not part of the delivered Kickoff v0.2 package.
`0010` and `0011` fix defects found by executing the migrations and the acceptance matrix
against real PostgreSQL — static validation catches neither.

- **`0010`** — `convert_paid_checkout` used `on conflict (external_payment_intent_id)`
  against a **partial** unique index. PostgreSQL only infers a partial index when the
  statement repeats the predicate, so every call raised "no unique or exclusion constraint
  matching the ON CONFLICT specification". No verified Stripe payment could produce an order.
- **`0011`** — `release_checkout_inventory` assigned an untyped `case … end` (which resolves
  to `text`) into the `reservation_status` enum column, so every call raised. That is the
  only path that returns reserved stock, so expiry, payment failure and the abandoned-checkout
  sweep all failed: every abandoned checkout stranded its units permanently.
- **`0012`** — storage buckets: `media-public` (public read) and `media-private`
  (owner-only), with their `storage.objects` policies.
- **`0013`** — `page_sections.version`, a trigger-maintained monotonic counter, is the
  Site Editor's optimistic-concurrency token (§13.2). A live probe showed `updated_at`
  could not do the job: `now()` is transaction start time, so a stale write slipped
  through. `inventory_levels.version` already set this precedent.
- **`0014`** — Phase 9: a `private.rate_limit_counters` table with the
  `consume_rate_limit` RPC; `citext` moved out of `public`; and
  `studio_adjust_inventory` revoked from `authenticated`, which had published it
  at `/rest/v1/rpc/` for any signed-in customer. Both call sites use the
  service-role client, so the grant bought nothing.
- **`0015`** — registers the six information pages (`about`, `privacy`, `terms`,
  `shipping`, `returns-policy`, `support`) in `pages`. Phase 10 built their
  routes and linked the footer at them, but only `home` had a row, so the Site
  Editor listed one page and the owner could never write the content. No
  revisions or sections are created: publishing is the owner's act.
- **`0016`** — `ensure_page_draft`, the ONE way a draft revision is created.
  One transaction behind a row lock on the page, re-checking for a draft under
  the lock. The owner's first Site Editor session showed why: the TypeScript
  read the one-to-one `page_drafts` embed as an array, believed no draft
  existed, forked a rival revision and died on `page_drafts_pkey` inside the
  preview frame. Acceptance case 18 races two callers and asserts one draft.
- **`0017`** — Studio products. `studio_adjust_inventory` checked `auth.uid()`,
  but both callers use the service-role client, which carries no user, so
  **every Studio stock change raised "studio owner required"** and the
  movement never recorded who made it. It now takes `p_actor`, which
  `private.resolve_studio_owner` honours only for the service role (an
  end-user token can act only as itself) and re-checks against `studio_users`.
  Plus `studio_create_product`: product, options, variants, stock rows,
  starting-stock movements and set components in ONE transaction, always a
  draft, sizes S/M/L/XL only, a set never holds stock. Acceptance cases 19, 20.
  **Live:** applied as `0017a/b/c` (function bodies verified identical by
  md5). The repo's `drop` of the 0008 five-argument `studio_adjust_inventory`
  needs the owner's confirmation in the Supabase tool, so on the live project
  that old, unusable version still exists beside the new one. Every caller
  passes `p_actor`, so PostgREST resolves to the new one. When the owner can
  confirm, run: `drop function if exists public.studio_adjust_inventory(uuid,
  uuid, integer, public.inventory_reason, text);`
- **`0018`** — `claim_stripe_event` inserted `on conflict do nothing`, so after
  a FAILED attempt (the webhook answers 5xx so Stripe retries) every retry
  claimed nothing and was answered 200: a transient error in
  `convert_paid_checkout` lost a paid order for good. A retry now re-claims an
  event whose last attempt failed, or one stuck in `received` for 10 minutes;
  processed, ignored and in-flight events stay no-ops. Safe because the
  commerce RPCs are idempotent. Acceptance case 21 (fails on the 0008 body).
  **Live:** applied 12 Nov 2026, verified (retry clause, empty search_path,
  service_role only).

Migrations `0001-0009` are left byte-identical to the delivered package so their published
SHA-256 checksums still verify.

`supabase/schema.combined.sql` is the full combined schema for reference.

**Domain groups:** identity/admin · catalog · providers · customers/carts · inventory ·
orders/payments · fulfillment · returns/refunds · support · content/publishing · checkout
snapshots.

**Atomic commerce RPCs** (`0008`), all transactional and idempotent:

| RPC | Invariant |
|---|---|
| `reserve_checkout_inventory` | Row-locks inventory; prevents oversell; append-only movement |
| `mark_checkout_payment_pending` | Delayed payment keeps stock reserved — does **not** release |
| `release_checkout_inventory` | Releases exactly once on expiry / failure / cancellation |
| `release_expired_checkout_inventory` | Recovery sweep for abandoned checkouts |
| `convert_paid_checkout` | One transaction: order + item snapshots + inventory conversion + payment + fulfillment groups |
| `studio_adjust_inventory` | Owner-only audited adjustment; blocks system-only reasons. Takes `p_actor` (0017) |
| `studio_create_product` | (0017) Whole product or nothing; draft; S/M/L/XL; sets hold no stock |

Helpers: `private.is_studio_owner()`, `private.current_customer_id()`.
Stripe event claiming: `claim_stripe_event()` / `finish_stripe_event()`.

`src/lib/db/commerce-rpc.ts` is the RPC boundary, implemented against the server-only
admin client (it began as the v0.2 throwing placeholder). Every function there calls one
SECURITY DEFINER routine and parses its result strictly; it never pre-checks, retries or
splits an operation, because atomicity lives in PostgreSQL.

---

## Local database validation

There is no hosted Supabase project yet. `scripts/local-db.sh` runs the full schema against
a local PostgreSQL 16 cluster so migrations, RLS and the commerce RPCs can be verified
without one.

```sh
npm run db:start     # initdb, start on :5433, replay migrations + seed
npm run db:reset     # drop and replay from scratch
npm run db:verify    # assert the 62-table / RLS / owner-policy / search_path invariants
npm run db:types     # regenerate src/lib/db/generated.types.ts from the live schema
npm run db:acceptance   # the v0.2 acceptance matrix, including the last-unit race
```

The acceptance matrix (`tests/integration/sql/`) is where the real commerce guarantees are
proven — atomicity, idempotency and oversell protection live in PostgreSQL, not in
TypeScript. Run it after ANY change to a migration or an RPC.

`scripts/supabase-shim.sql` recreates the platform objects Supabase provides (the `auth`
schema, `auth.uid()`, and the `anon` / `authenticated` / `service_role` roles). It is for
local validation **only** and must never be applied to a hosted project.

When the hosted project exists, regenerate types with the official Supabase CLI or the
Supabase MCP `generate_typescript_types` tool — the output shapes are interchangeable.

---

## Stripe webhook contract

Read the body with `request.text()` **before** signature verification. Never call
`request.json()` first — Stripe signature verification requires the unmodified raw body.

| Event | Action |
|---|---|
| `checkout.session.completed` + paid | `convert_paid_checkout` |
| `checkout.session.completed` + unpaid delayed method | `mark_checkout_payment_pending` — **do not release stock** |
| `checkout.session.async_payment_succeeded` | `convert_paid_checkout` |
| `checkout.session.async_payment_failed` | Release reservation, mark `payment_failed` |
| `checkout.session.expired` | Release reservation, mark `expired` |
| Duplicate event ID | `claim_stripe_event` returns false — no second commerce action |
| Retry of an event whose processing FAILED | `claim_stripe_event` re-claims it (0018) and it is processed again |
| A checkout converted into an order | The order confirmation email is sent after the response (`after()`), once per order |

Return 5xx on transient failure so Stripe retries; event claiming makes it idempotent.

---

## Fulfillment — provider-agnostic

One internal adapter contract (`src/lib/fulfillment/contract.ts`). Storefront, cart, order
and Studio business logic must contain **zero** provider-specific branching. New providers
implement the contract; provider auth, payload shapes, status names and retries stay inside
the adapter.

**Inventory / fulfillment modes** (owner-facing label → technical enum):

| Owner sees | Enum |
|---|---|
| I stock this | `STOCKED` |
| Supplier stocks this | `SUPPLIER_STOCKED` |
| Made when ordered | `MADE_TO_ORDER` |
| I send orders manually | `MANUAL_SUPPLIER` |
| Don't track quantity | `UNTRACKED` |
| *(deferred)* | `PREORDER` |

The owner-facing label is primary in the UI; the enum is small supporting metadata.

**Canonical provider states:** `PENDING_SUBMISSION → SUBMITTED → ACCEPTED → IN_PRODUCTION →
SHIPPED → DELIVERED`, plus `ACTION_REQUIRED`, `REJECTED`, `CANCELLED`. Always preserve the
raw provider status alongside the canonical one for diagnostics.

**Provider lifecycle:** `DRAFT → SAMPLE_TESTING → SANDBOX/TEST → LIVE_MANUAL →
LIVE_AUTOMATED → DISABLED`. Auto-submit is **OFF** by default for every new provider and
newly mapped product. Physical sample approval is a business gate.

**Rules that keep paid orders safe:**
- A successful payment is durable order truth. A provider failure changes fulfillment state
  and can never erase or invalidate the paid order. `ACTION_REQUIRED` is an operational
  state, not a payment state.
- Never submit a supplier order from the browser success page.
- Never submit a supplier order inside the same transaction that records Stripe payment truth.
- Retry reuses the same submission key / idempotency context — repeated clicks can never
  create a second provider order. Reconcile before re-submitting after a timeout.
- Never automatically retry non-retryable failures (validation, out-of-stock, rejection).
- Supplier quantity is provider data. It is **never** treated as BAD ERA on-hand inventory.
- A mixed cart produces **one** BAD ERA order with **independent** fulfillment groups.
- Changing a product's future provider never mutates historical orders.

**Issue codes:** `SUBMISSION_FAILED`, `PROVIDER_REJECTED`, `SUPPLIER_OUT_OF_STOCK`,
`VARIANT_MAPPING_ERROR`, `PROVIDER_AUTH_ERROR`, `INVALID_FULFILLMENT_ADDRESS`,
`PROVIDER_RATE_OR_QUOTE_ERROR`, `UNKNOWN_PROVIDER_ERROR`.

**Recovery actions:** Retry Submission · Fulfill Manually · Contact Supplier · Update
Mapping · Replace Item (requires recorded customer consent) · Correct Address (never mutates
the original order snapshot) · Cancel/Refund. Recovery attempts are append-only; resolved
issues stay in history.

Manual Supplier is a **first-class provider type, not a temporary hack**. `SUBMITTED` is not
`SHIPPED`. Opening a supplier portal changes no state.

---

## ARCHIVE 01 — locked product contract

A finite sell-through of genuine early BAD ERA inventory. It must feel intentional and
historical, **never** like a clearance page. No SALE / CLEARANCE / % OFF / countdown /
flashing badge / urgency timer / bargain-bin language, ever.

| Product | Price | Variants | Rules |
|---|---|---|---|
| BAD ERA Original Tee — Archive 01 | $30.00 | Black; **S / M / L only** | Track inventory per size. Restock: NEVER. Continue-selling: OFF |
| BAD ERA Original Crossbody | $25.00 | Black / Red / Blue | ~90 bags total (informational). Exact per-color counts entered in Studio. Restock: NEVER |
| Original Era Set | $45.00 | 1 Tee + 1 Crossbody | **Virtual composite. Never holds its own stock count** |

**Bundle math:** sellable quantity for a chosen combination = `min(selected tee-size
available, selected bag-color available)`. Generally `floor(min(aᵢ / qᵢ))` across tracked
components. Standalone and bundle purchases draw from the **exact same** variant pools.

A paid Medium + Blue set decrements Tee/M by 1 and Crossbody/Blue by 1. The order may show
one customer-facing bundle line, but must persist the component variants internally so
packing is unambiguous.

**Storefront stock messaging** (thresholds configurable in Studio; exact counts stay private
unless the owner enables them):

| Available | Message |
|---|---|
| > 10 | IN STOCK |
| 5–10 | LIMITED AVAILABILITY |
| 1–4 | ONLY A FEW LEFT |
| 0 | SOLD OUT |

Homepage module: **FROM THE ARCHIVE** / "The pieces that came first." Three-card editorial
row on desktop, stacked on mobile. Entirely enable/disable-able from Studio without deleting
products or code. Prices derive from commerce data — never a duplicated editable string.

After depletion, products stay viewable as ARCHIVED / SOLD OUT with purchase controls
disabled. Product history is never deleted.

---

## Information architecture

**Public:** `/` · `/products/[slug]` · `/cart` · `/checkout` · `/account` (+ `/orders`,
`/orders/[id]`, `/profile`, `/addresses`) · `/support` · `/returns` · `/about` · `/privacy` ·
`/terms` · `/shipping` · `/returns-policy`

**Studio:** `/studio` · `/site` (+ `/[page]`) · `/edit/[page]` (on-page editor) · `/products` (+ `/[id]`) · `/inventory` ·
`/orders` (+ `/[id]`) · `/customers` (+ `/[id]`) · `/fulfillment` (Overview · Ready to Ship ·
Supplier Orders · Providers · Action Required · Shipments · History) · `/returns` ·
`/support` · `/media` · `/publishing` · `/settings`

**Deferred — do not ship in v1:** `/lookbook`, ERA 00 editorial landing, Rollo Wireless
printing, multi-employee roles, live carrier rates.

**Homepage 3.0 structure:** header → cinematic hero (single SHOP NOW; **no** "Not a Scammer"
subtitle) → trust strip → ERA campaign feature → Featured Drops (Studio-curated) → editorial
story row (three tiles) → footer. The four-tile category row
(Tops/Outerwear/Accessories/Lookbook) was **removed** from the approved revision.
The cement design keeps this structure and the same section types; it changes how each is
drawn (the campaign feature is the cement statement slab, the story row is the photo story
on black).

---

## Order & content state machines

**Order:** `PENDING_PAYMENT → PAID → UNFULFILLED → IN_PROGRESS → FULFILLED`, plus
`CANCELED | PARTIALLY_FULFILLED | REFUNDED | PARTIALLY_REFUNDED`.

Keep `payment_status`, `fulfillment_status`, `return_status` and `refund_status` as
**separate fields**. Never collapse operational truth into one overloaded badge.

**Returns:** `REQUESTED → REVIEW → APPROVED → RECEIVED → REFUNDED`, plus
`REJECTED | CANCELED | CLOSED`. **Refund ≠ restock** — restock is an explicit, separate
per-item Studio decision after receipt.

**Publishing:** `DRAFT → PREVIEW → PUBLISHED → ARCHIVED`. Every publish creates an immutable
revision snapshot; live points at one published revision. Draft edits never overwrite live
in place. Rollback republishes an older revision as a *new* revision — it never erases
history. If publish fails, live stays on the last known-good revision.

Orders snapshot customer / shipping / item / price / display data. **Never** render a
historical order from mutable current product records.

---

## Site Editor

Schema-driven, not a one-off homepage editor. Three panes: page + section tree (left), live
draft preview at desktop/tablet/mobile (center), schema-generated inspector (right).

Build a typed **Section Registry** — never store arbitrary HTML. Each `section_type` maps to
a React renderer, a Zod schema, default data, allowed variants, an inspector definition and a
migration version.

Registered v1 sections: `hero.editorial` · `trust.strip` · `campaign.feature` ·
`product.rail` · `editorial.story_grid` · `archive01.feature` · `newsletter` ·
`legal.prose` (Phase 10, for policy pages) · `site.header` · `site.footer` ·
`shop.catalog` · `product.wording` · `site.bag` (see "Menu, footer, Shop & product
wording").

Field types: text (with max-length guidance) · restricted rich text · media (asset id, alt,
focal X/Y, optional mobile override) · product reference · collection reference · CTA (label,
destination, enabled) · boolean visibility · enum of approved variants · ordered reference
list.

Autosave draft with visible Saving / Saved / Error. Typography is locked — changing the words
"BAD ERA" to other text keeps the exact assigned display style. Give character guidance and
warnings, never freeform design controls.

---

## Domain layer (Phase 1)

```
src/lib/
  settings/store.ts               typed site_settings reader
  inventory/availability.ts       PURE rules: bundle math, stock states, clamping
  catalog/availability-lookup.ts  the ONE place sellable quantity is resolved
  catalog/queries.ts              customer-safe product/variant projections
  cart/service.ts                 cart lines, server-derived prices
  checkout/create-checkout.ts     snapshot -> reserve -> Stripe session
  orders/queries.ts               order reads from immutable snapshots
  db/commerce-rpc.ts              the SECURITY DEFINER RPC boundary
```

Rules that hold across this layer:

- **Availability is resolved in exactly one place.** `resolveSellableQuantities()` — so a
  bundle can never look sellable on the product page and unsellable in the cart.
- **Prices are never accepted from a client.** `cart_items` stores only variant and
  quantity; the price is read fresh and frozen only into the checkout snapshot.
- **Pre-checks are not guarantees.** Availability checks in TypeScript are fast rejections.
  Oversell protection is `reserve_checkout_inventory`, which takes row locks.
- **Catalog and order reads run on the service-role client**, which bypasses RLS, so each
  function lists its columns explicitly and is responsible for leaking nothing. Never
  `select("*")` on a table that has cost, credential or internal columns.
- **No fabricated values.** Flat shipping has no default: checkout fails loudly with
  `MissingSettingError` until the owner configures it.
- **Failed checkout creation releases its reservation** rather than stranding stock.

---

## Storefront (Phase 2)

```
src/components/
  ui/logo.tsx              BrandMark (primary BAD ERA) + SecondaryBrandMark (BAD). Images only.
  ui/media-slot.tsx        Every editorial image. Renders a placeholder until Studio fills it.
  ui/poster.tsx            The poster voice, the stitched seam, the pill arrow
  storefront/site-header.tsx   Locked global component (+ PhoneMenu)
  storefront/site-footer.tsx   Locked global component
  storefront/product-card.tsx  Price from commerce data, availability from stock state
  storefront/variant-picker.tsx  Client. Sold-out variants disabled but legible
  storefront/cart-lines.tsx      Client. Mutations go through Server Actions
  (bag, photo zoom, buy bar: see "Cement design")
  sections/                Section renderers, one per registered section_type
src/lib/cms/
  sections.ts              Typed section payloads + MediaSlot/CTA field types
  default-home.ts          Default Homepage 3.0 content — the Phase 4 seam
```

Rules that hold across the storefront:

- **The homepage renders from typed section payloads, not JSX literals.** Phase 4
  replaces the `DEFAULT_HOME_SECTIONS` import with a `page_sections` read and the
  renderers do not change. `renderSection` is exhaustive, so adding a section type
  without a renderer is a compile error rather than a blank page.
- **Every image is a `MediaSlot`.** Asset id, alt text, and independent desktop and
  mobile focal points. Final photography drops in from Studio with no code change.
  Never a CSS background, never a baked-in mockup.
- **Optional product surfaces degrade; commerce surfaces do not.** `safeCatalogRead`
  lets a product rail render nothing when the catalog is unreachable, so the brand
  page survives an outage. Never wrap a cart, checkout, inventory or order read in it —
  and a PDP catalog failure rethrows rather than rendering a misleading 404.
- **The display serif needs `lnum`.** Without lining figures forced in the theme,
  "ERA 00" renders as "ERA oo". (Studio and sign-in; the storefront's headlines are the
  poster voice, which `.storefront .font-display` applies to every storefront page.)
- Newsletter signup belongs to the footer only. The `newsletter` section type stays
  registered for other pages.
- Social links are owner-owed. Do not invent handles to fill the footer.

## Studio (Phase 3)

```
src/components/studio/
  nav.ts                   Navigation model + active-route matching
  studio-nav.tsx           Client. Desktop rail, mobile drawer
  top-bar.tsx              Environment + save state
  primitives.tsx           PageHeader, Panel, StatusChip, EmptyState, LoadError
  product-form.tsx         Client. Product fields
  variant-editor.tsx       Client. Variant fields (never quantity)
  inventory-table.tsx      Client. Audited +/- and absolute set
  media-library.tsx        Client. Upload, alt text, archive
src/lib/studio/
  dashboard.ts             Real-record summaries only
  products.ts   product-types.ts    server read / client-safe split
  inventory.ts  inventory-actions.ts
  media.ts      media-types.ts  media-actions.ts
  product-actions.ts
```

Rules that hold across Studio:

- **A `server-only` module may never be imported by a Client Component**, not even
  for a helper. Each server module has a `*-types.ts` sibling holding the shapes
  and pure helpers; the client imports that. Importing a runtime value across
  that line is a build failure, which is the guard working.
- **A failed read renders as a failure, never as a zero.** `LoadError` exists so
  the owner never acts on a fabricated "0 orders" that is really a broken query.
- **Quantity is never a form field.** Product and variant forms edit labels,
  price and policy; stock changes only through `studio_adjust_inventory`, which
  re-verifies ownership in PostgreSQL and writes an append-only movement. The
  one place a count is typed outside Inventory is **New product**'s starting
  stock, and it is written the same way: an audited `initial_stock` movement
  inside `studio_create_product`, never a bare number.
- **Authorization is checked twice**: `requireStudioOwner()` in the action for a
  clean message, and again inside the RPC as the real boundary.
- **Archive over delete.** Media archiving is refused while an asset is still
  referenced; variants deactivate rather than delete so order history survives.
- Owner-facing mode labels ("I stock this") are primary; the enum is metadata.
- Studio never displays a third party as "connected" — only whether BAD ERA has
  it *configured*, which is checkable without asserting something unverified.

## Site Editor (Phase 4)

```
src/lib/cms/
  registry.ts          Zod schemas + inspector definitions per section_type
  pages.ts             Draft/published revision reads
  page-actions.ts      Autosave, publish, rollback
  default-home.ts      Fallback only — the database is now the source
src/components/
  sections/render.tsx  The ONE renderer, shared by the page and the preview
  studio/site-editor.tsx  Three-pane shell, autosave, publish
  studio/inspector.tsx    Schema-generated fields
```

Rules that hold across the editor:

- **The inspector has exactly six field kinds**: text, textarea, media, cta,
  productList, repeater. There is no colour, font, size, spacing, CSS or HTML
  field, and that absence *is* the guardrail. `tests/unit/section-registry.test.ts`
  fails the build if a seventh kind appears.
- **A draft is always a separate revision.** Migration `0006` triggers reject any
  update to a published revision or its sections, so publishing is a state flip
  on the draft, never an edit of live content. Verified against the live
  database: a direct `UPDATE` on the live revision is rejected.
- **Publishing validates every section first.** If any fails, nothing is written
  and live keeps serving the previous revision.
- **Rollback republishes an old revision as a NEW one.** History is append-only.
- **The preview renders through `renderSections`, the same function the public
  page uses.** A preview that renders through a different path is a preview that
  lies. It is owner-gated and `force-dynamic` so draft content never reaches the
  public cache.
- **The preview is a read and has no Studio chrome.** Studio is split into route
  groups: `studio/layout.tsx` is the gate only (sign-in, MFA), `(workspace)/`
  draws the nav rail and top bar, and `(fullscreen)/` holds the editors and the
  preview, outside it. A nested layout cannot remove what a parent draws, which
  is why the earlier "bare" preview layout still showed Studio inside the frame.
  The preview calls `getExistingDraft`, never `getOrCreateDraft`.
- **One-to-one embeds are objects, not arrays.** `page_drafts`,
  `variant_financials`, `supplier_tasks` and the other relations whose FK is a
  primary or unique key come back from PostgREST as a single object or null.
  `scripts/gen-types.mjs` once marked every relation one-to-many, so indexing
  `page_drafts[0]` typechecked and was always undefined; it now matches the
  official generator. Do not cast embedded results to hand-written shapes —
  the cast is what hid it.
- **The homepage falls back to `DEFAULT_HOME_SECTIONS` when the published read
  fails.** `next build` prerenders that page, and a build that fails when the
  database is down cannot ship a hotfix. The failure is logged loudly.

## Click-to-edit (on-page editor + clickable Site Editor preview)

The owner's way in is the page itself: "Edit this page" on the live site, or
Studio → Site → Edit on the page. Computer: type in place. Phone: tap, edit in
a bottom sheet. The Site Editor ("All fields") is the same engine beside the
full field list, with a preview you can click.

```
src/lib/cms/
  edit-targets.ts      data-be-edit targets, registry resolution, change count
  edit-messages.ts     Site Editor <-> preview postMessage protocol (validated)
src/components/studio/
  on-page/on-page-editor.tsx  inline-text-editor.tsx  field-sheet.tsx
  media-field.tsx      photo field: upload, library, tap-to-set focal point
  preview-bridge.tsx   the preview frame's half of click-to-select
  edit-surface.ts      what is under the pointer (shared)
  use-section-autosave.ts    versioned, debounced saves (shared)
src/components/storefront/owner-edit-link.tsx
src/app/studio/(fullscreen)/edit/[page]/page.tsx
```

Rules that hold across click-to-edit:

- **A click can only reach a registry field.** Renderers mark elements with
  `data-be-edit="<sectionKey>::<path>"` via `editAttrs()`, which resolves the
  path against `SECTION_REGISTRY` and emits nothing for a path it does not
  declare. `applyFieldEdit` refuses any other key. The six field kinds remain
  the whole surface; the server still re-validates every save with Zod.
  `tests/unit/click-to-edit.test.tsx` renders every section and checks every
  mark resolves.
- **Customers never get the marks.** Only `{ editing: true }` adds them, and
  only the two owner-gated `(fullscreen)` routes pass it — the test sweeps the
  source tree and fails if a third caller appears.
- **What the owner edits is the server render.** Each save re-renders the page
  through `renderSections`; the client never imitates the page. In-place typing
  lays a text box over the element using its computed typography (copied,
  never chosen) and hides the element — never `contentEditable` on
  React-owned DOM, which breaks the next refresh. The box leaves only once the
  saved text is in the new render.
- **Words are hit only where the words are.** A headline is a full-width
  block; `editableAt` checks the text's line boxes, so a click beside it
  reaches the photo underneath. Found by driving the editor.
- **postMessage is checked both ways**: expected window AND origin, and only the
  exact message shapes in `edit-messages.ts`. A message can select a field or
  ask the preview to re-fetch; nothing in one is executed or rendered.
- **Photos render because `readRevisionSections` resolves them.** Payloads hold
  only `mediaAssetId`; `attachMediaUrls` fills `url` (public bucket, not
  archived, one query). Before this nothing did, so a chosen photo never
  appeared. Mobile and desktop focal points are now both honoured.
- **An information page is started by the owner, empty.**
  `startPageContentAction` adds one `legal.prose` section headed with the
  page title and an empty body — never placeholder policy text. Before it the
  editors had no way to add a section, so those pages could not be written.
- **Uploads allow 25 MB** (`serverActions.bodySizeLimit`); the 1 MB default
  refused phone photos. Vercel's 4.5 MB request cap still applies there — see
  `docs/LAUNCH_READINESS.md`.

## Menu, footer, Shop & product wording

The owner edits these like the homepage, in the same two editors with the
same draft → publish → rollback. Studio → Site lists them first: **Menu &
footer** (page `site`, kind `global`), **Shop** (`shop`, `/shop`) and
**Product pages** (`product`, no single route). Menu & footer also holds
**Bag & buy buttons** (`site.bag`): the slide-in bag's words and what every
buy button says.

```
src/lib/cms/
  default-pages.ts     shipped wording (also the outage fallback), pickSection, chromeFrom
  system-pages.ts      EDITABLE_PAGES + ensureEditablePages (insert-if-missing)
src/components/
  storefront/storefront-frame.tsx  header + page + footer, for the layout AND both editors
  storefront/nav-link.tsx          one link: shown/hidden, stand-ins, external = new tab
  sections/page-sections.tsx       ShopCatalog, ProductPage
  studio/editable-page.tsx         editablePageView: what each template looks like in an editor
```

Rules that hold here:

- **Defaults are the wording the site already shipped, word for word.**
  Registering a page or opening its editor changes nothing a customer sees;
  only Publish does. Social links start EMPTY and the product note starts
  empty — handles and shipping promises are the owner's to give.
- **These pages are registered by code, not a migration.** `getOrCreateDraft`
  and Studio → Site call `ensureEditablePages()`, which inserts any missing
  `pages` row and never updates one. The live project was not reachable from
  the build session; this keeps it from depending on a migration being run.
  A first draft of one of these templates is seeded from `TEMPLATE_DEFAULTS`.
- **Always shown.** `alwaysShown` in the registry: the Site Editor offers no
  hide toggle, `saveSectionAction` forces `enabled: true`,
  `setSectionEnabledAction` refuses, and `pickSection` renders them shown
  whatever is stored. Hiding the menu or the Shop grid breaks the store; it
  does not restyle it.
- **Account, Cart and the logo are not content.** The menu holds only the
  owner's links; those three are fixed in `SiteHeader`, as is the word Menu.
  On a phone the header is the logo, Menu and Cart; the owner's links and
  Account are behind Menu (`PhoneMenu`), one to a row. While the owner edits
  the menu on a phone the links are laid out under the header to be tapped.
- **A section added to a template later reaches existing drafts.**
  `getOrCreateDraft` tops a draft up with any `TEMPLATE_DEFAULTS` section it
  lacks (the bag's wording arrived after the menu and footer). New fields on
  an existing section carry a Zod `.default()`, so content saved before them
  still parses and shows what it showed.
- **Lists the owner manages carry `newItem`** (menu, footer and social links).
  Only they get add / remove / reorder, capped at the schema's max; a fixed set
  (the three story tiles) keeps its count. Clicking one link opens the whole
  list (`ResolvedField.listPath`); an empty list shows a stand-in that opens it.
- **The menu and footer render through `renderSections`** inside
  `StorefrontFrame`, in the public layout and both editors. While editing, the
  header's section wrapper is `display: contents` — any box would end the
  sticky header's range at its own bottom edge.
- **Product page words are shared; the product's own are not.** The wording
  section renders around a real live product (`sampleProduct` prefers an
  Archive 01 piece with a description). Archive-only lines appear as stand-ins
  on other products while editing, so every word is reachable from any one.
- **Every storefront route stays dynamic** (`ƒ` in the build output), so a
  published menu reaches every page on the next request.

The Codespace keeps itself current: `.devcontainer/start.sh` fetches and
fast-forwards on every start, reinstalls when `package*.json` changed, and
restarts a running site. It never discards work — it restores CLAUDE.md only
when Next's generated agent-rules block is the file's ONLY change — and skips
the update, saying so, when anything else is uncommitted.

## Cement design (owner-approved 12 November 2026)

The storefront's look, chosen by the owner from mockups (the approved one:
homepage, product page, slide-in bag, phone buy bar). It replaced the serif
storefront and retired the earlier ambient light (header underglow, hero
spotlight, archive shelf light). The mockup's movable light on the product
page was built and then **replaced by a photo zoom the same day, at the
owner's request** — do not bring the light back.

```
brand/texture/                 the owner's cement (master) + README: palette, rules
public/brand/texture/          cement / pale cement, upright and on its side
src/app/globals.css            "The cement system": surfaces, poster, pills, header tones,
                               drawers, the photo stage and zoom, the buy bar
src/components/ui/poster.tsx   Poster (line breaking + sizing), Stitch, Arrow
src/components/storefront/
  storefront-shell.tsx   Client. The frame, the bag (right) and phone menu (left) slabs
  shop-context.tsx       the bag, its words and how to open it, for every button
  header-buttons.tsx     Cart (a real link that slides the bag in) and Menu
  add-to-bag.tsx         the buy button; a card's add / choose / sold out
  photo-zoom.tsx         Client. A product photo opened full screen, zoomed
  card-photo.tsx         Client. A card's photo: a link that zooms where it stands
  product-detail.tsx     first photo + pale buy panel + more photos + phone buy bar
  site-effects.tsx       Client. Header tone, hero easing, posters rising
src/lib/cart/bag.ts  bag-types.ts   the bag as drawn: server read / client-safe shapes
```

Rules that hold across the design:

- **The look is fixed; Studio edits words and photos.** No section reads a
  face, size or colour from content. A poster is sized by the design to fit
  whatever the owner writes: `Poster` breaks the words into lines, works out
  how wide the widest line sets from the face's measured letter widths, and
  CSS sizes it to the column. Counting letters was tried and broke
  "CROSSBODY" mid-word, because an M is three I's wide.
- **No colour in the design.** Cement, pale cement, bone, black and shade.
  `tests/unit/cement.test.tsx` fails if a hue is written into the cement
  styles. A zoomed photo is the owner's photo, larger: no filter, no overlay.
- **The cement is a brand surface, not a photo slot.** It is not swapped from
  Studio. Photos are still `MediaSlot`s and still replaced with no code change.
- **The header follows what is under it.** Each section says `data-tone`
  (dark or light); `SiteEffects` gives the header that tone, and CSS (`:has`)
  gets a page that opens on pale cement right before any script runs.
- **The bag never leaves the page, and never does sums.** Adding a piece
  calls `addToCartAction(variantId, 1)` and slides the bag in with the
  `BagView` the server returned. Prices, totals and the count are read from
  that; the browser sends back a variant or a quantity, never a price. The
  layout reads the bag for the first paint (`readBagForRender`: no cart is
  created, a failed read is an empty bag). `/cart` and `/checkout` remain
  full pages, and Cart is a real link to `/cart`, so it works without script.
- **A slab that is open owns the keyboard.** The page behind is `inert`,
  Tab stays inside, Escape closes, and focus returns to what opened it.
- **Every product photo can be zoomed** (`PhotoZoom`). A tap or click opens
  it out of its place to fill the screen, already zoomed in on the spot that
  was touched (whole, from the keyboard). Touch: pinch, drag, double-tap; at
  full view a sideways swipe is the next photo and a pull down closes. Mouse:
  move to look around, click to zoom out or in, wheel to zoom. Keys: + − 0,
  arrows, Escape. Touches are taken over only inside the zoom, so a swipe on
  a photo on the page still scrolls. It opens with the copy already on screen
  and fades in the largest one (`sizes="300vw"`); a photo is only as sharp
  zoomed as the file the owner uploaded. Offered only on the public site
  (`shop.interactive`), never in the editors.
- **A card's photo zooms where it stands** (owner's request): the same zoom,
  opened from the line-up without leaving it, showing every photo of the
  piece. The photo is still a real link to the product page (`CardPhoto`),
  so it goes there before script loads, with a modifier key, in the editors
  and when there is no photo. Inside the zoom the piece's name is a link to
  its page, and the name and button under the photo are unchanged, so the
  product page is never further away than it was.
- **Whatever fills the screen holds the page.** The bag, the menu and the
  zoom all make the page behind `inert` and stop it scrolling
  (`shop.holdPage` for the zoom, which is portalled out of the frame).
- **On a phone, Add to bag stays in reach**: a bar along the bottom of the
  product page whenever the page's own button is out of sight. It adds the
  chosen variant, exactly as that button would, and steps aside for the bag.
- **Never `disabled` while saving** on the control that triggered the save
  (it drops keyboard focus); `aria-busy` says it and the button eases back.
- **Decoration never takes a click.** The seam, the hero's shade and the
  zoom hint are `pointer-events: none`; the on-page editor looks through
  them. The hints become tappable only while the owner is editing.
- **In the editors nothing opens.** `StorefrontFrame` is given the visitor's
  bag only by the public layout; without it the shell provides the words and
  no slabs. The bag's words are edited on the Menu & footer page, where
  `BagWording` lays them out (customers never get that block).
- **Sold out is said once**, on the button. A card with sizes or colours
  links to the product page rather than guessing one (its button; its photo
  zooms).

`tests/unit/cement.test.tsx` holds all of the above.

## Products & product photos

The owner's way to stock the store: Studio → Products → **+ New product**
(Archive 01 is one tap per piece; name, price, sizes, stock and an optional
description on one form), then the product's **Photos** tab, then
**Make it live**. The first photo is the main one: on every card, in the
bag, and leading the product page. Customers can zoom into every photo, so
the largest file the owner has is the one to upload.

```
supabase/migrations/0017_studio_products.sql   create product; actor-checked stock adjust
src/lib/studio/
  new-product-types.ts   PURE: answers -> options/variants/payload, set expansion, starters
  new-product.ts         set-piece candidates, taken handles
  product-actions.ts     createProductAction, setProductStatusAction (+ existing edits)
  product-photos.ts  product-photo-types.ts  product-photo-actions.ts
src/lib/catalog/
  photos.ts              mainPhoto / galleryFor / photoSlot (pure)
  variant-choice.ts      option picking (pure)
  invalidate.ts          expire the catalog cache from a Server Action
src/components/studio/  new-product-form.tsx  product-photos-editor.tsx  product-live-bar.tsx
src/components/storefront/  product-detail.tsx (gallery + picker share the chosen variant)
```

Rules that hold here:

- **A product is created whole or not at all, and always as a draft.** The
  database writes every row in one transaction; going live is a separate,
  deliberate **Make it live**. A refused product leaves nothing behind.
- **A set's variant ids are read on the server.** The browser names the piece
  products only; the action expands them to real variants itself, and the
  database refuses set pieces that are inactive, archived or sets themselves.
- **Starters invent no stock.** Names, prices and choices come from the locked
  Archive 01 contract; counts are always the owner's. Their handles match the
  homepage's `archive01.feature` `productHandles` — a test holds that.
- **Sizes are S / M / L / XL**, enforced by the size chips, the action's schema
  and the database.
- **A product photo is a `product_media` link.** The first is the main photo
  (every card). A photo may belong to one variant; the product page shows the
  chosen variant's photos first and never another variant's. Removing a photo
  removes the link only; archiving the asset is refused while a product shows it.
- **Never disable a control while a save is in flight if the click that
  triggered the save is that control.** Typing a description then tapping the
  photo blurs the field (saving it) on the same tap; a disabled photo
  swallowed the tap. Found by driving the editor.
- **Option picking changes one option and keeps the others.** The old picker
  mapped every value to the first variant carrying it, so on the Era Set
  "M / Blue" was unreachable. `variant-choice.ts`, covered by
  `tests/unit/products-and-photos.test.ts`.
- **Every product change expires the `catalog` cache tag** (`updateTag`).
  Revalidating page paths alone left the 60-second data cache in place.
- Action ids are validated with `z.uuid()` (RFC 4122). The dev seed's
  hand-written ids (`11000000-0000-…`) fail it; live ids are
  `gen_random_uuid()`. Test Studio mutations against generated ids.

## Selling setup: shipping, order email, customer accounts (Phase 12)

The three things between the keys and a working store, built at the owner's
request (12 November 2026), plus two defects found on the way.

```
supabase/migrations/0018_stripe_event_retry.sql   failed Stripe events are retried
src/lib/settings/shipping.ts      PURE: the shipping rule, money parsing
src/lib/settings/store.ts         readShippingRule / getShippingRule, readOrderEmailWords
src/lib/studio/settings-actions.ts   save shipping, save email words, send a test
src/lib/email/
  layout.ts                PURE: the email frame (palette, logo image, button)
  order-confirmation.ts    PURE: the order email; Studio's preview uses it too
  account-emails.ts        PURE: confirm email, reset password, already registered
  resend.ts                the one POST to Resend, with an idempotency key
  order-emails.ts          send once per order, record the outcome; status read
src/lib/studio/order-email-actions.ts   the owner sends it (again) from an order
src/lib/auth/actions.ts           + signUp, requestPasswordReset, confirmEmailLink, setNewPassword
src/lib/account/link-customer.ts  a confirmed account gets its customer record
src/lib/orders/address.ts         PURE: the ONE reader of order address snapshots
src/app/sign-up  forgot-password  auth/confirm  (storefront)/account/password
src/components/studio/  shipping-settings-form  order-email-form  order-email-panel  settings-fields
src/components/auth/    account-form  auth-page
```

Rules that hold here:

- **Shipping still has no default.** The owner sets a flat charge per order
  (0 = always free) and optionally a "free over" amount. Checkout charges and
  the checkout page shows it through the same `shippingCentsFor`, so the
  amount shown is the amount paid. Unset, checkout refuses and the summary
  quotes no number.
- **One confirmation email per paid order.** The webhook returns the order it
  converted and sends the email in `after()`, never on the success page and
  never inside the payment transaction. Each order has ONE
  `integration_events` row (`order-confirmation:<order id>`); the automatic
  send inserts it first, so a replay finds it and stops. The row records
  sent / failed (with Resend's reason) / ignored (email not set up), which the
  order page shows with **Send email / Send again**. An email failure never
  touches the order.
- **The email says only what is true.** Lines, totals and address come from
  the order's snapshot. The owner edits subject, heading, message, sign-off
  and reply-to (`{name}`, `{order}`); the layout is fixed. The default promises
  no shipping notice, because none is sent. The logo is the approved image;
  every typed value is escaped.
- **Every account email is BAD ERA's, through Resend.** The server asks
  Supabase for a one-time token (`auth.admin.generateLink`) and mails a link to
  `/auth/confirm`. Supabase's built-in mailer only reaches the project team,
  and this needs no Auth URL settings. Opening `/auth/confirm` uses nothing:
  the customer presses a button (`confirmEmailLinkAction` → `verifyOtp`), so a
  mail scanner that opens links cannot spend the token.
- **Nothing a visitor sees says whether an address has an account.** Sign-up
  answers the same for a taken address (the inbox gets "you already have an
  account"); reset answers the same for an unknown one. Sign-up, reset and the
  email link are rate limited per IP and per email, failing closed.
- **No email, no accounts.** Without Resend, sign-up says accounts are not
  open yet (checkout never needs one) and creates no user, since nobody could
  confirm it.
- **One address reader.** Checkout writes `{ name, line1, line2, city, region,
  postalCode, country, phone }`; every screen reads it through
  `readOrderAddress`, which also accepts the older snake_case spelling. Four
  screens had read `recipient_name` / `postal_code` / `country_code`, so every
  real order showed no name, postcode or country, including on Ready to Ship.
- **Form actions reset their fields.** The account forms and sign-in submit
  with `onSubmit` so a wrong password does not also wipe the typed email.
  Found by driving the forms.
- Studio's home shows **Before you can sell** (shipping, a live product,
  Stripe, Resend) until all four are done.

`tests/unit/selling-setup.test.ts` holds all of the above.

## Shopify starter store (owner's decision, 13 November 2026)

Most fulfillment companies only connect to Shopify, so the owner sells
made-to-order clothing (tees, hoodies) from a Shopify store,
`urbadera.myshopify.com` (Basic), until there is profit to buy in bulk.
badera.world and Studio stay built and saved for that stage; nothing here
replaces them.

- **The theme lives in `shopify/horizon-bad-era/`**: only the files that
  differ from Shopify's Horizon 4.5.0, plus tools that regenerate and
  validate them against Horizon's schemas. Read its README first.
- **`BAD ERA — Entry page` (`191422758995`) is the live theme** (published
  2 Dec 2026 at the owner's word; the landing and the drop published 10 Dec
  2026, also at the owner's word): a copy of `Horizon` whose home page opens
  on the landing (below) and whose products page opens on the drop. The
  entry hero (photo or phone video, flickering logo, ENTER) is kept in the
  home template, switched off. `Horizon` (`190577082451`) is kept, unpublished, as the backup.
  Compare JSON files by content, not `checksumMd5`.
- **Editing the live theme**: edits are saved as a version in the theme's
  history and reach customers only when published, and publishing is the
  owner's decision, asked every time.
  The owner also edits it in Shopify's editor: read the store's files before
  changing one, and carry the owner's choices into the repo copy. The
  `theme_bash` working copy is NOT refreshed by the owner's saves, so compare
  it with the live files (GraphQL `theme.files`) before previewing or
  committing, and preview from the live content. A commit sends only the
  files it changed. Publishing is refused (`changed_on_shopify`) when the
  owner saved a file after the copy was made: then copy that one file into
  the working copy byte for byte from its live content (GraphQL), check the
  md5 against that content, commit and publish (done 2 Dec 2026 for the
  products page). Never a retyped or near copy, which would overwrite the
  owner's file on publish. If the change is to that same file, publish their
  file byte for byte first, then make the change on top of it and publish
  again (done 11 Dec 2026 for the home page). This overwrites nothing of
  theirs, so `force` is never needed.
- **Same rules as the site:** the logos are the uploaded images, never
  typeset; no colour in the design; social links empty until the owner gives
  them; no shipping promise the made-to-order lead time cannot keep.
- **The home hero's logo stands still** apart from the flicker below. Its
  float and tilt ("Tilt in space", 1 Dec 2026) was taken out at the owner's
  request on 2 Dec 2026, so "never slant" holds there again. Do not bring
  back a sway, depth or effects without the owner asking.
- **ENTER is a link with an arrow** (owner's choice, 2 Dec 2026, from four
  designs): "ENTER →" in small tracked capitals with one fine line under it,
  no pill. It is the hero button's Link style, drawn in `bad-era.css`; the
  arrow is hidden from screen readers.
- **The 3-pack's turning picture** (`BAD_Three_Pack_Transparent.webp`, an
  animated GIF served as an animated WebP of up to ~3.7 MB): a floating band
  for it on the products page was built and dropped at the owner's word
  (2 Dec 2026, "looks odd"); do not rebuild it unasked. It turns in the
  footer (below). For the product itself the options being weighed are
  product photos, not theme code: it as the 3-pack's main photo, or as an
  extra 360° photo on the product page.
- **The footer is white and ends on the 3-pack** (owner's idea 6, "Last look",
  4 Dec 2026; published at the owner's word): no
  email signup, no cement or seam. One centred group: the 3-pack's card with
  the turning bag, the product's own name and price, "Shop the 3-pack →" in
  the ENTER arrow style, then the owner's black lockup. The bag is Custom
  Liquid with `loading: 'lazy'`: Horizon's image block writes no `loading`,
  so it would fetch the 3.7 MB file with every page. On the 3-pack's own page
  the card and link are hidden, so the footer never points at its own page.
- **The products page opens on the drop** (owner's choice, 9 Dec 2026,
  mockup 1 "Side by side"; published 10 Dec 2026 at the owner's word): on white, the rugby and the zip hoodie side by side, each a Flip card
  (`blocks/bad-era-flip.liquid`, a checkbox with no script) that turns to its
  back when tapped, then the email list ("Get on the list", Horizon's email
  signup). The owner's photo section above the title is kept, switched off.
  The four photos are in Files (`bad-era-rugby-*`, `bad-era-zip-hoodie-*`):
  the owner's own, backgrounds made pure white. "Rugby" and "Zip hoodie" are
  stand-in names; the pieces are not products yet, so no price is shown.
- **The home hero's logo flickers** (owner's choice, 2 Dec 2026, "Light up",
  looping): BAD holds, ERA flickers on beside it and off again, every five
  seconds. Showing ERA on and off is the owner's own exception, for this hero
  only. It is the approved lockup cut in two by one rectangle (ERA: right of
  660px, below 186px of the 863x270 master; no BAD pixel there), never a
  separate ERA artwork, a typed ERA or a mask image (a mask that fails to
  load hides the whole logo). At most two darkenings a second; reduced
  motion shows the full lockup, still.
- **The home page opens on the landing** (owner's choice, 9 Dec 2026, mockup
  1 "Swipe"; published with the drop on 10 Dec 2026 at the owner's word):
  `sections/bad-era-landing.liquid` + `assets/bad-era-landing.js`.
  The owner's slides (each a photo, a video, or both, chosen in the theme
  editor), one at a time on a phone and, on a computer, one at a time across
  the whole screen (owner's wish, 11 Dec 2026; three side by side is the
  section's "On a computer" setting), under
  the flickering lockup and ENTER. It turns by itself; a video stays until it
  has played through; a touch or keyboard focus holds it; the pause button
  (WCAG 2.2.2) stops the turning, the videos and the flicker; reduced motion
  starts it paused. ENTER goes down the page. Below it: the drop (the products
  page's section, copied), Featured drops on white, then the footer, which the
  home page no longer hides. The entry hero is kept, switched off. The owner
  picked their own slides in the theme editor and keeps four ("6 is too
  much", 11 Dec 2026): the night-street video, then three of their photos;
  `tools/build_index.py` carries them. No slide numbers (taken out at the
  owner's word, 11 Dec 2026): the ticks show the place. The four slides, full
  screen and no numbers were published on 11 Dec 2026 at the owner's word. The theme
  screenshot freezes motion, so the script is tested locally against pages
  that mirror the section's markup with Horizon's `component.js`. Scripts
  sent through `theme_bash` must not contain `||` (the store's network filter
  may refuse them).
- **Products are created inside the fulfillment app** (Apliiq / Tapstitch /
  Printful) so each order reaches the manufacturer; never hand-made in Shopify.
- The Toji-style fitted heavyweight tee is not available on demand (heavy
  on-demand tees are all boxy): it is the first bulk / pre-order candidate.

## Orders & customers (Phase 5)

```
src/lib/account/
  session.ts  session-types.ts   resolve the signed-in customer
  queries.ts  query-types.ts     their orders and addresses
  actions.ts                     profile + address mutations
src/lib/studio/
  orders.ts      Studio order list/detail (sees fulfillment groups)
  customers.ts   Studio customer list/detail
```

Rules that hold across this layer:

- **Two identities, never conflated.** `auth.users.id` is who is signed in;
  `customers.id` owns carts, orders and addresses. A signed-in visitor may have
  no customer record yet, so reads return null rather than creating one — nothing
  is created as a side effect of a read. The record is created or linked when an
  account CONFIRMS its email (`linkCustomerRecord`), which is what brings a
  guest's earlier orders into their account.
- **Ownership is enforced in the query, not by the URL.** These reads run on the
  service-role client, which bypasses RLS, so every one filters on the
  caller's own `customerId`.
- **The customer id never comes from user input.** Account mutations re-resolve
  identity server-side; a form field carrying `customerId` would let anyone edit
  another customer's profile.
- **Status stays decomposed.** Payment, fulfillment, return and refund are four
  separate fields in both Studio and the account area, never one badge.
- **Editing the address book never rewrites a past order.** Order snapshots are
  immutable, so history keeps showing where a parcel actually went.
- `tests/unit/customer-data-boundary.test.ts` asserts that no customer-facing
  read references supplier cost, credentials, internal notes, audit rows or
  `variant_financials`, and that none uses `select("*")`.

## Fulfillment (Phase 6)

```
src/lib/fulfillment/
  contract.ts  registry.ts        adapter boundary (Kickoff v0.2)
  types.ts                        badges, issue codes, recovery-action matrix
  queries.ts                      the five queues + provider cards
  actions.ts                      submit / track / retry / route manual / resolve
  product-fulfillment.ts  -types.ts   the Inventory & Fulfillment workspace
src/components/studio/
  fulfillment-tabs.tsx  ready-to-ship-card.tsx  supplier-task-card.tsx
  issue-card.tsx  inventory-fulfillment-panel.tsx
```

Rules that hold across fulfillment:

- **A paid order is durable truth.** Nothing in `actions.ts` cancels or
  invalidates a payment; these mutations move *fulfillment* state only.
  ACTION_REQUIRED is an operational state, and the cards say so on their face.
- **SUBMITTED is not SHIPPED.** Recording a supplier reference never creates a
  shipment or notifies the customer. Only tracking entry does, and it is what
  derives the order's fulfillment status from its groups.
- **Retry reuses the group's existing `submission_key`**, so repeated clicks
  cannot create a second provider order. Non-retryable failures refuse outright.
- **Recovery actions are contextual.** `availableRecoveryActions()` never offers
  Retry for out-of-stock or broken credentials, and always leaves at least one
  way forward. Covered by `tests/unit/fulfillment-recovery.test.ts`.
- **Opening a supplier portal changes no state**, which is why no action for it
  exists — the link is just a link.
- **No fake sync data.** Manual and internal providers show no sync timestamp,
  and provider metrics render "Not enough data" rather than a fabricated rate.
- **Auto-submit is off by default** and refuses to enable unless the provider is
  an API provider at `live_automated`.
- Mode-conditional fields: only STOCKED shows a local quantity; manual suppliers
  never show API or sync controls.

## Returns, refunds & support (Phase 7)

```
src/lib/returns/
  types.ts       eligibility, transitions, condition/disposition labels
  queries.ts     customer + Studio reads
  actions.ts     request / transition / inspect / RESTOCK
src/lib/refunds/
  actions.ts     Stripe refund, deliberately its own module
src/lib/support/
  types.ts  queries.ts  actions.ts
```

Rules that hold across this layer:

- **Refund is not restock, and approval is not refund.** Three lifecycles that
  never trigger one another: the return moves through its own states, money
  moves only in `refunds/actions.ts`, and stock moves only through
  `restockReturnItemAction`. `tests/unit/returns-refunds.test.ts` asserts the
  refund path contains no inventory call and the approval path contains no
  Stripe call.
- **Restock is gated three ways**: the return must be received, the item must
  have been inspected and dispositioned `restock`, and it must not already carry
  a `restocked_at`. A damaged item can never be dispositioned as restock.
- **Restock runs through `studio_adjust_inventory`**, so a returned unit enters
  stock as an audited movement like every other change.
- **The refund row is written before Stripe is called**, so a crash mid-call
  leaves a pending row to reconcile rather than an invisible refund. It becomes
  `succeeded` only once Stripe confirms, and `failed` if Stripe refuses.
- **Pending refunds count against the refundable limit**, so two concurrent
  refunds cannot together exceed what was captured. Stripe gets an idempotency
  key derived from the local refund id.
- **Internal notes live in `support_notes`, messages in `support_messages`.**
  A note has no visibility flag to misconfigure, and no customer-facing query
  reads that table.
- The return window is configurable from Studio settings; unlike flat shipping
  it has a sane default, because a policy that silently accepts nothing is worse
  than a conservative one.

## Publishing & version control (Phase 8)

```
supabase/migrations/0013_page_section_version.sql   monotonic concurrency token
src/lib/cms/
  publish-core.ts        server-only shared internals (validate, commit, fork, sets, audit)
  page-actions.ts        single-page publish + rollback
  publish-set-actions.ts multi-page publish + set rollback
  publishing.ts  publishing-types.ts   history reads / client-safe shapes
src/components/studio/
  publish-queue.tsx      select -> confirm -> publish
  revision-history.tsx   per-page restore, per-set rollback
src/app/studio/publishing/page.tsx
```

Rules that hold across publishing:

- **A `"use server"` module exports nothing that does not authorize.** Every
  exported async function there is a browser-callable endpoint, so the shared
  internals (`commitPagePublish`, `forkRevisionToDraft`, `recordPublishSet`,
  `writePublishAudit`) live in `publish-core.ts` behind `server-only` instead.
  `tests/unit/publishing.test.ts` sweeps every `"use server"` file in the repo
  and fails the build on an unguarded export; `auth/actions` (sign-in, and the
  customer account actions: sign-up, reset, email link, new password) and
  `cart/actions` are the two documented, deliberate exceptions.
- **Optimistic concurrency uses a monotonic counter, not a timestamp.**
  `page_sections.version` is bumped by a trigger; a save carries the value it
  read and lands only if the row still holds it. `updated_at` was tried first
  and rejected: `now()` is transaction start time, so two writes in one
  transaction share it. Acceptance case 16 asserts both halves of that.
- **Every change to live is a publish set**, including a single-page publish
  from the Site Editor and a rollback. A publish history that omitted the
  owner's most common action would be a history they cannot trust.
- **`publish_set_items.previous_revision_id` is what makes a set reversible.**
  It records where each page pointed *before*, so rollback has a concrete
  target per page rather than a guess.
- **A set validates every page before the first pointer moves.** One invalid
  page publishes nothing. PostgREST offers no cross-page transaction, so if a
  write still fails mid-set the result names exactly which pages went live and
  which did not — it never claims a rollback that did not happen.
- **Set rollback skips pages published again since**, and says which. Silently
  overwriting newer work would be the worse failure.
- **Rollback appends.** It forks the old revision forward as a new revision;
  no CMS module may delete from `page_revisions` or `page_sections`. Clearing
  `page_drafts` is fine — that table is a pointer, not content. Acceptance
  case 17 proves history survives a rollback.
- **The audit trail names the actor.** Publishing writes carry
  `actor_user_id`, and the console reads only action/entity/metadata — never
  the `before_state` / `after_state` blobs other subsystems write there.

## Hardening (Phase 9)

```
supabase/migrations/0014_hardening.sql   rate-limit counter, citext relocation, grant revoke
middleware.ts                            nonce CSP, HSTS, baseline headers
src/lib/observability/logger.ts          structured logs with redaction
src/lib/security/rate-limit.ts           the rule table + DB-backed limiter
src/lib/auth/mfa.ts  mfa-actions.ts      TOTP status / enrol / challenge
src/lib/catalog/cache.ts                 the cache that moved off the page
src/app/robots.ts  sitemap.ts            SEO surface
src/app/global-error.tsx  (storefront)/error.tsx  studio/error.tsx
docs/runbooks/backup-and-restore.md
```

Rules that hold across hardening:

- **A nonce CSP and a prerendered page are incompatible.** A page baked at
  build time cannot carry a per-request nonce, so every script on it is
  blocked and it serves unhydrated. Measured: the prerendered homepage
  rendered 13 script tags with 0 nonces; a dynamic route rendered 11 of 11.
  So the public pages are `force-dynamic` and the **catalog read** is cached
  (`unstable_cache`, 60s, tag `catalog`) instead of the page. The database
  sees the load it saw under ISR; what is given up is the full-page CDN
  cache. `tests/unit/hardening.test.ts` fails the build if `revalidate`
  returns to one of those pages.
- **Unmatched paths render through `(storefront)/[...unmatched]`.** Next's
  built-in `/_not-found` is always prerendered, so the 404 page had no nonce
  either. A dynamic catch-all calling `notFound()` resolves the storefront's
  own `not-found.tsx` inside a dynamic render. Concrete routes still win.
- **`script-src` never carries `unsafe-inline`.** `style-src` does, knowingly:
  Next and Tailwind emit inline `<style>` during hydration, and inline style
  cannot exfiltrate on its own. That trade is taken deliberately, not by
  omission.
- **Rate-limit state lives in PostgreSQL, not a module-level Map.** Every
  serverless instance gets its own Map, so the real limit would be
  (limit × instances) and a cold start resets it. `consume_rate_limit` is one
  atomic upsert in a fixed window.
- **Fail direction is per-bucket.** Auth buckets fail CLOSED — if the limiter
  is down we refuse rather than leave credential stuffing unmetered. Support
  and returns fail OPEN — a customer with a real problem must never be blocked
  by our own outage.
- **Sign-in is limited per IP *and* per email.** The IP budget alone never
  sees a distributed attempt against one account.
- **MFA is enforced when enrolled, never before.** Requiring aal2
  unconditionally would lock the only owner out of the only interface that can
  enrol a factor. Enforcement lives in `requireStudioOwner()`, not just the
  layout — otherwise an unsatisfied session could still drive every Server
  Action. The MFA actions themselves call `getStudioIdentity()` directly for
  exactly this reason; routing them through `requireStudioOwner()` would demand
  a second factor from the code whose job is to satisfy it.
- **Removing a factor requires aal2.** Otherwise a stolen password would be
  enough to strip MFA and re-enrol, making it decorative.
- **Redaction is by key name, not by call site.** The call site is where it
  gets forgotten. Keys are normalised to lowercase alphanumerics so one entry
  catches `first_name`, `firstName` and `FirstName` — without that, the snake
  and camel spellings are different strings and only one is caught. Errors are
  unwrapped to name/message/stack, because a PostgrestError carries row data on
  properties nobody remembers.
- **Uploads are checked by magic bytes.** `file.type` comes from the browser.
  SVG has no magic number, so it is parsed and refused outright if it carries
  script, event handlers or embedded content — refused rather than sanitised,
  because a sanitiser is a thing to get subtly wrong.
- **`citext` lives in `extensions`.** Safe because nothing casts to it by
  unqualified name. A future migration must write `extensions.citext`. The
  local harness drops the extension on reset so `db:reset` stays a true
  from-scratch replay — without that, 0001 skips and 0002 fails.

## QA & launch readiness (Phase 10)

`docs/LAUNCH_READINESS.md` is the assessment and the owner handoff list;
`docs/GETTING_STARTED.md` is how the owner runs it and signs in.
**The site has not been launched for sale.**

**Hosting (owner's request, 12 November 2026): Railway, at https://badera.world**
(the domain the owner bought through Railway). The project is the owner's own
(created as "industrious-celebration"; the owner is renaming it "BAD ERA"),
separate from the Out of Sight Market project, with service `BAD-ERA-2.0`
deploying `claude/festive-cray-354clx` on every push. It also answers at
https://bad-era-20-production.up.railway.app. A duplicate project this build
had created was retired at the owner's choice, so there is exactly one copy;
do not create another. `NEXT_PUBLIC_*` values are baked in
at build time, so changing one needs a redeploy (Railway does it on a variable
change). The Supabase URL, anon key and site URL (`https://badera.world`) are set; the service-role,
Stripe and Resend secrets are the owner's to enter in Railway and are never
put in chat or code. Until the service-role key is in, the storefront renders
its shipped defaults with no products and Studio cannot open — by design, the
reads degrade rather than fail. Railway has no 4.5 MB request cap, so 25 MB
uploads work there.

QA found the storefront's navigation substantially broken — real defects, not
missing features, now fixed:

- **`/checkout` did not exist.** The cart's Checkout button dead-ended, so
  purchase was impossible. The page and form are built; the server performs the
  whole invariant.
- **`/api/checkout/create` accepted `cartId` from the request body.** A caller
  could check out someone else's cart, reserving their stock against a shipping
  address of the caller's choosing. The cart id now comes from the session
  cookie and anything sent under `cartId` is discarded.
- **Five footer links 404'd** (`/about`, `/privacy`, `/terms`, `/shipping`,
  `/returns-policy`). Built as Studio-managed content pages.
- **`/checkout/success` was a placeholder** — the page a customer lands on
  after paying. It now reads verified order state and shows an honest "being
  confirmed" state until the webhook lands. It never asserts payment.
- **`sitemap.xml` advertised six URLs that did not exist** — introduced in
  Phase 9. Information pages are now listed only once published.

Rules that came out of this phase:

- **No placeholder legal text, ever.** Privacy, terms, shipping and returns are
  binding statements about real money and real data. A customer could rely on
  placeholder wording and BAD ERA would be bound by words nobody wrote. An
  unpublished policy page says so plainly and routes to support. The
  `legal.prose` section type exists so the owner writes them in Studio.
- **A content page returns 200, not 404, when unpublished.** The route is real
  and linked; the CONTENT is pending. A 404 claims the policy does not exist,
  which is a different and worse claim.
- **The success page never echoes the customer's email.** It is reachable by
  anyone holding the checkout id in the URL, and `CustomerOrder` rightly does
  not carry the address — printing it would turn a shared link into a
  disclosure.
- **`/checkout/cancelled` changes no state.** A browser hitting a URL is not a
  decision. The reservation is released by the verified `checkout.session.expired`
  event or the sweep, so a mis-click does not lose the customer their stock.
- **An owner locked out uses Forgot password (once email is set up) or
  `npm run owner:password`.** Never Supabase's own recovery email: it links to
  the Auth Site URL, and widening the redirect allow-list to every Codespace
  address would let a stranger's Codespace receive a recovery code. The reset
  link BAD ERA sends goes to `NEXT_PUBLIC_SITE_URL` (see "Selling setup"). The
  script runs where the service-role key already is, offers only active
  `studio_users` owners, and calls the Auth admin API — never a hand-written
  UPDATE on `auth.users`.
- **Dead surface is removed, not left returning 501.** Six API routes
  superseded by Server Actions, plus `RouteShell`, `notImplemented`,
  `PREVIEW_SECRET` and the unlinked `/collections` stub.

Accepted, not defects: the 17 "multiple permissive policies" advisories are the
intended owner + customer pattern on one table; the 92 unindexed-FK and 26
unused-index notices are meaningless at zero traffic.

## Build phases

Work **one phase at a time**. Write a short plan for the current phase only. Never attempt
every phase in one uncontrolled pass.

| Phase | Scope | Status |
|---|---|---|
| 0 | Foundation: Next.js/TS/Tailwind, design tokens, Supabase migrations, auth skeleton, env validation, route shells | **Complete** |
| 1 | Commerce core: products, variants, inventory, cart, Stripe Checkout, verified webhooks, order snapshots | **Complete** (domain layer; awaiting live credentials for an end-to-end Stripe run) |
| 2 | Public storefront: Home, Shop All, PDP, cart, responsive | **Complete** (renders against a live catalog; awaiting database credentials for an end-to-end pass) |
| 3 | Studio core: shell, dashboard, media library, product/variant/inventory editors, authorization | **Complete** (awaiting an owner account for a visual pass) |
| 4 | Site Editor: section registry, three-pane editor, autosave, preview, publish integration | **Complete** (awaiting an owner session for a visual pass) |
| 5 | Orders & customers: accounts, addresses, order history, Studio workspaces | **Complete** (awaiting real orders for an end-to-end pass) |
| 6 | Fulfillment: Providers, Inventory & Fulfillment panel, Manual Supplier, Action Required recovery | **Complete** (awaiting real paid orders for an end-to-end pass) |
| 7 | Returns / refunds / support | **Complete** (refunds await live Stripe keys to exercise) |
| 8 | Publishing / version control: optimistic concurrency, publish sets, revision history, rollback, audit trail | **Complete** |
| 9 | Hardening: security headers, MFA, rate limits, observability, a11y, SEO, performance, backups | **Complete** (MFA awaits an owner enrolment; leaked-password protection is an owner dashboard toggle) |
| 10 | Full QA / launch readiness — **stop and report; do not launch publicly** | **Complete** — reported in `docs/LAUNCH_READINESS.md`. Not launched. Blocking items are owner-owed credentials and content |
| 11 | Cement redesign of the storefront: surfaces, poster voice, slide-in bag, phone menu, product photo zoom (in place of the mockup's light), phone buy bar; all new wording editable | **Complete** (driven in a browser against fixtures; awaiting live products and a real phone for an end-to-end pass). Not launched |
| 12 | Selling setup: shipping price in Studio, order confirmation email, customer accounts; failed Stripe events retried (0018, live); order address reader | **Complete** (forms and emails driven in a browser; awaiting Resend and Stripe test keys for an end-to-end pass). Not launched |

Keep this table current as phases complete.

After each phase: run lint / typecheck / tests / build and report **exact** results. For UI
phases, capture desktop and mobile screenshots and compare against the references in
`brand/reference/` (see `brand/ASSET_MAP.md`).

---

## Verification

```sh
npm run verify   # lint -> typecheck -> test -> build
```

Run it before every commit, and report **exact** results after each phase. Builds must stay
hermetic: `next build` must succeed with no secrets present. That is why Stripe is
constructed lazily per-request and why the Studio segment is `force-dynamic`.

---

## Working rules

- Inspect the existing repo, `package.json`, routes, migrations and env conventions before
  changing code. Preserve working infrastructure unless the spec requires replacement.
- Use migrations for every schema change. Never depend on undocumented production DB state.
- Do not hard-code copy or images that Studio is supposed to manage.
- Do not call privileged RPCs from browser code.
- Do not widen anonymous DB access to simplify a storefront query — use a server read.
- When a requirement is ambiguous, choose the option that preserves data integrity, owner
  editability, responsive elegance and future extensibility — then document the assumption.
- Do not launch publicly. Stop at launch-readiness and hand the owner the remaining
  environment and content tasks.
- Seed data must be obviously replaceable and non-authoritative.

---

## Deferred — approved, but not in v1

Lookbook (dark luxury campaign journal) · ERA 00 collection landing · BE FRAME 00 "GLIM"
eyewear · Rollo Wireless label printing · supplier API automation · advanced Studio staff
roles · live carrier rates.

Keep the content and catalog models extensible for these. Do not build them.

Candidate providers under evaluation (**not** dependencies, and only after physical sample
validation): Apliiq, Printful, Printify, an eyewear OEM/dropship supplier. BAD ERA STOCK is
the native internal provider and is always supported.

---

## Open items the owner still owes

- Enable **Point-in-Time Recovery** on the Supabase project, and rehearse one
  restore (`docs/runbooks/backup-and-restore.md`)
- Turn on **leaked-password protection** (Supabase dashboard → Auth → Passwords);
  it is a project toggle, not something a migration can set
- Enrol a **TOTP authenticator** for the Studio owner (Studio → Settings →
  Security). Until then the MFA gate is inert by design
- **Rotate the Supabase service-role key** — it was pasted into a chat
  transcript during the build, and it bypasses RLS entirely
- Archive 01 products and exact physical counts: Tee S/M/L, Crossbody
  Black/Red/Blue — Studio → Products → **+ New product** (starters)
- Final production photography for every slot (see the handoff checklist in master spec §23.1)
- **Shipping price**: Studio → Settings → Shipping
- Stripe keys (test first, then live) + the webhook endpoint at
  `https://badera.world/api/webhooks/stripe` (four `checkout.session.*` events)
- **Resend**: verify badera.world (its DNS records go in Railway → workspace →
  Domains → badera.world → DNS records), then `RESEND_API_KEY` and
  `RESEND_FROM_EMAIL` (e.g. orders@badera.world). Order emails and customer
  accounts both wait on it; then send a test from Studio → Settings
- Product copy: descriptions, materials, care, fit
- Policy and legal language; social links (Studio → Site → Menu & footer); newsletter configuration
- **Railway secrets**: `SUPABASE_SERVICE_ROLE_KEY` (a NEW secret key, since the old
  one was exposed), then Stripe and Resend, in Railway → the badera.world project →
  BAD-ERA-2.0 → Variables
- **Railway tidy-up**: rename the badera.world project ("industrious-celebration")
  to "BAD ERA" (project Settings → General), and delete the empty project already
  called "BAD ERA" that the build left behind (its one service has been removed)
- **Publish the home page draft** prepared with the cement design's approved wording
  (Studio → Site → Home), once it reads right
