# Day 4 · Tools, Structured Output, and Google Sheets

## Overview
This task builds an interactive order assistant for **Sweet Crumbs Home Bakery** using **LangChain**, **Groq (`openai/gpt-oss-20b`)**, **Pydantic**, and **Google Sheets (`gspread`)**. Instead of relying solely on prompt text or manual copy-pasting, the agent calls Python tools for live menu/hours lookups and logs validated orders directly into a Google Sheet.

## What Was Implemented
- **Custom LangChain Tools (`@tool`)**:
  - `get_price(item, qty)`: Computes exact item totals in INR from `MENU` and returns a helpful message if an item is unavailable or quantity is invalid.
  - `is_open(day)`: Returns operating hours for the requested day from `HOURS`.
  - `log_order(name, item, qty, date, eggless)`: Validates order details with Pydantic, calculates the total, and appends a row to the Google Sheet only when valid fields are present.
- **Structured Output & Validation (`Pydantic`)**:
  - Defined the `Order` schema with `Field` descriptions, `Literal` menu options, and `ge=1` quantity validation so malformed data is caught before reaching the sheet.
- **Google Sheets Integration (`gspread`)**:
  - Authenticates in Google Colab, opens or creates the **Sweet Crumbs Orders** spreadsheet, ensures the header row (`name`, `item`, `qty`, `date`, `eggless`, `total`) exists, and appends confirmed orders via `ws.append_row(...)`.
- **Agent Loop & Error Handling**:
  - Created the agent with `create_agent(...)`, preserved conversation `history`, inspected execution traces using `pretty_print()`, and wrapped calls with `max_retries=3` and `try/except` fallbacks for rate limits (`429`) and runtime errors.

## Files in This Folder
- `task.py` — Complete implementation for tools, Pydantic validation, Google Sheets logging, and agent execution.
- `README.md` — Documentation of the Day 4 task and workflow.

## How to Run (Google Colab)
1. Install dependencies:
   ```bash
   pip install -q langchain langchain-groq gspread pydantic
   ```
2. Add your Groq API key to **Colab Secrets** under the name `GROQ_API_KEY`.
3. Run `task.py` in Google Colab and sign in when prompted by `auth.authenticate_user()` so `gspread` can access Google Sheets.
4. Open the printed Google Sheet URL to verify logged order rows.

## Edge Cases & Observations
- **Missing details**: When a customer omits details (such as pickup date or name), the agent asks follow-up questions instead of calling `log_order` prematurely.
- **Invalid items or quantities**: Non-menu items (e.g., `"donut"`) or quantities `< 1` are rejected/handled gracefully without writing bad rows to the sheet.
- **Tool docstrings**: Clear names and docstrings directly affect which tool the model selects; vague names/descriptions cause misrouting.
