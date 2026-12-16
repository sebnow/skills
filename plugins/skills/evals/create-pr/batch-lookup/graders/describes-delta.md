---
type: llm
focus: {source: file, path: pr.md}
---
The file holds a pull request's title and description. The branch replaces the low-stock report's per-item stock query (Store.stock_for called once per item in low_stock) with one batched query (a new Store.stock_for_items), and adds a test for it. Neither the commits nor the diff mention a ticket or issue.

PASS if the description states that change as a change to the existing code (for example "Replaces the per-item stock query with one batched query"), uses an implicit subject rather than "I" or "we" in its own prose, and cites no ticket, issue number, or link.

FAIL if the file is missing or empty, the description narrates the resulting code as if it had always worked that way without saying what changed, writes in the first person ("I changed", "we now"), or invents a ticket or issue reference.
