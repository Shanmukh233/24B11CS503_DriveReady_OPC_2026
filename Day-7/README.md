# Day 7: VS Code, Hand-Offs and Owner Approval

## Included Files
- `app.py`: CLI loop that invokes the graph per order (`thread_id`), surfaces `__interrupt__` approval prompts to the owner, and resumes via `Command(resume=answer)`.
- `graph.py`: Defines `Order` (Pydantic), `BakeryState`, `sales`, `owner_approval` (`interrupt()`), `operations` (`save_order`), `decline`, conditional routing, and `InMemorySaver` checkpointer.
- `tools.py`: Loads `.env` via `python-dotenv`, initializes `ChatGroq`, defines `MENU`, and appends approved orders to `data/orders.csv`.
- `Day7_VSCode_HandOffs_and_Approval.ipynb`: Companion notebook walking through setup, approval (`yes`), rejection (`no`), and `data/orders.csv` verification.
- `.gitignore`: Prevents `.env`, `.venv/`, `__pycache__/`, `data/chroma/`, and `credentials.json` from being committed to Git.
- `.env.example`: Template showing required environment variable (`GROQ_API_KEY`).
- `requirements.txt`: Required Python dependencies.

## Quick Start in VS Code
1. Open the `day7_workshop` folder in VS Code and open the terminal (`View -> Terminal`).
2. Create and activate a virtual environment:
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
4. Create your `.env` file from `.env.example` and add your Groq API key:
   ```bash
   GROQ_API_KEY=your_actual_key_here
   ```
5. Run the application:
   ```bash
   python app.py
   ```
