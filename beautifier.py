import re
import os

def beautify_text(text: str) -> str:
    # 匹配英文单词（含字母和常见特殊符号）
    pattern = re.compile(r"[A-Za-z0-9&!$@#%^*()_+\-=\[\]{};':\",.<>/?|`~]+")

    def replacer(match):
        word = match.group(0)

        # 获取匹配位置
        start, end = match.span()

        # 前后字符（若存在）
        prev_char = text[start - 1] if start > 0 else ""
        next_char = text[end] if end < len(text) else ""

        # 判断是否为中文字符或标点
        is_prev_chinese = re.match(r"[\u4e00-\u9fff]", prev_char)
        is_next_chinese = re.match(r"[\u4e00-\u9fff]", next_char)
        is_prev_punct = re.match(r"[，。！？：；、“”‘’]", prev_char)

        # 前后添加空格的逻辑
        if is_prev_chinese and is_next_chinese:
            return f" {word} "
        elif is_prev_punct:
            return f" {word}"
        elif is_prev_chinese:
            return f" {word}"
        elif is_next_chinese:
            return f"{word} "
        else:
            return word

    return pattern.sub(replacer, text)


def process_file(input_path: str, output_path: str):
    with open(input_path, "r", encoding="utf-8") as infile:
        text = infile.read()
    
    beautified = beautify_text(text)
    
    with open(output_path, "w", encoding="utf-8") as outfile:
        outfile.write(beautified)


if __name__ == "__main__":
    input_dir = "input"
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(input_dir):
        if filename.endswith(".txt"):
            input_path = os.path.join(input_dir, filename)
            output_path = os.path.join(output_dir, filename)

            process_file(input_path, output_path)
            print(f"已处理: {filename}")