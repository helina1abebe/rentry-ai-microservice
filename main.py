from fastapi import FastAPI, HTTPException
from database import get_db_products
from services.recommendation import calculate_similar_items

app = FastAPI()

@app.get("/recommend/{product_uuid}")
async def recommend_products(product_uuid: str):
    # Step 1: Get data from the actual database
    data = get_db_products()
    
    if not data:
        raise HTTPException(status_code=500, detail="Could not retrieve product data")

    # Step 2: Run the Recommendation Logic
    recommendations = calculate_similar_items(product_uuid, data)
    
    if not recommendations:
        return {"status": "success", "message": "No similar products found", "data": []}

    return {
        "status": "success",
        "original_product_id": product_uuid,
        "recommended_ids": recommendations
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)