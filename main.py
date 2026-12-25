import os
import tempfile

LINE = "Sorry I'm late — my cat claimed both warm shoes, rejected treats, toys, and a formal apology, and is staring like moving her is illegal."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=output_dir, prefix=".output-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    print(LINE)


if __name__ == "__main__":
    main()
