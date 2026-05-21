from enum import Enum


class MailboxStatus(str, Enum):
    BROKEN = "broken"
    OK = "ok"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
