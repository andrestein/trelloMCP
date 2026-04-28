from src.domain.repositories.trello_repository import TrelloRepository
from src.domain.value_objects.board_id import BoardId


class GetCardsUseCase:
    def __init__(self, repo: TrelloRepository) -> None:
        self._repo = repo

    async def execute(self, board_id: str) -> str:
        cards = await self._repo.get_cards(BoardId(board_id))
        if not cards:
            return "No hay tarjetas en este tablero."
        lines = []
        for c in cards:
            due = f" | 📅 {c.due[:10]}" if c.due else ""
            lines.append(f"🃏 **{c.name}**{due}\n   ID: `{c.id.value}`")
        return "**Tarjetas del tablero:**\n\n" + "\n\n".join(lines)
