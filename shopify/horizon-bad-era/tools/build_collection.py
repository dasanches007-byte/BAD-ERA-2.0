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

# The owner's choices in the theme editor. 2 Dec 2026: a picture behind the
# collection title, from Files. 4 Dec 2026: a video there instead (the picture
# is kept in its setting), and the product grid on white. All are pickers and
# colours in the theme editor, so the owner changes them there.
d["sections"]["section"]["settings"].update(
    {"background_media": "video",
     "video": "shopify://files/videos/gemini_generated_video_3396367C.mov",
     "background_image": "shopify://shop_images/F8B7E975-1D01-4B8E-8FF5-60B98E24FB33.png"})
d["sections"]["main"]["settings"].update({"background_color": "#FFFFFF"})

sections = {"hero_collection_bad_era": photo}
sections.update(d["sections"])
out = {"sections": sections, "order": ["hero_collection_bad_era"] + d["order"]}
pathlib.Path("templates/collection.json").write_text(HEADER + json.dumps(out, indent=2) + "\n")
print(out["order"])
