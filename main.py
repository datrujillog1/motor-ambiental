
# MOTOR AMBIENTAL
# Archivo principal

from pathlib import Path

from Funciones_Metadatos import extraer_metadatos
from Parser_Estructura import extraer_estructura_articulos
from Funciones_Digitalización import leer_pdf, guardar_texto

from Exportar_Excel import exportar_excel

# IMPORTAR AQUI leer_pdf y guardar_texto
# desde los archivos actuales donde quedaron esas funciones.


# Directorio donde se encuentra el programa
BASE_DIR = Path(__file__).resolve().parent


# Ubicación del archivo PDF a procesar
PDF_PATH = (
    BASE_DIR
    / "Datos_Pruebas"
    / "resolucion_prueba.pdf"
)


# Ubicación del archivo TXT donde se guardará el texto extraído
TXT_PATH = (
    BASE_DIR
    / "Datos_Pruebas"
    / "resolucion_prueba.txt"
)


def ejecutar_motor():

    print("\nINICIANDO MOTOR AMBIENTAL")
    print("----------------------------")

    # 1. Lectura del documento PDF
    print("\nLeyendo documento PDF...")

    total_paginas, paginas = leer_pdf(PDF_PATH)

    print("Documento leído correctamente.")
    print(f"Total de páginas: {total_paginas}")

    # 2. Guardar texto extraído
    print("\nGuardando texto extraído...")

    guardar_texto(paginas, TXT_PATH)

    texto_extraido = TXT_PATH.read_text(encoding="utf-8")

    print("\nTEXTO GUARDADO CORRECTAMENTE EN:", TXT_PATH)
    print("----------------------------")

    # 3. Extracción de metadatos
    print("\nExtrayendo metadatos del documento...")

    metadatos = extraer_metadatos(texto_extraido)

    print("\nMetadatos extraídos:")
    print("----------------------------")
    print("Autoridad:", metadatos["autoridad_ambiental"])
    print("Acto Administrativo:", metadatos["acto_administrativo"])
    print("Fecha:", metadatos["fecha_expedicion"])

    print("----------------------------")

    # 4. Extracción de estructura normativa
    print("\nExtrayendo estructura de artículos...")

    estructura = extraer_estructura_articulos(texto_extraido)

    print("\nEstructura extraída:")
    print("----------------------------")

    for fila in estructura:
        print(fila)

    print(f"\nTotal de registros: {len(estructura)}")

    print("\nPROCESO FINALIZADO")
    print("----------------------------")

    print("\nExportando información a Excel...")

    EXCEL_PATH = (
        BASE_DIR
        / "Resultados"
        / "Estructura_Extraida.xlsx"
    )

    exportar_excel(
        metadatos,
        estructura,
        EXCEL_PATH
    )

if __name__ == "__main__":
    ejecutar_motor()
