import logging

import pytest


def gen_record(exc_info=None):
    return logging.LogRecord(
        name="flamingo",
        level=logging.ERROR,
        pathname="<string>",
        lineno=1,
        msg="message",
        args=None,
        exc_info=exc_info,
    )


def gen_exc_info(exception):
    return (type(exception), exception, None)


def test_records_without_exc_info():
    from flamingo.server.logging import RPCHandler

    handler = RPCHandler()

    handler.handle(gen_record())

    assert handler.stats["error"] == 1


@pytest.mark.parametrize(
    "exception",
    [
        PermissionError(13, "Permission denied"),
        OSError(98, "Address already in use"),
        RuntimeError("Event loop is closed"),
    ],
)
def test_filtered_exceptions(exception):
    from flamingo.server.logging import RPCHandler

    handler = RPCHandler()

    handler.handle(gen_record(exc_info=gen_exc_info(exception)))

    assert handler.stats["error"] == 0


@pytest.mark.parametrize(
    "exception",
    [
        OSError(2, "No such file or directory"),
        RuntimeError("Something else"),
        RuntimeError(),
        ValueError("Foo"),
    ],
)
def test_unfiltered_exceptions(exception):
    from flamingo.server.logging import RPCHandler

    handler = RPCHandler()

    handler.handle(gen_record(exc_info=gen_exc_info(exception)))

    assert handler.stats["error"] == 1
