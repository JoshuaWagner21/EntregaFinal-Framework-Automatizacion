

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_checkout_completo(driver):

    login = LoginPage(driver)
    login.abrir_pagina()
    login.iniciar_sesion("standard_user", "secret_sauce")

    WebDriverWait(driver, 15).until(
        EC.url_contains("/inventory.html")
    )

    inventario = InventoryPage(driver)

    nombre_producto = inventario.obtener_nombre_primer_producto()
    inventario.agregar_primer_producto_al_carrito()
    inventario.ir_al_carrito()

    WebDriverWait(driver, 15).until(
        EC.url_contains("/cart.html")
    )

    carrito = CartPage(driver)
    assert carrito.verificar_producto(nombre_producto)

    carrito.continuar_compra()

    WebDriverWait(driver, 15).until(
        EC.url_contains("/checkout-step-one.html")
    )

    checkout = CheckoutPage(driver)

    checkout.completar_datos_personales(
        "QA",
        "Automation",
        "1878"
    )

    # Comprobar que los campos recibieron los datos
    print("\n--- VERIFICACIÓN DE DATOS ---")

    print("Nombre:", driver.find_element(By.ID, "first-name").get_attribute("value"))
    print("Apellido:", driver.find_element(By.ID, "last-name").get_attribute("value"))
    print("Código postal:", driver.find_element(By.ID, "postal-code").get_attribute("value"))

    # Presionar Continue
    checkout.continuar()

    # Esperar a que la página procese la acción
    WebDriverWait(driver, 15).until(
        lambda d: (
            "/checkout-step-two.html" in d.current_url
            or len(d.find_elements(By.CSS_SELECTOR, "[data-test='error']")) > 0
        )
    )

    print("\n--- RESULTADO DEL CHECKOUT ---")
    print("URL actual:", driver.current_url)

    errores = driver.find_elements(
        By.CSS_SELECTOR, "[data-test='error']"
    )

    if errores:
        print("Mensaje de SauceDemo:", errores[0].text)

    assert "/checkout-step-two.html" in driver.current_url, (
        "No se pudo avanzar al resumen del checkout"
    )

    # Verificar producto
    nombre_resumen = checkout.obtener_nombre_producto_resumen()
    assert nombre_resumen == nombre_producto

    checkout.finalizar_compra()

    WebDriverWait(driver, 15).until(
        EC.url_contains("/checkout-complete.html")
    )

    confirmacion = checkout.obtener_mensaje_confirmacion()

    assert confirmacion == "Thank you for your order!"

    print("\nProducto comprado:", nombre_producto)
    print("Checkout completado correctamente")
