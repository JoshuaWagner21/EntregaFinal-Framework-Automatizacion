
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def completar_datos_personales(self, nombre, apellido, codigo_postal):
        campo_nombre = self.wait.until(
            EC.visibility_of_element_located((By.ID, "first-name"))
        )
        campo_apellido = self.wait.until(
            EC.visibility_of_element_located((By.ID, "last-name"))
        )
        campo_codigo = self.wait.until(
            EC.visibility_of_element_located((By.ID, "postal-code"))
        )

        campo_nombre.clear()
        campo_apellido.clear()
        campo_codigo.clear()

        campo_nombre.send_keys(nombre)
        campo_apellido.send_keys(apellido)
        campo_codigo.send_keys(codigo_postal)

    def continuar(self):
        boton = self.wait.until(
            EC.element_to_be_clickable((By.ID, "continue"))
        )
        boton.click()

    def obtener_mensaje_error(self):
        mensaje = self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[data-test='error']")
            )
        )
        return mensaje.text

    def finalizar_compra(self):
        boton = self.wait.until(
            EC.element_to_be_clickable((By.ID, "finish"))
        )
        boton.click()

    def obtener_mensaje_confirmacion(self):
        mensaje = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "complete-header")
            )
        )
        return mensaje.text

    def obtener_nombre_producto_resumen(self):
        producto = self.wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "cart_item"))
        )
        return producto.find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).text


