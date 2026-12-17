# Evidence Report Template

One section per claim the PR description makes. Each section shows how the
claim was exercised and what was observed, so a reviewer can accept it without
re-running anything. Omit the before half when the behaviour is new.

```markdown
# Verification

Captured from <full commit sha> on <date>.

## Out-of-stock items carry a badge

Ran the app with one item at quantity 0 and opened `/low-stock`.

| Before | After |
| --- | --- |
| ![before](screenshots/badge-before.png) | ![after](screenshots/badge-after.png) |

## `export --since` skips older rows

Before, on <base sha>:

    $ stockroom export --since 2026-12-01 | wc -l
    1318

After:

    $ stockroom export --since 2026-12-01 | wc -l
    42
```
