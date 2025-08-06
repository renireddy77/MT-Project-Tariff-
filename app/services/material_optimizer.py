import openai
from app.config import OPENAI_API_KEY
openai.api_key = OPENAI_API_KEY

def suggest_material_mix(hts_code: str, current_mix: str, num_alternatives: int = 4) -> str:
    prompt = f"""
    You are a material optimization advisor.
    Suggest {num_alternatives} closest alternative material compositions 
    that could reduce tariff impact while keeping product quality.

    Current Mix: {current_mix}
    HTS Code: {hts_code}

    Respond strictly in JSON array format like this:
    [
      {{"Material": "...", "Reason": "...", "Estimated Tariff Impact": "..."}},
      {{"Material": "...", "Reason": "...", "Estimated Tariff Impact": "..."}}
      ...
    ]
    (Return exactly {num_alternatives} items)
    """
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a tariff optimization expert."},
            {"role": "user", "content": prompt}
        ],
    )
    return response.choices[0].message.content.strip()