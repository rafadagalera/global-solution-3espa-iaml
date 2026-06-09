"""Consolidação de CSVs brutos, limpeza e engenharia de atributos."""
import glob
import os
import numpy as np
import pandas as pd

from src import config


def load_all_raw(raw_dir=None):
    raw_dir = raw_dir or config.RAW_DIR
    paths = sorted(glob.glob(os.path.join(raw_dir, "*.csv")))
    frames = [pd.read_csv(p, parse_dates=["date"]) for p in paths]
    return pd.concat(frames, ignore_index=True)


def clean(df, target="ALLSKY_SFC_SW_DWN"):
    out = df.copy()
    out = out.dropna(subset=[target])
    return out.reset_index(drop=True)


def add_time_features(df):
    out = df.copy()
    out["ano"] = out["date"].dt.year
    out["mes"] = out["date"].dt.month
    out["dia_do_ano"] = out["date"].dt.dayofyear
    out["mes_sin"] = np.sin(2 * np.pi * out["mes"] / 12)
    out["mes_cos"] = np.cos(2 * np.pi * out["mes"] / 12)
    return out


def monthly_profile(df, value="ALLSKY_SFC_SW_DWN"):
    """Matriz cidade x mês (1..12) com a média do valor."""
    out = df.copy()
    out["mes"] = out["date"].dt.month
    prof = out.groupby(["cidade", "mes"])[value].mean().unstack("mes")
    prof = prof.reindex(columns=range(1, 13))
    return prof


def build_processed(raw_dir=None, target="ALLSKY_SFC_SW_DWN"):
    df = load_all_raw(raw_dir)
    df = clean(df, target=target)
    df = add_time_features(df)
    return df


if __name__ == "__main__":
    os.makedirs(config.PROCESSED_DIR, exist_ok=True)
    df = build_processed()
    out = os.path.join(config.PROCESSED_DIR, "dataset.csv")
    df.to_csv(out, index=False)
    print(f"salvo {len(df)} linhas em {out}")
