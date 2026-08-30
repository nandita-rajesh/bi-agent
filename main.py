from google import genai

gemini_client = genai.Client()


from fastapi import FastAPI
from monday_service import get_board_items
import os

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/test")
def test():
    return {"message": "BI Agent is running"}


def clean_items(items):
    cleaned = []

    for item in items:
        record = {
            "name": item.get("name"),
            "columns": {}
        }

        for column in item.get("column_values", []):
            column_id = column.get("id")
            value = column.get("text")

            record["columns"][column_id] = value

        cleaned.append(record)

    return cleaned

@app.get("/deals")
def get_deals():
    board_id = os.getenv("DEALS_BOARD_ID")
    items = get_board_items(board_id)

    return {
        "count": len(items),
        "items": clean_items(items)
    }


@app.get("/work-orders")
def get_work_orders():
    board_id = os.getenv("WORK_ORDERS_BOARD_ID")
    items = get_board_items(board_id)

    return {
        "count": len(items),
        "items": items
    }


from pydantic import BaseModel

class Question(BaseModel):
    question: str

@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.post("/ask")
def ask_question(data: Question):

    try:
        deals = clean_items(
            get_board_items(os.getenv("DEALS_BOARD_ID"))
        )

        work_orders = clean_items(
            get_board_items(os.getenv("WORK_ORDERS_BOARD_ID"))
        )

        prompt = f"""
You are a Business Intelligence assistant for a company.

Answer the user's business question using the live Monday.com data below.

Be concise and useful for a founder or executive.
If the data is missing or incomplete, clearly mention that.
Do not invent numbers.

USER QUESTION:
{data.question}

DEALS DATA:
{deals}

WORK ORDERS DATA:
{work_orders}
"""

        response = gemini_client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return {
            "question": data.question,
            "answer": response.text
        }

    except Exception as e:
        print("ERROR IN /ask:", repr(e))
        return {
            "question": data.question,
            "answer": "I couldn't complete the analysis because one of the data or AI services is currently unavailable. Please try again."
        }