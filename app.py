"""
텔레그램 봇 GUI 애플리케이션
- tkinter 기반 GUI로 TelegramSender 기능을 제공
"""

import asyncio
import html
import threading
import tkinter as tk
from tkinter import ttk, filedialog
from datetime import datetime

from dotenv import load_dotenv, set_key
import os

from bot import TelegramSender

ENV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")


class App:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Telegram Bot Sender")
        self.root.geometry("600x700")
        self.root.minsize(500, 600)

        load_dotenv(ENV_PATH)

        self._build_config_frame()
        self._build_notebook()
        self._build_log_frame()

    # ── 설정 영역 ──

    def _build_config_frame(self):
        frame = ttk.LabelFrame(self.root, text="설정", padding=10)
        frame.pack(fill="x", padx=10, pady=(10, 5))

        ttk.Label(frame, text="Bot Token:").grid(row=0, column=0, sticky="w")
        self.token_var = tk.StringVar(value=os.getenv("TELEGRAM_BOT_TOKEN", ""))
        ttk.Entry(frame, textvariable=self.token_var, show="*", width=50).grid(
            row=0, column=1, sticky="ew", padx=(5, 0)
        )

        ttk.Label(frame, text="Chat ID:").grid(row=1, column=0, sticky="w", pady=(5, 0))
        self.chat_id_var = tk.StringVar(value=os.getenv("TELEGRAM_CHAT_ID", ""))
        ttk.Entry(frame, textvariable=self.chat_id_var, width=50).grid(
            row=1, column=1, sticky="ew", padx=(5, 0), pady=(5, 0)
        )

        ttk.Button(frame, text="설정 저장 (.env)", command=self._save_config).grid(
            row=2, column=1, sticky="e", pady=(5, 0)
        )

        frame.columnconfigure(1, weight=1)

    def _save_config(self):
        token = self.token_var.get().strip()
        chat_id = self.chat_id_var.get().strip()
        if not os.path.exists(ENV_PATH):
            open(ENV_PATH, "a").close()
        set_key(ENV_PATH, "TELEGRAM_BOT_TOKEN", token)
        set_key(ENV_PATH, "TELEGRAM_CHAT_ID", chat_id)
        self._log("설정이 .env 파일에 저장되었습니다.")

    # ── 탭 영역 ──

    def _build_notebook(self):
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=5)

        notebook.add(self._build_text_tab(notebook), text="텍스트")
        notebook.add(self._build_image_tab(notebook), text="이미지")
        notebook.add(self._build_link_tab(notebook), text="링크")
        notebook.add(self._build_document_tab(notebook), text="문서")

    def _build_text_tab(self, parent):
        frame = ttk.Frame(parent, padding=10)

        ttk.Label(frame, text="메시지:").pack(anchor="w")
        self.text_input = tk.Text(frame, height=10, wrap="word")
        self.text_input.pack(fill="both", expand=True, pady=(5, 10))

        bottom_frame = ttk.Frame(frame)
        bottom_frame.pack(fill="x")

        self.html_mode_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(bottom_frame, text="HTML로 전송", variable=self.html_mode_var).pack(side="left")
        ttk.Button(bottom_frame, text="전송", command=self._send_text).pack(side="right")

        return frame

    def _build_image_tab(self, parent):
        frame = ttk.Frame(parent, padding=10)

        # 파일 선택
        file_frame = ttk.Frame(frame)
        file_frame.pack(fill="x")
        ttk.Label(file_frame, text="파일:").pack(side="left")
        self.image_path_var = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.image_path_var).pack(
            side="left", fill="x", expand=True, padx=5
        )
        ttk.Button(file_frame, text="찾아보기", command=self._browse_image).pack(side="left")

        # URL 입력
        url_frame = ttk.Frame(frame)
        url_frame.pack(fill="x", pady=(10, 0))
        ttk.Label(url_frame, text="또는 URL:").pack(side="left")
        self.image_url_var = tk.StringVar()
        ttk.Entry(url_frame, textvariable=self.image_url_var).pack(
            side="left", fill="x", expand=True, padx=5
        )

        # 캡션
        caption_frame = ttk.Frame(frame)
        caption_frame.pack(fill="x", pady=(10, 0))
        ttk.Label(caption_frame, text="캡션:").pack(side="left")
        self.image_caption_var = tk.StringVar()
        ttk.Entry(caption_frame, textvariable=self.image_caption_var).pack(
            side="left", fill="x", expand=True, padx=5
        )

        ttk.Button(frame, text="전송", command=self._send_image).pack(anchor="e", pady=(10, 0))
        return frame

    def _build_link_tab(self, parent):
        frame = ttk.Frame(parent, padding=10)

        ttk.Label(frame, text="제목 (버튼 텍스트):").pack(anchor="w")
        self.link_title_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.link_title_var).pack(fill="x", pady=(0, 10))

        ttk.Label(frame, text="URL:").pack(anchor="w")
        self.link_url_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.link_url_var).pack(fill="x", pady=(0, 10))

        ttk.Label(frame, text="설명:").pack(anchor="w")
        self.link_desc_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.link_desc_var).pack(fill="x", pady=(0, 10))

        ttk.Button(frame, text="전송", command=self._send_link).pack(anchor="e")
        return frame

    def _build_document_tab(self, parent):
        frame = ttk.Frame(parent, padding=10)

        file_frame = ttk.Frame(frame)
        file_frame.pack(fill="x")
        ttk.Label(file_frame, text="파일:").pack(side="left")
        self.doc_path_var = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.doc_path_var).pack(
            side="left", fill="x", expand=True, padx=5
        )
        ttk.Button(file_frame, text="찾아보기", command=self._browse_document).pack(side="left")

        caption_frame = ttk.Frame(frame)
        caption_frame.pack(fill="x", pady=(10, 0))
        ttk.Label(caption_frame, text="캡션:").pack(side="left")
        self.doc_caption_var = tk.StringVar()
        ttk.Entry(caption_frame, textvariable=self.doc_caption_var).pack(
            side="left", fill="x", expand=True, padx=5
        )

        ttk.Button(frame, text="전송", command=self._send_document).pack(anchor="e", pady=(10, 0))
        return frame

    # ── 로그 영역 ──

    def _build_log_frame(self):
        frame = ttk.LabelFrame(self.root, text="로그", padding=5)
        frame.pack(fill="x", padx=10, pady=(5, 10))

        self.log_text = tk.Text(frame, height=8, state="disabled", wrap="word")
        self.log_text.pack(fill="x")

    def _log(self, message: str):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.config(state="normal")
        self.log_text.insert("end", f"[{timestamp}] {message}\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    # ── 파일 탐색 ──

    def _browse_image(self):
        path = filedialog.askopenfilename(
            filetypes=[("이미지 파일", "*.png *.jpg *.jpeg *.gif *.bmp *.webp"), ("모든 파일", "*.*")]
        )
        if path:
            self.image_path_var.set(path)

    def _browse_document(self):
        path = filedialog.askopenfilename(filetypes=[("모든 파일", "*.*")])
        if path:
            self.doc_path_var.set(path)

    # ── 전송 헬퍼 ──

    def _create_sender(self) -> TelegramSender:
        token = self.token_var.get().strip()
        chat_id = self.chat_id_var.get().strip()
        return TelegramSender(token=token or None, chat_id=chat_id or None)

    def _run_async(self, coro_func):
        """별도 스레드에서 async 코루틴을 실행"""

        def target():
            try:
                sender = self._create_sender()
                result = asyncio.run(coro_func(sender))
                self.root.after(0, self._log, f"전송 완료 (message_id={result.message_id})")
            except Exception as e:
                self.root.after(0, self._log, f"오류: {e}")

        threading.Thread(target=target, daemon=True).start()

    # ── 전송 메서드 ──

    def _send_text(self):
        text = self.text_input.get("1.0", "end-1c").strip()
        if not text:
            self._log("오류: 메시지를 입력하세요.")
            return
        if not self.html_mode_var.get():
            text = html.escape(text)
        self._log("텍스트 전송 중...")
        self._run_async(lambda s: s.send_text(text))

    def _send_image(self):
        path = self.image_path_var.get().strip()
        url = self.image_url_var.get().strip()
        caption = self.image_caption_var.get().strip() or None

        if not path and not url:
            self._log("오류: 이미지 파일 또는 URL을 입력하세요.")
            return

        if path:
            self._log("이미지 파일 전송 중...")
            self._run_async(lambda s: s.send_image(path, caption=caption))
        else:
            self._log("이미지 URL 전송 중...")
            self._run_async(lambda s: s.send_image_url(url, caption=caption))

    def _send_link(self):
        title = self.link_title_var.get().strip()
        url = self.link_url_var.get().strip()
        desc = self.link_desc_var.get().strip() or None

        if not title or not url:
            self._log("오류: 제목과 URL을 입력하세요.")
            return

        self._log("링크 전송 중...")
        self._run_async(lambda s: s.send_link(title, url, description=desc))

    def _send_document(self):
        path = self.doc_path_var.get().strip()
        caption = self.doc_caption_var.get().strip() or None

        if not path:
            self._log("오류: 파일을 선택하세요.")
            return

        self._log("문서 전송 중...")
        self._run_async(lambda s: s.send_document(path, caption=caption))


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
