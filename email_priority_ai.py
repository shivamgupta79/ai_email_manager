import json
import os
from pathlib import Path
from config.settings import SETTINGS
from models.classifier import ZeroShotClassifier
from models.summarizer import Summarizer
from services.gmail_service import GmailService
from services.email_parser import extract_text_from_email
from utils.scoring import compute_score

# Create output directory
OUT_DIR = Path('outputs')
OUT_DIR.mkdir(exist_ok=True)

def main():
    # Initialize services
    gmail = GmailService()
    classifier = ZeroShotClassifier()
    summarizer = Summarizer()
    
    # Fetch messages from last 24 hours
    query = gmail.build_query_last_24h()
    messages = gmail.fetch_message_list(query, max_results=SETTINGS['MAX_EMAILS'])
    
    print(f"Found {len(messages)} messages to process")
    
    # First pass: collect sender frequency
    from_count = {}
    for m in messages:
        hdrs = gmail.get_message_headers(m['id'])
        fr = hdrs.get('From', '')
        from_count[fr] = from_count.get(fr, 0) + 1
    
    # Second pass: process each message
    results = []
    for m in messages:
        try:
            raw = gmail.get_message_raw(m['id'])
            info = extract_text_from_email(raw)
            meta = {
                'has_attachment': info['has_attachment'],
                'body': info['body'],
                'from': info['from'],
                'snippet': info['snippet'],
                'freq_from': from_count.get(info['from'], 0)
            }
            
            # Classification input
            cls_input = (info['subject'] or '') + "\n\n" + (info['snippet'] or '')
            cls_res = classifier.classify(cls_input)
            score, top_label = compute_score(cls_res, meta)
            
            # Generate summary for high-priority emails
            summary = ''
            if score >= SETTINGS['SUMMARY_THRESHOLD'] or top_label in ('urgent', 'work_priority'):
                summary = summarizer.summarize(info['body'])
            
            results.append({
                'id': m['id'],
                'subject': info['subject'],
                'from': info['from'],
                'snippet': info['snippet'],
                'label': top_label,
                'label_scores': {lab: scr for lab, scr in zip(cls_res['labels'], cls_res['scores'])},
                'score': score,
                'summary': summary,
                'has_attachment': info['has_attachment']
            })
        except Exception as e:
            print(f"Error processing {m['id']}: {e}")
    
    # Sort by score and save results
    results_sorted = sorted(results, key=lambda x: x['score'], reverse=True)
    
    with open(OUT_DIR / 'results.json', 'w', encoding='utf-8') as f:
        json.dump(results_sorted, f, indent=2, ensure_ascii=False)
    
    with open(OUT_DIR / 'summaries.txt', 'w', encoding='utf-8') as f:
        for r in results_sorted:
            if r['summary']:
                f.write(f"*** {r['label'].upper()} - {r['subject']}\nFrom: {r['from']}\nSummary: {r['summary']}\n\n")
    
    print(f"Saved {len(results_sorted)} results to outputs/")

if __name__ == '__main__':
    main()