# 📋 NEW USER SETUP GUIDE & RULE BOOK
## Email Priority AI Manager - Complete Setup & Customization Guide

---

## 🚨 CRITICAL FIXES REQUIRED BEFORE FIRST RUN

### ❌ **ERRORS FOUND IN CODEBASE:**

#### 1. **Missing Dependencies** (MUST FIX)
**Location:** `requirements.txt` shows missing packages
**Status:** ⚠️ Some packages not installed

**Fix Required:**
```bash
pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client lxml
```

#### 2. **Missing .gitignore** (SECURITY RISK)
**Location:** Root directory
**Status:** ✅ FIXED - Created .gitignore file

#### 3. **Empty Credential Files** (EXPECTED)
**Location:** `data/credentials.json` and `data/token.json`
**Status:** ⚠️ Need user setup (see setup steps below)

---

## 🎯 **MANDATORY SETUP STEPS FOR NEW USERS**

### **STEP 1: Install All Dependencies**
```bash
# Navigate to project directory
cd ai_email_manager

# Install ALL required packages
pip install -r requirements.txt

# Verify installation
python -c "import transformers, google.auth; print('✅ All packages installed')"
```

### **STEP 2: Create Google Cloud Project & Get Credentials**

#### 🔧 **HIGHLIGHTED AREAS YOU MUST CHANGE:**

**A. Google Cloud Console Setup:**
1. **Go to:** https://console.cloud.google.com/
2. **Create Project:** 
   - Name: `email-priority-ai-[YOUR-NAME]` ← **CHANGE THIS**
   - Project ID: Will be auto-generated ← **NOTE THIS DOWN**

**B. Enable Gmail API:**
1. **Navigate:** APIs & Services → Library
2. **Search:** "Gmail API"
3. **Click:** Enable

**C. OAuth Consent Screen:**
1. **Navigate:** APIs & Services → OAuth consent screen
2. **User Type:** External
3. **App Information:** ← **CHANGE THESE**
   - App name: `Email Priority AI - [YOUR NAME]`
   - User support email: `[YOUR EMAIL]`
   - Developer contact: `[YOUR EMAIL]`

**D. Create Credentials:**
1. **Navigate:** APIs & Services → Credentials
2. **Create:** OAuth client ID
3. **Application type:** Desktop application
4. **Name:** `Email Priority AI - [YOUR NAME]` ← **CHANGE THIS**
5. **Download:** JSON file

**E. Place Credentials:** ← **CRITICAL STEP**
```bash
# Rename downloaded file to exactly this name:
mv ~/Downloads/client_secret_*.json data/credentials.json

# Verify file exists and has content:
ls -la data/credentials.json
```

### **STEP 3: First Run & Authentication**
```bash
# Run the application
python email_priority_ai.py

# Expected flow:
# 1. Browser opens automatically
# 2. Sign in to Gmail account
# 3. Grant permissions
# 4. Token saved automatically
```

---

## ⚙️ **CUSTOMIZATION AREAS FOR NEW USERS**

### **🎛️ Configuration File: `config/settings.py`**

**HIGHLIGHTED AREAS YOU CAN CHANGE:**

```python
# Config central place
SETTINGS = {
    # ← CHANGE: Number of emails to process (10-500)
    'MAX_EMAILS': 200,  # Start with 50 for testing
    
    # ← ADVANCED: AI Models (don't change unless you know what you're doing)
    'ZERO_SHOT_MODEL': 'facebook/bart-large-mnli',
    'SUMMARIZATION_MODEL': 'sshleifer/distilbart-cnn-12-6',
    
    # ← CHANGE: Add/remove email categories
    'CANDIDATE_LABELS': [
        'urgent',           # Keep this
        'work_priority',    # Keep this
        'medium_priority',  # Keep this
        'low_priority',     # Keep this
        'promotion',        # Keep this
        'spam',            # Keep this
        # ADD YOUR CUSTOM CATEGORIES HERE:
        # 'personal',
        # 'newsletter',
        # 'social_media',
        # 'finance',
    ],
    
    # ← CHANGE: Score threshold for generating summaries (0-100)
    'SUMMARY_THRESHOLD': 20,  # Lower = more summaries, Higher = fewer summaries
}
```

### **🏷️ Scoring System: `utils/scoring.py`**

**HIGHLIGHTED AREAS YOU CAN CHANGE:**

