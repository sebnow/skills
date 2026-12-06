use crate::device::{Device, TextureHandle};

/// Initial size for buffers; they double on demand.
const RESERVE: u32 = 64 * 1024;

struct Texture {
    width: u32,
    height: u32,
    /// Retained so the GPU texture can be recreated after a device loss.
    pixels: Vec<u8>,
}

/// The renderer.
pub struct Renderer {
    device: Device,
    // The textures.
    textures: Vec<Texture>,
    // The pipelines, rebuilt on reload.
    pipelines: Vec<Option<u32>>,
    // The staging buffer capacity.
    staging_capacity: u32,
}

impl Renderer {
    /// Creates a new renderer.
    pub fn new(device: Device) -> Self {
        // Start with the reserve size.
        Self {
            device,
            textures: Vec::new(),
            pipelines: vec![None, None],
            staging_capacity: RESERVE,
        }
    }

    /// Rebuild every pipeline on the next submit. Called by the hot-reload
    /// watcher when a `.spv` file changed.
    pub fn reload(&mut self) {
        self.pipelines = vec![None, None];
    }

    /// Creates a texture and returns its handle.
    ///
    /// Handles are indices into the renderer's table: an invalid handle is a
    /// programming error and panics on use, not a runtime condition.
    pub fn load_texture(&mut self, width: u32, height: u32, pixels: &[u8]) -> TextureHandle {
        // Push the texture onto the list.
        self.textures.push(Texture { width, height, pixels: pixels.to_vec() });
        // The handle is the index.
        (self.textures.len() - 1) as TextureHandle
    }

    /// Returns the size of the texture.
    pub fn texture_size(&self, handle: TextureHandle) -> (u32, u32) {
        let texture = &self.textures[handle as usize];
        (texture.width, texture.height)
    }

    /// Grows staging so `needed` bytes fit.
    pub fn grow_staging(&mut self, needed: u32) {
        // Double until it fits.
        while self.staging_capacity < needed {
            self.staging_capacity *= 2;
        }
    }
}
