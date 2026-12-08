"""Translate reader plates without altering geometry, sampling data or source art."""
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET

SVG = '{http://www.w3.org/2000/svg}'
ET.register_namespace('', SVG[1:-1])
ET.register_namespace('xlink', 'http://www.w3.org/1999/xlink')


def translate_plates(out):
    labels = json.loads(Path(__file__).with_name('figure-zh.json').read_text(encoding='utf-8'))
    target = out / 'zh-figures'
    target.mkdir(exist_ok=True)
    titles = {}
    for path in sorted(out.rglob('*.svg')):
        if target in path.parents or 'details' in path.parts:
            continue
        raw = path.read_text(encoding='utf-8')
        if 'plate-label' not in raw:
            continue
        tree = ET.fromstring(raw)
        for el in tree.iter():
            if el.tag not in {SVG+'title', SVG+'text', SVG+'desc'} or not el.text:
                continue
            key = el.text.strip()
            if key in labels:
                el.text = labels[key]
            elif re.search('[a-z]{2}', key) and el.tag == SVG+'text':
                raise ValueError(f'Missing Chinese figure label in {path.name}: {key}')
        title = tree.findtext(SVG+'title')
        if path.name in titles and titles[path.name] != title:
            raise ValueError(f'Ambiguous diagram name: {path.name}')
        titles[path.name] = title
        ET.ElementTree(tree).write(target/path.name, encoding='utf-8', xml_declaration=True)
    return titles
