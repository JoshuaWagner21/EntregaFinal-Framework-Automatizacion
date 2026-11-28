
import requests


BASE_URL = "https://jsonplaceholder.typicode.com"


def test_obtener_post_existente():
    """Verifica que se pueda consultar un post existente."""

    response = requests.get(
        f"{BASE_URL}/posts/1",
        timeout=10
    )

    assert response.status_code == 200

    datos = response.json()

    # Validar estructura JSON
    assert "userId" in datos
    assert "id" in datos
    assert "title" in datos
    assert "body" in datos

    # Validar contenido
    assert datos["id"] == 1
    assert datos["userId"] == 1
    assert datos["title"] != ""
    assert datos["body"] != ""

    print("\nGET exitoso: post obtenido correctamente")


def test_obtener_post_inexistente():
    """Verifica la respuesta de error al consultar un post inexistente."""

    response = requests.get(
        f"{BASE_URL}/posts/9999",
        timeout=10
    )

    assert response.status_code == 404
    assert response.json() == {}

    print("\nGET 404: recurso inexistente verificado")


def test_crear_post():
    """Verifica la creación de un post mediante POST."""

    datos_nuevos = {
        "title": "Prueba automatizada QA",
        "body": "Creacion de recurso mediante Requests y Pytest",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=datos_nuevos,
        timeout=10
    )

    assert response.status_code == 201

    datos_respuesta = response.json()

    # Validar que la respuesta contenga los datos enviados
    assert datos_respuesta["title"] == datos_nuevos["title"]
    assert datos_respuesta["body"] == datos_nuevos["body"]
    assert datos_respuesta["userId"] == datos_nuevos["userId"]

    # Validar que la API haya devuelto un ID
    assert "id" in datos_respuesta
    assert datos_respuesta["id"] > 0

    print("\nPOST exitoso: recurso creado correctamente")


def test_eliminar_post():
    """Verifica la eliminación de un post mediante DELETE."""

    response = requests.delete(
        f"{BASE_URL}/posts/1",
        timeout=10
    )

    assert response.status_code == 200
    assert response.json() == {}

    print("\nDELETE exitoso: solicitud de eliminación verificada")
