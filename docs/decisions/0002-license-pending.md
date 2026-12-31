# ADR 0002 — Licensing

**Status:** Accepted on December 31, 2026, when the owner chose the licences. Before that, this record deferred the decision and kept the repository private with no licence.

## Context

The playbook is an independent synthesis of the owner's own work and attributed external frameworks, talks and public references. The repository was created private with no licence while the content matured. Before making it public, the owner reviewed the options this record listed:

- CC BY 4.0 for documentation reuse with attribution.
- CC BY-NC 4.0 if only noncommercial reuse is wanted.
- All rights reserved if reuse should stay restricted.
- Separate licensing for reusable code and scripts.

## Decision

- **Documentation**, including `PLAYBOOK.md`, its templates and the other Markdown files: **Creative Commons Attribution 4.0 International (CC BY 4.0)**. The full text is in [`LICENSE`](../../LICENSE).
- **Code** in `scripts/` and `tests/`: **MIT License**, in [`LICENSE-CODE`](../../LICENSE-CODE).
- **Copyright holder:** Kamau Waiharo.
- **Contributions:** issues and suggestions are welcome, and pull requests are by invitation. Invited contributions are licensed under the same terms: CC BY 4.0 for documentation and MIT for code.

## Why

- CC BY 4.0 is the most widely used licence for open documentation. It lets others reuse and adapt the playbook, including commercially, while requiring credit.
- MIT is the conventional permissive licence for small scripts. It keeps the validator and tests easy to reuse.
- Separating documentation and code licences follows Creative Commons' own guidance against using CC licences for software.

## Consequences and limits

- The licences cover this repository's own expression. Ideas attributed to external sources remain credited in the playbook's Sources and attribution section.
- GitLab's handbook was historically published under CC BY-SA 4.0, but its current footer shows "All rights reserved", and its present terms could not be confirmed. The playbook cites GitLab and restates its ideas in its own words. Before quoting GitLab text directly, confirm GitLab's current terms.
- Changing a licence later is a separate decision with its own review. Material already released under these licences stays available under them.
