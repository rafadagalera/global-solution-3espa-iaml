import json
from src import download_data, config


def test_build_url_contem_coordenadas_e_parametros():
    city = {"nome": "Manaus", "lat": -3.10, "lon": -60.02}
    url = download_data.build_url(city)
    assert "latitude=-3.1" in url
    assert "longitude=-60.02" in url
    assert "ALLSKY_SFC_SW_DWN" in url
    assert f"start={config.START_DATE}" in url
    assert f"end={config.END_DATE}" in url


def test_parse_response_vira_dataframe_com_data():
    payload = {
        "properties": {
            "parameter": {
                "ALLSKY_SFC_SW_DWN": {"20040101": 5.5, "20040102": 6.1},
                "T2M": {"20040101": 27.0, "20040102": 28.2},
            }
        }
    }
    df = download_data.parse_response(payload)
    assert list(df.columns[:1]) == ["date"]
    assert "ALLSKY_SFC_SW_DWN" in df.columns
    assert len(df) == 2
    assert str(df["date"].iloc[0].date()) == "2004-01-01"


def test_parse_response_trata_valor_faltante():
    payload = {"properties": {"parameter": {
        "ALLSKY_SFC_SW_DWN": {"20040101": -999.0, "20040102": 6.1}}}}
    df = download_data.parse_response(payload)
    assert df["ALLSKY_SFC_SW_DWN"].isna().iloc[0]
