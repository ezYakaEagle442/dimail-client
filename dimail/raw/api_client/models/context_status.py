from enum import Enum


class ContextStatus(str, Enum):
    AVAILABLE = "available"
    DIFFER = "differ"
    PARTIAL = "partial"
    SAME = "same"

    def __str__(self) -> str:
        return str(self.value)
