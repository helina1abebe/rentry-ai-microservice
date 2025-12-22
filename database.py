import psycopg2
import os
import pandas as pd # Make sure to pip install pandas
from dotenv import load_dotenv

load_dotenv()

def get_db_products():
    """Fetches products. Falls back to CSV if DB is offline."""
    url = os.getenv("DATABASE_URL")
    
    try:
        # 1. Try Live Database first
        if not url:
            raise ConnectionError("No URL")
        conn = psycopg2.connect(url)
        # ... (rest of your live DB code)
        
    except Exception:
        print("⚠️ Database offline. Reading from pricing_data.csv instead.")
        
        # 2. Use the CSV as the "Mock Database"
        try:
            df = pd.read_csv("pricing_data.csv")
            # Convert the CSV rows into the format the AI expects: (id, name, description)
            mock_list = list(df[['id', 'name', 'description']].itertuples(index=False, name=None))
            return mock_list
        except Exception as e:
            print(f"❌ Could not even read CSV: {e}")
            return []