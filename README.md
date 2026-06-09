# Global Solution — Potencial de Energia Solar das Regiões do Brasil (NASA POWER)

Análise de IA/ML sobre irradiância solar e potencial fotovoltaico de 15 cidades
brasileiras (3 por macrorregião), com dados da NASA POWER.

## Reprodução

1. `python3 -m venv .venv && . .venv/bin/activate`
2. `pip install -r requirements.txt`
3. Baixar dados: `python -m src.download_data` (gera `data/raw/*.csv`)
4. Rodar testes: `pytest -v`
5. Abrir o notebook: `jupyter notebook notebooks/analise_solar_brasil.ipynb`

## Estrutura
- `src/` — config, download, features, geração FV (testável com pytest)
- `data/raw/` — CSVs baixados da API NASA POWER
- `notebooks/` — análise principal
- `report/` — relatório explicativo

## Fonte dos dados
NASA POWER (https://power.larc.nasa.gov) — API daily/point, comunidade RE.

## Integrantes:

- Iago Diniz rm: 553776
- Lucas rm:554070
- Enzzo Monteiro rm: 552616
- Rafael Nascimento rm: 553117