

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_navegacion_catalogo(driver):

    # 1. Iniciar sesión
    login = LoginPage(driver)
    login.abrir_pagina()
    login.iniciar_sesion("standard_user", "secret_sauce")

    # 2. Esperar a que cargue el catálogo
    WebDriverWait(driver, 10).until(
        EC.url_contains("/inventory.html")
    )

    # 3. Crear el objeto de la página de inventario
    inventario = InventoryPage(driver)

    # 4. Validar el título Products
    assert inventario.obtener_titulo() == "Products"

    # 5. Verificar que haya productos visibles
    productos = inventario.obtener_productos()
    assert len(productos) >= 1

    # 6. Verificar el menú
    assert inventario.verificar_menu_visible()

    # 7. Verificar el filtro de ordenamiento
    assert inventario.verificar_filtro_visible()

    # 8. Obtener nombre y precio del primer producto
    nombre = inventario.obtener_nombre_primer_producto()
    precio = inventario.obtener_precio_primer_producto()

    print(f"\nPrimer producto: {nombre}")
    print(f"Precio: {precio}")
    print("Catálogo verificado correctamente")
