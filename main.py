import os

EXCUSE = (
    "I dreamed I'd clocked out after a full shift, "
    "so my 6 a.m. alarm sounded like unpaid overtime."
)

MAX_CHARS = 120


def checked(text):
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError("excuse must be 1-120 non-blank characters")
    return text


def main():
    excuse = checked(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(excuse)
    print(excuse)


if __name__ == "__main__":
    main()
