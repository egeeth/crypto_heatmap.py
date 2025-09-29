import requests
import matplotlib.pyplot as plt
import numpy as np

# CoinGecko API URL (Bitcoin son 24 saat fiyat verileri)
API_URL = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"

params = {
    "vs_currency": "usd",
    "days": 1,  # 1 gün (24 saat)
    "interval": "hourly"
}

def get_prices():
    try:
        response = requests.get(API_URL, params=params)
        data = response.json()
        prices = [p[1] for p in data["prices"]]  # sadece fiyatları al
        return prices
    except Exception as e:
        print("Hata:", e)
        return []

def plot_heatmap(prices):
    if not prices:
        print("Fiyat verisi alınamadı!")
        return
    
    # Listeyi 2D matris yapıyoruz (örnek: 6x4 = 24 saatlik veri)
    heatmap_data = np.array(prices).reshape(6, 4)

    plt.imshow(heatmap_data, cmap="coolwarm", aspect="auto")
    plt.colorbar(label="BTC/USD Fiyatı")
    plt.title("Bitcoin 24 Saatlik Fiyat Isı Haritası")
    plt.xlabel("Saat Blokları")
    plt.ylabel("Zaman Dilimleri")
    plt.show()

if __name__ == "__main__":
    prices = get_prices()
    plot_heatmap(prices)
