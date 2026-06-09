import pandas as pd
import numpy as np
from src import features


def _df_exemplo():
    dates = pd.to_datetime(["2004-01-01", "2004-04-01", "2004-07-01"])
    return pd.DataFrame({
        "date": dates,
        "cidade": ["Manaus"] * 3,
        "regiao": ["Norte"] * 3,
        "ALLSKY_SFC_SW_DWN": [5.0, np.nan, 6.0],
        "T2M": [27.0, 28.0, 26.0],
    })


def test_add_time_features_cria_colunas_ciclicas():
    out = features.add_time_features(_df_exemplo())
    for col in ["ano", "mes", "dia_do_ano", "mes_sin", "mes_cos"]:
        assert col in out.columns
    assert out["mes_sin"].between(-1, 1).all()
    assert out["mes_cos"].between(-1, 1).all()


def test_clean_remove_linhas_sem_alvo():
    out = features.clean(_df_exemplo(), target="ALLSKY_SFC_SW_DWN")
    assert out["ALLSKY_SFC_SW_DWN"].notna().all()
    assert len(out) == 2


def test_monthly_profile_retorna_12_meses_por_cidade():
    dates = pd.date_range("2004-01-01", periods=365, freq="D")
    df = pd.DataFrame({
        "date": dates,
        "cidade": "Manaus",
        "regiao": "Norte",
        "ALLSKY_SFC_SW_DWN": np.linspace(4, 7, 365),
    })
    prof = features.monthly_profile(df, value="ALLSKY_SFC_SW_DWN")
    assert prof.shape == (1, 12)  # 1 city x 12 months
    assert prof.index.tolist() == ["Manaus"]
