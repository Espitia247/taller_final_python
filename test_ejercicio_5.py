"""
Pruebas unitarias para las funciones de cálculo de IVA (scope global).
"""

import pytest

import ejercicio_5


@pytest.fixture(autouse=True)
def resetear_tasa_global():
    """
    Fixture de Pytest para resetear la tasa de IVA global.

    Se ejecuta automáticamente ('autouse=True') después de *cada*
    test, asegurando que TASA_IVA vuelva a su valor original (0.19)
    y que los tests no interfieran entre sí.
    """
    # 'yield' pausa la fixture, ejecuta el test, y luego
    # continúa con el código de limpieza (teardown).
    yield

    # --- Código de limpieza (Teardown) ---
    # Reseteamos la variable global a su estado original
    ejercicio_5.TASA_IVA = 0.19


def test_calcular_iva_tasa_default():
    """
    Prueba el cálculo de IVA con la tasa global por defecto (0.19).
    """
    assert ejercicio_5.TASA_IVA == 0.19
    assert ejercicio_5.calcular_iva(100.0) == 19.0
    assert ejercicio_5.calcular_iva(200.0) == 38.0


def test_actualizar_tasa_iva():
    """
    Prueba que la función 'actualizar_tasa_iva' modifica
    correctamente la variable global.
    """
    # Estado inicial
    assert ejercicio_5.TASA_IVA == 0.19

    # Acción: Modificar la variable global
    ejercicio_5.actualizar_tasa_iva(0.25)  # 25%

    # Verificación
    assert ejercicio_5.TASA_IVA == 0.25


def test_calcular_iva_despues_de_actualizar():
    """
    Prueba que 'calcular_iva' usa el nuevo valor global
    después de que ha sido modificado.
    """
    # Acción: Modificar
    ejercicio_5.actualizar_tasa_iva(0.10)  # 10%

    # Verificación
    assert ejercicio_5.TASA_IVA == 0.10
    assert ejercicio_5.calcular_iva(100.0) == 10.0


def test_independencia_de_pruebas():
    """
    Esta prueba verifica que la fixture 'resetear_tasa_global'
    funcionó, y que la tasa volvió a ser 0.19 después de que
    los tests anteriores la modificaron.
    """
    assert ejercicio_5.TASA_IVA == 0.19
