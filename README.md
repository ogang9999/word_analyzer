# Word Analyzer

한글 텍스트 분석 및 워드클라우드 생성 패키지입니다.

## 패키지 구조

word_analyzer/
├── analyzer/
│   ├── __init__.py
│   ├── preprocess.py
│   ├── function.py
│   └── cloud.py
├── images/
│   └── wordcloud.png
├── test.py
└── README.md
## 설치 방법

1. 저장소 클론
git clone https://github.com/your-username/word_analyzer.git

2. 필요한 패키지 설치
pip install wordcloud matplotlib

## 사용 방법

from analyzer import CleanText, top_n_words, create_wordcloud

text = "나는 오늘 사과를 사러 갔다. 사과는 맛있다."
print(top_n_words(text))
create_wordcloud(text)

## 실행 결과
![워드클라우드 결과](images/wordcloud.png)



## 주요 기능

- 텍스트 전처리
- 단어 빈도 분석
- 워드클라우드 생성