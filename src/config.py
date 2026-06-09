"""Configuração central: cidades, variáveis NASA POWER, período e constantes FV."""

CITIES = [
    {"nome": "Manaus", "uf": "AM", "regiao": "Norte", "lat": -3.10, "lon": -60.02},
    {"nome": "Belém", "uf": "PA", "regiao": "Norte", "lat": -1.46, "lon": -48.50},
    {"nome": "Porto Velho", "uf": "RO", "regiao": "Norte", "lat": -8.76, "lon": -63.90},
    {"nome": "Petrolina", "uf": "PE", "regiao": "Nordeste", "lat": -9.39, "lon": -40.50},
    {"nome": "Fortaleza", "uf": "CE", "regiao": "Nordeste", "lat": -3.73, "lon": -38.52},
    {"nome": "Salvador", "uf": "BA", "regiao": "Nordeste", "lat": -12.97, "lon": -38.51},
    {"nome": "Brasília", "uf": "DF", "regiao": "Centro-Oeste", "lat": -15.78, "lon": -47.93},
    {"nome": "Cuiabá", "uf": "MT", "regiao": "Centro-Oeste", "lat": -15.60, "lon": -56.10},
    {"nome": "Campo Grande", "uf": "MS", "regiao": "Centro-Oeste", "lat": -20.44, "lon": -54.65},
    {"nome": "São Paulo", "uf": "SP", "regiao": "Sudeste", "lat": -23.55, "lon": -46.63},
    {"nome": "Rio de Janeiro", "uf": "RJ", "regiao": "Sudeste", "lat": -22.91, "lon": -43.20},
    {"nome": "Belo Horizonte", "uf": "MG", "regiao": "Sudeste", "lat": -19.92, "lon": -43.94},
    {"nome": "Porto Alegre", "uf": "RS", "regiao": "Sul", "lat": -30.03, "lon": -51.23},
    {"nome": "Curitiba", "uf": "PR", "regiao": "Sul", "lat": -25.43, "lon": -49.27},
    {"nome": "Florianópolis", "uf": "SC", "regiao": "Sul", "lat": -27.59, "lon": -48.55},
]

PARAMETERS = [
    "ALLSKY_SFC_SW_DWN",
    "CLRSKY_SFC_SW_DWN",
    "ALLSKY_KT",
    "T2M",
    "RH2M",
    "WS2M",
    "PRECTOTCORR",
    "CLOUD_AMT",
]

START_DATE = "20040101"
END_DATE = "20231231"
COMMUNITY = "RE"

FV_AREA_M2 = 10.0
FV_EFICIENCIA = 0.20
FV_PERFORMANCE_RATIO = 0.78

RAW_DIR = "data/raw"
PROCESSED_DIR = "data/processed"
