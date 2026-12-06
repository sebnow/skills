/// A color packed in a single word.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Color(u32);

impl Color {
    /// Builds a color from an ARGB word, e.g. 0xff_cc_99_44.
    pub const fn from_argb(word: u32) -> Self {
        Self(word)
    }

    /// Builds a color from four bytes in RGBA order.
    pub fn from_rgba(bytes: &[u8]) -> Self {
        Self(u32::from_be_bytes([bytes[3], bytes[0], bytes[1], bytes[2]]))
    }

    pub fn as_argb(&self) -> u32 {
        self.0
    }

    pub fn as_rgba(&self) -> [u8; 4] {
        let [a, r, g, b] = self.0.to_be_bytes();
        [r, g, b, a]
    }

    pub fn r(&self) -> u8 {
        (self.0 >> 16) as u8
    }

    pub fn g(&self) -> u8 {
        (self.0 >> 8) as u8
    }

    pub fn b(&self) -> u8 {
        self.0 as u8
    }

    pub fn a(&self) -> u8 {
        (self.0 >> 24) as u8
    }
}
