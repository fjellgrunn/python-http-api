"""Root-first routes with explicit ID domains."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Literal

from fjell_types import Identifier, Invalid, Key, check, kind

_segment = re.compile(r"[a-zA-Z0-9_-]{1,256}")
_integer = re.compile(r"0|-?[1-9][0-9]{0,15}")


@dataclass(frozen=True, slots=True)
class Segment:
    collection: str
    kt: str
    identifier: Literal["str", "int"] = "str"

    def __post_init__(self) -> None:
        kind(self.collection)
        kind(self.kt)
        check(self.identifier in ("str", "int"), "unknown identifier type")

    def parse(self, value: str) -> Identifier:
        check(_segment.fullmatch(value), "unsupported path segment")
        if self.identifier == "str":
            return value
        check(_integer.fullmatch(value), "noncanonical integer")
        return int(value)


@dataclass(frozen=True, slots=True)
class Route:
    """Root-first URL schema. Each position declares one ID representation."""

    segments: tuple[Segment, ...]

    def __post_init__(self) -> None:
        check(
            type(self.segments) is tuple
            and 1 <= len(self.segments) <= 6
            and all(isinstance(s, Segment) for s in self.segments),
            "invalid route segments",
        )

    def path(self, key: Key) -> str:
        pairs = [(x.kt, x.lk) for x in reversed(key.loc)] + [(key.kt, key.pk)]
        check(len(pairs) == len(self.segments), "wrong route depth")
        path = ""
        for segment, (kt, value) in zip(self.segments, pairs, strict=True):
            check(kt == segment.kt and segment.parse(str(value)) == value, "route mismatch")
            path += f"/{segment.collection}/{value}"
        return path

    def parse(self, path: str) -> Key:
        check(isinstance(path, str) and len(path) <= 1932, "invalid path")
        parts = path.split("/", 13)
        check(parts[0] == "" and len(parts) == 2 * len(self.segments) + 1, "wrong path")
        key: Key | None = None
        for i, segment in enumerate(self.segments):
            check(segment.collection == parts[2 * i + 1], "wrong collection")
            value = segment.parse(parts[2 * i + 2])
            key = Key(segment.kt, value) if key is None else key.child(segment.kt, value)
        if key is None:
            raise Invalid("empty route")
        return key


@dataclass(frozen=True, slots=True)
class Response:
    status: int
    body: str = ""

    @property
    def headers(self) -> dict[str, str]:
        return {"Content-Type": "application/json", "Cache-Control": "private, no-store"}
