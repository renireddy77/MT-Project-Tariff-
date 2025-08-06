# app/rag/build_chroma.py
import pandas as pd
from langchain_community.vectorstores import Chroma
from langchain.schema import Document
from langchain_openai import OpenAIEmbeddings
from app.config import OPENAI_API_KEY

def build_chroma_index():
    """
    Build and persist Chroma DB with tariff dataset embeddings.
    """
    # Load dataset
    df = pd.read_csv("data/tariff_data_35k.csv")

    docs = []
    for _, row in df.iterrows():
        content = f"""
        Product: {row.get('product_name', '')}
        Brand: {row.get('brand_name', '')}
        Country of Origin: {row.get('country_of_origin', '')}
        HS Code: {row.get('hs_code', '')}
        HTS Code: {row.get('hts_code', '')}
        Material Composition: {row.get('material_composition', '')}
        Base Price (USD): {row.get('base_price_usd', '')}
        Tariff Rate: {row.get('tariff_rate_percent', '')}%
        Merchandise Processing Fee (USD): {row.get('mpf_usd', '')}
        Landed Cost (USD): {row.get('landed_cost_usd', '')}
        Suggested Alternative Material: {row.get('suggested_alt_material', '')}
        Suggested Alternative Country: {row.get('suggested_alt_country', '')}
        """
        docs.append(Document(page_content=content))

    # Create embeddings
    embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)

    # Build Chroma DB and persist
    db = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory="chroma_index"
    )
    db.persist()

    print("Chroma DB built successfully with tariff dataset.")

if __name__ == "__main__":
    build_chroma_index()