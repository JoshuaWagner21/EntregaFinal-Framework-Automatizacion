
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_agregar_producto_carrito(driver):

    # 1. Iniciar sesión
    login = LoginPage(driver)
    login.abrir_pagina()
    login.iniciar_sesion("standard_user", "secret_sauce")

    # 2. Esperar a que cargue el catálogo
    WebDriverWait(driver, 10).until(
        EC.url_contains("/inventory.html")
    )

    # 3. Crear el objeto de inventario
    inventario = InventoryPage(driver)

    # 4. Obtener el nombre del primer producto
    nombre = inventario.obtener_nombre_primer_producto()

    # 5. Agregar el producto al carrito
    inventario.agregar_primer_producto_al_carrito()

    # 6. Verificar el contador del carrito
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            ( "class name", "shopping_cart_badge"),
            "1"
        )
    )

    contador = inventario.obtener_contador_carrito()
    assert contador == "1"

    # 7. Ir al carrito
    inventario.ir_al_carrito()

    WebDriverWait(driver, 10).until(
        EC.url_contains("/cart.html")
    )

    # 8. Verificar que el producto esté en el carrito
    carrito = CartPage(driver)

    assert carrito.verificar_producto(nombre)

    nombre_carrito = carrito.obtener_nombre_primer_producto()

    assert nombre_carrito == nombre

    print(f"\nProducto agregado: {nombre}")
    print(f"Contador del carrito: {contador}")
    print("Producto verificado correctamente")
