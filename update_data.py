import requests
import json
from datetime import datetime

def get_rates():
    try:
        # Bitcoin Price fetch kar raha hai
        btc_url = "https://api.coindesk.com/v1/bpi/currentprice.json"
        btc_data = requests.get(btc_url).json()
        btc_price = btc_data['bpi']['USD']['rate']

        # Data ko save kar raha hai
        data = {
            "bitcoin": btc_price,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        with open('data.json', 'w') as f:
            json.dump(data, f)
        print("Data updated successfully!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    get_rates()
