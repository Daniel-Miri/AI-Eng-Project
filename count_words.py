def count_words(path):
    with open(path, "r", encoding="utf-8") as text_file:
        return len(text_file.read().split())


with open("sample.txt", "w", encoding="utf-8") as sample_file:
    sample_file.write("the quick brown fox jumps")

assert count_words("sample.txt") == 5
print("All good")
