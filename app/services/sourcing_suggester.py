import json
from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def suggest_sourcing(hts_code: str, material_composition: str, base_price: float):
    prompt = f"""
    You are a tariff sourcing advisor.
    Suggest 3 alternative sourcing options for a product.

    - HTS Code: {hts_code}
    - Material: {material_composition}
    - Base Price: {base_price}

    Respond in JSON array format like this:
    [
      {{"Country": "...", "Reason": "...", "Estimated Tariff Impact": "..."}},
      {{"Country": "...", "Reason": "...", "Estimated Tariff Impact": "..."}},
      {{"Country": "...", "Reason": "...", "Estimated Tariff Impact": "..."}}
    ]
    """

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        raw_text = response.choices[0].message.content.strip()
        # Parse into Python list
        try:
            suggestions = json.loads(raw_text)
        except json.JSONDecodeError:
            suggestions = [{"Error": "Could not parse suggestions", "Raw Response": raw_text}]

        return suggestions

    except Exception as e:
        return [{"Error": f"⚠️ Error generating sourcing suggestions: {str(e)}"}]