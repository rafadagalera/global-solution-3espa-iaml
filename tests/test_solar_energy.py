import pytest
from src import solar_energy, config


def test_geracao_diaria_formula():
    # E = H * A * eficiencia * PR
    h = 5.0
    esperado = h * config.FV_AREA_M2 * config.FV_EFICIENCIA * config.FV_PERFORMANCE_RATIO
    assert solar_energy.daily_generation_kwh(h) == pytest.approx(esperado)


def test_geracao_zero_para_irradiancia_zero():
    assert solar_energy.daily_generation_kwh(0.0) == 0.0


def test_geracao_anual_escala_por_365():
    h = 5.0
    diaria = solar_energy.daily_generation_kwh(h)
    assert solar_energy.annual_generation_kwh(h) == pytest.approx(diaria * 365)


def test_irradiancia_negativa_levanta_erro():
    with pytest.raises(ValueError):
        solar_energy.daily_generation_kwh(-1.0)
