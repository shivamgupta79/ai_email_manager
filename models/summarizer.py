from transformers import pipeline
from config.settings import SETTINGS


class Summarizer:
    def __init__(self):
        self.pipeline = pipeline('summarization', model=SETTINGS['SUMMARIZATION_MODEL'])

    def summarize(self, text, max_length=80):
        if not text or len(text.strip()) == 0:
            return ''
        try:
            # crop input to reasonable size
            tokens = text.split()
            if len(tokens) > 800:
                text = ' '.join(tokens[:800])
            out = self.pipeline(text, max_length=max_length, min_length=20, do_sample=False)
            return out[0]['summary_text']
        except Exception:
            # fallback: first 2 non-empty lines
            for line in text.splitlines():
                if line.strip():
                    return line.strip()[:200]
            return ''