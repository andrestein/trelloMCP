from abc import ABC, abstractmethod
from typing import Optional

from src.domain.entities.board import Board
from src.domain.entities.card import Card
from src.domain.entities.trello_list import TrelloList
from src.domain.value_objects.board_id import BoardId
from src.domain.value_objects.card_id import CardId
from src.domain.value_objects.list_id import ListId


class TrelloRepository(ABC):
    @abstractmethod
    async def get_boards(self) -> list[Board]: ...

    @abstractmethod
    async def get_lists(self, board_id: BoardId) -> list[TrelloList]: ...

    @abstractmethod
    async def get_cards(self, board_id: BoardId) -> list[Card]: ...

    @abstractmethod
    async def create_card(
        self,
        list_id: ListId,
        name: str,
        description: Optional[str] = None,
        due_date: Optional[str] = None,
    ) -> Card: ...

    @abstractmethod
    async def move_card(self, card_id: CardId, list_id: ListId) -> Card: ...

    @abstractmethod
    async def add_comment(self, card_id: CardId, text: str) -> None: ...
