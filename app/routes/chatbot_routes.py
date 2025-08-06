# app/routes/chatbot_routes.py
from fastapi import APIRouter
from pydantic import BaseModel

# Service imports
from app.services.tariff_calculator import calculate_tariff
from app.services.hts_code_inference import infer_hts_code
from app.services.material_optimizer import suggest_material_mix
from app.services.scenario_simulator import simulate_tariff_change
from app.services.sourcing_suggester import suggest_sourcing
from app.rag.query_engine import rag_tariff_lookup

# Single router for all features
router = APIRouter()

# ----------- 1. Tariff Impact -----------
class TariffRequest(BaseModel):
    base_price: float
    tariff_percent: float
    shipping_cost: float = 0.0
    mpf: float = 0.0

@router.post("/tariff-impact")
def calculate_tariff_route(data: TariffRequest):
    result = calculate_tariff(
        base_price=data.base_price,
        tariff_percent=data.tariff_percent,
        shipping_cost=data.shipping_cost,
        mpf=data.mpf
    )
    return {"tariff_impact": result}


# ----------- 2. HTS Code Inference -----------
class HTSRequest(BaseModel):
    product_name: str
    material_info: str

@router.post("/infer-hts")
def get_hts_code(data: HTSRequest):
    result = infer_hts_code(data.product_name, data.material_info)
    return {"hts_code": result}


# ----------- 3. Material Optimizer -----------
class MaterialRequest(BaseModel):
    hts_code: str
    current_mix: str
    num_alternatives: int = 3

@router.post("/optimize-material")
def optimize_material(request: MaterialRequest):
    suggestions = suggest_material_mix(
        request.hts_code,
        request.current_mix,
        request.num_alternatives
    )
    return {"alternatives": suggestions}


# ----------- 4. Scenario Simulator -----------
class ScenarioRequest(BaseModel):
    old_country: str
    new_country: str
    hts_code: str
    base_price: float
    new_tariff_rate: float
    material_mix: str

@router.post("/scenario-simulate")
def simulate_scenario(request: ScenarioRequest):
    result = simulate_tariff_change(
        request.old_country,
        request.new_country,
        request.hts_code,
        request.base_price,
        request.new_tariff_rate,
        request.material_mix
    )
    return {"simulated_tariff": result}


# ----------- 5. Sourcing Suggestion -----------
class SourcingRequest(BaseModel):
    hts_code: str
    material_composition: str
    base_price: float

@router.post("/suggest-sourcing")
def alternative_sourcing(request: SourcingRequest):
    suggestions = suggest_sourcing(
        request.hts_code,
        request.material_composition,
        request.base_price
    )
    return {"suggestions": suggestions}


# ----------- 6. Semantic RAG Search -----------
class QueryModel(BaseModel):
    query: str

@router.post("/semantic-search")
def semantic_search(data: QueryModel):
    try:
        print("📩 Received Query:", data.query)
        answer = rag_tariff_lookup(data.query)
        if not answer:
            return {
                "response": "⚠️ No structured answer generated. Try refining your query."
            }
        return {
            "response": answer.strip()
        }
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {
            "error": str(e),
            "response": "⚠️ Something went wrong while fetching tariff info."
        }
