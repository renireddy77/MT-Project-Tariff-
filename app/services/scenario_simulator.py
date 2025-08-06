import openai
import os
from app.config import OPENAI_API_KEY
from openai import OpenAI
openai.api_key = OPENAI_API_KEY
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def simulate_tariff_change(old_country, new_country, hts_code, base_price, new_tariff_rate, material_mix):
    prompt = f"""
You are a trade and tariff expert.

A product with HTS code **{hts_code}**, originally from **{old_country}**, is being considered for sourcing from **{new_country}**.

- Base price: ${base_price}
- New tariff rate: {new_tariff_rate}%
- Material mix: {material_mix}

Estimate and compare the **tariff impact** if sourced from the new country instead of the old one. Return:
1. Estimated tariff from old country (assume 10% if unknown).
2. Estimated tariff from new country using provided rate.
3. Long summary explanation.
"""
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.strip()