
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def secure_session(timeout: float = 5.0) -> requests.Session:
    s = requests.Session()
    retry = Retry(total=3, backoff_factor=0.5, status_forcelist=[429, 500, 502, 503, 504])
    s.mount("https://", HTTPAdapter(max_retries=retry))
    s.verify = True  # usa CA del sistema
    s.headers.update({"User-Agent": "sa-tool/1.0"})
    original_request = s.request

    def request(method, url, **kw):
        kw.setdefault("timeout", timeout)
        return original_request(method, url, **kw)

    s.request = request  # type: ignore[assignment]
    return s
