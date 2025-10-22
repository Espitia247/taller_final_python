"""
Pruebas unitarias para las funciones de cálculo e interpretación de IMC.
"""

import pytest

from ejercicio_1 import calcular_imc, interpretar_imc


def test_calcular_imc_normal():
    """Prueba el cálculo de IMC para un caso estándar."""
    assert calcular_imc(70, 1.75) == pytest.approx(22.86, 0.01)


def test_calcular_imc_limites():
    """Prueba el cálculo de IMC con valores diferentes."""
    assert calcular_imc(50, 1.60) == pytest.approx(19.53, 0.01)


def test_calcular_imc_error_altura_cero():
    """Prueba que se lanza un error si la altura es cero."""
    with pytest.raises(ValueError):
        calcular_imc(70, 0)


def test_calcular_imc_error_peso_negativo():
    """Prueba que se lanza un error si el peso es negativo."""
    with pytest.raises(ValueError):
        calcular_imc(-70, 1.75)


def test_interpretar_imc_bajo_peso():
    """Prueba la categoría 'Bajo peso'."""
    assert interpretar_imc(18.4) == "Bajo peso"


def test_interpretar_imc_peso_normal():
    """Prueba la categoría 'Peso normal' (límite inferior)."""
    assert interpretar_imc(18.5) == "Peso normal"
    assert interpretar_imc(24.9) == "Peso normal"


def test_interpretar_imc_sobrepeso():
    """Prueba la categoría 'Sobrepeso' (límite inferior)."""
    assert interpretar_imc(25.0) == "Sobrepeso"
    assert interpretar_imc(29.9) == "Sobrepeso"


def test_interpretar_imc_obesidad():
    """Prueba la categoría 'Obesidad' (límite inferior)."""
    assert interpretar_imc(30.0) == "Obesidad"
