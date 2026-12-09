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

# The drop (owner's choice, 9 Dec 2026: mockup 1, "Side by side"). On white,
# above the title: the rugby and the zip hoodie, fronts first, each turning to
# its back when tapped (blocks/bad-era-flip.liquid), then the email list for
# new drops and discounts. The photo above stays in the template, switched off,
# so the owner can bring it back in the theme editor.
photo["disabled"] = True
GREY = "#6B6A66"
NO_PAD = {"padding-block-start": 0, "padding-block-end": 0, "padding-inline-start": 0, "padding-inline-end": 0}
NO_BORDER = {"border": "none", "border_width": 1, "border_opacity": 100, "border_color": "", "border_radius": 0}

def group(name, direction, *, gap, width="fill", custom_width=100, align="center", valign="center", blocks, order):
    return {"type": "group", "name": name, "settings": {
        "content_direction": direction, "vertical_on_mobile": False, "horizontal_alignment": align,
        "vertical_alignment": valign, "align_baseline": False, "horizontal_alignment_flex_direction_column": align,
        "vertical_alignment_flex_direction_column": "center", "gap": gap, "width": width, "custom_width": custom_width,
        "width_mobile": "fill", "custom_width_mobile": 100, "height": "fit", "custom_height": 100,
        "background_media": "none", "background_color": "", "video_position": "cover",
        "background_image_position": "cover", "toggle_overlay": False, "overlay_color": "#00000026",
        "overlay_style": "solid", "gradient_direction": "to top", **NO_BORDER, "link": "", "open_in_new_tab": False,
        "placeholder": "", **NO_PAD}, "blocks": blocks, "block_order": order}

def text(html, preset, *, color="", size="1rem", case="none", top=0, bottom=0):
    return {"type": "text", "settings": {
        "text": html, "width": "100%", "max_width": "normal", "alignment": "center", "type_preset": preset,
        "font": "var(--font-body--family)", "font_size": size, "line_height": "normal", "letter_spacing": "normal",
        "case": case, "wrap": "balance", "text_color": color, "background": False, "background_color": "#00000026",
        "corner_radius": 0, **NO_PAD, "padding-block-start": top, "padding-block-end": bottom}, "blocks": {}}

def flip(front, back, label):
    return {"type": "bad-era-flip", "settings": {
        "front_image": f"shopify://shop_images/{front}", "back_image": f"shopify://shop_images/{back}",
        "label": label}, "blocks": {}}

drop = {
 "type": "section", "name": "The drop",
 "blocks": {
  "group_pieces": group("Pieces", "row", gap=16, valign="flex-end", blocks={
     "flip_rugby": flip("bad-era-rugby-front.jpg", "bad-era-rugby-back.jpg", "Rugby"),
     "flip_zip_hoodie": flip("bad-era-zip-hoodie-front.jpg", "bad-era-zip-hoodie-back.jpg", "Zip hoodie")},
     order=["flip_rugby", "flip_zip_hoodie"]),
  "text_hint": text("<p>Tap to see the back</p>", "custom", color=GREY, size="0.75rem", case="uppercase", top=6),
  "divider_list": {"type": "_divider", "settings": {
     "thickness": 1, "corner_radius": "square", "divider_color": "#E2E2E2", "width_percent": 100,
     "padding-block-start": 16, "padding-block-end": 16}, "blocks": {}},
  "group_list": group("The list", "column", gap=10, width="custom", custom_width=36, blocks={
     "text_list_title": text("<h2>Get on the list</h2>", "h2"),
     "text_list_note": text("<p>New drops and discounts, first.</p>", "paragraph", color=GREY),
     "email_list": {"type": "email-signup", "settings": {
        "width": "fill", "custom_width": 100, "heading": "", "heading_preset": "h3",
        "border_style": "underline", "input_style": "custom", "border_width": 1, "border_radius": 0,
        "input_background_color": "rgba(0,0,0,0)", "input_text_color": "#121211", "input_border_color": "#121211",
        "input_type_preset": "paragraph", "style_class": "button-unstyled",
        "custom_button_background": "#121211", "custom_button_text": "#FFFFFF", "custom_button_border": "#121211",
        "link_text_color": "#121211", "display_type": "arrow", "label": "Sign up", "integrated_button": True,
        "button_type_preset": "paragraph", **NO_PAD, "padding-block-start": 12}, "blocks": {}},
     "text_list_small": text("<p>Unsubscribe anytime.</p>", "custom", color=GREY, size="0.75rem", top=4)},
     order=["text_list_title", "text_list_note", "email_list", "text_list_small"])},
 "block_order": ["group_pieces", "text_hint", "divider_list", "group_list"],
 "settings": {
  "content_direction": "column", "vertical_on_mobile": True, "horizontal_alignment": "flex-start",
  "vertical_alignment": "center", "align_baseline": False, "horizontal_alignment_flex_direction_column": "center",
  "vertical_alignment_flex_direction_column": "center", "gap": 16, "section_width": "page-width",
  "section_height": "", "section_height_custom": 50, "background_media": "none", "background_color": "#FFFFFF",
  "video_position": "cover", "background_image_position": "cover", "toggle_overlay": False,
  "overlay_color": "#00000026", "overlay_style": "solid", "gradient_direction": "to top", **NO_BORDER,
  "padding-block-start": 40, "padding-block-end": 48}}

sections = {"drop_bad_era": drop, "hero_collection_bad_era": photo}
sections.update(d["sections"])
out = {"sections": sections, "order": ["drop_bad_era", "hero_collection_bad_era"] + d["order"]}
pathlib.Path("templates/collection.json").write_text(HEADER + json.dumps(out, indent=2) + "\n")
print(out["order"])
