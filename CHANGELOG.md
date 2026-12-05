# Changelog

## 0.1.15

* The standard examples are created in `media_templates/examples`, by `init` and on a new installation (the new
  default `templates_path`). An existing `pibooth.cfg` keeps its setting.
* `check` without a folder checks every sub-folder of `media_templates`.

## 0.1.14

* `init --set` now creates each set in its own sub-folder (`media_templates/fancy`, `media_templates/pibooth`);
  choose it with `[MEDIA_TEMPLATES] templates_path`.

## 0.1.13

* New example sets matching pibooth-picture-template's `fancy.xml` and `pibooth.xml`:
  `pibooth-media-templates init --set fancy` (or `pibooth`).
* A template's `texts` can place pibooth's footer texts with `footer: 1` or `footer: 2`.

## 0.1.12

* GIF animation and wigglegram templates save the GIF as the final picture, without a companion JPEG.
  The preview command uses the same output behavior. Pibooth-gallery creates a first-frame GIF thumbnail.

## 0.1.11

* Fix: pibooth 3 crashed ("Oops, something went wrong") when a template was chosen, because `win.update()` now takes
  the events. The icon bar is now drawn from the window's own `draw()` after the scene, and the animated picture on
  the print and finish screens is shown with `win.scene.set_image()`. pibooth 2 keeps its old calls.

## 0.1.10

* Fix: the plugin did nothing under pibooth 3 (no templates, no `[MEDIA_TEMPLATES]` options): `get_event_pos` moved
  from `pibooth.utils` to `pibooth.evts`, and the failed import silently turned every hook off.

## 0.1.9

* Fix: the `overlay` of a single-photo template is now laid on the full-size capture and cropped and scaled with it,
  as slot overlays are, instead of being stretched to the cropped picture. Give it the camera's shape; a frame of a
  different shape now has its edges cropped with the photo, where it used to be distorted.

## 0.1.8

* Fix: a slot `overlay` is now laid on the full-size capture and cropped and scaled with it, instead of being
  stretched to the already cropped slot. A 16:9 overlay no longer ends up squashed and out of line with the photo.

## 0.1.7

* A slot can have its own `overlay`, a transparent PNG stretched over that capture only (it turns with a rotated
  slot). The template `overlay` still covers the whole picture, on top. The new Polaroids example uses both.

## 0.1.6

* New `[MEDIA_TEMPLATES] print_size` / `print_dpi` / `print_fit`: pictures are made at the exact pixel size of the
  paper (`postcard` is the Canon SELPHY 100 x 148 mm, 1181 x 1748 px at 300 dpi), with the dpi saved in the file.
  Single photos fill the paper before the overlay and footer are laid out; collages are cropped slightly or centred
  on the canvas colour, never stretched. `preview --paper SIZE [--dpi N] [--fit MODE]` shows the result.

## 0.1.5

* Fix: touching a template tile on the right half of the screen also made pibooth print the previous picture
  (pibooth treats a tap there as the print button). Taps on tiles are now kept from pibooth's handlers.

## 0.1.4

* Footer text has a contrasting outline, so white text no longer disappears on white margins or bright photos.
* The Two Worlds example leaves room for the footer instead of running its photos to the bottom of the canvas.

## 0.1.3

* Animation, wigglegram and video templates now play their frames on pibooth's print, finish and wait screens
  instead of showing only the still picture. Frame speed follows the template (`frame_ms` / `frame_s`); the wait
  screen uses pibooth's `animate_delay`, and replaces pibooth's un-templated `animate` frames.

## 0.1.2

* pibooth's `[PICTURE]` footer text works again (`footer_text1/2`, `text_colors`, `text_fonts`, `text_alignments`,
  `{date}`, `{count}`), laid out as in pibooth. Drawn over a single photo, with room made on preset collages; a
  template can change this or opt out with `footer`.
* A template's own `texts` now work on single photos without a `size`, accept `font_size`, and support `{time}`.
* `pibooth-media-templates preview --footer TEXT` previews footer text.
* The Photo Strip example uses a white canvas so the default black footer text is readable.

## 0.1.1

* Template icons are frosted-glass tiles floating over the wait screen, instead of a solid bar.
* `icon:` takes a Google Material icon name (as in photobooth-app) or an image file; bundled outlined and filled
  Material Icons fonts, `icon_style` option, type-based default icons, suggestions for misspelt names.
* `color:` sets the tint of a template's tile.

## 0.1.0

* Initial release: YAML media templates (single, collage, animation, video, wigglegram) chosen from an icon bar on the wait screen, with per-template and per-slot background replacement through pibooth-modnet.
