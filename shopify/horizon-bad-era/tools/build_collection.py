import os
import json, re, pathlib
ROOT = pathlib.Path(os.environ.get("HORIZON", "/home/user/shopify/horizon"))
HEADER = pathlib.Path("config/settings_data.json").read_text().split("*/", 1)[0] + "*/\n"
d = json.loads(re.sub(r"^/\*.*?\*/", "", (ROOT / "templates/collection.json").read_text(), flags=re.S))

# The page ENTER and Catalog open (owner's design, 2 Dec 2026): the owner's
# black-and-white photograph across the top, then Horizon's title and grid.
# The photo is an image picker: the owner swaps it in the theme editor.
photo = {
 "type": "hero", "name": "t:names.hero", "blocks": {}, "block_order": [],
 "settings": {
  "media_type_1": "image", "image_1": "shopify://shop_images/IMG_9779.jpg",
  "media_type_2": "image", "stack_media_on_mobile": False, "custom_mobile_media": False,
  "media_type_1_mobile": "image", "media_type_2_mobile": "image",
  "link": "", "open_in_new_tab": False,
  "content_direction": "column", "vertical_on_mobile": True, "horizontal_alignment": "center",
  "vertical_alignment": "center", "align_baseline": False,
  "horizontal_alignment_flex_direction_column": "center", "vertical_alignment_flex_direction_column": "center",
  "gap": 36, "section_width": "full-width", "section_height": "large", "section_height_custom": 70,
  "toggle_overlay": False, "overlay_color": "#00000026", "overlay_style": "solid", "gradient_direction": "to top",
  "blurred_reflection": False, "reflection_opacity": 75, "padding-block-start": 0, "padding-block-end": 0}}

# The collection title in the poster voice, like every other headline.
d["sections"]["section"]["blocks"]["text_tqQTNE"]["settings"].update(
    {"font": "var(--font-heading--family)", "case": "uppercase"})

# The owner's choice in the theme editor (2 Dec 2026): a picture behind the
# collection title, from Files. An image picker, so it is swapped there.
d["sections"]["section"]["settings"].update(
    {"background_media": "image",
     "background_image": "shopify://shop_images/F8B7E975-1D01-4B8E-8FF5-60B98E24FB33.png"})

# The 3-pack band (owner's request, 2 Dec 2026), between the photograph and
# the title: the owner's animated picture of the 3-pack (it turns all the way
# round by itself) on cement, and "Shop the 3-pack" under it. The bag and the
# words both open the product; bad-era.css floats the bag and drops it in.
# Every piece is a setting: the picture, the words and both links.
PRODUCT = "shopify://products/3-pack-perfect-tee-s"
bag = {
 "type": "section", "name": "t:names.section",
 "blocks": {
  "image_bag": {"type": "image", "name": "t:names.image", "settings": {
     "image": "shopify://shop_images/BAD_Three_Pack_Transparent.webp", "link": PRODUCT,
     "image_ratio": "adapt", "width": "custom", "custom_width": 26,
     "width_mobile": "custom", "custom_width_mobile": 76, "height": "fit",
     "border": "none", "border_width": 1, "border_opacity": 100, "border_radius": 0,
     "padding-block-start": 0, "padding-block-end": 0, "padding-inline-start": 0, "padding-inline-end": 0},
   "blocks": {}},
  "button_bag": {"type": "button", "name": "t:names.button", "settings": {
     "label": "Shop the 3-pack", "link": PRODUCT, "open_in_new_tab": False,
     "style_class": "button-unstyled",
     "width": "fit-content", "custom_width": 100, "width_mobile": "fit-content", "custom_width_mobile": 100},
   "blocks": {}},
 },
 "block_order": ["image_bag", "button_bag"],
 "settings": {
  "content_direction": "column", "vertical_on_mobile": True, "horizontal_alignment": "center",
  "vertical_alignment": "center", "align_baseline": False,
  "horizontal_alignment_flex_direction_column": "center", "vertical_alignment_flex_direction_column": "center",
  "gap": 16, "section_width": "full-width", "section_height": "", "section_height_custom": 50,
  # The cement is the band's Background image, so it can be changed in the editor.
  "background_media": "image", "video_position": "cover",
  "background_image": "shopify://shop_images/bad-era-cement-wide.webp", "background_image_position": "cover",
  "toggle_overlay": True, "overlay_color": "#00000059", "overlay_style": "gradient", "gradient_direction": "to top",
  "border": "none", "border_width": 1, "border_opacity": 100, "border_radius": 0,
  "padding-block-start": 72, "padding-block-end": 72}}

sections = {"hero_collection_bad_era": photo, "three_pack_bad_era": bag}
sections.update(d["sections"])
out = {"sections": sections, "order": ["hero_collection_bad_era", "three_pack_bad_era"] + d["order"]}
pathlib.Path("templates/collection.json").write_text(HEADER + json.dumps(out, indent=2) + "\n")
print(out["order"])
