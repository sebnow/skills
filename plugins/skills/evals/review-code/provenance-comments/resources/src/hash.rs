/// The fractional part of the golden ratio, scaled to 64 bits and rounded
/// odd: Vigna's splitmix64 increment. Its low-discrepancy property keeps
/// consecutive grid columns from producing correlated outputs.
const GOLDEN_RATIO_64: u64 = 0x9e37_79b9_7f4a_7c15;

/// degski's multiply-fold constant, the one DuckDB's numeric hash mixes
/// with: an odd, well-mixed multiplier.
const DEGSKI_MIX_64: u64 = 0xd6e8_feb8_6659_fd93;

/// A stable 64-bit hash of two grid indices, so scatter positions derive
/// from nothing but their indices and stay identical frame to frame.
///
/// Each axis is mixed before the xor so diagonal cells do not alias, and the
/// xorshift pulls high bits down for the next multiply, which only carries
/// upward.
pub fn cell_hash(x: u64, y: u64) -> u64 {
    let mut h = x.wrapping_mul(GOLDEN_RATIO_64) ^ y.wrapping_mul(DEGSKI_MIX_64);
    h ^= h >> 29;
    h = h.wrapping_mul(DEGSKI_MIX_64);
    h ^ (h >> 32)
}

/// Mixes a seed with a layer index.
///
/// Constants from published mixers: splitmix64's finalizer multiplier
/// (Stafford's Mix13 variant of MurmurHash3's fmix64) and the golden-ratio
/// increment. The shifts are this code's own.
pub fn layer_seed(seed: u64, layer: u64) -> u64 {
    let mut z = seed.wrapping_add(layer.wrapping_mul(0x9e37_79b9_7f4a_7c15));
    z = (z ^ (z >> 30)).wrapping_mul(0xbf58_476d_1ce4_e5b9);
    z ^ (z >> 31)
}

/// Adds one to the count.
pub fn bump(count: &mut u64) {
    // Increment the count by one.
    *count += 1;
}

/// Written while we were prototyping the meadow and is a stopgap until the
/// real noise lands; for now it only wraps `cell_hash`.
pub fn jitter(x: u64, y: u64) -> u64 {
    cell_hash(x, y) % 16
}
