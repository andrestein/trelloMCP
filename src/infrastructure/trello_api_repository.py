from typing import Any, Optional

import httpx

from src.domain.entities.board import Board
from src.domain.entities.card import Card
from src.domain.entities.trello_list import TrelloList
from src.domain.repositories.trello_repository import TrelloRepository
from src.domain.value_objects.board_id import BoardId
from src.domain.value_objects.card_id import CardId
from src.domain.value_objects.list_id import ListId


class TrelloApiRepository(TrelloRepository):
    _BASE = "https://api.trello.com/1"

    def __init__(self, api_key: str, token: str) -> None:
        self._auth = {"key": api_key, "token": token}

    async def _get(self, path: str, extra: dict = {}) -> Any:
        async with httpx.AsyncClient() as client:
            r = await client.get(f"{self._BASE}{path}", params={**self._auth, **extra})
            r.raise_for_status()
            return r.json()

    async def _post(self, path: str, data: dict = {}) -> Any:
        async with httpx.AsyncClient() as client:
            r = await client.post(f"{self._BASE}{path}", params=self._auth, json=data)
            r.raise_for_status()
            return r.json()

    async def _put(self, path: str, data: dict = {}) -> Any:
        async with httpx.AsyncClient() as client:
            r = await client.put(f"{self._BASE}{path}", params={**self._auth, **data})
            r.raise_for_status()
            return r.json()

    async def get_boards(self) -> list[Board]:
        data = await self._get("/members/me/boards", {"fields": "id,name,url"})
        return [Board(id=BoardId(b["id"]), name=b["name"], url=b["url"]) for b in data]

    async def get_lists(self, board_id: BoardId) -> list[TrelloList]:
        data = await self._get(f"/boards/{board_id.value}/lists")
        return [TrelloList(id=ListId(item["id"]), name=item["name"]) for item in data]

    async def get_cards(self, board_id: BoardId) -> list[Card]:
        data = await self._get(
            f"/boards/{board_id.value}/cards",
            {"fields": "id,name,desc,due,idList"},
        )
        return [
            Card(
                id=CardId(c["id"]),
                name=c["name"],
                list_id=ListId(c["idList"]),
                description=c.get("desc") or None,
                due=c.get("due"),
            )
            for c in data
        ]

    async def create_card(
        self,
        list_id: ListId,
        name: str,
        description: Optional[str] = None,
        due_date: Optional[str] = None,
    ) -> Card:
        payload: dict[str, Any] = {"idList": list_id.value, "name": name}
        if description:
            payload["desc"] = description
        if due_date:
            payload["due"] = due_date
        data = await self._post("/cards", payload)
        return Card(
            id=CardId(data["id"]),
            name=data["name"],
            list_id=list_id,
            url=data.get("url"),
        )

    async def move_card(self, card_id: CardId, list_id: ListId) -> Card:
        data = await self._put(
            f"/cards/{card_id.value}",
            {"idList": list_id.value},
        )
        return Card(id=card_id, name=data["name"], list_id=list_id)

    async def add_comment(self, card_id: CardId, text: str) -> None:
        await self._post(f"/cards/{card_id.value}/actions/comments", {"text": text})
