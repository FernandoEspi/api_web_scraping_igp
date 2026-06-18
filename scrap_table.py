import json
import requests
import boto3
from bs4 import BeautifulSoup

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('TablaWebScrapping')

def lambda_handler(event, context):

    url = "https://ultimosismo.igp.gob.pe/productos/reportes-sismicos"

    response = requests.get(url)

    if response.status_code != 200:
        return {
            "statusCode": 500,
            "body": json.dumps("No se pudo acceder a la web")
        }

    soup = BeautifulSoup(response.text, "html.parser")

    filas = soup.find_all("tr")

    contador = 0

    for fila in filas:

        columnas = fila.find_all("td")

        if len(columnas) > 0:

            item = {
                "id": str(contador),
                "contenido": fila.get_text(" ", strip=True)
            }

            table.put_item(Item=item)

            contador += 1

            if contador >= 10:
                break

    return {
        "statusCode": 200,
        "body": json.dumps({
            "mensaje": "Datos almacenados",
            "registros": contador
        })
    }