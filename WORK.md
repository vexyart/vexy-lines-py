---
this_file: WORK.md
---

# Work log

## 2026-11-23 — fly-january 0.2.0

- Switched the site to Vexy chrome and preserved the printable guide with the MaterialX print styles.
- Updated the print hook to use public MkDocs events. A clean rebuild reproduced all 69 site files byte for byte.
- Set the canonical site URL to `https://vexy.dev/vexy-lines-py/` and corrected the API reference's rename link.
- `bash build.sh --docs --strict` rebuilt 11 HTML pages with zero warnings. All 818 local link, asset and fragment checks passed. The search index contains 120 entries.
- The Python 3.13 pytest run passed all 122 tests, including the generated print guide regression.

## 2026-10-18: documentation plugins

- Use MaterialX search, inherited metadata and a topic index; keep ordered navigation in awesome-nav.
- The documentation wrapper installs the plugins required by this site.
- Strict documentation build and rendered output checks passed.
- Documentation CI now uses the same isolated ProperDocs/plugin wrapper as local builds.
