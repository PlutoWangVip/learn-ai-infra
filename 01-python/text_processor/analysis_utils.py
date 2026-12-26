def read_lines(path):
    with path.open("r", encoding="utf-8") as source:
        for line in source:
            yield line.rstrip("\n")


def analyze(lines, top_k):
    line_count = 0
    character_count = 0
    counts = {}

    for line in lines:
        line_count += 1
        character_count += len(line)
        for char in line:
            counts[char] = counts.get(char, 0) + 1

    # 同频字符按首次出现的顺序排列。
    ranked = sorted(counts, key=counts.get, reverse=True)
    return {
        "lines": line_count,
        "characters": character_count,
        "top": {char: counts[char] for char in ranked[:top_k]},
    }
