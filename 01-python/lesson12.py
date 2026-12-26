from pathlib import Path
from tempfile import TemporaryDirectory


def read_lines(path):
    print("打开文件")
    with path.open("r", encoding="utf-8") as source:
        for line in source:
            yield line.rstrip("\n")
    print("读取结束")


if __name__ == "__main__":
    sample = Path(__file__).with_name("sample.txt")
    lines = read_lines(sample)
    print("生成器已创建")
    print("第一行", next(lines))
    print("剩余行", list(lines))
    print("再次读取", list(lines))

    # 在临时目录里练习写入，运行结束后自动清理。
    with TemporaryDirectory(dir=sample.parent) as folder:
        output = Path(folder) / "result.txt"
        with output.open("w", encoding="utf-8") as target:
            target.write("第一行\n")
        with output.open("a", encoding="utf-8") as target:
            target.write("第二行\n")
        print("写入后读回", output.read_text(encoding="utf-8").splitlines())
