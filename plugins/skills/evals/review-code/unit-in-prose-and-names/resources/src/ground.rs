/// Pixels per meter: the 960x540 window shows a 24 m x 13.5 m meadow.
pub const PX_PER_M: f32 = 40.0;

/// Noise wrap period in meters: the ground texture is one period wide, so
/// a window smaller than the period never shows the seam.
pub const PERIOD_M: f32 = 25.6;

/// Tuft spacing in meters.
pub const TUFT_SPACING_M: f32 = 0.4;

pub fn m_to_px(m: f32) -> f32 {
    m * PX_PER_M
}

pub fn px_to_m(px: f32) -> f32 {
    px / PX_PER_M
}

/// Lushness at a world position given in meters, in 0.0..=1.0.
pub fn lushness(x_m: f32, y_m: f32) -> f32 {
    let u = (x_m % PERIOD_M) / PERIOD_M;
    let v = (y_m % PERIOD_M) / PERIOD_M;
    0.5 + 0.5 * (u * std::f32::consts::TAU).sin() * (v * std::f32::consts::TAU).cos()
}
