import gradio as gr
import requests
import pandas as pd  # for displaying suggestions nicely

API_BASE = "http://127.0.0.1:8000/api"  # FastAPI base URL

# -------- Feature Functions --------

def tariff_calculator(base_price, tariff_percent, shipping_cost, mpf):
    res = requests.post(f"{API_BASE}/tariff-impact", json={
        "base_price": base_price,
        "tariff_percent": tariff_percent,
        "shipping_cost": shipping_cost,
        "mpf": mpf
    }).json()
    return res

def infer_hts(product_name, material_info):
    res = requests.post(f"{API_BASE}/infer-hts", json={
        "product_name": product_name,
        "material_info": material_info
    })
    return res.json()

def optimize_material(current_mix, hts_code, num_alternatives):
    res = requests.post(f"{API_BASE}/optimize-material", json={
        "current_mix": current_mix,
        "hts_code": hts_code,
        "num_alternatives": num_alternatives
    })
    return res.json()

def scenario_simulation(old_country, new_country, hts_code, base_price, new_tariff_rate, material_mix):
    res = requests.post(f"{API_BASE}/scenario-simulate", json={
        "old_country": old_country,
        "new_country": new_country,
        "hts_code": hts_code,
        "base_price": base_price,
        "new_tariff_rate": new_tariff_rate,
        "material_mix": material_mix
    })
    return res.json()

def suggest_sourcing(hts_code, material_composition, base_price):
    res = requests.post(f"{API_BASE}/suggest-sourcing", json={
        "hts_code": hts_code,
        "material_composition": material_composition,
        "base_price": base_price
    })

    try:
        suggestions = res.json().get("suggestions", [])
        # If it's already a list of dicts → show as table
        if isinstance(suggestions, list):
            return pd.DataFrame(suggestions)
        else:
            return pd.DataFrame([{"Message": "⚠️ No suggestions returned"}])
    except Exception:
        return pd.DataFrame([{"Message": "⚠️ Internal Server Error"}])

def semantic_search_gradio(query):
    res = requests.post(f"{API_BASE}/semantic-search", json={"query": query})
    response = res.json().get("response", "No result found")
    # Format response as markdown
    formatted_response = "### AI Tariff Analysis\n\n" + response.replace("-", "\n-")
    return formatted_response

# -------- Gradio UI --------

with gr.Blocks(css="body { background-color: #0f1117; color: white; font-family: 'Segoe UI'; }") as demo:
    gr.Markdown("## 🛃 TariffBot: AI Assistant for Tariff Management")

    with gr.Accordion("Tariff Impact Calculator", open=False):
        base = gr.Number(label="Base Price ($)")
        tariff = gr.Number(label="Tariff %")
        ship = gr.Number(label="Shipping Cost")
        mpf = gr.Number(label="MPF")
        btn_calc = gr.Button("Calculate Tariff Impact")
        result = gr.JSON()
        btn_calc.click(tariff_calculator, [base, tariff, ship, mpf], result)

    with gr.Accordion("HTS Code Inference", open=False):
        pname = gr.Textbox(label="Product Name")
        material = gr.Textbox(label="Material Info")
        btn_hts = gr.Button("Get HTS Code")
        hts_result = gr.JSON()
        btn_hts.click(infer_hts, [pname, material], hts_result)

    with gr.Accordion("Material Mix Suggestion", open=False):
        current_mix = gr.Textbox(label="Product Description")
        hts = gr.Textbox(label="HTS Code")
        alt_count = gr.Slider(minimum=1, maximum=4, step=1, value=4, label="Number of Alternatives")
        btn_mat = gr.Button("Suggest Material Mix")
        mat_result = gr.JSON()
        btn_mat.click(optimize_material, [current_mix, hts, alt_count], mat_result)

    with gr.Accordion("Scenario Simulation", open=False):
        old_c = gr.Textbox(label="Old Country")
        new_c = gr.Textbox(label="New Country")
        hts_sim = gr.Textbox(label="HTS Code")
        price_sim = gr.Number(label="Base Price")
        new_tariff = gr.Number(label="New Tariff %")
        mat_sim = gr.Textbox(label="Material Mix")
        btn_sim = gr.Button("Simulate")
        sim_result = gr.JSON()
        btn_sim.click(scenario_simulation, [old_c, new_c, hts_sim, price_sim, new_tariff, mat_sim], sim_result)

    with gr.Accordion("Sourcing Suggestions", open=False):
        hts_s = gr.Textbox(label="HTS Code")
        mat_s = gr.Textbox(label="Material Composition")
        price_s = gr.Number(label="Base Price")
        btn_sourcing = gr.Button("Suggest Sourcing")
        sourcing_result = gr.Dataframe(label="Alternative Sourcing Options", interactive=False)
        btn_sourcing.click(suggest_sourcing, [hts_s, mat_s, price_s], sourcing_result)

    with gr.Accordion("Ask AI Anything", open=True):
        query = gr.Textbox(label="", placeholder="Type your question here...")
        btn_semantic = gr.Button("Ask AI")
        semantic_output = gr.Markdown()
        btn_semantic.click(semantic_search_gradio, query, semantic_output)

# -------- Run Gradio --------

if __name__ == '__main__':
    demo.launch()
