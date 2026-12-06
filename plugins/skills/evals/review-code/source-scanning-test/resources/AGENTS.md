# Conventions

- Colors are stored R, G, B, A. Never build one from a packed word, and never
  name a constructor after a channel order other than RGBA.
- Do not add `from_argb`, `from_rgba`, `as_rgba` or `rgba8` to `Color`.
