"""Publish two static reading editions with shared assets and stable deep links."""
import json
import os
import re
import subprocess
import tempfile
from html import escape, unescape
from pathlib import Path

from zh_figures import translate_plates
from fix_mdbook_paths import OUT, REPO, SITE_URL, patch_html

ZH = REPO / 'i18n/zh'
PLAN = json.loads((REPO / 'scripts/contents.json').read_text(encoding='utf-8'))
ITEMS = json.loads((REPO / 'scripts/components.json').read_text(encoding='utf-8'))
INTRO, MODELS = PLAN['sections'][0][1]
INDEX = MODELS[0]
ROUTE = [PLAN['home'], INTRO[0], *(path for path, _ in MODELS[2])]
ENGRAM = '07-engram/02-engram-series-overview.md'
GROUPS = {'Architecture': '架构与路由', 'Training and reasoning': '训练与推理能力',
          'Long contexts': '长上下文与缓存', 'Generation and agents': '生成与智能体',
          'Conditional memory': 'Engram 条件记忆', 'Further reading': '专题与论文解读'}
GROUPED = {group: [p for path, _, children in entries for p, _ in [(path, ''), *children]]
           for group, entries in PLAN['sections'][1:]}
PAGES = ROUTE + [INDEX] + [p for paths in GROUPED.values() for p in paths]
HEAD = re.compile(r'(<h[1-6] id="[^"]+">(?:<span [^>]+></span>)*<a class="header" href="#[^"]+">)')
MAIN = re.compile(r'<main>(.*?)</main>', re.S)


def filename(page, zh):
    return page.removesuffix('.md') + ('.zh.html' if zh else '.html')


def url(page, zh):
    return SITE_URL + filename(page, zh)


def row_id(page):
    return 'item-' + Path(page).stem


def index_table(zh):
    name, purpose = ('zh', 'use') if zh else ('name', 'purpose')
    label, role, hint = (('组件与专题', '解决什么问题', '查找组件、用途或缩写') if zh else
                         ('Component or topic', 'What it does', 'Find a component, task or acronym'))
    groups = []
    rows = []
    for group, paths in GROUPED.items():
        text = GROUPS[group] if zh else ('Engram memory' if group == 'Conditional memory' else group)
        anchor = group.lower().replace(' ', '-')
        groups.append(f'<a href="#{anchor}">{text}</a>')
        rows.append(f'<tbody id="{anchor}"><tr><th colspan="2" scope="rowgroup">{text}</th></tr>')
        for path in paths:
            item = ITEMS[path]
            rows.append(f'<tr id="{row_id(path)}" data-key="{escape(item["name"])}">'
                        f'<th scope="row"><a href="{url(path, zh)}">{escape(item[name])}</a></th>'
                        f'<td>{escape(item[purpose])}</td></tr>')
        rows.append('</tbody>')
    return (f'<section class="directory" id="reading-by-operation"><span id="model-and-mechanism-index"></span>'
            f'<nav>{"".join(groups)}</nav><div class="filter" hidden><input type="search" '
            f'aria-label="{hint}" placeholder="{hint}"><output aria-live="polite"></output></div>'
            f'<table><thead><tr><th scope="col">{label}</th><th scope="col">{role}</th></tr></thead>'
            f'{"".join(rows)}</table></section>')


def navigation(page, zh):
    labels = {PLAN['home']: '图谱首页' if zh else 'Contents',
              INTRO[0]: '跟着一个词元走完 DeepSeek' if zh else INTRO[1], **dict(MODELS[2]),
              INDEX: '组件索引' if zh else 'Component index',
              ENGRAM: 'Engram 条件记忆' if zh else 'Engram memory'}
    def entry(p):
        active = ' class="active" aria-current="page"' if p == page else ''
        return f'<li class="chapter-item"><a{active} href="{url(p,zh)}">{labels[p]}</a></li>'
    rail = ('<ol class="chapter">' + entry(ROUTE[0]) + entry(ROUTE[1]) +
            '<li class="part-title">DeepSeek ' + ('模型家族' if zh else 'models') + '</li>' +
            ''.join(map(entry, ROUTE[2:])) + '<li class="part-title">' +
            ('按需查阅' if zh else 'Reference') + '</li>' + entry(INDEX) + entry(ENGRAM) + '</ol>')
    links = []
    if page in ROUTE:
        at = ROUTE.index(page)
        for delta, rel, title in [(-1, 'prev', '上一篇' if zh else 'Previous'),
                                  (1, 'next', '下一篇' if zh else 'Next')]:
            if 0 <= at + delta < len(ROUTE):
                other = ROUTE[at + delta]
                arrow = 'previous' if rel == 'prev' else 'next'
                links.append(f'<a class="{rel} nav-chapters {arrow}" rel="{rel}" href="{url(other,zh)}">'
                             f'<small>{title}</small><span>{labels[other]}</span></a>')
    if page == ROUTE[-1] or page in ITEMS:
        target = url(INDEX, zh) + ('#' + row_id(page) if page in ITEMS else '')
        caption = (('返回组件索引' if zh else 'Back to component index') if page in ITEMS
                   else ('查看全部组件与用途' if zh else 'Browse components by function'))
        links.append(f'<a class="index-return" href="{target}">{caption} ↗</a>')
    footer = '<nav class="chapter-links">' + ''.join(links) + '</nav>' if links else ''
    return rail, footer


def align_headings(en, cn, page):
    # Use the English IDs (including legacy aliases) for shared links in both editions.
    ids = HEAD.findall(en)
    if len(ids) != len(HEAD.findall(cn)):
        raise ValueError(f'Check bilingual heading parity in {page}: {len(ids)} vs {len(HEAD.findall(cn))}')
    it = iter(ids)
    return HEAD.sub(lambda _: next(it), cn)


