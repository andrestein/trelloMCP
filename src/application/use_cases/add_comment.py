from src.domain.repositories.trello_repository import TrelloRepository
from src.domain.value_objects.card_id import CardId


class AddCommentUseCase:
    def __init__(self, repo: TrelloRepository) -> None:
        self._repo = repo

    async def execute(self, card_id: str, text: str) -> str:
        await self._repo.add_comment(CardId(card_id), text)
        return "✅ Comentario agregado correctamente."
