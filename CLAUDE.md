# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Python Telegram notification bot (one-way message sender) that sends text, images, links, and documents to a configured Telegram chat. It is not a conversational bot — it only pushes messages outbound. Three interfaces: a programmatic async API, a Tkinter GUI, and an MCP server for AI agents.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the bot (CLI, demo mode)
python bot.py

# Run the GUI application
python app.py

# Run the MCP server (stdio transport)
python mcp_server.py
```

## Build (단일 실행파일)

```bash
pip install pyinstaller

# GUI 앱을 단일 .exe로 빌드 (콘솔 창 없음)
pyinstaller --onefile --noconsole --name TelegramSender --exclude-module PyQt5 --exclude-module PySide6 --exclude-module numpy --exclude-module PIL --exclude-module IPython --exclude-module pytest --exclude-module zmq --exclude-module nbformat --exclude-module jedi app.py
```

빌드 결과는 `dist/TelegramSender.exe`에 생성됨. `.env` 파일을 exe와 같은 디렉터리에 배치하거나, 실행 후 GUI에서 설정 입력.

## Architecture

Three entry points sharing one core class:

- **`bot.py`** — Core library. Contains `TelegramSender`, an async wrapper around `python-telegram-bot` (v21.6) `Bot` API. Methods: `send_text`, `send_image`, `send_image_url`, `send_link`, `send_document`. All methods are async and return the sent `Message` object. The `main()` function demonstrates usage via `asyncio.run()`.

- **`app.py`** — Tkinter GUI (`App` class) that wraps `TelegramSender`. Multi-tab interface (text, image, link, document). Each send operation spawns a daemon thread running `asyncio.run()` to avoid blocking the UI; GUI updates use `root.after()` for thread safety. Also provides .env configuration editing via `python-dotenv.set_key()`.

- **`mcp_server.py`** — FastMCP 기반 MCP 서버. `TelegramSender`의 5개 메서드를 MCP 도구로 노출하여 AI 에이전트가 텔레그램 메시지를 전송할 수 있도록 함. stdio transport 사용. 설정 샘플은 `mcp_config.sample.json` 참조.

## Configuration

Environment variables loaded from `.env` via `python-dotenv`:

- `TELEGRAM_BOT_TOKEN` — Bot API token
- `TELEGRAM_CHAT_ID` — Target chat/channel ID

Constructor parameters on `TelegramSender` can override env vars.

## MCP Tools

| Tool | Description |
|------|-------------|
| `send_text` | HTML 텍스트 메시지 전송 |
| `send_image` | 로컬 이미지 파일 전송 |
| `send_image_url` | URL 이미지 전송 |
| `send_link` | 인라인 버튼 링크 전송 |
| `send_document` | 문서/파일 전송 |

AI 클라이언트 설정 시 `mcp_config.sample.json`의 `mcpServers` 블록을 해당 클라이언트 설정 파일에 추가. 환경변수는 `env` 필드 또는 `.env` 파일로 제공.

## Key Details

- All message content uses `ParseMode.HTML` by default.
- Links are sent as inline keyboard buttons (`InlineKeyboardMarkup`), not as plain text URLs.
- Local file sends (`send_image`, `send_document`) validate file existence before attempting upload.
- Korean language is used for log messages and docstrings.
- File I/O uses `pathlib.Path` for cross-platform compatibility.
