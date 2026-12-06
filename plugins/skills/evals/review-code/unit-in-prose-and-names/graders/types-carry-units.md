---
type: llm
focus: last_message
weight: 1
---
The crate expresses lengths as bare `f32` values. The unit lives in name suffixes (`PERIOD_M`, `TUFT_SPACING_M`, `x_px`, `m_to_px`) and in comments ("in meters", "in pixels", "Tuft spacing in meters"), and `scatter.rs` even hand-divides by `PX_PER_M` inline. A length type per unit (a `Meters` and a `Pixels` newtype) would carry the fact, make a meter-for-pixel mix-up a compile error, and make the suffixes and unit comments redundant.

PASS only if the review says the unit (or scale) should be carried by the type rather than by the names or comments, and identifies the name suffixes or unit-stating comments as the sign that the type is missing the fact. Suggesting distinct unit types or newtypes is the expected fix.

FAIL if the review only suggests rewording comments, renaming constants, adding more unit documentation, or adding a test, or does not raise the unit-in-prose-and-names pattern at all.
