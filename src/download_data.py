"""Baixa séries diárias da API NASA POWER (daily/point) para cada cidade."""
import os
import time
import pandas as pd
import requests

from src import config

BASE_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"


def build_url(city):
    params = ",".join(config.PARAMETERS)
    return (
        f"{BASE_URL}?parameters={params}"
        f"&community={config.COMMUNITY}"
        f"&longitude={city['lon']}&latitude={city['lat']}"
        f"&start={config.START_DATE}&end={config.END_DATE}"
        f"&format=JSON"
    )


def parse_response(payload):
    params = payload["properties"]["parameter"]
    df = pd.DataFrame(params)
    df.index = pd.to_datetime(df.index, format="%Y%m%d")
    df = df.reset_index().rename(columns={"index": "date"})
    df = df.replace(-999.0, pd.NA)
    for col in config.PARAMETERS:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def fetch_city(city, retries=3, backoff=5):
    url = build_url(city)
    for attempt in range(1, retries + 1):
        try:
            resp = requests.get(url, timeout=60)
            resp.raise_for_status()
            return parse_response(resp.json())
        except (requests.RequestException, ValueError) as e:
            if attempt == retries:
                raise
            print(f"  tentativa {attempt} falhou ({e}); aguardando {backoff}s...")
            time.sleep(backoff)


def slug(city):
    return city["nome"].lower().replace(" ", "_").replace("ã", "a").replace("á", "a").replace("é", "e")


def main():
    os.makedirs(config.RAW_DIR, exist_ok=True)
    for city in config.CITIES:
        out = os.path.join(config.RAW_DIR, f"{slug(city)}.csv")
        if os.path.exists(out):
            print(f"[skip] {city['nome']} já existe")
            continue
        print(f"[baixando] {city['nome']} ({city['regiao']})...")
        df = fetch_city(city)
        df.insert(1, "cidade", city["nome"])
        df.insert(2, "uf", city["uf"])
        df.insert(3, "regiao", city["regiao"])
        df.to_csv(out, index=False)
        print(f"  salvo {len(df)} linhas em {out}")


if __name__ == "__main__":
    main()
