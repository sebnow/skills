use crate::color::Color;

/// Fills a texture upload buffer from colors. The GPU texture format is
/// RGBA8, so each color is written as four bytes.
pub fn fill_texels(colors: &[Color], out: &mut Vec<u8>) {
    for color in colors {
        out.extend_from_slice(&color.as_rgba());
    }
}

/// Reads decoded surface bytes (RGBA order) back into colors.
pub fn read_texels(bytes: &[u8]) -> Vec<Color> {
    bytes.chunks_exact(4).map(Color::from_rgba).collect()
}

/// Reads one texel from a surface that the decoder delivered as a packed
/// word, which on this platform is ARGB.
pub fn texel_from_word(word: u32) -> Color {
    Color::from_argb(word)
}
