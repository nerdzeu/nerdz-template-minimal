# Nerdz Minimal

A minimal, responsive template for [NERDZ](https://github.com/nerdzeu/nerdz.eu): one column of
cards on phones, three columns on wide screens, light and dark colour schemes.

It started from [nerdz-template-black](https://github.com/nerdzeu/nerdz-template-black) and keeps
every hook the core and the shared JavaScript depend on (ids, classes, `data-*` attributes),
so it works with an unmodified nerdz.eu.

## Install

The template lives in `tpl/<number>/` of nerdz.eu; this repository is meant to be the `tpl/1`
submodule. Once it is there, users pick it in *Settings → Themes*. The colour scheme
(automatic, light or dark) and compact mode (about 20% less padding, margin and gap, through the
`--sp` CSS variable) are chosen in the same panel and stored with the user's template variables.

## Layout

| Path | What |
| --- | --- |
| `base/` | pages named like the PHP script that renders them (`base/faq.html` for `/faq.php`) plus header and footer |
| `home/`, `profile/`, `project/` | layouts, post lists and comments of those pages |
| `pm/`, `preferences/`, `search/` | private messages, settings fragments loaded over AJAX, search |
| `common/` | pieces included by other templates (composer, login form) |
| `css/default.css` | the whole stylesheet: design tokens at the top, responsive rules at the end |
| `js/minimal.js` | colour scheme, mobile drawer and toggles, counters, tabs |
| `js/*.js` | page scripts shared with black, fixed where they leaked globals or used wrong ids |
| `langs/` | template strings (`json/default.json`) and the long pages (FAQ, terms, ...) |
| `template.values` | which CSS and JS each page loads (JSON with comments) |
| `tools/gen-*.py` | generate the post and comment templates, which share one structure |

Post and comment templates are generated: edit `tools/gen-posts.py` or `tools/gen-comments.py`
and run them from the template root instead of editing the HTML they write.

## Checks

The CI runs `ci/check.sh`, and so can you:

```sh
npm ci
ci/check.sh          # everything (Docker and Chrome or Chromium needed)
ci/check.sh lint     # only stylelint, eslint and the template.values check
ci/check.sh site     # only the stack, render, PHP log and HTML checks (what nerdz.eu's CI runs)
```

`ci/check.sh` runs, failing on the first problem:

1. **stylelint** on the CSS and **eslint** on the JavaScript (the vendored jQuery plugins are skipped);
2. a **template.values** check: it parses, and every file it names exists;
3. a throwaway **stack** (`ci/stack.sh`): nerdz.eu cloned from GitHub, dependencies from
   its `composer.lock`, the schema from nerdzeu/docker plus `ci/seed.sql`, PHP in the production
   image behind Caddy for TLS. The template is served as template 1 to the test user and as
   template 0 to guests;
4. **render** (`ci/render.mjs`): every page, as a guest and as the test user, at 1440px and 360px.
   It fails on HTTP errors, JavaScript or console errors, horizontal overflow and broken
   interactions (comments, notifications, mobile drawer, PMs, settings tabs, appearance picker);
5. the **PHP error log** must stay empty: no error, warning or deprecation;
6. **html-validate** on the HTML the server sent, including the fragments loaded over AJAX;
7. **Lighthouse** (`ci/lighthouserc.cjs`): performance at least 90, accessibility and best
   practices 100, CLS at most 0.1; SEO 100 on guest pages and 90 on logged-in ones (their
   `<head>` comes from the core and they are not indexable).

Screenshots, the validated HTML and the Lighthouse reports end up in `.ci-out/`.

Useful settings: `NERDZ_SRC=/path/to/nerdz.eu` tests against a local checkout instead of a
clone, `NERDZ_REF` picks the branch to clone, `KEEP_STACK=1` leaves the stack running
(then `ci/stack.sh down`). The stack listens on ports 55432, 58080 and 58443; see the top of
`ci/stack.sh` to change them.

A change that needs new code of nerdz.eu, or new migrations of nerdz-api, goes in branches with the
**same name** in each repository: the CI tests them together (`NERDZ_BRANCH` in `ci/stack.sh`), so
every pull request can pass before any is merged. Merge nerdz-api first, then nerdz.eu (which pins the
templates' commits), then the templates.

## License

AGPL-3.0, like NERDZ: see `COPYING`.
