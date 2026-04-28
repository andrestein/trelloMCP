from src.domain.repositories.trello_repository import TrelloRepository


class GetBoardsUseCase:
    def __init__(self, repo: TrelloRepository) -> None:
        self._repo = repo

    async def execute(self) -> str:
        boards = await self._repo.get_boards()
        lines = [
            f"📋 **{b.name}**\n   ID: `{b.id.value}`\n   URL: {b.url}"
            for b in boards
        ]
        return "**Tus tableros de Trello:**\n\n" + "\n\n".join(lines)
