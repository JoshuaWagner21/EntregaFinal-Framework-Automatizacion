# Framework de Automatización de Pruebas - SauceDemo

## 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de un framework de automatización de pruebas funcionales para la aplicación web [SauceDemo](https://www.saucedemo.com/).

El framework está desarrollado en Python y utiliza Pytest, Selenium WebDriver y Requests para automatizar pruebas de interfaz de usuario (UI) y pruebas de API.

Se aplica el patrón de diseño **Page Object Model (POM)** para separar las acciones de cada página de la lógica de los casos de prueba, facilitando el mantenimiento, la reutilización y la escalabilidad del código.

## 2. Objetivos

- Automatizar los principales flujos funcionales de SauceDemo.
- Validar el inicio de sesión con credenciales válidas e inválidas.
- Verificar la navegación del catálogo y la gestión del carrito.
- Automatizar el proceso completo de compra (checkout).
- Realizar pruebas de API mediante Requests.
- Implementar pruebas parametrizadas utilizando datos externos en CSV.
- Generar reportes HTML automáticamente.
- Registrar eventos mediante logging.
- Guardar capturas de pantalla automáticamente cuando una prueba de UI falla.

## 3. Tecnologías utilizadas

- **Python 3.12:** lenguaje de programación.
- **Pytest:** ejecución y organización de pruebas.
- **Selenium WebDriver:** automatización de pruebas de interfaz.
- **Requests:** ejecución de pruebas de API.
- **pytest-html:** generación de reportes HTML.
- **Google Chrome:** navegador utilizado para las pruebas.
- **Page Object Model (POM):** patrón de diseño.
- **CSV:** almacenamiento externo de datos de prueba.
- **Logging:** registro de eventos.
- **Git y GitHub:** control de versiones y alojamiento del proyecto.
- **Visual Studio Code:** entorno de desarrollo.

## 4. Estructura del proyecto

