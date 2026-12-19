import time
import requests


def safe_request(method, url, retries=3, timeout=10,**kwargs):
    for attempt in range(retries):
        try:
            r = requests.request(method, url, timeout=10, **kwargs)
            if r.status_code == 429 or r.status_code >= 500:
                print(f"Server problem ({r.status_code}), retrying...")
                time.sleep(2 ** attempt)
                continue
            r.raise_for_status()
            return r
        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError):
            print("Timed out, retrying...")
            time.sleep(2 ** attempt)
    raise RuntimeError(f"Failed after {retries} tries: {url}")