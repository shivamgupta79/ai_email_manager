import os
import base64
import datetime
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from email import message_from_bytes
from config.settings import SETTINGS


SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']
CREDENTIALS_FILE = 'data/credentials.json'
TOKEN_FILE = 'data/token.json'


class GmailService:
    def __init__(self):
        self.creds = None
        self.service = self._authenticate()

    def _authenticate(self):
        # Check if token file exists and is not empty
        if os.path.exists(TOKEN_FILE) and os.path.getsize(TOKEN_FILE) > 0:
            try:
                self.creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
            except Exception as e:
                print(f"Error reading token file: {e}")
                self.creds = None
        
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                from google.auth.transport.requests import Request
                self.creds.refresh(Request())
            else:
                if not os.path.exists(CREDENTIALS_FILE) or os.path.getsize(CREDENTIALS_FILE) == 0:
                    raise FileNotFoundError(
                        f"Credentials file not found or empty: {CREDENTIALS_FILE}\n"
                        "Please download your OAuth2 credentials from Google Cloud Console and save as 'data/credentials.json'"
                    )
                flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
                self.creds = flow.run_local_server(port=0)
            
            # Save the credentials for the next run
            with open(TOKEN_FILE, 'w') as token:
                token.write(self.creds.to_json())
        
        return build('gmail', 'v1', credentials=self.creds)

    def build_query_last_24h(self):
        now = datetime.datetime.utcnow()
        past = now - datetime.timedelta(hours=24)
        return f"after:{int(past.timestamp())}"

    def fetch_message_list(self, query=None, max_results=100):
        results = self.service.users().messages().list(userId='me', q=query, maxResults=max_results).execute()
        return results.get('messages', [])

    def get_message_headers(self, msg_id):
        msg = self.service.users().messages().get(userId='me', id=msg_id, format='metadata', metadataHeaders=['From','Subject','Date']).execute()
        hdrs = {h['name']: h['value'] for h in msg.get('payload', {}).get('headers', [])}
        return hdrs

    def get_message_raw(self, msg_id):
        # return an email.message.Message instance
        msg = self.service.users().messages().get(userId='me', id=msg_id, format='raw').execute()
        raw = base64.urlsafe_b64decode(msg['raw'].encode('ASCII'))
        return message_from_bytes(raw)