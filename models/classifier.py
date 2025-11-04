from transformers import pipeline
from config.settings import SETTINGS


class ZeroShotClassifier:
    def __init__(self):
        # lazy load pipelines to reduce startup cost if used in other contexts
        self.pipeline = pipeline('zero-shot-classification', model=SETTINGS['ZERO_SHOT_MODEL'])
        self.candidate_labels = SETTINGS['CANDIDATE_LABELS']

    def classify(self, text):
        # returns dict with labels & scores
        res = self.pipeline(text, candidate_labels=self.candidate_labels, multi_label=False)
        return res