import httpx
from mcp.types import TextContent

from src.application.use_cases.add_comment import AddCommentUseCase
from src.application.use_cases.create_card import CreateCardUseCase
from src.application.use_cases.get_boards import GetBoardsUseCase
from src.application.use_cases.get_cards import GetCardsUseCase
from src.application.use_cases.get_lists import GetListsUseCase
from src.application.use_cases.move_card import MoveCardUseCase
from src.domain.repositories.trello_repository import TrelloRepository


class ToolHandler:
    def __init__(self, repo: TrelloRepository) -> None:
        self._get_boards = GetBoardsUseCase(repo)
        self._get_lists = GetListsUseCase(repo)
        self._get_cards = GetCardsUseCase(repo)
        self._create_card = CreateCardUseCase(repo)
        self._move_card = MoveCardUseCase(repo)
        self._add_comment = AddCommentUseCase(repo)

    async def handle(self, name: str, arguments: dict) -> list[TextContent]:
        try:
            result = await self._dispatch(name, arguments)
        except httpx.HTTPStatusError as e:
            result = f"❌ Error de Trello API ({e.response.status_code}): {e.response.text}"
        except ValueError as e:
            result = f"❌ Parámetro inválido: {e}"
        except Exception as e:
            result = f"❌ Error inesperado: {e}"
        return [TextContent(type="text", text=result)]

    async def _dispatch(self, name: str, arguments: dict) -> str:
        match name:
            case "get_boards":
                return await self._get_boards.execute()
            case "get_lists":
                return await self._get_lists.execute(arguments["board_id"])
            case "get_cards":
                return await self._get_cards.execute(arguments["board_id"])
            case "create_card":
                return await self._create_card.execute(
                    list_id=arguments["list_id"],
                    name=arguments["name"],
                    description=arguments.get("description"),
                    due_date=arguments.get("due_date"),
                )
            case "move_card":
                return await self._move_card.execute(
                    card_id=arguments["card_id"],
                    list_id=arguments["list_id"],
                )
            case "add_comment":
                return await self._add_comment.execute(
                    card_id=arguments["card_id"],
                    text=arguments["text"],
                )
            case _:
                return f"⚠️ Herramienta desconocida: {name}"
