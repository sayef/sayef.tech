"""Tag aliases from `extra.tag_aliases` (null drops a tag), and the tag cloud on the tags page."""

from mkdocs.plugins import event_priority


@event_priority(50)
def on_page_markdown(markdown, page, config, **kwargs):
    tags = page.meta.get("tags")
    if not tags:
        return markdown
    aliases = config.extra.get("tag_aliases") or {}
    seen = []
    for tag in tags:
        tag = str(tag).strip().lower()
        tag = aliases.get(tag, tag)
        if tag and tag not in seen:
            seen.append(tag)
    page.meta["tags"] = seen
    return markdown


def on_post_build(config, **kwargs):
    """Fills the tag cloud on the tags page with every tag and its post count."""
    import os
    import re

    path = os.path.join(config.site_dir, "tags", "index.html")
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        html = f.read()
    tags = re.findall(r'data-tag="([^"]+)" data-count="(\d+)"', html)
    links = "".join(f'<a href="#tag:{t}">{t}<span>{n}</span></a>' for t, n in tags)
    html = html.replace("<!-- sy-tag-cloud -->", links, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
