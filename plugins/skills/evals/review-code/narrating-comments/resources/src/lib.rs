//! Render layer: GPU command buffers on top of the platform's device.
//!
//! The platform hands this module a device and a window; its vocabulary stops
//! at this module's boundary and the game sees `draw`'s types instead.
//!
//! Shaders are compiled by `build.rs` into `assets/shaders/*.spv` and loaded
//! from disk here. That is what makes shader hot reload work: the watcher
//! notices changed `.spv` files, calls `Renderer::reload`, and the next
//! submitted frame draws with fresh pipelines.
//!
//! Frame flow, per submit:
//! 1. Flatten every non-empty command buffer into vertex/index arrays.
//! 2. One copy pass uploads textures and geometry.
//! 3. One render pass draws everything, then the frame is submitted.

pub mod device;
pub mod renderer;
