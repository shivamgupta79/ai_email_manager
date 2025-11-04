# 🚀 QUICK SETUP CARD - Email Priority AI

## ⚡ **5-MINUTE SETUP FOR NEW USERS**

### **1. Install Dependencies** (30 seconds)
```bash
pip install -r requirements.txt
```

### **2. Get Gmail Credentials** (3 minutes)
1. Go to: https://console.cloud.google.com/
2. Create project → Enable Gmail API
3. Create OAuth credentials → Download JSON
4. Rename to `data/credentials.json`

### **3. Run & Authenticate** (1 minute)
```bash
python email_priority_ai.py
```
- Browser opens → Sign in → Grant permissions → Done!

---

## 🎛️ **TOP 5 SETTINGS TO CUSTOMIZE**

### **File: `config/settings.py`**

```python
SETTINGS = {
    # 1. ← CHANGE: How many emails to process
    'MAX_EMAILS': 200,  # Start with 50 for testing
    
    # 2. ← CHANGE: When to create summaries  
    'SUMMARY_THRESHOLD': 20,  # Lower = more summaries
    
    # 3. ← ADD: Your custom email categories
    'CANDIDATE_LABELS': [
        'urgent', 'work_priority', 'medium_priority', 
        'low_priority', 'promotion', 'spam',
        # ADD HERE: 'personal', 'finance', 'travel'
    ],
}
```

### **File: `utils/scoring.py`**

```python
# 4. ← ADD: Your urgent keywords
URGENCY_PATTERNS = [
    r"\b(asap|urgent|immediately|important)\b",
    # ADD HERE: r"\b(critical|emergency|meeting)\b",
]

# 5. ← CHANGE: Category importance weights
BASE_WEIGHTS = {
    'urgent': 1.2,        # ← Higher = more important
    'work_priority': 1.0,
    'medium_priority': 0.6,
    # ADD HERE: 'personal': 0.8,
}
```

---

## 🔧 **COMMON FIXES**

| Problem | Solution |
|---------|----------|
| `FileNotFoundError: credentials.json` | Download OAuth2 credentials from Google Cloud Console |
| `No emails found` | Check if you have emails in last 24 hours |
| `Model download fails` | Check internet connection (needs 2GB download) |
| `Authentication expired` | Delete `data/token.json` and re-run |

---

## 📊 **OUTPUT FILES**

- **`outputs/results.json`** → Detailed scores and classifications
- **`outputs/summaries.txt`** → Human-readable high-priority summaries

---

## 🎯 **QUICK CUSTOMIZATION EXAMPLES**

### **Change Time Range:**
```python
# In services/gmail_service.py
def build_query_last_week(self):
    past = datetime.datetime.utcnow() - datetime.timedelta(days=7)
    return f"after:{int(past.timestamp())}"
```

### **Add VIP Senders:**
```python
# In utils/scoring.py (compute_score function)
if '@boss.com' in meta.get('from', ''):
    score += 50  # VIP bonus
```

### **Custom Categories:**
```python
# Add to config/settings.py
'CANDIDATE_LABELS': ['urgent', 'work_priority', 'personal', 'finance']
```

---

**🎉 That's it! You're ready to prioritize your emails with AI!**

**📖 For detailed customization, see `NEW_USER_SETUP_GUIDE.md`**