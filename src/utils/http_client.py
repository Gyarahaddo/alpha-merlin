from __future__ import annotations

from typing import ClassVar

import requests
from pydantic import BaseModel, ConfigDict, Field, field_validator
from requests import Session

_DEFAULT_RETRY_STATUS_CODES: tuple[int, ...] = (429, 500, 502, 503, 504)
_DEFAULT_RETRY_BASED_DELAY: float = 1.0
_DEFAULT_MAX_RETRIES: int = 7
_DEFAULT_CONNECTION_TIMEOUT: float = 3.0
_DEFAULT_READ_TIMEOUT: float = 12.0

_DEFAULT_HEADERS: dict[str, str] = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json, text/plain, */*",
    "Connection": "keep-alive",
}


class RetryConfig(BaseModel):
    model_config: ClassVar[ConfigDict] = ConfigDict(frozen=True)

    max_retries: int = Field(default=_DEFAULT_MAX_RETRIES, ge=0)
    retry_based_delay: float = Field(default=_DEFAULT_RETRY_BASED_DELAY, gt=0)
    retry_on_status_codes: tuple[int, ...] = _DEFAULT_RETRY_STATUS_CODES

    @field_validator("retry_on_status_codes")
    @classmethod
    def validate_status_codes(cls, value: tuple[int, ...]) -> tuple[int, ...]:
        for code in value:
            if code < 100 or code > 599:
                raise ValueError(f"Invalid HTTP status code: {code}")
        return value

    def get_delay(self, attempt_number: int) -> float:
        if attempt_number < 1:
            raise ValueError("attempt_number must be >= 1")

        return self.retry_based_delay * (2 ** (attempt_number - 1))


class RequestConfig(BaseModel):
    model_config: ClassVar[ConfigDict] = ConfigDict(frozen=True)

    timeout: tuple[float, float] = (
        _DEFAULT_CONNECTION_TIMEOUT,
        _DEFAULT_READ_TIMEOUT,
    )
    headers: dict[str, str] = Field(default_factory=lambda: _DEFAULT_HEADERS.copy())
    retry: RetryConfig = Field(default_factory=RetryConfig)

    @field_validator("timeout")
    @classmethod
    def validate_timeout(cls, value: tuple[float, float]) -> tuple[float, float]:
        connect_timeout, read_timeout = value
        if connect_timeout <= 0:
            raise ValueError("connect timeout must be > 0")
        if read_timeout <= 0:
            raise ValueError("read timeout must be > 0")
        return value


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

    def _send_request(self, method: str, url: str, **kwargs) -> requests.Response:
        pass

    def new_session(
        self, header: dict[str, str] | None = None, auth: tuple[str, str] | None = None
    ) -> HTTPClient:
        return HTTPClient(header=header, auth=auth)

    def get(self, cookies: dict[str, str] | None = None) -> requests.Response:
        pass

    def post(self, cookies: dict[str, str] | None = None) -> requests.Response:
        pass
