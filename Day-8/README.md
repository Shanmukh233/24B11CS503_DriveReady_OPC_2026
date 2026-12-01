# Day 8: An AI Workforce with a Supervisor

## Included Files
- `app.py`: Terminal runner configuring logging (`team.log` + console), invoking the graph with `recursion_limit=15`, handling `GraphRecursionError`, and resuming `__interrupt__` via `Command(resume=...)`.
- `team.py`: Defines `TeamState`, structured `Decision` output, `supervisor` (code rules + LLM judgement), hub-and-spoke graph edges, and `InMemorySaver`.
- `agents.py`: Defines `sales` (with `get_price`, `is_open`, `search_faq` + `OrderCheck`), `marketing` (Instagram draft generator), `owner_approval` (`interrupt()`), `operations` (`save_order` + invoice), and `decline`.
- `tools.py`: Loads `.env`, initializes `ChatGroq`, sets up `PersistentClient(path="data/chroma")` for FAQs, and provides `save_order`, `get_price`, `is_open`, and `search_faq`.
- `Day8_Supervisor_Workforce.ipynb`: Colab / Jupyter notebook demonstrating FAQ routing, approved order, rejected order, and marketing post drafting.
- `.gitignore`, `.env.example`, `requirements.txt`: Project environment and Git exclusion configuration.

## Quick Start in VS Code
1. Open `day8_workshop` in VS Code and open a terminal (`View -> Terminal`).
2. Create and activate `.venv`:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create `.env` from `.env.example` and add your `GROQ_API_KEY`.
5. Run the team:
   ```bash
   python app.py
   ```
