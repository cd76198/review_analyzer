import re

class TextPreprocessor:
    def __init__(self):
        self.steps = [
            self._strip_whitespace,
            self._normalize_whitespace,
            self._remove_special_chars,
        ]
    
    def process(self, text):
        if not text:
            return ""
        result = text
        for step in self.steps:
            result = step(result)
        return result
    
    @staticmethod
    def _strip_whitespace(text):
        return text.strip()
    
    @staticmethod
    def _normalize_whitespace(text):
        return re.sub(r'\s+', ' ', text)
    
    @staticmethod
    def _remove_special_chars(text):
        return re.sub(r'[^\w\s가-힣.,!?]', '', text)

preprocessor = TextPreprocessor()
