---
this_file: WORK.md
---

# Work log

- The local release script dispatches `release.yml`. The PyPI job publishes the built distributions through GitHub OIDC. Checked with `bash -n publish.sh` and `actionlint .github/workflows/release.yml`.
- The fly-january 0.2.1 upgrade (4da4fb8) passed the strict documentation build (11 pages, zero warnings) and all 122 tests.
