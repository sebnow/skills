# 9. Courtesy entries for repairs taken in before 2.0

Status: accepted

## Context

Before 2.0, customers had no keys. A customer's note on their repair ("the
brakes squeal too", "please call before replacing the chain") was typed in by
a clerk and stored in the front desk's own table. 2.0 moves every shared note
to the work log, where every entry is signed by its author. Repairs taken in
before 2.0 have customers with no key to sign with, and some of those repairs
are still open or still within the warranty period.

## Decision

For a repair taken in before the 2.0 cutover, the front desk writes each
customer note to the work log as a courtesy entry: an entry signed with the
front desk key that names the customer as the note's source.

Repairs taken in from 2.0 on never get courtesy entries. Their customers sign
their own notes.

## Consequences

- Courtesy entries stay while any pre-2.0 repair is on record. They are not
  removed as dead code; the path is reached only for old repairs, by design.
- Readers of the work log must not treat a courtesy entry as the customer's
  own signature.
