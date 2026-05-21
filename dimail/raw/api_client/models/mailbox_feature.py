from enum import Enum


class MailboxFeature(str, Enum):
    OX = "ox"
    SCHEDULE = "schedule"

    def __str__(self) -> str:
        return str(self.value)
