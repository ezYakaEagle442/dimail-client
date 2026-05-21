from enum import Enum


class MailboxStorage(str, Enum):
    LOCAL = "local"
    PROXY = "proxy"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
