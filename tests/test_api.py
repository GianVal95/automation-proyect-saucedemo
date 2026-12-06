
import pytest
import requests


def test_obtener_usuario(base_url,headers):
    url = f"{base_url}/users/2"

    response = requests.get(url,headers=headers)

    codigo = response.status_code
    assert codigo == 200
   
    #Nivel 2: Headers
    assert "application/json" in response.headers["Content-Type"]

    #Nivel 3: Estructura
    data = response.json()

    assert isinstance(data,dict) #validar que el contenido sea un diccionario
    assert "data" in data
    assert isinstance(data["data"],dict)

    assert "id" in data["data"]
    assert "email" in data["data"]
    assert "first_name" in data["data"]
    assert "last name" in data["data"]

    #Nivel 4:Contenido

    assert data["data"]["id"] == 2
    assert data["data"]["email"] == ""

    #Nivel 5: Tiempo de Respuesta
    assert response.elapsed.total_seconds() < 2

def test_crear_usuario(base_url,headers):
    url = f"{base_url}/users/2"
    
    usuario = {
        
        "email":"jose.montezuma@bue.edu.ar",
        "first_name":"Jose",
        "last_name":"Montezuma",
        "job":"instructor"

    }

    response = requests.post(url,headers=headers,json=usuario)

def test_eliminar_usuario(base_url,headers):
    url = f"{base_url}/users/2"

    response = requests.delete(url,headers=headers)
    assert response.status_code == 204 #Nivel 1 Status Code
    assert "Content-Type" not in response.headers #Nivel 2 Headers
    assert response.content == b"" #Nivel 3 y 4 Estructura y Contenido
    assert response.elapsed.total_seconds() < 2 #Nivel 5 Tiempo de respuesta




    
          






     