```text
EntregaFinal-Framework-Automatizacion/
│
├── data/
│   └── credenciales.csv
│
├── logs/                  # Generado durante la ejecución
│   └── pytest.log
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── reports/               # Generado durante la ejecución
│   └── reporte.html
│
├── screenshots/
│   └── capturas generadas automáticamente
│
├── tests/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── test_api.py
│   │
│   ├── test_login.py
│   ├── test_catalogo.py
│   ├── test_carrito.py
│   ├── test_checkout.py
│   └── test_login_negativo.py
│
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

**Nota:** las carpetas `logs/` y `reports/` contienen archivos generados durante la ejecución. Los reportes HTML y logs están excluidos del control de versiones mediante `.gitignore`.

## 5. Instalación y configuración

### 5.1. Clonar el repositorio

```bash
git clone https://github.com/JoshuaWagner21/EntregaFinal-Framework-Automatizacion.git
```

### 5.2. Ingresar al proyecto

```bash
cd EntregaFinal-Framework-Automatizacion
```

### 5.3. Crear un entorno virtual

```powershell
python -m venv .venv
```

### 5.4. Activar el entorno virtual

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5.5. Instalar las dependencias

```powershell
pip install -r requirements.txt
```

Se necesita tener Google Chrome instalado para ejecutar las pruebas de interfaz de usuario.

## 6. Ejecución de las pruebas

Para ejecutar todos los casos automatizados:

```powershell
pytest
```

Para obtener información detallada durante la ejecución:

```powershell
pytest -v -s
```

Para ejecutar únicamente las pruebas de interfaz de usuario:

```powershell
pytest tests/test_login.py tests/test_catalogo.py tests/test_carrito.py tests/test_checkout.py tests/test_login_negativo.py -v
```

Para ejecutar únicamente las pruebas de API:

```powershell
pytest tests/api/ -v
```

## 7. Casos de prueba implementados

### 7.1. Pruebas de interfaz de usuario (UI)

| Módulo | Validación |
|---|---|
| Login | Inicio de sesión exitoso con credenciales válidas. |
| Catálogo | Visualización de productos, nombres y precios. |
| Carrito | Agregado de productos y actualización del contador. |
| Checkout | Completar el proceso de compra y verificar la confirmación. |
| Login parametrizado | Validación de credenciales válidas e inválidas mediante CSV. |

### 7.2. Pruebas de API

Se utiliza la API de prueba [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

Los casos implementados son:

| Método HTTP | Validación |
|---|---|
| GET | Obtener un recurso existente y verificar su contenido. |
| GET | Consultar un recurso inexistente y verificar el código 404. |
| POST | Enviar información y verificar la respuesta de creación. |
| DELETE | Enviar una solicitud de eliminación y verificar la respuesta. |

**Nota:** JSONPlaceholder simula las operaciones de escritura. Las solicitudes POST y DELETE no modifican permanentemente los datos del servidor.

## 8. Patrón Page Object Model (POM)

El proyecto implementa Page Object Model para organizar las interacciones con la aplicación.

Cada clase representa una página o sección funcional:

- `login_page.py`: acciones relacionadas con el inicio de sesión.
- `inventory_page.py`: navegación y selección de productos.
- `cart_page.py`: gestión y verificación del carrito.
- `checkout_page.py`: carga de datos y finalización de la compra.

Los casos de prueba utilizan estos objetos para ejecutar acciones y verificar los resultados esperados.

## 9. Pruebas parametrizadas y datos externos

Se utiliza el archivo:

```text
data/credenciales.csv
```

Este archivo contiene diferentes combinaciones de usuario y contraseña para validar escenarios positivos y negativos.

Pytest utiliza parametrización para ejecutar el mismo caso de prueba con distintos datos de entrada.

## 10. Reportes HTML

El framework utiliza `pytest-html` para generar automáticamente un reporte de ejecución.

Ubicación:

```text
reports/reporte.html
```

El reporte contiene:

- Casos de prueba ejecutados.
- Resultados aprobados y fallidos.
- Duración de ejecución.
- Información del entorno.
- Detalles de errores.
- Capturas de pantalla asociadas a pruebas fallidas.

Para abrir el reporte desde PowerShell:

```powershell
start reports/reporte.html
```

## 11. Capturas automáticas de pantalla

El archivo `conftest.py` implementa un hook de Pytest que detecta los fallos durante la ejecución de las pruebas de UI.

Cuando ocurre un fallo:

1. Se captura automáticamente la pantalla del navegador.
2. Se guarda la imagen en la carpeta `screenshots/`.
3. El nombre del archivo incluye el nombre del test y la fecha y hora.
4. La imagen se incorpora al reporte HTML para facilitar el análisis del error.

## 12. Sistema de logging

El framework utiliza el módulo `logging` de Python para registrar información sobre la ejecución.

Los registros se almacenan en:

```text
logs/pytest.log
```

Se registran eventos como:

- Inicio y cierre del navegador.
- Pruebas aprobadas.
- Pruebas fallidas.
- Generación de capturas de pantalla.
- Información relevante durante la ejecución.

## 13. Configuración de Pytest

La configuración general se encuentra en `pytest.ini`.

Se establece:

- Directorio de descubrimiento de pruebas: `tests/`.
- Convención de nombres: `test_*.py`.
- Generación automática del reporte HTML.
- Registro de eventos en consola y archivo de log.

## 14. Resultado de ejecución

En la última ejecución completa del framework se obtuvieron los siguientes resultados:

- **Total de pruebas:** 11.
- **Pruebas aprobadas:** 11.
- **Pruebas fallidas:** 0.
- **Tiempo de ejecución:** 59.14 segundos.

```text
======================= 11 passed in 59.14s =======================
```

## 15. Autor y repositorio

Proyecto desarrollado como Trabajo Final Integrador del curso de Framework de Automatización de Pruebas.

**Repositorio GitHub:**

https://github.com/JoshuaWagner21/EntregaFinal-Framework-Automatizacion
