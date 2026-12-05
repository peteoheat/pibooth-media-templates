import pytest

from pibooth_media_templates.cli import main
from pibooth_media_templates.model import TemplateError, load_template, load_templates
from pibooth_media_templates.render import render

FOOTERS = [('Happy Birthday', None, (0, 255, 0), 'center'), ('Alexandra', None, (0, 0, 255), 'center')]


@pytest.mark.parametrize('name', ['fancy', 'pibooth'])
def test_set_has_every_capture_count_and_orientation(tmp_path, name):
    assert main(['init', str(tmp_path), '--set', name]) == 0
    templates, errors = load_templates(str(tmp_path / name))
    assert not errors
    assert sorted((t.captures, t.size) for t in templates) == sorted(
        (n, size) for n in (1, 2, 3, 4) for size in ((2400, 3600), (3600, 2400)))
    assert all(t.places_footer and len(t.slots) == t.captures for t in templates)


def colours(image):
    """Which of the two footer colours appear in the picture."""
    found = {colour for _, colour in image.getcolors(image.width * image.height)}
    return (0, 255, 0) in found, (0, 0, 255) in found


def test_footer_texts_go_where_the_template_says(tmp_path, photos):
    path = tmp_path / 'one.yaml'
    path.write_text("size: [600, 900]\nslots: [{x: 0, y: 0, w: 600, h: 300}]\n"
                    "texts: [{footer: 2, x: 0, y: 400, w: 600, h: 100}]\n", encoding='utf-8')
    final, _ = render(load_template(str(path)), photos[:1], footer_texts=FOOTERS)
    assert colours(final) == (False, True)  # only footer_text2, and no automatic footer band
    left, top, right, bottom = final.crop((0, 300, 600, 900)).convert('L').point(lambda v: 255 - v).getbbox()
    assert 100 <= top and bottom <= 200


def test_footer_false_and_missing_footer_texts(tmp_path, photos):
    path = tmp_path / 'off.yaml'
    text = "size: [600, 900]\nslots: [{x: 0, y: 0, w: 600, h: 300}]\ntexts: [{footer: 1, y: 400, h: 100}]\n"
    path.write_text(text, encoding='utf-8')
    render(load_template(str(path)), photos[:1])
    path.write_text(text + "footer: false\n", encoding='utf-8')
    final, _ = render(load_template(str(path)), photos[:1], footer_texts=FOOTERS)
    assert colours(final) == (False, False)


def test_footer_number_is_checked(tmp_path):
    path = tmp_path / 'bad.yaml'
    path.write_text("texts: [{footer: 3}]\n", encoding='utf-8')
    with pytest.raises(TemplateError):
        load_template(str(path))


def test_init_writes_the_examples_in_a_sub_folder(tmp_path):
    assert main(['init', str(tmp_path)]) == 0
    assert [p.name for p in tmp_path.iterdir()] == ['examples']
    templates, errors = load_templates(str(tmp_path / 'examples'))
    assert len(templates) == 10 and not errors
