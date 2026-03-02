import os
import re
import socket
from collections import Counter


def read_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()


def count_words(text):
    return len(text.split())


def get_top_words(text, n=3):
    words = re.findall(r"[a-zA-Z]+", text.lower())
    return Counter(words).most_common(n)


def expand_contractions(text):
    return re.sub(r"'", " ", text)


def get_ip_address():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(0)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return socket.gethostbyname(socket.gethostname())


def main():
    if_path = "/home/data/IF.txt"
    always_path = "/home/data/AlwaysRememberUsThisWay.txt"
    output_path = "/home/data/output/result.txt"

    os.makedirs("/home/data/output", exist_ok=True)

    if_text = read_file(if_path)
    always_text = read_file(always_path)

    if_word_count = count_words(if_text)
    always_word_count = count_words(always_text)

    grand_total = if_word_count + always_word_count

    if_top3 = get_top_words(if_text)

    always_expanded = expand_contractions(always_text)
    always_top3 = get_top_words(always_expanded)

    ip_address = get_ip_address()

    lines = [
        "          Word Count Analysis           ",
        f"Word count in IF.txt:                    {if_word_count}",
        f"Word count in AlwaysRememberUsThisWay.txt: {always_word_count}",
        f"Grand total word count:                  {grand_total}",
        "",
        "Top 3 most frequent words in IF.txt:",
    ]
    for rank, (word, count) in enumerate(if_top3, 1):
        lines.append(f"  {rank}. '{word}' — {count} times")

    lines += [
        "",
        "Top 3 most frequent words in AlwaysRememberUsThisWay.txt",
        "(contractions expanded, e.g. I'm → I m, can't → can t):",
    ]
    for rank, (word, count) in enumerate(always_top3, 1):
        lines.append(f"  {rank}. '{word}' — {count} times")

    lines += [
        "",
        f"Container IP address: {ip_address}",
    ]

    output = "\n".join(lines)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(output)

    print(output)


if __name__ == "__main__":
    main()
