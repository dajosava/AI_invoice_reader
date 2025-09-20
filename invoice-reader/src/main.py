# invoice-reader/invoice-reader/src/main.py

import os
import sys
from google_ai_sdk import GoogleAISDK
from utils import setup_logging

def procesar_factura(file_path):
    from pdf_reader import PdfReader
    from xml_reader import XmlReader
    from google_ai_sdk import GoogleAISDK
    import os

    if file_path.lower().endswith('.pdf'):
        reader = PdfReader(file_path)
        content = reader.read_pdf()
        data = reader.extract_data(content)
    elif file_path.lower().endswith('.xml'):
        reader = XmlReader(file_path)
        content = reader.read_xml()
        data = reader.extract_data(content)
    else:
        return None

    pregunta = "lista de productos, cantidades, precios, codigos"
    google_ai_sdk = GoogleAISDK(os.getenv("GOOGLE_API_KEY"))
    respuesta = google_ai_sdk.analyze_text(f"{data}\nPregunta: {pregunta}")
    return respuesta

def main():
    setup_logging()
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        file_path = input("Ingrese la ruta del archivo PDF o XML: ").strip()

    respuesta = procesar_factura(file_path)
    if respuesta is not None:
        print("Respuesta:", respuesta)
    else:
        print("Archivo no soportado. Debe ser PDF o XML.")

if __name__ == "__main__":
    main()