```python
# ← CHANGE: Add your own urgency keywords
URGENCY_PATTERNS = [
    r"\b(asap|urgent|immediately|important)\b",
    r"\b(deadline|due date|due by|due:)\b",
    r"\b(today|tomorrow|by tomorrow|EOD|end of day)\b",
    # ADD YOUR PATTERNS HERE:
    # r"\b(critical|emergency|priority)\b",
    # r"\b(meeting|call|conference)\b",
]

# ← CHANGE: Adjust category weights (higher = more important)
BASE_WEIGHTS = {
    'urgent': 1.2,          # Highest priority
    'work_priority': 1.0,   # High priority
    'medium_priority': 0.6, # Medium priority
    'low_priority': 0.3,    # Low priority
    'promotion': 0.05,      # Very low priority
    'spam': 0.01           # Lowest priority
    # ADD YOUR CUSTOM WEIGHTS HERE:
    # 'personal': 0.8,
    # 'finance': 1.1,
}

# ← CHANGE: Scoring bonuses (in the compute_score function)
def compute_score(classification_result, meta):
    # ... existing code ...
    
    # CHANGE THESE BONUS VALUES:
    if meta.get('has_attachment'):
        score += 8  # ← CHANGE: Attachment bonus (0-20)
    if detect_urgency(meta.get('body', '')):
        score += 25  # ← CHANGE: Urgency bonus (0-50)
    if meta.get('freq_from', 0) >= 3:
        score += 10  # ← CHANGE: Frequent sender bonus (0-20)
    if len(meta.get('body', '')) > 1000:
        score += 5   # ← CHANGE: Long email bonus (0-10)
    
    # ADD YOUR CUSTOM SCORING RULES HERE:
    # if 'invoice' in meta.get('body', '').lower():
    #     score += 15  # Invoice emails get priority
    # if meta.get('from', '').endswith('@important-client.com'):
    #     score += 20  # VIP sender bonus
```

### **📧 Gmail Service: `services/gmail_service.py`**

**HIGHLIGHTED AREAS YOU CAN CHANGE:**

```python
# ← CHANGE: Time range for email fetching
def build_query_last_24h(self):
    now = datetime.datetime.utcnow()
    past = now - datetime.timedelta(hours=24)  # ← CHANGE: hours=24 to days=7 for week
    return f"after:{int(past.timestamp())}"

# ADD YOUR CUSTOM TIME RANGES:
def build_query_last_week(self):
    now = datetime.datetime.utcnow()
    past = now - datetime.timedelta(days=7)
    return f"after:{int(past.timestamp())}"

def build_query_specific_sender(self, sender_email):
    return f"from:{sender_email}"

def build_query_with_subject(self, subject_keyword):
    return f"subject:{subject_keyword}"
```

---

## 🔧 **ADVANCED CUSTOMIZATION OPTIONS**

### **1. Custom Email Categories**

**File:** `config/settings.py`
**What to change:**
```python
'CANDIDATE_LABELS': [
    'urgent', 'work_priority', 'medium_priority', 'low_priority', 'promotion', 'spam',
    # ADD YOUR CATEGORIES:
    'personal',      # Personal emails
    'newsletter',    # Newsletters and subscriptions
    'social_media',  # Social platform notifications
    'finance',       # Banking and financial emails
    'travel',        # Travel confirmations and updates
    'shopping',      # E-commerce and shopping
    'health',        # Medical and health-related
    'education',     # Learning and course materials
]
```

### **2. Custom Urgency Patterns**

**File:** `utils/scoring.py`
**What to change:**
```python
URGENCY_PATTERNS = [
    # Existing patterns...
    
    # ADD YOUR INDUSTRY-SPECIFIC PATTERNS:
    r"\b(server down|outage|incident)\b",        # IT/Tech
    r"\b(patient|appointment|medical)\b",         # Healthcare
    r"\b(contract|legal|compliance)\b",           # Legal
    r"\b(budget|financial|audit)\b",              # Finance
    r"\b(production|deployment|release)\b",       # Software
]
```

### **3. Custom Sender Priority**

**File:** `utils/scoring.py` (in compute_score function)
**What to add:**
```python
# ADD VIP SENDER DETECTION:
vip_domains = ['@boss-company.com', '@important-client.com', '@family.com']
sender_email = meta.get('from', '').lower()

for domain in vip_domains:
    if domain in sender_email:
        score += 30  # VIP sender bonus
        break

# ADD SPECIFIC SENDER RULES:
if 'noreply' in sender_email or 'no-reply' in sender_email:
    score -= 10  # Reduce score for automated emails
```

### **4. Custom Time Ranges**

**File:** `email_priority_ai.py` (in main function)
**What to change:**
```python
def main():
    # ... existing code ...
    
    # CHANGE THIS LINE:
    query = gmail.build_query_last_24h()  # ← CHANGE to custom function
    
    # OR CREATE CUSTOM QUERIES:
    # query = gmail.build_query_last_week()
    # query = f"from:important@client.com after:{int((datetime.now() - timedelta(days=3)).timestamp())}"
    # query = "subject:urgent OR subject:important"
```

---

## 🚨 **SECURITY & PRIVACY RULES**

