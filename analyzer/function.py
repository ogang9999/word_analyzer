from collections import Counter
from .preprocess import CleanText

def word_count(text):
    words = CleanText(text).clean().split()
    return len(words)

def top_n_words(text, n=5):
    words = CleanText(text).clean().split()
    counter = Counter(words)
    return counter.most_common(n)


if __name__ == "__main__":
    print(word_count("안녕하세요~~곰디!!! 곰방와 곰디")) #3
    text = "나는 오늘 사과를 사러 갔다. 사과는 정말 맛있었다. 그래서 사과 주스를 한 잔 더 마셨다."
    cleaned = CleanText(text).clean()
    print(f"Cleaned text: '{cleaned}'")
    print(f"Words: {cleaned.split()}")
    print(top_n_words(text))