# Day 6: Workflows, Planning and LangGraph — Sweet Crumbs Router & Tool-Calling Agent

## Included Files
- `Day6_Workflows_and_LangGraph.ipynb`: Complete Google Colab / Jupyter Notebook covering:
  - Plain Python router (`Intent` structured output + `if/else`)
  - Basic linear `StateGraph` (`START` → `classify` → `faq` → `END`)
  - Full Sweet Crumbs conditional router (`add_conditional_edges`) dispatching to focused `faq_agent` and `order_agent` sub-agents
  - Mermaid graph visualization (`draw_mermaid_png()`) and step-by-step streaming (`stream_mode="updates"`)
  - Bonus LangGraph chatbot using `ToolNode` and `tools_condition` with Wikipedia and Arxiv tools
- `sweet_crumbs_router.py`: Standalone Python script ready to run locally.
- `bakery_faqs.json`: Structured FAQ knowledge base loaded into ChromaDB.
- `requirements.txt`: Required Python dependencies.

## Quick Start
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your Groq API key:
   ```bash
   export GROQ_API_KEY="your_api_key_here"
   ```
3. Open `Day6_Workflows_and_LangGraph.ipynb` in Google Colab or run:
   ```bash
   python sweet_crumbs_router.py
   ```
