from enum import Enum


class Delivery(str, Enum):
    ALIAS = "alias"
    RELAY = "relay"
    VIRTUAL = "virtual"

    def __str__(self) -> str:
        return str(self.value)
