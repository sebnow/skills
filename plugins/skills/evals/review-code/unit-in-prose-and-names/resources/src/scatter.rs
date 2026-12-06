use crate::ground::{lushness, m_to_px, PERIOD_M, TUFT_SPACING_M};

pub struct Tuft {
    pub x_px: f32,
    pub y_px: f32,
}

/// Places a tuft on every grid point whose lushness passes `threshold`.
/// `extent_px` is the size of the area to cover, in pixels.
pub fn scatter_tufts(extent_px: f32, threshold: f32) -> Vec<Tuft> {
    let step_px = m_to_px(TUFT_SPACING_M);
    let mut tufts = Vec::new();
    let mut y_px = 0.0;
    while y_px < extent_px {
        let mut x_px = 0.0;
        while x_px < extent_px {
            // Convert back to meters for the noise lookup.
            let (x_m, y_m) = (x_px / crate::ground::PX_PER_M, y_px / crate::ground::PX_PER_M);
            if lushness(x_m, y_m) > threshold {
                tufts.push(Tuft { x_px, y_px });
            }
            x_px += step_px;
        }
        y_px += step_px;
    }
    tufts
}

/// How many noise periods the area spans.
pub fn periods_across(extent_px: f32) -> f32 {
    extent_px / m_to_px(PERIOD_M)
}
