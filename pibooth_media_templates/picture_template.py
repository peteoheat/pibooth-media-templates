# -*- coding: utf-8 -*-
"""Example templates matching the layouts of pibooth-picture-template, to ease moving from it.

https://github.com/pibooth/pibooth-picture-template ships two files, ``fancy.xml`` (the one it installs) and
``pibooth.xml``, each with a page for 1 to 4 captures in portrait and landscape. The numbers below are the
positions of those pages as Flowchart Maker shows them: hundredths of an inch on a 4 x 6 inch page.
They are written out as pixels at 600 dpi, as pibooth-picture-template renders them.
"""

import os
import os.path as osp

SCALE = 6  # pixels per hundredth of an inch at 600 dpi

# One page: (captures, footer texts), each box being (x, y, width, height[, clockwise rotation]).
# Captures are listed in number order, footer texts as footer_text1 then footer_text2.


def _pibooth_page(landscape, *captures):
    """The pages of pibooth.xml share their footer boxes."""
    if landscape:
        return captures, ((20, 338, 270, 40), (310, 348, 270, 20))
    return captures, ((20, 500, 360, 40), (20, 560, 360, 20))


SETS = {
    'fancy': {
        'portrait': (
            (((50, 20, 330, 470),),
             ((20, 510, 360, 70), (-205, 245, 470, 20, -90))),
            (((200, 0, 210, 300), (-10, 300, 210, 300)),
             ((20, 70, 160, 140), (220, 390, 160, 140))),
            (((7, 52, 160, 260, 45), (128, 174, 160, 260, 45), (250, 296, 160, 260, 45)),
             ((-25.9, 440.1, 310, 80, 45), (128.36, 83.32, 310, 80, 45))),
            (((20, 420, 110, 160), (145, 420, 110, 160), (270, 420, 110, 160), (20, 20, 280, 350)),
             ((170, 160, 350, 70, -90), (20, 380, 360, 30))),
        ),
        'landscape': (
            (((120, 20, 460, 310),),
             ((-90, 130, 310, 80, -90), (20, 350, 560, 30))),
            (((20, 20, 330, 200), (220, 150, 360, 230)),
             ((20, 240, 180, 140), (370, 70, 210, 40))),
            (((-19, -2, 280, 180, -15), (290, -10, 300, 200, -15), (15, 191, 300, 200, -15)),
             ((350, 230, 240, 100), (350, 340, 240, 30))),
            (((20, 260, 170, 120), (215, 260, 170, 120), (410, 260, 170, 120), (240, 20, 340, 220)),
             ((20, 60, 200, 100), (20, 170, 200, 30))),
        ),
    },
    'pibooth': {
        'portrait': (
            _pibooth_page(False, (20, 20, 360, 460)),
            _pibooth_page(False, (20, 20, 360, 220), (20, 260, 360, 220)),
            _pibooth_page(False, (20, 20, 360, 140), (20, 180, 360, 140), (20, 340, 360, 140)),
            _pibooth_page(False, (20, 20, 170, 220), (210, 20, 170, 220), (20, 260, 170, 220), (210, 260, 170, 220)),
        ),
        'landscape': (
            _pibooth_page(True, (20, 20, 560, 300)),
            _pibooth_page(True, (20, 20, 270, 300), (310, 20, 270, 300)),
            _pibooth_page(True, (20, 20, 170, 300), (215, 20, 170, 300), (410, 20, 170, 300)),
            _pibooth_page(True, (20, 20, 270, 140), (310, 20, 270, 140), (20, 180, 270, 140), (310, 180, 270, 140)),
        ),
    },
}


def _box(box):
    x, y, width, height = (int(value * SCALE) for value in box[:4])
    text = "x: {}, y: {}, w: {}, h: {}".format(x, y, width, height)
    if len(box) > 4:
        text += ", rotation: {}".format(box[4])
    return text


def template_yaml(set_name, orientation, captures):
    """The ``template.yaml`` text of one page."""
    slots, footers = SETS[set_name][orientation][captures - 1]
    lines = ["name: {} {} {}".format(set_name.title(), captures, orientation.title()),
             "type: {}".format('single' if captures == 1 else 'collage'),
             "captures: {}".format(captures),
             "size: {}           # 4 x 6 inch {} at 600 dpi".format(
                 [2400, 3600] if orientation == 'portrait' else [3600, 2400], orientation),
             'canvas: {color: "#ffffff"}     # or {image: background.jpg}',
             "# overlay: overlay.png         # a transparent PNG over the whole picture",
             "slots:"]
    lines += ["  - {{capture: {}, {}}}".format(i + 1, _box(box)) for i, box in enumerate(slots)]
    lines.append("texts:                          # footer: N is [PICTURE] footer_textN, with its font and colour")
    lines += ["  - {{footer: {}, {}}}".format(i + 1, _box(box)) for i, box in enumerate(footers)]
    return '\n'.join(lines) + '\n'


def write_set(folder, set_name, overwrite=False):
    """Create the 8 templates of a set in the ``set_name`` sub-folder of ``folder``.

    :return: list of template folders written
    """
    made = []
    for orientation in ('portrait', 'landscape'):
        for captures in range(1, 5):
            target = osp.join(folder, set_name, '{}_{}_{}'.format(set_name, captures, orientation))
            path = osp.join(target, 'template.yaml')
            if osp.exists(path) and not overwrite:
                continue
            os.makedirs(target, exist_ok=True)
            with open(path, 'w', encoding='utf-8') as fp:
                fp.write(template_yaml(set_name, orientation, captures))
            made.append(target)
    return made
