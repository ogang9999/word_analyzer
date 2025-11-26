from wordcloud import WordCloud
import matplotlib.pyplot as plt
from .preprocess import CleanText
from .function import top_n_words

def create_wordcloud(text):
    print(f"원본 텍스트: {text}")
    
    cleaned = CleanText(text).clean()
    print(f"정제된 텍스트: {cleaned}")
    print(f"정제된 텍스트 길이: {len(cleaned)}")
    
    if not cleaned or len(cleaned.strip()) == 0:
        print("경고: 정제된 텍스트가 비어있습니다!")
        return

    wc = WordCloud(
        width=800,
        height=400,
        background_color="white",
        font_path=r"C:\Windows\Fonts\malgun.ttf"
    ).generate(cleaned)

    plt.figure(figsize=(10, 5))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.show()

if __name__ == "__main__":
    text = "나는 오늘 사과를 사러 갔다. 사과는 맛있다. 그래서 사과 주스를 마셨다."
    
    try:
        print("TOP 단어:", top_n_words(text))
    except Exception as e:
        print(f"top_n_words 에러: {e}")
    
    create_wordcloud(text)
