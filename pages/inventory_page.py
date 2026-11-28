
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self):
        titulo = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "title")
            )
        )
        return titulo.text

    def obtener_productos(self):
        productos = self.wait.until(
            EC.visibility_of_all_elements_located(
                (By.CLASS_NAME, "inventory_item")
            )
        )
        return productos

    def obtener_nombre_primer_producto(self):
        producto = self.obtener_productos()[0]
        return producto.find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).text

    def obtener_precio_primer_producto(self):
        producto = self.obtener_productos()[0]
        return producto.find_element(
            By.CLASS_NAME, "inventory_item_price"
        ).text

    def agregar_primer_producto_al_carrito(self):
        producto = self.obtener_productos()[0]
        boton = producto.find_element(
            By.CSS_SELECTOR, "button"
        )
        boton.click()

    def obtener_contador_carrito(self):
        elementos = self.driver.find_elements(
            By.CLASS_NAME, "shopping_cart_badge"
        )

        if elementos:
            return elementos[0].text

        return "0"

    def ir_al_carrito(self):
        self.driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()
        
    def verificar_menu_visible(self):
        menu = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "react-burger-menu-btn")
            )
        )
        return menu.is_displayed()

    def verificar_filtro_visible(self):
        filtro = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "product_sort_container")
            )
        )
        return filtro.is_displayed()

