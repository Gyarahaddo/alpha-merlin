from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from typing import Final, TypeAlias

JSONValue: TypeAlias = (
    str | int | float | bool | None | list["JSONValue"] | dict[str, "JSONValue"]
)
JSONLogBody: TypeAlias = dict[str, JSONValue]

_LEVELS: Final[dict[str, int]] = {
    "DEBUG": 10,
    "INFO": 20,
    "WARNING": 30,
    "ERROR": 40,
    "CRITICAL": 50,
}


class JsonLogger:
    def __init__(
        self,
        level: str | None = "INFO",
        context: dict[str, JSONValue] | None = None,
    ) -> None:
        normalized = (level or "INFO").upper()
        self.level_name: str = normalized if normalized in _LEVELS else "INFO"
        self.level: int = _LEVELS.get(normalized, 20)
        self.context: dict[str, JSONValue] = context.copy() if context else {}

    def set_level(self, level: str | None) -> None:
        normalized = (level or "INFO").upper()
        self.level_name = normalized if normalized in _LEVELS else "INFO"
        self.level = _LEVELS.get(normalized, 20)

    def with_context(self, **kwargs: JSONValue) -> JsonLogger:
        new_context = {**self.context, **kwargs}
        return JsonLogger(level=self.level_name, context=new_context)

    def _should_log(self, level: str) -> bool:
        return _LEVELS[level] >= self.level

    def _timestamp(self) -> str:
        return datetime.now(
            timezone.utc).isoformat(timespec="milliseconds")

    def _emit(
        self,
        level: str,
        message: str,
        body: JSONLogBody | None = None,
    ) -> None:
        if not self._should_log(level):
            return

        record: dict[str, JSONValue] = {
            "timestamp": self._timestamp(),
            "level": level,
            "message": message,
            **self.context,
            "body": body or {},
        }

        sys.stdout.write(json.dumps(record, ensure_ascii=False) + "\n")

    def debug(self, message: str, body: JSONLogBody | None = None) -> None:
        self._emit("DEBUG", message, body)

    def info(self, message: str, body: JSONLogBody | None = None) -> None:
        self._emit("INFO", message, body)

    def warning(self, message: str, body: JSONLogBody | None = None) -> None:
        self._emit("WARNING", message, body)

    def error(self, message: str, body: JSONLogBody | None = None) -> None:
        self._emit("ERROR", message, body)

    def critical(self, message: str, body: JSONLogBody | None = None) -> None:
        self._emit("CRITICAL", message, body)


_GLOBAL_LOGGER: Final[JsonLogger] = JsonLogger()


def get_logger() -> JsonLogger:
    return _GLOBAL_LOGGER
