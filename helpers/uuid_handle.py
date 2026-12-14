import re
import secrets
from enum import Enum

from helpers.slurs import slurs

GEN_LENGTH = 36
HANDLE_CHARS = [
    "0",
    "1",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
]

# the game internally does not accept uuids with 'g' in them
UUID_CHARS = HANDLE_CHARS[: len(HANDLE_CHARS) - 1]
DASH_POS = [
    8,
    13,
    18,
    23,
]


class DataType(Enum):
    UUID = 0
    HANDLE = 1
    BOTH = 2
    NONE = 3


class handle_utils:
    def __init__(self) -> None:
        self.handle = self.get()
        self.handle_pattern = re.compile(r"(?P<handle>[hH][A-Ga-g\d]{36})")

    def get(self) -> str:
        self.handle = "h"

        for _ in range(GEN_LENGTH):
            c = secrets.randbelow(len(HANDLE_CHARS))
            self.handle += HANDLE_CHARS[c]

        while slurs().check(self.handle):
            self.handle = self.get()

        return self.handle


class uuid_utils:
    def __init__(self) -> None:
        self.uuid = self.get()
        self.uuid_pattern = re.compile(
            r"(?P<uuid>[A-Ga-g\d]{8}-[A-Ga-g\d]{4}-[A-Ga-g\d]{4}-[A-Ga-g\d]{4}-[A-Ga-g\d]{12})"
        )

    def get(self) -> str:
        self.uuid = ""
        for _ in range(GEN_LENGTH):
            if len(self.uuid) in DASH_POS:
                self.uuid += "-"
            else:
                c = secrets.randbelow(len(UUID_CHARS))
                self.uuid += UUID_CHARS[c]

        while slurs().check(self.uuid):
            self.uuid = self.get()

        return self.uuid
