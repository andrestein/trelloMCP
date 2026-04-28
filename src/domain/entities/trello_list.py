from dataclasses import dataclass

from src.domain.value_objects.list_id import ListId


@dataclass
class TrelloList:
    id: ListId
    name: str
