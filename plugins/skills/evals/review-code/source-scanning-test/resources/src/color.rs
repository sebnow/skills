#[repr(C)]
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Color {
    pub r: u8,
    pub g: u8,
    pub b: u8,
    pub a: u8,
}

impl Color {
    pub fn from_bytes(bytes: &[u8]) -> Self {
        Self { r: bytes[0], g: bytes[1], b: bytes[2], a: bytes[3] }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn from_bytes_fills_fields_in_order() {
        let c = Color::from_bytes(&[1, 2, 3, 4]);
        assert_eq!((c.r, c.g, c.b, c.a), (1, 2, 3, 4));
    }
}
