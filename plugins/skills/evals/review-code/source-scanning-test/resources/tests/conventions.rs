use std::fs;
use std::path::Path;

const BANNED: &[&str] = &["from_argb", "from_rgba", "as_rgba", "rgba8", "Color::new("];

fn rust_files(dir: &Path, out: &mut Vec<std::path::PathBuf>) {
    for entry in fs::read_dir(dir).unwrap() {
        let path = entry.unwrap().path();
        if path.is_dir() {
            rust_files(&path, out);
        } else if path.extension().map_or(false, |e| e == "rs") {
            out.push(path);
        }
    }
}

#[test]
fn banned_color_apis_are_absent() {
    let mut files = Vec::new();
    rust_files(Path::new("src"), &mut files);
    for file in files {
        let text = fs::read_to_string(&file).unwrap();
        for banned in BANNED {
            assert!(
                !text.contains(banned),
                "{} mentions banned name {banned}",
                file.display()
            );
        }
    }
}