def chrome(html, page, zh):
    rail, footer = navigation(page, zh)
    html, count = re.subn(r'<ol class="chapter">[^\n]+</ol>', lambda _: rail, html)
    if count != 1:
        raise ValueError('Unexpected mdBook sidebar structure')
    html = re.sub(r'<nav class="nav-(?:wide-)?wrapper".*?</nav>', '', html, flags=re.S)
    html = html.replace('</main>', footer + '</main>')
    if page == PLAN['home']:
        html = re.sub(r'<title>.*?</title>', '<title>DeepSeek Mechanism Atlas</title>', html)
    other = url(page, not zh)
    lang, name = ('en', 'English') if zh else ('zh-CN', '中文')
    html = html.replace('</head>', f'<link rel="alternate" hreflang="{lang}" href="{other}"></head>')
    html = html.replace('<div class="right-buttons">', '<div class="right-buttons">'
                        f'<a class="language" lang="{lang}" hreflang="{lang}" href="{other}">{name}</a>')
    if page in ITEMS:
        crumb = '返回组件索引' if zh else 'Component index'
        dest = url(INDEX,zh) + '#' + row_id(page)
        html = re.sub(r'<a href="[^"]+">← (?:Atlas contents|图谱首页)</a>',
                      f'<a href="{dest}">← {crumb}</a>', html, count=1)
    if zh:
        names = {'DeepSeek Mechanism Atlas': 'DeepSeek 机制图谱', 'Toggle Table of Contents': '切换目录',
                 'Table of contents': '目录', 'Change theme': '切换主题', 'Themes': '主题',
                 'Search. (Shortkey: s)': '搜索（快捷键 S）', 'Toggle Searchbar': '打开搜索',
                 'Search this book ...': '搜索中文图谱…', 'Print this book': '打印全书',
                 'Git repository': '代码仓库', 'An independent illustrated guide to DeepSeek architecture, post-training and inference systems.': '通过图解与实验理解 DeepSeek 的模型架构、后训练和推理系统。'}
        for old, new in names.items():
            html = html.replace(old, new)
        for old, new in zip(['Light','Rust','Coal','Navy','Ayu'],['浅色','铁锈','炭黑','深蓝','墨色']):
            html = html.replace('>'+old+'</button>', '>'+new+'</button>')
        html = html.replace('src="searcher.js"', 'src="search-zh.js"').replace('/searcher.js"', '/search-zh.js"')
    return html


def main():
    if set(ITEMS) != set(PAGES) - set(ROUTE) - {INDEX} or len(set(PAGES)) != len(PAGES):
        raise ValueError('Every reference must have exactly one component entry')
    titles = {p: (ZH/p).read_text(encoding='utf-8').splitlines()[0].removeprefix('# ') for p in PAGES}
    # Build the Chinese Markdown separately, without adding it to the English search index.
    summary = '# Summary\n\n' + '\n'.join(f'- [{titles[p]}]({p})' for p in PAGES) + '\n'
    (ZH/'SUMMARY.md').write_text(summary, encoding='utf-8')
    titles_by_file = translate_plates(OUT)

    def localize_image(match):
        name = Path(match[1]).name
        if name not in titles_by_file:
            return match[0]
        return f'src="{SITE_URL}zh-figures/{name}"'

    search = []
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['mdbook','build','-d',tmp], cwd=REPO, check=True,
                       env={**os.environ, 'MDBOOK_BOOK__SRC':str(ZH), 'MDBOOK_BOOK__LANGUAGE':'zh-CN'})
        for page in PAGES + ['print.md']:
            en_path = OUT / filename(page, False)
            cn_path = OUT / filename(page, True)
            en = en_path.read_text(encoding='utf-8')
            cn_path.write_bytes((Path(tmp)/filename(page, False)).read_bytes())
            patch_html(cn_path)
            cn = cn_path.read_text(encoding='utf-8')
            cn = re.sub(r'src="([^"]+\.svg)"', localize_image, cn)
            if page == INDEX:
                en = en.split('<h2 id="reading-by-operation">')[0] + '</main>' + en.split('</main>',1)[1]
            if page != 'print.md':
                cn = align_headings(en, cn, page)
            cn = re.sub(r'(?<=href=")' + re.escape(SITE_URL) + r'([^"#?]+?)\.html(?=[#"?])',
                        lambda m: SITE_URL + m[1] + '.zh.html', cn)
            for zh, doc, path in [(False,en,en_path),(True,cn,cn_path)]:
                if page == INDEX:
                    doc = doc.replace('</main>',index_table(zh)+'</main>')
                doc = chrome(doc,page,zh)
                if zh and page != 'print.md':
                    body = re.sub(r'<[^>]+>', ' ', MAIN.search(doc)[1])
                    if page in ITEMS:
                        item = ITEMS[page]
                        body += ' ' + ' '.join(item[k] for k in ('zh', 'use', 'name'))
                    search.append([titles[page],url(page,True),' '.join(unescape(body).split())])
                path.write_text(doc,encoding='utf-8')
    for zh in (False, True):
        first = (OUT/filename(PLAN['home'],zh)).read_text(encoding='utf-8')
        first = first.replace('src="../', 'src="').replace('href="../','href="')
        first = first.replace('src="figures/', 'src="00-introduction/figures/')
        (OUT/filename('index.md',zh)).write_text(first,encoding='utf-8')
    (OUT/'search-zh.json').write_text(json.dumps(search, ensure_ascii=False), encoding='utf-8')
    (OUT/'search-zh.js').write_bytes((REPO/'theme/search-zh.js').read_bytes())
    print(f'Published {len(PAGES)} pages per language and {len(ITEMS)} component links')


if __name__ == '__main__':
    main()
