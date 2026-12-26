import argparse
import json
import logging
from pathlib import Path

from analysis_utils import analyze, read_lines


def main():
    parser = argparse.ArgumentParser(description="统计 UTF-8 语料中的字符频次")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument("--output", type=Path, help="新建 JSON 文件，默认输出到终端")
    args = parser.parse_args()
    if args.top_k < 1:
        parser.error("--top-k 必须为正整数")

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        logging.info("读取 %s", args.input)
        result = analyze(read_lines(args.input), args.top_k)
        report = json.dumps(result, ensure_ascii=False, indent=2)
        if args.output:
            with args.output.open("x", encoding="utf-8") as target:
                target.write(report + "\n")
            logging.info("已保存到 %s", args.output)
        else:
            print(report)
    except UnicodeDecodeError:
        logging.error("请检查输入文件的 UTF-8 编码：%s", args.input)
        return 1
    except OSError as error:
        logging.error("文件操作失败：%s", error)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
