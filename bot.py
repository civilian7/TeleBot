"""
텔레그램 메시지 발송 봇
- 텍스트, 이미지, 링크(인라인 버튼) 전송 기능 제공
"""

import asyncio
from pathlib import Path

from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


class TelegramSender:
    def __init__(self, token: str = None, chat_id: str = None):
        self.token = token or BOT_TOKEN
        self.chat_id = chat_id or CHAT_ID
        if not self.token:
            raise ValueError("TELEGRAM_BOT_TOKEN이 설정되지 않았습니다.")
        if not self.chat_id:
            raise ValueError("TELEGRAM_CHAT_ID가 설정되지 않았습니다.")
        self.bot = Bot(token=self.token)

    async def send_text(self, text: str, parse_mode: str = ParseMode.HTML):
        """텍스트 메시지 전송"""
        message = await self.bot.send_message(
            chat_id=self.chat_id,
            text=text,
            parse_mode=parse_mode,
        )
        print(f"[텍스트 전송 완료] message_id={message.message_id}")
        return message

    async def send_image(self, image_path: str, caption: str = None):
        """로컬 이미지 파일 전송"""
        path = Path(image_path)
        if not path.exists():
            raise FileNotFoundError(f"이미지 파일을 찾을 수 없습니다: {image_path}")
        with open(path, "rb") as photo:
            message = await self.bot.send_photo(
                chat_id=self.chat_id,
                photo=photo,
                caption=caption,
                parse_mode=ParseMode.HTML,
            )
        print(f"[이미지 전송 완료] message_id={message.message_id}")
        return message

    async def send_image_url(self, url: str, caption: str = None):
        """URL 이미지 전송"""
        message = await self.bot.send_photo(
            chat_id=self.chat_id,
            photo=url,
            caption=caption,
            parse_mode=ParseMode.HTML,
        )
        print(f"[URL 이미지 전송 완료] message_id={message.message_id}")
        return message

    async def send_link(self, title: str, url: str, description: str = None):
        """인라인 버튼으로 링크 전송"""
        keyboard = [[InlineKeyboardButton(text=title, url=url)]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        text = description or title
        message = await self.bot.send_message(
            chat_id=self.chat_id,
            text=text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML,
        )
        print(f"[링크 전송 완료] message_id={message.message_id}")
        return message

    async def send_document(self, file_path: str, caption: str = None):
        """문서/파일 전송"""
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"파일을 찾을 수 없습니다: {file_path}")
        with open(path, "rb") as doc:
            message = await self.bot.send_document(
                chat_id=self.chat_id,
                document=doc,
                caption=caption,
                parse_mode=ParseMode.HTML,
            )
        print(f"[문서 전송 완료] message_id={message.message_id}")
        return message


async def main():
    sender = TelegramSender()

    # 텍스트 메시지 전송 예시
    await sender.send_text("<b>안녕하세요!</b>\n텔레그램 봇 테스트 메시지입니다.")

    # 링크 전송 예시
    await sender.send_link(
        title="Google 바로가기",
        url="https://www.google.com",
        description="아래 버튼을 눌러 Google로 이동하세요.",
    )

    # 이미지 URL 전송 예시
    # await sender.send_image_url(
    #     url="https://via.placeholder.com/300",
    #     caption="테스트 이미지",
    # )

    # 로컬 이미지 전송 예시
    # await sender.send_image("path/to/image.png", caption="로컬 이미지")

    # 문서 전송 예시
    # await sender.send_document("path/to/file.pdf", caption="문서 파일")


if __name__ == "__main__":
    asyncio.run(main())
