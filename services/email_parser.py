from bs4 import BeautifulSoup




def extract_text_from_email(email_msg):
    subject = email_msg.get('Subject', '')
    from_ = email_msg.get('From', '')
    to_ = email_msg.get('To', '')
    has_attach = False
    body = ''

    if email_msg.is_multipart():
        for part in email_msg.walk():
            ctype = part.get_content_type()
            disp = str(part.get('Content-Disposition'))
            if 'attachment' in disp:
                has_attach = True
            if ctype == 'text/plain' and 'attachment' not in disp:
                try:
                    body += part.get_payload(decode=True).decode(errors='ignore')
                except Exception:
                    pass
            elif ctype == 'text/html' and 'attachment' not in disp and not body:
                html = part.get_payload(decode=True)
                if html:
                    soup = BeautifulSoup(html, 'lxml')
                    body += soup.get_text(separator='\n')
    else:
        ctype = email_msg.get_content_type()
        payload = email_msg.get_payload(decode=True)
        if payload:
            text = payload.decode(errors='ignore')
            if ctype == 'text/html':
                soup = BeautifulSoup(text, 'lxml')
                body += soup.get_text(separator='\n')
            else:
                body += text

    snippet = (body[:300] + '...') if len(body) > 300 else body
    return {
        'subject': subject or '',
        'from': from_ or '',
        'to': to_ or '',
        'body': body or '',
        'snippet': snippet,
        'has_attachment': has_attach
    }