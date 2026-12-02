# Day 9: Capstone — Your Team Meets the Real World

## Included Files
- `bot.py`: Telegram front door (`python-telegram-bot`) using `asyncio.to_thread`, chat ID owner verification, inline `Approve` / `Decline` buttons, and `Command(resume=...)`.
- `tools.py`: Real-world adapters — persistent Chroma FAQ (`data/chroma`), Google Sheets service account (`gspread`) with automatic `save_order_csv` fallback, and Gmail invoice sender via `smtplib.SMTP_SSL` + App Password.
- `agents.py`: Worker agents (`sales`, `marketing`, `owner_approval`, `operations`, `decline`) updated so `operations` emails an invoice copy to `OWNER_EMAIL`.
- `team.py`: Unchanged Day 8 supervisor graph (`TeamState`, structured `Decision`, hub-and-spoke routing, `InMemorySaver`).
- `Day9_Capstone_Real_World.ipynb`: Jupyter / Colab notebook running all 5 Day 9 capstone sign-off tests.
- `.gitignore`, `.env.example`, `requirements.txt`: Secret exclusions (`.env`, `credentials.json`, `team.log`) and dependency list.

## Setup & Run in VS Code
1. Open `day9_workshop` in VS Code and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Place your Google Cloud service account key in the project root as `credentials.json` and share your Google Sheet with its `client_email` as **Editor**.
4. Copy `.env.example` to `.env` and fill in `GROQ_API_KEY`, `TELEGRAM_BOT_TOKEN`, `OWNER_CHAT_ID`, `SHEET_ID`, `GMAIL_ADDRESS`, `GMAIL_APP_PASSWORD`, and `OWNER_EMAIL`.
   *(Tip: Set `OWNER_CHAT_ID=0` first, run `python bot.py`, send `/myid` from the owner's Telegram account, update `.env`, and restart.)*
5. Run the Telegram bot:
   ```bash
   python bot.py
   ```
