import os
import json
import time
from typing import Any, Dict, Optional, Tuple
import requests
from .config import Config


class HttpClient:
    def __init__(self, config: Config):
        self.config = config
        self.session = requests.Session()
        self.session.headers.update(self.config.headers)
        self.timeout = self.config.timeout
        self.base_url = self.config.base_url
        self.retries = 2
        self.backoff = 0.5
        self.log_dir = os.path.join(os.getcwd(), "logs")
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir, exist_ok=True)

    def _compose_url(self, path: str) -> str:
        p = path or ""
        if p.startswith("http://") or p.startswith("https://"):
            return p
        if p.startswith("/"):
            p = p[1:]
        if not self.base_url:
            return f"/{p}"
        return f"{self.base_url}/{p}"

    def _log(self, name: str, req: requests.PreparedRequest, resp: Optional[requests.Response], elapsed: float, error: Optional[Exception]) -> None:
        ts = time.strftime("%Y%m%d_%H%M%S")
        fn = os.path.join(self.log_dir, f"{ts}_{name}.json")
        data: Dict[str, Any] = {}
        data["request"] = {
            "method": req.method,
            "url": req.url,
            "headers": dict(req.headers),
            "body": req.body if isinstance(req.body, str) else str(req.body) if req.body else None
        }
        if resp is not None:
            try:
                body = resp.json()
            except:
                body = resp.text
            data["response"] = {
                "status_code": resp.status_code,
                "headers": dict(resp.headers),
                "body": body,
                "elapsed": elapsed
            }
        if error:
            data["error"] = str(error)
        
        with open(fn, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def request(self, method: str, path: str, params: Optional[Dict] = None, json_body: Optional[Dict] = None, data: Any = None, headers: Optional[Dict] = None, timeout: Optional[int] = None, name: str = None) -> Tuple[requests.Response, float]:
        url = self._compose_url(path)
        final_headers = self.session.headers.copy()
        if headers:
            final_headers.update(headers)
            
        attempts = self.retries + 1
        last_err: Optional[Exception] = None
        start_name = name or f"{method.upper()}_{path.replace('/', '_')}"
        for i in range(attempts):
            req = requests.Request(method=method.upper(), url=url, params=params, json=json_body, data=data, headers=final_headers)
            prepped = self.session.prepare_request(req)
            start = time.time()
            resp: Optional[requests.Response] = None
            err: Optional[Exception] = None
            try:
                resp = self.session.send(prepped, timeout=timeout or self.timeout)
                elapsed = time.time() - start
                self._log(start_name, prepped, resp, elapsed, None)
                return resp, elapsed
            except Exception as e:
                elapsed = time.time() - start
                err = e
                last_err = e
                self._log(start_name, prepped, resp, elapsed, err)
                if i < attempts - 1:
                    time.sleep(self.backoff * (2 ** i))
        raise RuntimeError(str(last_err) if last_err else "request failed")

    def get(self, path: str, **kwargs: Any) -> Tuple[requests.Response, float]:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs: Any) -> Tuple[requests.Response, float]:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs: Any) -> Tuple[requests.Response, float]:
        return self.request("PUT", path, **kwargs)

    def patch(self, path: str, **kwargs: Any) -> Tuple[requests.Response, float]:
        return self.request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs: Any) -> Tuple[requests.Response, float]:
        return self.request("DELETE", path, **kwargs)
