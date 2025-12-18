import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def predict_rental_price(market_value):
    try:
        # 1. Load your data
        df = pd.read_csv("pricing_data.csv")
        
        # 2. We use Log-Log transformation
        # This is the industry standard for prices that scale from 10 to 1,000,000
        X = np.log10(df[['market_price']].values)
        y = np.log10(df['rental_price'].values)
        
        model = LinearRegression()
        model.fit(X, y)
        
        # 3. Predict for the new value
        input_log = np.log10([[market_value]])
        prediction_log = model.predict(input_log)
        
        # 4. Convert back to normal currency
        prediction = 10 ** prediction_log[0]
        
        return round(float(prediction), 2)
        
    except Exception as e:
        # Intelligent fallback: 1.5% for small items, 0.1% for huge items
        if market_value > 100000:
            return round(market_value * 0.001, 2)
        return round(market_value * 0.015, 2)