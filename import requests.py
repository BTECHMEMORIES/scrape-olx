import requests
from bs4 import BeautifulSoup
import csv

def scrape_olx(query="car cover"):
    url = f"https://www.olx.in/items/q-{query.replace(' ', '-')}"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    results = []

    for item in soup.select("li.EIR5N"):
        title = item.select_one("._2tW1I").get_text(strip=True) if item.select_one("._2tW1I") else "N/A"
        price = item.select_one("._89yzn").get_text(strip=True) if item.select_one("._89yzn") else "N/A"
        location = item.select_one(".tjgMj").get_text(strip=True) if item.select_one(".tjgMj") else "N/A"
        link = item.find("a")["href"] if item.find("a") else "N/A"
        
        results.append([title, price, location, f"https://www.olx.in{link}"])

    # Save to CSV
    with open("olx_car_covers.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Price", "Location", "Link"])
        writer.writerows(results)
    
    print("✅ Saved results to olx_car_covers.csv")

if __name__ == "__main__":
    scrape_olx()