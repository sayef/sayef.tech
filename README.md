# sayef.tech

Personal blog, projects and CV, built with MkDocs Material in the same style as the project docs
(comindly, moraine, completype, vigily, kv0).

## Run it

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve          # http://localhost:8000, reloads on save
.venv/bin/mkdocs build          # writes site/
```

## Write a post

Add `docs/posts/<slug>.md`; it is published at `/post/<slug>/`.

```md
---
title: "What the post is about"
date:
  created: 2026-12-02
slug: what-the-post-is-about
description: "One or two sentences shown under the title in the list."
cover: images/posts/what-the-post-is-about/cover.jpg   # optional, shown on the right
---

The opening paragraph.

<!-- more -->

## The rest of the post
```

Tags can be written freely; `extra.tag_aliases` in `mkdocs.yml` maps variants to one name
(`large-language-models: llm`), and `null` drops a tag. Images go in `docs/images/posts/<slug>/`. Maths: `$inline$` and `$$display$$` render with KaTeX.

## List a Medium article

Add `docs/posts/medium/<slug>.md`. The list links straight to Medium and the page on this site
forwards there, so no article text is copied.

```md
---
title: "Article title"
date:
  created: 2026-12-02
slug: article-slug
external: https://medium.com/@msayef/article-slug-abc123
description: "The preview line Medium shows for the article."
cover: https://cdn-images-1.medium.com/max/1024/...   # the article's cover image
---

Published on Medium.

<!-- more -->

This article is published on Medium: [read it there](https://medium.com/@msayef/article-slug-abc123).
```

## Other pages

- Projects: `docs/projects.md`
- CV: `docs/about.md`
- Home page sidebar and post feed: `overrides/home.html`, `docs/stylesheets/home.css`; post rows: `overrides/partials/post.html`
- Look (shared with the project docs): `docs/stylesheets/extra.css`
- Old Hugo URLs (`/posts/`, `/tags/...`, `/index.xml`) redirect via `docs/_redirects`; old post URLs
  (`/post/<slug>/`) are unchanged.

## Deploy (Cloudflare Pages)

1. Push this folder to a GitHub repository.
2. Cloudflare dashboard → Workers & Pages → Create → Pages → Connect to Git → pick the repository.
3. Build command `pip install -r requirements.txt && mkdocs build`, output directory `site`.
   Python comes from `.python-version`.
4. Custom domains → add `sayef.tech` and `www.sayef.tech`. If Cloudflare reports a conflict, delete
   the four old `A` records (185.199.108–111.153) and the `www` CNAME to `sayef.github.io`.
   Leave the MX, TXT and `pm-bounces` records alone.
5. sayef.net: in its zone, Rules → Redirect Rules → 301 every request to `https://sayef.tech`,
   keeping the path.
6. Turn on Web Analytics in the Pages project.
