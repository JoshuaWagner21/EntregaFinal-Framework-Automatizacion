
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_productos_carrito(self):
        productos = self.wait.until(
            EC.visibility_of_all_elements_located(
                (By.CLASS_NAME, "cart_item")
            )
        )
        return productos

    def obtener_nombre_primer_producto(self):
        productos = self.obtener_productos_carrito()

        return productos[0].find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).text

    def verificar_producto(self, nombre_producto):
        productos = self.obtener_productos_carrito()

        nombres = [
            producto.find_element(
                By.CLASS_NAME, "inventory_item_name"
            ).text
            for producto in productos
        ]

        return nombre_producto in nombres

    def continuar_compra(self):
        boton = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "checkout")
            )
        )
        boton.click()
