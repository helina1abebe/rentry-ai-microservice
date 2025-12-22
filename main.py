from fastapi import FastAPI, HTTPException
from database import get_db_products
from services.recommendation import calculate_similar_items
from services.pricing import predict_rental_price
from services.image_validator import validate_image_quality # Import your worker

app = FastAPI()

# --- 1. Recommendation Route ---
@app.get("/recommend/{product_uuid}")
async def recommend(product_uuid: str):
    data = get_db_products()
    recs = calculate_similar_items(product_uuid, data)
    return {"status": "success", "recommended_ids": recs}

# --- 2. Pricing Route ---
@app.get("/predict-price/{market_value}")
async def price(market_value: float):
    suggestion = predict_rental_price(market_value)
    return {"status": "success", "suggested_rent": suggestion}

# --- 3. NEW: Image Validation Route ---
@app.get("/validate-image/")
async def check_image(path: str):
    # This calls the code you wrote in services/image_validator.py
    result = validate_image_quality(path)
    return result

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)