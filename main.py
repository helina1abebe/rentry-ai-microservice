from fastapi import FastAPI, HTTPException
from database import get_db_products
from services.recommendation import calculate_similar_items
# --- ADD THIS IMPORT ---
from services.pricing import predict_rental_price

app = FastAPI()

@app.get("/recommend/{product_uuid}")
async def recommend_products(product_uuid: str):
    data = get_db_products()
    if not data:
        raise HTTPException(status_code=500, detail="Could not retrieve product data")

    recommendations = calculate_similar_items(product_uuid, data)
    
    if not recommendations:
        return {"status": "success", "message": "No similar products found", "data": []}

    return {
        "status": "success",
        "original_product_id": product_uuid,
        "recommended_ids": recommendations
    }

# --- ADD THIS NEW ROUTE ---
@app.get("/predict-price/{market_value}")
async def get_suggested_price(market_value: float):
    try:
        suggestion = predict_rental_price(market_value)
        return {
            "status": "success",
            "market_value_input": market_value,
            "suggested_daily_rent": suggestion,
            "algorithm": "Linear Regression"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)