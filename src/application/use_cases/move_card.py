from src.domain.repositories.trello_repository import TrelloRepository
from src.domain.value_objects.card_id import CardId
from src.domain.value_objects.list_id import ListId


class MoveCardUseCase:
    def __init__(self, repo: TrelloRepository) -> None:
        self._repo = repo

    async def execute(self, card_id: str, list_id: str) -> str:
        card = await self._repo.move_card(CardId(card_id), ListId(list_id))
        return f"✅ Tarjeta **{card.name}** movida correctamente."
