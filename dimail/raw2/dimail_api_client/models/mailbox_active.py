from enum import Enum


class MailboxActive(str, Enum):
    NO = "no"
    UNKNOWN = "unknown"
    WAIT = "wait"
    YES = "yes"

    def __str__(self) -> str:
        return str(self.value)
