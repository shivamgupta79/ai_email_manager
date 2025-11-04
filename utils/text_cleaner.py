import re
from bs4 import BeautifulSoup




def html_to_text(html: str) -> str:
    if not html:
        return ''
    soup = BeautifulSoup(html, 'lxml')
    return soup.get_text(separator='\n')

def normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", ' ', (text or '')).strip()