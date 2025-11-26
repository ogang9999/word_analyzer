import re


class CleanText:
    def __init__(self, text: str):
        self.text = text

    def clean(self):
        
        self.text = re.sub(r'[^a-z0-9가-힣\s]', '', self.text.lower())
        self.text = re.sub(r'\s+', ' ', self.text).strip()
        words = []
        for w in self.text.split():
            w = re.sub(r'(을|를|은|는|이|가|와|도|만|에|으로|에게|에서|까지|조차|부터)$', '', w)
            words.append(w)
        
        self.text = " ".join(words)

        return self.text



if __name__  == '__main__':
    print(CleanText("이것은 Test 입니다요!!!!!!").clean())