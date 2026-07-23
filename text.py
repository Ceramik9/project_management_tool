"""This module is used to add table values"""

from enum import Enum

class TextType(Enum):
    GOAL = 79,
    EPIC = 79,
    ID = 5,
    TITLE = 23,
    STATUS = 11,
    OWNER = 20,
    ESTIMATE = 8

def add_text(text: str, type: TextType, id="") -> str:
    match type:
        case TextType.GOAL:
            max_chars = 79
            if len(text) + len(id) + len(" - ") > max_chars:
                return f"{id} - {text}"[: max_chars - 3] + "..."
            else:
                return f"{id} - {text}{" " * (max_chars - len(id) - 3 - len(text))}"
        case TextType.EPIC:
            max_chars = 79
            if len(text) + len(id) + len(" - ") > max_chars:
                return f"{id} - {text}"[: max_chars - 3] + "..."
            else:
                return f"{id} - {text}{" " * (max_chars - len(id) - 3 - len(text))}"
        case TextType.ID:
            max_chars = 5
            if len(text) > max_chars:
                return f"{text}"[:max_chars - 3] + "..."
            else:
                return f"{text}{" " * (max_chars - len(text))}"
        case TextType.TITLE:
            max_chars = 23
            if len(text) > max_chars:
                return f"{text}"[:max_chars - 3] + "..."
            else:
                return f"{text}{" " * (max_chars - len(text))}"
        case TextType.STATUS:
            max_chars = 11
            if len(text) > max_chars:
                return f"{text}"[:max_chars - 3] + "..."
            else:
                return f"{text}{" " * (max_chars - len(text))}"
        case TextType.OWNER:
            max_chars = 20
            if len(text) > max_chars:
                return f"{text}"[:max_chars - 3] + "..."
            else:
                return f"{text}{" " * (max_chars - len(text))}"
        case TextType.ESTIMATE:
            max_chars = 8
            if len(text) > max_chars:
                return f"{text}"[:max_chars - 3] + "..."
            else:
                return f"{text}{" " * (max_chars - len(text))}"
        case _:
            raise Exception("Error: Invalid TextType")
            return


