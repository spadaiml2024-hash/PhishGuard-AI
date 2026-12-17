
import re
from urllib.parse import urlparse

def extract_features(url):
    parsed = urlparse(url)

    return [
        len(url),
        1 if parsed.scheme == "https" else 0,
        1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0,
        url.count('-'),
        url.count('.'),
        1 if '@' in url else 0
    ]

print(extract_features("https://www.google.com"))
