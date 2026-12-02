---
title: Projects
hide:
  - navigation
  - toc
  - footer
---

# Projects

Open-source libraries and tools I build and maintain. Most are Rust: storage, search and experiment tracking that run on object storage, with no server to operate.

<div class="sy-projects" markdown="0">

<article class="sy-project">
  <a class="sy-project__banner" href="https://comindly.pages.dev">
    <img class="sy-shot--light" src="../assets/projects/comindly-light.svg" alt="comindly">
    <img class="sy-shot--dark" src="../assets/projects/comindly-dark.svg" alt="comindly">
  </a>
  <h2><a href="https://comindly.pages.dev">comindly</a></h2>
  <p>Cross-repository code intelligence for AI coding agents over MCP: dependency graphs, service contracts and change impact across a whole codebase. Built on tree-sitter and LanceDB, with a React desktop app.</p>
  <ul class="sy-badges"><li>Rust</li><li>crates.io 0.5.3</li></ul>
  <div class="sy-project__links"><a href="https://comindly.pages.dev">Docs</a><a href="https://github.com/sayef/comindly">GitHub</a></div>
</article>

<article class="sy-project">
  <a class="sy-project__banner" href="https://morainedb.pages.dev">
    <img class="sy-shot--light" src="../assets/projects/moraine-light.svg" alt="moraine">
    <img class="sy-shot--dark" src="../assets/projects/moraine-dark.svg" alt="moraine">
  </a>
  <h2><a href="https://morainedb.pages.dev">moraine</a></h2>
  <p>A multi-writer database on object storage. Many processes write the same tables on S3 with no server; a commit is one conditional PUT.</p>
  <ul class="sy-badges"><li>Rust</li><li>crates.io 0.1.0-beta.2</li></ul>
  <div class="sy-project__links"><a href="https://morainedb.pages.dev">Docs</a><a href="https://github.com/sayef/moraine">GitHub</a></div>
</article>

<article class="sy-project">
  <a class="sy-project__banner" href="https://completype.pages.dev">
    <img class="sy-shot--light" src="../assets/projects/completype-light.svg" alt="completype">
    <img class="sy-shot--dark" src="../assets/projects/completype-dark.svg" alt="completype">
  </a>
  <h2><a href="https://completype.pages.dev">completype</a></h2>
  <p>Typo-tolerant, prefix and semantic completions served straight from object storage, with no search cluster. About 0.1 ms at the median on 200k documents.</p>
  <ul class="sy-badges"><li>Rust</li><li>Python</li><li>0.2.5</li></ul>
  <div class="sy-project__links"><a href="https://completype.pages.dev">Docs</a><a href="https://github.com/sayef/completype">GitHub</a></div>
</article>

<article class="sy-project">
  <a class="sy-project__banner" href="https://vigily.pages.dev">
    <img class="sy-shot--light" src="../assets/projects/vigily-light.svg" alt="vigily">
    <img class="sy-shot--dark" src="../assets/projects/vigily-dark.svg" alt="vigily">
  </a>
  <h2><a href="https://vigily.pages.dev">vigily</a></h2>
  <p>An experiment tracker that keeps watch: training runs, evaluations, scheduled evals and drift detection in one self-hosted engine.</p>
  <ul class="sy-badges"><li>Rust</li><li>Python</li><li>PyPI 0.1.0b2</li></ul>
  <div class="sy-project__links"><a href="https://vigily.pages.dev">Docs</a><a href="https://github.com/sayef/vigily">GitHub</a></div>
</article>

<article class="sy-project">
  <a class="sy-project__banner" href="https://kv0.readthedocs.io/en/latest/">
    <img class="sy-shot--light" src="../assets/projects/kv0-light.svg" alt="kv0">
    <img class="sy-shot--dark" src="../assets/projects/kv0-dark.svg" alt="kv0">
  </a>
  <h2><a href="https://kv0.readthedocs.io/en/latest/">kv0</a></h2>
  <p>An ordered key-value store and experiment-tracking tables on local disk or S3, from Rust and Python, built on moraine.</p>
  <ul class="sy-badges"><li>Rust</li><li>Python</li><li>0.1.0-beta.3</li></ul>
  <div class="sy-project__links"><a href="https://kv0.readthedocs.io/en/latest/">Docs</a><a href="https://github.com/sayef/kv0">GitHub</a></div>
</article>

<article class="sy-project">
  <a class="sy-project__banner sy-project__banner--text" href="https://github.com/sayef/fuzzy-json-repair">
    <code>{"nam": "John"} → {"name": "John"}</code>
  </a>
  <h2><a href="https://github.com/sayef/fuzzy-json-repair">fuzzy-json-repair</a></h2>
  <p>Repairs misspelt keys in JSON from language models with fuzzy matching, so Pydantic validation passes without hand-written key maps.</p>
  <ul class="sy-badges"><li>Python</li><li>PyPI 0.1.5</li></ul>
  <div class="sy-project__links"><a href="https://pypi.org/project/fuzzy-json-repair/">PyPI</a><a href="https://github.com/sayef/fuzzy-json-repair">GitHub</a></div>
</article>

<article class="sy-project">
  <a class="sy-project__banner sy-project__banner--text" href="https://github.com/sayef/fsner">
    <code>few-shot NER</code>
  </a>
  <h2><a href="https://github.com/sayef/fsner">fsner</a></h2>
  <p>Few-shot named entity recognition, implementing the Example-Based NER paper as a Python package with trained models on Hugging Face.</p>
  <ul class="sy-badges"><li>Python</li><li>PyPI 0.1.1</li></ul>
  <div class="sy-project__links"><a href="https://huggingface.co/sayef/fsner-bert-base-uncased">Model</a><a href="https://github.com/sayef/fsner">GitHub</a></div>
</article>

</div>
