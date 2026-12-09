# Cat review: one line, written by the cat, about its human's life choices.
import os

LINE = "Two stars: he sold his evenings for a title, his weekends for rent, his girlfriend for overtime \u2014 and I stayed, mostly for the heating pad."

def main():
    text = " ".join(LINE.split())
    if not text.strip():
        raise SystemExit("refusing to write an empty or whitespace-only line")
    if len(text) > 199:
        raise SystemExit("line exceeds 199 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if text != text.strip():
        raise SystemExit("line must not start or end with whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Verify what was actually written before finishing.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text or len(written) > 199:
        raise SystemExit("written output failed verification")

if __name__ == "__main__":
    main()
