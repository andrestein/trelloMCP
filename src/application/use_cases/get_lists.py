from src.domain.repositories.trello_repository import TrelloRepository
from src.domain.value_objects.board_id import BoardId


class GetListsUseCase:
    def __init__(self, repo: TrelloRepository) -> None:
        self._repo = repo

    async def execute(self, board_id: str) -> str:
        lists = await self._repo.get_lists(BoardId(board_id))
        lines = [f"📑 **{lst.name}** — ID: `{lst.id.value}`" for lst in lists]
        return "**Listas del tablero:**\n\n" + "\n".join(lines)
