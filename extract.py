import os
from typing import Optional
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
MODEL = "gemini-3.5-flash-lite"   # use the model name that works for you


class Item(BaseModel):
    name: str
    quantity: int
    unit_price: float


class Invoice(BaseModel):
    vendor: str
    invoice_number: Optional[str] = Field(None, description="null if not present")
    date: Optional[str] = Field(None, description="ISO format YYYY-MM-DD")
    items: list[Item]
    total: Optional[float] = None
    currency: Optional[str] = Field(None, description="3-letter code like INR, USD")


def extract(text: str) -> Invoice:
    response = client.models.generate_content(
        model=MODEL,
        contents=f"Extract the invoice details from this text:\n\n{text}",
        config=types.GenerateContentConfig(
            system_instruction=(
                "You extract data. Use only what is in the text. "
                "If a field is missing, use null. Never guess."
            ),
            response_mime_type="application/json",
            response_schema=Invoice,
            temperature=0,
        ),
    )
    return response.parsed   # already an Invoice object


if __name__ == "__main__":
    sample = """
    hi, pls find bill from Sri Balaji Stationers, inv no SB-2291,
    dated 3rd Nov 2026. 10 notebooks @ Rs 45 each, 2 boxes of pens
    at 120 per box, and 1 stapler 85 rupees. total 775. thanks!
    """
    invoice = extract(sample)
    print(invoice.model_dump_json(indent=2))

    # prove it's real data, not text
    calc = sum(i.quantity * i.unit_price for i in invoice.items)
    print("\nCalculated:", calc, "| Model said:", invoice.total)