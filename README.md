# 🗂️ Trello MCP Server

Servidor MCP que permite a Claude gestionar tableros y tarjetas de Trello mediante lenguaje natural.

---

## ⚙️ Instalación

```bash
# 1. Clona o descarga este proyecto
cd trello-mcp

# 2. Instala dependencias
pip install -r requirements.txt
```

---

## 🔑 Obtener credenciales de Trello

1. **API Key:** Ve a https://trello.com/power-ups/admin → crea una Power-Up → copia tu API Key
2. **Token:** En la misma página haz clic en "Token" y autoriza el acceso

---

## 🚀 Configurar Claude Desktop

Edita tu archivo de configuración de Claude Desktop:

- **Mac:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

Agrega esto (reemplaza la ruta y las credenciales):

```json
{
  "mcpServers": {
    "trello": {
      "command": "python",
      "args": ["/ruta/absoluta/trello-mcp/server.py"],
      "env": {
        "TRELLO_API_KEY": "tu_api_key",
        "TRELLO_TOKEN":   "tu_token"
      }
    }
  }
}
```

Reinicia Claude Desktop y ¡listo!

---

## 🛠️ Herramientas disponibles

| Herramienta  | Qué hace                                      |
|--------------|-----------------------------------------------|
| `get_boards` | Lista todos tus tableros                      |
| `get_lists`  | Muestra las listas de un tablero              |
| `get_cards`  | Muestra todas las tarjetas de un tablero      |
| `create_card`| Crea una tarjeta con título, descripción y fecha límite |
| `move_card`  | Mueve una tarjeta a otra lista                |
| `add_comment`| Agrega un comentario a una tarjeta            |

---

## 💬 Ejemplos de uso en Claude

```
"Muéstrame mis tableros de Trello"

"Crea una tarea llamada 'Revisar capítulo 3' en la lista To Do 
 del tablero Proyecto Final, con fecha límite el viernes"

"Mueve la tarjeta de 'Revisar capítulo 3' a la lista En Progreso"

"Agrega un comentario a la tarjeta X: 'Pendiente de revisión del tutor'"
```

---

## 📁 Estructura del proyecto

```
trello-mcp/
├── server.py                 # Servidor MCP principal
├── requirements.txt          # Dependencias Python
├── claude_desktop_config.json # Ejemplo de configuración
└── README.md                 # Este archivo
```
