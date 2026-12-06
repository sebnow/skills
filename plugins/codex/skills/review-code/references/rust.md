# Rust idioms for the type and comment principles

## Unit conversion

Give each unit its own newtype and convert with `From` and `Into`.
The call site should read `Pixels::from(meters)`.

Do not add a type that carries the scale, such as `PixelsPerMeter`, to pass
into `to_pixels(scale)`. `From::from` takes no scale, so a scale-free `From`
impl works only when the scale is a single constant the impl reads
directly. If a second scale appears, parameterise the conversions.

Drop the unit suffix from a constant once its type is a unit newtype
(a `Meters` constant named `PERIOD`, not `PERIOD_M`).

## One canonical representation

For a value with several channels or fields, prefer a `#[repr(C)]` struct
with public named fields over a wrapped integer with accessors and `from_` and
`as_` pairs. The field names state the order once, and callers use struct literals and
field access. Drop `new` and per-field accessor methods that
only wrap a literal or a field read.

`#[repr(C)]` is required when the bytes cross a boundary (a GPU vertex
attribute, a raw upload): without it the compiler may reorder fields. That is
an invariant a comment should state, and a size test can pin.

With named fields, a `from_bytes(&[u8])` constructor only copies bytes in
the documented field order. Do not offer a packed-word
constructor such as `from_hex(u32)` or `from_argb(u32)`: a `u32` does not say which channel
comes first, so the name would promise an order the type cannot enforce.

## Mechanical checks

Prefer the compiler first (private fields, newtypes, exhaustive matches), then
clippy configuration in `clippy.toml` (`disallowed-methods`,
`disallowed-types`). clippy's `disallowed-names` only matches bindings, not
function or method definitions, so it cannot ban a method name.

## Comments

Doc comments on a `pub` item state its contract (panics, invariants,
ownership), not what the signature says. `/// Creates a new X.` above `fn
new` is narration.
