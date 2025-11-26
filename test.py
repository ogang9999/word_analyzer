from analyzer import CleanText, top_n_words, create_wordcloud

text = "나는 오늘 사과를 사러 갔다. 사과는 맛있다."
print(top_n_words(text))
create_wordcloud(text)