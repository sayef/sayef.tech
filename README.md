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

Every push to `main` builds the site and publishes it with `.github/workflows/deploy.yml`
(Cloudflare Pages project `sayef`, sayef.pages.dev). Pull requests only build. The workflow uses the
repository secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`.

Personal notes go in `private/`, which git ignores.
