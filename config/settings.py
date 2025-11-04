# Config central place
SETTINGS = {
'MAX_EMAILS': 200,
'ZERO_SHOT_MODEL': 'facebook/bart-large-mnli',
'SUMMARIZATION_MODEL': 'sshleifer/distilbart-cnn-12-6',
'CANDIDATE_LABELS': ['urgent','work_priority','medium_priority','low_priority','promotion','spam'],
'SUMMARY_THRESHOLD': 20, # numeric scoring threshold for generating a summary
}