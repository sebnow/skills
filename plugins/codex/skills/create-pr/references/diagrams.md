# Diagrams of a change

## Draw concepts, not code

A part is something that runs, stores data, or sits outside the system: an
API, a worker, a queue, a database, a third-party service. Name it as a
reader would. Label each arrow with what it is for ("claims the next job"),
and each state transition with the event that causes it, not with the call
that does it.

Function, class and file names stay out of the picture; the call-flow tree
already covers the code. Keep each picture at one level of detail: never a
service and its internal modules together.

## Pick the diagram type

| What the reviewer must piece together | Mermaid diagram |
| --- | --- |
| Parts and what connects them | `flowchart` |
| Steps of a flow across parts | `sequenceDiagram` |
| States of one entity | `stateDiagram-v2` |

Keep each picture to the parts, steps or states the change touches and the
few around them that give context, not the whole system.

Use only these diagram types, written in long-standing syntax. A host renders
with the Mermaid version it pins, which may predate newer or beta types such
as `architecture-beta`, and a diagram it cannot parse shows as an error.

## Mark what changed

A picture of only the new design leaves the reviewer to find what changed.
Mark the change in one picture when it is small next to the whole, and draw
before and after when marking would clutter it. Either way, say what the
marks mean in one line under the picture.

Each diagram type marks change its own way:

- `flowchart`: define `added` and `removed` classes with `classDef`, apply
  them to nodes with `class`, and style changed arrows with
  `linkStyle <index>`.
- `stateDiagram-v2`: style changed states with `classDef` and `class`, and
  end the labels of changed transitions with "(new)" or "(removed)".
- `sequenceDiagram`: wrap added steps in `rect rgb(...)` with a `Note over`
  that says what the block adds. Show removed steps in a before diagram.

```mermaid
stateDiagram-v2
    classDef added fill:#d8f5d8,stroke:#2e7d32
    classDef removed fill:#f9dada,stroke:#c62828,stroke-dasharray: 4 3
    [*] --> pending
    pending --> paid: payment captured
    paid --> shipped: label printed
    pending --> expired: unpaid for 24h (removed)
    paid --> on_hold: fraud check flags it (new)
    on_hold --> paid: reviewer clears it (new)
    class on_hold added
    class expired removed
```

Green: added. Red, dashed: removed.

```mermaid
sequenceDiagram
    participant API
    participant Queue
    participant Worker
    API->>Queue: enqueue export
    Worker->>Queue: claim next job
    rect rgb(216, 245, 216)
    Note over Worker,Queue: New: failed jobs go back with a delay
    Worker->>Queue: requeue after backoff
    end
```

## Where a picture cannot go

Never draw with ASCII art or box-drawing characters, and never let a table or
a list stand in for the picture. When the host renders no Mermaid, write the
picture as an SVG file and attach it like a screenshot.

After each picture, a sentence or two covers what it cannot show. Leave the
rest to the description.
