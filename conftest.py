
import base64
import pytest
import pytest_html
import logging

from pathlib import Path
from datetime import datetime

from selenium import webdriver
from selenium.common.exceptions import WebDriverException


# Configurar logger del framework
logger = logging.getLogger("framework")


@pytest.fixture
def driver(request):
    """
    Inicializa Chrome para cada prueba y lo cierra al finalizar.
    """

    logger.info("Iniciando navegador para: %s", request.node.name)

    navegador = webdriver.Chrome()
    navegador.maximize_window()

    request.node.driver = navegador

    yield navegador

    try:
        navegador.quit()
        logger.info(
            "Navegador cerrado correctamente para: %s",
            request.node.name
        )

    except WebDriverException:
        logger.warning(
            "El navegador ya estaba cerrado o desconectado."
        )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Guarda una captura cuando falla una prueba
    y la incorpora al reporte HTML.
    """

    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call":

        navegador = getattr(item, "driver", None)

        if reporte.failed:

            logger.error("Prueba fallida: %s", item.nodeid)

            if navegador:

                carpeta = Path(__file__).parent / "screenshots"
                carpeta.mkdir(parents=True, exist_ok=True)

                fecha = datetime.now().strftime("%Y%m%d_%H%M%S")

                nombre_test = (
                    item.name
                    .replace("[", "_")
                    .replace("]", "")
                )

                nombre_archivo = f"{nombre_test}_{fecha}.png"
                ruta_captura = carpeta / nombre_archivo

                try:
                    navegador.save_screenshot(str(ruta_captura))

                    logger.info(
                        "Captura guardada: %s",
                        ruta_captura
                    )
                    # Incorporar captura directamente al reporte HTML
                    reporte.extras = getattr(reporte, "extras", [])

                    with open(ruta_captura, "rb") as imagen:
                        imagen_codificada = base64.b64encode(
                            imagen.read()
                        ).decode("ascii")

                    html_captura = f"""
                    <div>
                        <h3>Captura de pantalla del error</h3>
                        <img
                            src="data:image/png;base64,{imagen_codificada}"
                            alt="Captura del error"
                            style="max-width: 100%; height: auto;"
                        >
                    </div>
                    """

                    reporte.extras.append(
                        pytest_html.extras.html(html_captura)
                    )

                    logger.info("Captura incorporada al reporte HTML.")

                    # Leer y codificar la imagen para incrustarla en el HTML
                    with open(ruta_captura, "rb") as imagen:
                        imagen_codificada = base64.b64encode(
                           imagen.read()
                        ).decode("ascii")

                    reporte.extras.append(
                        pytest_html.extras.image(
                            imagen_codificada,
                            mime_type="image/png",
                            name="Captura del error"
                        )
                    )


                    logger.info(
                        "Captura incorporada al reporte HTML."
                    )

                except (WebDriverException, OSError) as error:
                    logger.warning(
                        "No se pudo procesar la captura: %s",
                        error
                    )

        else:
            logger.info("Prueba aprobada: %s", item.nodeid)

