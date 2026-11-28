
import csv
import pytest
from pathlib import Path

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage


# Ruta del archivo CSV
ruta_csv = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "credenciales.csv"
)


# Leer los datos de prueba
with open(ruta_csv, mode="r", encoding="utf-8") as archivo:
    datos = list(csv.DictReader(archivo))


# Ejecutar una prueba por cada conjunto de credenciales
@pytest.mark.parametrize(
    "datos_login",
    datos,
    ids=[
        "login_valido",
        "usuario_invalido",
        "password_incorrecta"
    ]
)
def test_login_parametrizado(driver, datos_login):

    login = LoginPage(driver)

    # Abrir la página de inicio
    login.abrir_pagina()

    # Ingresar las credenciales del CSV
    login.iniciar_sesion(
        datos_login["username"],
        datos_login["password"]
    )

    # Validar el resultado esperado
    if datos_login["expected_result"] == "success":

        WebDriverWait(driver, 10).until(
            EC.url_contains("/inventory.html")
        )

        assert driver.current_url.endswith("/inventory.html")

        assert login.obtener_titulo() == "Products"

        print("\nLogin exitoso: prueba aprobada")

    else:

        mensaje = login.obtener_mensaje_error()

        assert "Username and password do not match" in mensaje

        print("\nLogin rechazado correctamente")
        print(f"Mensaje: {mensaje}")
