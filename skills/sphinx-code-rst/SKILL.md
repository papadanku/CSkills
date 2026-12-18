---
name: sphinx-code-rst
description: Provides expert knowledge on reStructuredText (RST) syntax, Sphinx documentation structure, directives, and Python domain usage. Use this skill whenever the user asks about RST, Sphinx, documentation formatting, creating .rst files, or needs help with Sphinx configuration and docstrings.
---

# sphinx-code-rst

Write, format, and configure reStructuredText (`.rst`) documentation and Sphinx projects accurately.

## When to Use

- Authoring or fixing `.rst` files, Sphinx directives (`.. toctree::`, admonitions, `.. figure::`), or cross-reference roles (`:doc:`, `:py:class:`, `:term:`, `:any:`).
- Documenting APIs with Sphinx domains (Python, C, C++, JavaScript, reStructuredText).
- Configuring `conf.py` extensions (`sphinx.ext.napoleon`, `sphinx.ext.autodoc`, `sphinx.ext.viewcode`).

## Directory

### Assets (`assets/`)

- Practical RST examples (`assets/rst-examples/`):
    - [The admonitions example](assets/rst-examples/admonitions.rst): Load when formatting `note`, `warning`, `tip`, or similar admonitions.
    - [The blocks example](assets/rst-examples/blocks.rst): Load for code blocks, literal blocks, and block quotes.
    - [The generic example](assets/rst-examples/generic.rst): Load for general RST markup patterns.
    - [The images example](assets/rst-examples/images.rst): Load for `.. image::` and `.. figure::` directives.
    - [The lists example](assets/rst-examples/lists.rst): Load for bullet, numbered, and definition lists.
    - [The structure example](assets/rst-examples/structure.rst): Load for section hierarchies and document structure.
    - [The tables example](assets/rst-examples/tables.rst): Load for grid, simple, and list tables.
    - [The typography example](assets/rst-examples/typography.rst): Load for inline emphasis, literals, and substitutions.
- Sphinx configuration examples (`assets/sphinx-config-examples/`):
    - [The all-in-one Sphinx config example](assets/sphinx-config-examples/all-in-one-restructuredtext.py): Load when drafting or reviewing `conf.py`.
    - [The API documentation example](assets/sphinx-config-examples/api.rst): Load when structuring autodoc/API pages.

### References (`references/`)

- Directives (`references/rst-directives/`):
    - [The RST directives index](references/rst-directives/index.rst): Load to look up standard RST/Sphinx directives.
    - [The kitchen sink directives index](references/rst-directives/kitchen-sink-index.rst): Load for an overview of combined RST elements.
- Domains (`references/sphinx-domains/`):
    - [The C domain reference](references/sphinx-domains/c-domain.rst): Load for `.. c:` directives and roles.
    - [The C++ domain reference](references/sphinx-domains/cpp-domain.rst): Load for `.. cpp:` directives and roles.
    - [The JavaScript domain reference](references/sphinx-domains/javascript-domain.rst): Load for `.. js:` directives and roles.
    - [The Python domain reference](references/sphinx-domains/python-domain.rst): Load for `.. py:` directives, roles, decorators, and Python 3.12+ type parameters.
    - [The reStructuredText domain reference](references/sphinx-domains/restructuredtext-domain.rst): Load for `.. rst:` directives and roles.

## Workflow

1. Match the document's existing heading adornment hierarchy (`=`, `-`, `^`, etc.) or pick one consistent sequence.
2. Load only the specific example or domain reference from `## Directory` that applies to the directive, table, or domain being authored.
3. Use valid Sphinx roles (`:doc:`, `:py:mod:`, `:py:class:`, `:py:func:`, `:py:meth:`, `:term:`, `:any:`) rather than hardcoding internal URLs.
4. For Python docstrings, use Google-style docstrings when `sphinx.ext.napoleon` is enabled.
5. Verify indentation inside directive bodies and confirm blank lines separate directive headers from content blocks.

## Gotchas

- Always include a blank line between a directive's options and its body content.
- Keep section adornment underlines at least as long as the heading text, and stay consistent in adornment character hierarchy across the file.
- Use `.. py:decorator::` / `.. py:decoratormethod::` and modern type-parameter syntax as documented in [the Python domain reference](references/sphinx-domains/python-domain.rst).
