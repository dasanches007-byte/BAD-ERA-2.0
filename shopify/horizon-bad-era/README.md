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

- **Theme:** the store's `Horizon` theme
  (`gid://shopify/OnlineStoreTheme/190577082451`), live since the owner
  published it in November 2026 (`Drive` is kept, unpublished). An edit to it
  is saved as a version in the theme's history and reaches customers only
  when it is published, which is the owner's decision every time.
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
| `assets/bad-era.css` | New. Poster voice on every heading preset (condensed Archivo, 800, capitals, widened word spaces), tracked small capitals for menu and labels, pill lettering and the 1.5px outline; the footer's cement and the stitched seam on the hero, statement slab and footer, found by section id (`[id$='__hero_bad_era']`…); the floating, tilting, flickering logo on the home hero |
| `snippets/bad-era-styles.liquid` | New. Loads the font and exposes the cement textures from Files as CSS variables, then the stylesheet |
| `layout/theme.liquid` | Two lines: renders `bad-era-styles` last in `<head>`, so its overrides win |
| `config/settings_data.json` | Palette near-black / bone / steel / hairline; BAD logo (white, black inverse); favicon; uppercase headings; pill buttons, variants and badges; square cards and inputs. The `Horizon` preset is kept untouched |
| `sections/header-group.json` | Announcement "Limited drops. Quality over quantity."; uppercase menu; no country/language pickers; header transparent over the home hero |
| `sections/footer-group.json` | Footer (cement and seam come from `bad-era.css`) with the site's newsletter wording and the full BAD ERA lockup across the width; social links EMPTY (the owner's to give), no "Powered by Shopify" |
| `templates/index.json` | Hero (the owner's photograph, the BAD ERA lockup as an image, floating and tilting, "enter", stitched seam) → the owner's 3-pack slab with one button to that product → Featured drops, three across on a computer and one per row on a phone |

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

**Flickering logo, 2 Dec 2026 (owner's choice: "Light up", looping).** The
hero's BAD ERA lockup flickers like a neon sign: BAD holds, ERA flickers on
beside it, holds, flickers off, every five seconds, on top of the float and
tilt. It is the approved lockup itself, cut in two by one rectangle: ERA is
everything right of 660px and below 186px of the 863x270 master, and no BAD
pixel is there (measured). The hero's image is clipped to BAD and the same
file, clipped to ERA, is laid over it (`snippets/bad-era-styles.liquid` sets
the file and the two shapes; `assets/bad-era.css` animates them). The float
and tilt moved from the image to its box so both parts tilt as one. With ERA
on, the render matches the still lockup except for edge smoothing (157 pixels
at a 50% tolerance, all on edges). At most two darkenings in any second.
Reduced motion: the full lockup, still and flat. Safe by construction: the
cut applies only while the hero's image is the lockup, and only while the
lockup is in Files; otherwise the full logo shows. A first version used a
mask image instead; in a test the mask failed to load and the whole logo
vanished, so masks are not used. Saved to Horizon as a version awaiting the
owner's publish.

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

The owner's home page as of 1 Dec 2026 (carried into `tools/build_index.py`):
the hero is their black-and-white photograph (`IMG_9779.jpg`) on a computer and
their blurred night-street video on a phone, with the button "enter"; the statement slab has no heading, their 3-pack photograph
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
