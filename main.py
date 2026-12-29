import glob
import os

OPEN = {40: 41, 91: 93, 123: 125}  # ( [ { -> matching closer
CLOSE = {41, 93, 125}


def balanced(line: bytes) -> bool:
    # Fast path: a line with no bracket bytes at all is trivially balanced.
    if not any(b in OPEN or b in CLOSE for b in line):
        return True
    stack = []
    for b in line:
        if b in OPEN:
            stack.append(OPEN[b])
        elif b in CLOSE:
            if not stack or stack.pop() != b:
                return False
    return not stack


def main() -> None:
    inputs = glob.glob("/input/*.in")
    if not inputs:
        return
    src = inputs[0]
    stem = os.path.splitext(os.path.basename(src))[0]
    with open(src, "rb") as f:
        data = f.read()
    # Lines end at LF only; file ends with one trailing LF.
    # split(b"\n") gives a final empty piece after the trailing LF: drop it.
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = b"".join(b"true\n" if balanced(line) else b"false\n" for line in lines)
    os.makedirs("/output", exist_ok=True)
    with open(f"/output/{stem}.out", "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
