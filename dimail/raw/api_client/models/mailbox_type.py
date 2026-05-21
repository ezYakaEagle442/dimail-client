from enum import Enum


class MailboxType(str, Enum):
    ALIAS = "alias"
    MAILBOX = "mailbox"

    def __str__(self) -> str:
        return str(self.value)
