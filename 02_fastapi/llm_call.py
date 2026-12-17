# Connect to OpenRouter
# `pip install os, dotenv, openai

from typing import Literal
import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field
import fastapi
from typing import Literal

# Load key
load_dotenv()
OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY")

# Call open router
llm = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=OPENROUTER_KEY)

# Develope class for BaseModel to check against
class HouseInput(BaseModel):
    property_type: Literal["Room", "Appartment", "House"]
    city: str=Field(min_length=2, max_length=50)
    rooms: int=Field(ge=2, le=10)
    square_meters: float=Field(gt=9, le=2000)
    offer_price: float=Field(ge=0, le=10000000)
    condition: Literal["new", "ok", "needs_work"]

class Estimate(BaseModel):
    market_value: float=Field(ge=0)
    offer_price: float=Field(ge=0)
    reasoning: str
    bid_price: float=Field(ge=0)

# Call FastAPI
app = fastapi.FastAPI()

# Create post API
@app.post("/estimate")
def estimate(house:HouseInput):
    # Call the LLM
    reply = llm.chat.completions.create(
        model="google/gemini-2.5-flash-lite",
        messages=[
            {"role": "system", "content": "You are a real estate expert in Germany, specialising in property value. Estimate the market_value and evaluate the offer_price against the market_value and recommend a bid_price. Respond using this JSON schema: " + json.dumps(Estimate.model_json_schema())},
            {"role": "user", "content": house.model_dump_json()},
        ],
    )
    return {"estimate": reply.choices[0].message.content}
