"""
Day 4 Task: Tools, Structured Output (Pydantic), and Google Sheets Logging
Case Study: Sweet Crumbs Home Bakery (LangChain + Groq + gspread)
"""

import os
from typing import Literal

import gspread
from google.auth import default
from google.colab import auth, userdata
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field


MENU: dict[str, int] = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80,
}

HOURS: dict[str, str] = {
    "monday": "9 am to 8 pm",
    "tuesday": "9 am to 8 pm",
    "wednesday": "9 am to 8 pm",
    "thursday": "9 am to 8 pm",
    "friday": "9 am to 8 pm",
    "saturday": "9 am to 8 pm",
    "sunday": "10 am to 6 pm",
}

SHEET_TITLE = "Sweet Crumbs Orders"
HEADERS = ["name", "item", "qty", "date", "eggless", "total"]

SYSTEM_PROMPT = """ROLE:   You are the friendly order assistant for Sweet Crumbs Home Bakery.
FACTS:  Orders need 24 hours' notice. All cakes have eggless versions.
RULES:  Always use get_price for prices and is_open for timings; never guess them.
        Before log_order, make sure you have name, item, quantity and pickup date; ask if missing.
        After saving, read the order back with the total.
FORMAT: Under 60 words, friendly, English or Telugu matching the customer."""


class Order(BaseModel):
    """Validated cake order extracted from a customer's request."""

    name: str = Field(description="Customer's first name")
    item: Literal["plum cake", "chocolate cake", "cupcake"] = Field(
        description="Menu item name"
    )
    qty: int = Field(description="Quantity ordered (at least 1)", ge=1)
    date: str = Field(description="Pickup date as stated by the customer, e.g. '24 Dec'")
    eggless: bool = Field(description="True if the customer requested eggless")


def init_llm() -> ChatGroq:
    """Initialize the Groq chat model with retry support for rate limits (429)."""
    api_key = (
        userdata.get("GROQ_API_KEY")
        if os.getenv("COLAB_RELEASE_TAG")
        else os.getenv("GROQ_API_KEY")
    )
    if api_key:
        os.environ["GROQ_API_KEY"] = api_key
    return ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        max_retries=3,
    )


def init_worksheet(sheet_title: str = SHEET_TITLE):
    """Authenticate in Colab and open or create the target Google Sheet worksheet."""
    auth.authenticate_user()
    creds, _ = default()
    gc = gspread.authorize(creds)

    try:
        sh = gc.open(sheet_title)
    except gspread.SpreadsheetNotFound:
        sh = gc.create(sheet_title)

    ws = sh.sheet1
    existing = ws.get_all_values()
    if not existing:
        ws.append_row(HEADERS)
    elif existing[0] != HEADERS:
        ws.insert_row(HEADERS, index=1)

    return sh, ws


def build_tools(ws):
    """Create LangChain @tool functions bound to the target Google Sheet worksheet."""

    @tool
    def get_price(item: str, qty: int = 1) -> str:
        """Get the total price in rupees for a quantity of one menu item.

        Args:
            item: Menu item, e.g. "plum cake", "chocolate cake" or "cupcake"
            qty: How many units the customer wants
        """
        clean_item = item.lower().strip()
        price = MENU.get(clean_item)
        if price is None:
            return (
                f"'{item}' is not on the menu. "
                f"Available items: {', '.join(MENU.keys())}."
            )
        if qty < 1:
            return "Quantity must be at least 1."
        return f"{qty} x {clean_item} = Rs {price * qty}"

    @tool
    def is_open(day: str) -> str:
        """Check the bakery's opening hours for a day of the week, e.g. 'sunday'."""
        clean_day = day.lower().strip()
        hours = HOURS.get(clean_day)
        if not hours:
            return f"'{day}' is not a valid day of the week."
        return f"Open {hours} on {clean_day}."

    @tool
    def log_order(name: str, item: str, qty: int, date: str, eggless: bool) -> str:
        """Save a confirmed cake order to the Orders sheet.
        Use only when the customer has given their name, item, quantity, and pickup date."""
        clean_name = name.strip()
        clean_item = item.lower().strip()
        clean_date = date.strip()

        if not clean_name or not clean_date:
            return "Missing customer name or pickup date. Ask the customer before saving."

        try:
            order = Order(
                name=clean_name,
                item=clean_item,
                qty=qty,
                date=clean_date,
                eggless=eggless,
            )
        except Exception as exc:
            return f"Could not save the order: {exc}. Ask the customer to correct it."

        total = MENU[order.item] * order.qty
        ws.append_row([
            order.name,
            order.item,
            order.qty,
            order.date,
            "yes" if order.eggless else "no",
            total,
        ])
        return (
            f"Saved: {order.qty} x {order.item} for {order.name} "
            f"on {order.date}, Rs {total}."
        )

    return [get_price, is_open, log_order]


def demo_structured_output(llm: ChatGroq) -> None:
    """Demonstrate Pydantic structured extraction on sample/messy messages."""
    extractor = llm.with_structured_output(Order)
    sample_messages = [
        "hi ravi here, need 2 plum cakes for 24th dec, eggless pls",
        "book 6 cupcakes for Sravani tomorrow no eggless",
        "Arjun wants 1 chocolate cake on Saturday eggless",
    ]
    for msg in sample_messages:
        try:
            parsed = extractor.invoke(msg)
            print("Extracted:", parsed.model_dump())
        except Exception as exc:
            print("Extraction error for:", msg, "->", exc)


def main() -> None:
    llm = init_llm()
    sh, ws = init_worksheet()
    print("Sheet ready:", sh.url)

    tools = build_tools(ws)
    agent = create_agent(model=llm, tools=tools, system_prompt=SYSTEM_PROMPT)

    history = []

    def chat(text: str) -> str:
        nonlocal history
        if not text or not text.strip():
            return "Please enter a message."
        try:
            result = agent.invoke({
                "messages": history + [{"role": "user", "content": text.strip()}]
            })
            history = result["messages"]
            return history[-1].content
        except Exception as exc:
            print("Agent error:", exc)
            return "Sorry, I'm a little busy. Please try again in a minute."

    print("\n--- Conversation ---")
    print(chat("Are you open on Sunday? How much are 2 chocolate cakes?"))
    print(chat("I'm Ravi. Please book 2 eggless chocolate cakes for 24 Dec."))

    print("\n--- Execution Trace ---")
    for msg in history:
        msg.pretty_print()

    print("\n--- Structured Output Demo ---")
    demo_structured_output(llm)


if __name__ == "__main__":
    main()
