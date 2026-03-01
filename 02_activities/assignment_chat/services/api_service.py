import requests

def get_fx_rate():

    url = "https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?recent=1"

    response = requests.get(url)

    data = response.json()

    rate = data["observations"][0]["FXUSDCAD"]["v"]

    return (
        f"The most recent USD/CAD exchange rate is {rate}. "
        "Significant movements in FX levels may affect "
        "credit exposure for internationally sensitive portfolios."
    )