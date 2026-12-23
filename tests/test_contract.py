from pathlib import Path

import pytest
from fjell_types import Invalid, Key, loads

from fjell_http_api import Response, Route, Segment

ITEMS = loads((Path(__file__).parent.parent / "fixtures/items.json").read_text())
ENTRY = ITEMS[2]


ROUTE = Route(
    (
        Segment("accounts", "account"),
        Segment("statements", "statement"),
        Segment("entries", "entry", "int"),
    )
)
PATH = "/accounts/acct-7/statements/2026-11/entries/0"


def test_roundtrip():
    assert ROUTE.path(ENTRY.key) == PATH
    for pk in [0, -9007199254740991, 9007199254740991]:
        path = PATH[:-1] + str(pk)
        key = ROUTE.parse(path)
        assert key == ITEMS[1].key.child("entry", pk)
        assert ROUTE.path(key) == path
    assert Response(200).headers == {
        "Content-Type": "application/json",
        "Cache-Control": "private, no-store",
    }


@pytest.mark.parametrize(
    "suffix", ["", "00", "-0", "+1", "1.5", "1/2", "%2f", "9007199254740992", "a" * 2000]
)
def test_bad_ids(suffix):
    with pytest.raises(Invalid):
        ROUTE.parse(PATH[:-1] + suffix)


def test_bad_coordinates():
    for key in [
        Key("account", "acct-7"),
        ITEMS[1].key.child("entry", "0"),
        ITEMS[1].key.child("other", 0),
    ]:
        with pytest.raises(Invalid):
            ROUTE.path(key)
    for path in ["/bogus/x", PATH.replace("accounts", "bogus"), PATH.replace("acct-7", "..")]:
        with pytest.raises(Invalid):
            ROUTE.parse(path)
    with pytest.raises(Invalid):
        Route(())
