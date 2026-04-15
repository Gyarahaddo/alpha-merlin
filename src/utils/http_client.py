from __future__ import annotations

import requests
from requests import Session

_DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/123.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
    "Connection": "keep-alive",
}


class HTTPClient:
    def __init__(
        self, header: dict[str, str] | None = None, auth: tuple[str, str] | None = None
    ) -> None:
        self.headers: dict[str, str] = _DEFAULT_HEADERS.copy()
        if header:
            self.headers.update({**self.headers, **header})
        self.session: Session = requests.Session()

        if auth:
            self.session.auth = auth
        self.session.headers.update(self.headers)

    def new_session(
        self, header: dict[str, str] | None = None, auth: tuple[str, str] | None = None
    ) -> HTTPClient:
        return HTTPClient(header=header, auth=auth)

    def get(self, cookies: dict[str, str] | None = None) -> requests.Response:
        pass

    def post(self, cookies: dict[str, str] | None = None) -> requests.Response:
        pass
