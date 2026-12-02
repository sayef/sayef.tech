"""Rewrites page tags through `extra.tag_aliases`; an alias mapped to null drops the tag."""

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
