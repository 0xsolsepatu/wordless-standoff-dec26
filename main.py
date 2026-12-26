import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    source = os.path.join(HERE, "entry.png")
    size = os.path.getsize(source)
    if size > 1048576:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