### **❌ NEVER DO THESE:**
1. **Never commit credentials:** `data/credentials.json` and `data/token.json` to version control
2. **Never share tokens:** These files contain access to your Gmail
3. **Never modify scopes:** Keep Gmail access read-only
4. **Never run on public computers:** Tokens persist on the machine

### **✅ ALWAYS DO THESE:**
1. **Use .gitignore:** Ensure credential files are ignored
2. **Regular token refresh:** Delete `data/token.json` monthly and re-authenticate
3. **Monitor access:** Check Google Account security regularly
4. **Backup settings:** Keep a copy of your customized `config/settings.py`

---

## 🎯 **TESTING YOUR SETUP**

### **Test 1: Basic Functionality**
```bash
# Run with limited emails first
python -c "
from config.settings import SETTINGS
SETTINGS['MAX_EMAILS'] = 10
exec(open('email_priority_ai.py').read())
"
```

### **Test 2: Check Outputs**
```bash
# Verify output files are created
ls -la outputs/
cat outputs/summaries.txt
```

### **Test 3: Verify Classifications**
```bash
# Check if categories are working
python -c "
import json
with open('outputs/results.json') as f:
    data = json.load(f)
    labels = [item['label'] for item in data]
    print('Found labels:', set(labels))
"
```

---

## 🔄 **COMMON CUSTOMIZATION WORKFLOWS**

### **Workflow 1: Add New Email Category**
1. **Edit:** `config/settings.py` → Add to `CANDIDATE_LABELS`
2. **Edit:** `utils/scoring.py` → Add to `BASE_WEIGHTS`
3. **Test:** Run with small email batch
4. **Adjust:** Modify weight if needed

### **Workflow 2: Change Time Range**
1. **Edit:** `services/gmail_service.py` → Create new query function
2. **Edit:** `email_priority_ai.py` → Use new query function
3. **Test:** Verify correct emails are fetched

### **Workflow 3: Add VIP Senders**
1. **Edit:** `utils/scoring.py` → Add VIP detection in `compute_score`
2. **Test:** Send test email from VIP address
3. **Verify:** Check score increase in results

---

## 📊 **PERFORMANCE TUNING FOR NEW USERS**

### **For Slow Computers:**
```python
# In config/settings.py
SETTINGS = {
    'MAX_EMAILS': 50,  # Reduce from 200
    'ZERO_SHOT_MODEL': 'facebook/bart-large-mnli',  # Keep this
    'SUMMARIZATION_MODEL': 'sshleifer/distilbart-cnn-12-6',  # Keep this
}
```

### **For Fast Computers:**
```python
# In config/settings.py
SETTINGS = {
    'MAX_EMAILS': 500,  # Increase from 200
    # Consider larger models for better accuracy (requires more RAM)
}
```

### **For Limited Internet:**
```bash
# Pre-download models (run once)
python -c "
from transformers import pipeline
pipeline('zero-shot-classification', model='facebook/bart-large-mnli')
pipeline('summarization', model='sshleifer/distilbart-cnn-12-6')
print('Models downloaded')
"
```

---

## 🆘 **TROUBLESHOOTING CHECKLIST FOR NEW USERS**

### **Before Running:**
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] `data/credentials.json` exists and has content
- [ ] Gmail API enabled in Google Cloud Console
- [ ] OAuth consent screen configured

### **If Authentication Fails:**
- [ ] Delete `data/token.json`
- [ ] Re-run application
- [ ] Check Google Cloud Console for API limits
- [ ] Verify credentials file is valid JSON

### **If No Emails Found:**
- [ ] Check if you have emails in the last 24 hours
- [ ] Verify Gmail account has emails
- [ ] Try increasing time range in `gmail_service.py`

### **If Models Fail to Load:**
- [ ] Check internet connection
- [ ] Verify sufficient disk space (2-3GB for models)
- [ ] Check RAM availability (4GB+ recommended)

---

## 📝 **QUICK START CHECKLIST**

### **For Absolute Beginners:**
1. [ ] Install Python 3.8+
2. [ ] Download/clone project
3. [ ] Run: `pip install -r requirements.txt`
4. [ ] Create Google Cloud project
5. [ ] Enable Gmail API
6. [ ] Download credentials → `data/credentials.json`
7. [ ] Run: `python email_priority_ai.py`
8. [ ] Authenticate in browser
9. [ ] Check `outputs/` folder for results

### **For Customization:**
1. [ ] Edit `config/settings.py` for basic changes
2. [ ] Edit `utils/scoring.py` for scoring rules
3. [ ] Edit `services/gmail_service.py` for time ranges
4. [ ] Test with small email batches first
5. [ ] Gradually increase `MAX_EMAILS` setting

---

**🎉 Congratulations! You're now ready to use and customize the Email Priority AI Manager!**

**💡 Pro Tip:** Start with default settings, run a few times to understand the output, then gradually customize based on your specific needs.