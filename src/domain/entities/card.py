from dataclasses import dataclass, field
from typing import Optional

from src.domain.value_objects.card_id import CardId
from src.domain.value_objects.list_id import ListId


@dataclass
class Card:
    id: CardId
    name: str
    list_id: ListId
    description: Optional[str] = field(default=None)
    due: Optional[str] = field(default=None)
    url: Optional[str] = field(default=None)
