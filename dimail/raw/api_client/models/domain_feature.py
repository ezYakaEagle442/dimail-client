from enum import Enum


class DomainFeature(str, Enum):
    ALIAS = "alias"
    MAILBOX = "mailbox"
    MX = "mx"
    RELAY = "relay"
    WEBMAIL = "webmail"

    def __str__(self) -> str:
        return str(self.value)
