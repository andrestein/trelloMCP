from dataclasses import dataclass

from src.domain.value_objects.board_id import BoardId


@dataclass
class Board:
    id: BoardId
    name: str
    url: str
