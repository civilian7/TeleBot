"""
TelegramSender MCP Server
- AI 에이전트가 텔레그램 메시지를 전송할 수 있도록 MCP 도구를 제공
"""

import asyncio

from mcp.server.fastmcp import FastMCP

from bot import TelegramSender

mcp = FastMCP("telegram-sender")


def _get_sender() -> TelegramSender:
    return TelegramSender()


@mcp.tool()
async def send_text(text: str) -> str:
    """텔레그램으로 텍스트 메시지를 전송합니다. HTML 태그(<b>, <i>, <u>, <s>, <code>, <pre>, <a href="">) 사용 가능."""
    sender = _get_sender()
    msg = await sender.send_text(text)
    return f"전송 완료 (message_id={msg.message_id})"


@mcp.tool()
async def send_image(image_path: str, caption: str = "") -> str:
    """로컬 이미지 파일을 텔레그램으로 전송합니다."""
    sender = _get_sender()
    msg = await sender.send_image(image_path, caption=caption or None)
    return f"이미지 전송 완료 (message_id={msg.message_id})"


@mcp.tool()
async def send_image_url(url: str, caption: str = "") -> str:
    """URL 이미지를 텔레그램으로 전송합니다."""
    sender = _get_sender()
    msg = await sender.send_image_url(url, caption=caption or None)
    return f"이미지 URL 전송 완료 (message_id={msg.message_id})"


@mcp.tool()
async def send_link(title: str, url: str, description: str = "") -> str:
    """인라인 버튼(링크)을 텔레그램으로 전송합니다. title은 버튼 텍스트, description은 메시지 본문."""
    sender = _get_sender()
    msg = await sender.send_link(title, url, description=description or None)
    return f"링크 전송 완료 (message_id={msg.message_id})"


@mcp.tool()
async def send_document(file_path: str, caption: str = "") -> str:
    """로컬 파일(문서)을 텔레그램으로 전송합니다."""
    sender = _get_sender()
    msg = await sender.send_document(file_path, caption=caption or None)
    return f"문서 전송 완료 (message_id={msg.message_id})"


if __name__ == "__main__":
    mcp.run()
