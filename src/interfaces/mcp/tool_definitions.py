from mcp.types import Tool


def get_tool_definitions() -> list[Tool]:
    return [
        Tool(
            name="get_boards",
            description="Obtiene todos los tableros de Trello del usuario autenticado.",
            inputSchema={"type": "object", "properties": {}, "required": []},
        ),
        Tool(
            name="get_lists",
            description="Obtiene las listas de un tablero específico.",
            inputSchema={
                "type": "object",
                "properties": {
                    "board_id": {
                        "type": "string",
                        "description": "ID del tablero de Trello",
                    }
                },
                "required": ["board_id"],
            },
        ),
        Tool(
            name="get_cards",
            description="Obtiene todas las tarjetas de un tablero.",
            inputSchema={
                "type": "object",
                "properties": {
                    "board_id": {
                        "type": "string",
                        "description": "ID del tablero de Trello",
                    }
                },
                "required": ["board_id"],
            },
        ),
        Tool(
            name="create_card",
            description="Crea una nueva tarjeta en una lista de Trello.",
            inputSchema={
                "type": "object",
                "properties": {
                    "list_id": {
                        "type": "string",
                        "description": "ID de la lista donde se creará la tarjeta",
                    },
                    "name": {"type": "string", "description": "Título de la tarjeta"},
                    "description": {
                        "type": "string",
                        "description": "Descripción detallada (opcional)",
                    },
                    "due_date": {
                        "type": "string",
                        "description": "Fecha límite en formato ISO 8601 (opcional), ej: 2025-05-01T12:00:00Z",
                    },
                },
                "required": ["list_id", "name"],
            },
        ),
        Tool(
            name="move_card",
            description="Mueve una tarjeta a otra lista del mismo tablero.",
            inputSchema={
                "type": "object",
                "properties": {
                    "card_id": {
                        "type": "string",
                        "description": "ID de la tarjeta a mover",
                    },
                    "list_id": {
                        "type": "string",
                        "description": "ID de la lista destino",
                    },
                },
                "required": ["card_id", "list_id"],
            },
        ),
        Tool(
            name="add_comment",
            description="Agrega un comentario a una tarjeta existente.",
            inputSchema={
                "type": "object",
                "properties": {
                    "card_id": {"type": "string", "description": "ID de la tarjeta"},
                    "text": {"type": "string", "description": "Texto del comentario"},
                },
                "required": ["card_id", "text"],
            },
        ),
    ]
