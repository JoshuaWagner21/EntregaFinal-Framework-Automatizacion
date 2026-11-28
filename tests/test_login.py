
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage


def test_login_exitoso(driver):

    login = LoginPage(driver)

    # 1. Abrir la página de login
    login.abrir_pagina()

    # 2. Ingresar las credenciales
    login.iniciar_sesion("standard_user", "secret_sauce")

    # 3. Esperar a que aparezca el inventario
    WebDriverWait(driver, 10).until(
        EC.url_contains("/inventory.html")
    )

    # 4. Validar la URL
    assert driver.current_url.endswith("/inventory.html")

    # 5. Validar el título Products
    assert login.obtener_titulo() == "Products"

    print("Login exitoso: prueba aprobada")
