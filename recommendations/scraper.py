import requests
from bs4 import BeautifulSoup
from .models import MandiPrice


def scrape_mandi_prices():

    url = "https://www.commodityonline.com/mandi-prices"  # example static table site

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    table = soup.find("table")

    if not table:
        print("No table found")
        return

    rows = table.find_all("tr")[1:]  # skip header

    for row in rows:
        cols = row.find_all("td")

        if len(cols) >= 6:
            crop = cols[0].text.strip()
            market = cols[1].text.strip()
            min_price = cols[2].text.strip()
            max_price = cols[3].text.strip()
            modal_price = cols[4].text.strip()
            date = cols[5].text.strip()

            if not MandiPrice.objects.filter(
                crop_name=crop,
                market_name=market,
                date=date
            ).exists():

                MandiPrice.objects.create(
                    crop_name=crop,
                    market_name=market,
                    min_price=min_price,
                    max_price=max_price,
                    modal_price=modal_price,
                    date=date
                )

    print("Mandi prices updated successfully")