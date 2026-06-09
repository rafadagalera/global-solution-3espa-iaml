from src import config


def test_15_cidades_e_5_regioes():
    assert len(config.CITIES) == 15
    regioes = {c["regiao"] for c in config.CITIES}
    assert regioes == {"Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"}
    # 3 cidades por região
    for r in regioes:
        assert sum(1 for c in config.CITIES if c["regiao"] == r) == 3


def test_cidades_tem_campos_obrigatorios():
    for c in config.CITIES:
        assert {"nome", "uf", "regiao", "lat", "lon"} <= set(c)
        assert -34 <= c["lat"] <= 6
        assert -74 <= c["lon"] <= -34


def test_parametros_e_periodo():
    assert "ALLSKY_SFC_SW_DWN" in config.PARAMETERS
    assert config.START_DATE == "20040101"
    assert config.END_DATE == "20231231"


def test_constantes_fv_validas():
    assert 0 < config.FV_EFICIENCIA < 1
    assert 0 < config.FV_PERFORMANCE_RATIO <= 1
    assert config.FV_AREA_M2 > 0
