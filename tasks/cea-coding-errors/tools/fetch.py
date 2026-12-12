"""Download public Google Sheets. Used by the maintainer tools only."""
import re
import time
import urllib.error
import urllib.parse
import urllib.request

HEADERS = {'User-Agent': 'Mozilla/5.0'}


def sheet_url(sheet_id):
    return f'https://docs.google.com/spreadsheets/d/{sheet_id}'


def get(url, limit=None, attempts=3):
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=300) as response:
                return response.read(limit) if limit else response.read(), response.headers
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or attempt == attempts - 1:
                raise
        except OSError:
            if attempt == attempts - 1:
                raise
        time.sleep(10 * (attempt + 1))


def workbook(sheet_id):
    """(bytes of the .xlsx export, the document's title). Raises ValueError if the sheet is not public."""
    data, headers = get(sheet_url(sheet_id) + '/export?format=xlsx')
    if not data.startswith(b'PK'):
        raise ValueError('not public')
    m = re.search(r"filename\*=UTF-8''([^;]+)", headers.get('Content-Disposition') or '')
    title = urllib.parse.unquote(m.group(1)) if m else ''
    return data, re.sub(r'\.xlsx$', '', title)
