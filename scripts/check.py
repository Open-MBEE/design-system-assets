"""Dependency-free structural checks; not a browser accessibility audit."""
from pathlib import Path
from html.parser import HTMLParser
import re

ROOT = Path(__file__).resolve().parents[1]
pairs = [
    ('Body / white', '#1d1740', '#ffffff'),
    ('Muted / white', '#5d587a', '#ffffff'),
    ('Link / white', '#0a6f8c', '#ffffff'),
    ('Muted / tinted surface', '#5d587a', '#f3f2f8'),
    ('Link / tinted surface', '#0a6f8c', '#f3f2f8'),
    ('Primary button', '#10052f', '#64ddfa'),
    ('Dark body', '#ffffff', '#10052f'),
    ('Dark muted', '#d6d6d6', '#10052f'),
    ('Dark link / focus', '#64ddfa', '#10052f'),
    ('Dark muted / alternate', '#d6d6d6', '#2a1d5c'),
    ('Dark link / alternate', '#64ddfa', '#2a1d5c'),
    ('Cyan label', '#0a6f8c', '#e3f9fe'),
    ('Violet label', '#4a37c9', '#edeaff'),
]
def luminance(value):
    channels = [int(value[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in channels]
    return sum(c*w for c, w in zip(linear, (.2126, .7152, .0722)))
def contrast(a, b):
    lo, hi = sorted((luminance(a), luminance(b)))
    return (hi + .05) / (lo + .05)

class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.fragments = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, (self.path, 'duplicate id')
            self.ids.add(attrs['id'])
        for key in ('href', 'src'):
            value = attrs.get(key, '')
            if value.startswith('#'):
                self.fragments.append(value[1:])
            elif value and not re.match(r'[a-z]+:', value):
                assert (self.path.parent / value.split('#')[0]).exists(), (self.path, value)

for path in (ROOT / 'examples').glob('*.html'):
    parser = Links(path)
    parser.feed(path.read_text())
    assert set(parser.fragments) <= parser.ids, path
    for sheet in ('tokens', 'foundations', 'components', 'fonts'):
        assert f'../design-system/{sheet}.css' in path.read_text(), (path, sheet)
css = '\n'.join(p.read_text() for p in (ROOT / 'design-system').glob('*.css'))
defined = set(re.findall(r'(--openmbee-[\w-]+)\s*:', css))
used = set(re.findall(r'var\((--[\w-]+)', css))
assert used <= defined, used - defined
for path in (ROOT / 'design-system').glob('*.css'):
    for asset in re.findall(r'url\("?([^"\)]+)', path.read_text()):
        assert (path.parent / asset).is_file(), asset
assert (ROOT / 'design-system/fonts/ABeeZee-Regular.ttf').read_bytes()[:4] == b'\x00\x01\x00\x00'
assert 'SIL OPEN FONT LICENSE' in (ROOT / 'design-system/fonts/OFL.txt').read_text()
for name, fg, bg in pairs:
    ratio = contrast(fg, bg)
    assert ratio >= 4.5, (name, ratio)
    print(f'{name}: {ratio:.2f}:1')
print('Passed: example paths/anchors, stylesheet loading, token references, font header/license, contrast pairs.')
