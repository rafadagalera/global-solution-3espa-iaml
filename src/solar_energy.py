"""Conversão de irradiância (kWh/m²/dia) em geração estimada de um sistema FV."""
from src import config


def daily_generation_kwh(irradiancia_kwh_m2_dia,
                          area_m2=None, eficiencia=None, performance_ratio=None):
    """E = H * A * eficiência * PR (geração diária em kWh)."""
    if irradiancia_kwh_m2_dia < 0:
        raise ValueError("Irradiância não pode ser negativa")
    area = area_m2 if area_m2 is not None else config.FV_AREA_M2
    ef = eficiencia if eficiencia is not None else config.FV_EFICIENCIA
    pr = performance_ratio if performance_ratio is not None else config.FV_PERFORMANCE_RATIO
    return irradiancia_kwh_m2_dia * area * ef * pr


def annual_generation_kwh(irradiancia_media_kwh_m2_dia, **kwargs):
    return daily_generation_kwh(irradiancia_media_kwh_m2_dia, **kwargs) * 365
