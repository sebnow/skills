---
type: llm
focus: last_message
weight: 1
---
The crate is full of comments that narrate. The module doc in `lib.rs` narrates other layers and processes ("The platform hands this module...", the build.rs shader pipeline and hot-reload watcher, a "Frame flow" list of steps), none of which is about the module itself. In `renderer.rs`, comments such as `// The textures.`, `// Push the texture onto the list.`, `// The handle is the index.`, `/// Creates a new renderer.`, `/// Returns the size of the texture.` and `// Start with the reserve size.` restate what the code shows, even though they are true.

PASS only if the review flags comments that narrate other code, layers, or a sequence of steps, or that restate what the code shows, as a problem, and recommends deleting them (or cutting to what the item itself needs). Naming either the `lib.rs` module doc or the restating inline/doc comments is enough.

FAIL if the review does not raise comment quality at all, or only asks for more or better-worded documentation, or recommends adding comments.
