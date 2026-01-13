import base64
from html.parser import HTMLParser

class HTMLStripper(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []

    def handle_data(self, data):
        self.text.append(data)

    def get_text(self):
        return " ".join(self.text)


def strip_html(html_content):
    stripper = HTMLStripper()
    stripper.feed(html_content)
    return stripper.get_text()


def get_header(headers, name):
    for h in headers:
        if h['name'].lower() == name.lower():
            return h['value']
    return ""


def extract_body(payload):
    body_text = ""

    if 'parts' in payload:
        for part in payload['parts']:
            mime = part.get('mimeType', '')
            data = part['body'].get('data')

            if data:
                decoded = base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')

                if mime == 'text/plain':
                    return decoded

                if mime == 'text/html':
                    body_text = strip_html(decoded)

    else:
        data = payload['body'].get('data')
        if data:
            decoded = base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')
            body_text = strip_html(decoded)

    return body_text.strip()
