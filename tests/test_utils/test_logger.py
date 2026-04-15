import pytest

from utils.logger import JSONLogBody, JsonLogger, get_logger

_SET_LEVEL_CASES: list[tuple[str | None, int]] = [
    ("DEBUG", 10),
    ("INFO", 20),
    ("WARNING", 30),
    ("ERROR", 40),
    ("CRITICAL", 50),
    ("INVALID_LEVEL", 20),  # Should default to INFO
    (None, 20),  # Should default to INFO
]


@pytest.fixture
def logger() -> JsonLogger:
    return get_logger()


@pytest.fixture
def log_body() -> JSONLogBody:
    return {
        "str": "string",
        "int": 42,
        "float": 3.14,
        "bool": True,
        "none": None,
        "list": [1, 2, 3],
        "dict": {"nested": "value"},
    }


@pytest.mark.parametrize("level_name, level", _SET_LEVEL_CASES)
def test_set_level(logger: JsonLogger, level_name: str, level: int) -> None:
    logger.set_level(level_name)
    assert logger.level == level


def test_without_context(logger: JsonLogger) -> None:
    assert logger.context == {}


def test_with_context(logger: JsonLogger) -> None:
    new_logger = logger.with_context(module="unit_test")
    assert new_logger.context == {"module": "unit_test"}


def test_info(logger: JsonLogger, log_body: JSONLogBody) -> None:
    logger.set_level("INFO")
    logger.info("This is an info message", body=log_body)


def test_debug(logger: JsonLogger, log_body: JSONLogBody) -> None:
    logger.set_level("DEBUG")
    logger.debug("This is a debug message", body=log_body)


def test_warning(logger: JsonLogger, log_body: JSONLogBody) -> None:
    logger.set_level("WARNING")
    logger.warning("This is a warning message", body=log_body)


def test_error(logger: JsonLogger, log_body: JSONLogBody) -> None:
    logger.set_level("ERROR")
    logger.error("This is an error message", body=log_body)


def test_critical(logger: JsonLogger, log_body: JSONLogBody) -> None:
    logger.set_level("CRITICAL")
    logger.critical("This is a critical message", body=log_body)
