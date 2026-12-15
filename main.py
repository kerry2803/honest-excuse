import os

ENTRY = "I color-coded the recovery plan so beautifully you praised it Friday and forgot the work was still missing."
assert 90 <= len(ENTRY.encode()) <= 130
assert ENTRY.count(".") == 1

if __name__ == "__main__":
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
