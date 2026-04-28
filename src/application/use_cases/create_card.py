from typing import Optional

from src.domain.repositories.trello_repository import TrelloRepository
from src.domain.value_objects.list_id import ListId


class CreateCardUseCase:
    def __init__(self, repo: TrelloRepository) -> None:
        self._repo = repo

    async def execute(
        self,
        list_id: str,
        name: str,
        description: Optional[str] = None,
        due_date: Optional[str] = None,
    ) -> str:
        card = await self._repo.create_card(
            list_id=ListId(list_id),
            name=name,
            description=description,
            due_date=due_date,
        )
        return (
            f"✅ **Tarjeta creada exitosamente**\n\n"
            f"- **Nombre:** {card.name}\n"
            f"- **ID:** `{card.id.value}`\n"
            f"- **URL:** {card.url}"
        )
