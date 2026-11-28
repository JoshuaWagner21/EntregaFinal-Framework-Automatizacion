
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    URL = "https://www.saucedemo.com/"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir_pagina(self):
        self.driver.get(self.URL)

    def ingresar_credenciales(self, username, password):
        campo_usuario = self.wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        )
        campo_password = self.driver.find_element(By.ID, "password")

        campo_usuario.send_keys(username)
        campo_password.send_keys(password)

    def hacer_login(self):
        boton_login = self.driver.find_element(By.ID, "login-button")
        boton_login.click()

    def obtener_mensaje_error(self):
        mensaje = self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[data-test='error']")
            )
        )
        return mensaje.text

    def iniciar_sesion(self, username, password):
        self.ingresar_credenciales(username, password)
        self.hacer_login()
        
    def obtener_titulo(self):
        titulo = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "title")
            )
        )
        return titulo.text