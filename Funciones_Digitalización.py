###Motor Ambiental

#Lector de PDF
import fitz
from pathlib import Path

def leer_pdf(ruta_pdf):

    """
    Abre un documento PDF y extrae el texto de cada página.

    Retorna:
        - Número total de páginas.
        - Texto extraído por página.
    """

    ruta = Path(ruta_pdf)
    if not ruta.exists():
        raise FileNotFoundError(f"El archivo {ruta_pdf} no existe.")

    documento = fitz.open(ruta_pdf)
    paginas = []

    for numero_paginas, pagina in enumerate(documento, start=1):
        texto = pagina.get_text()
        paginas.append({"pagina": numero_paginas, "texto": texto})

    total_paginas = len(documento)
    documento.close()
    return total_paginas, paginas

def guardar_texto(paginas, ruta_salida):

    """
    Guarda el texto extraído en un archivo TXT.
    Conserva la separación por páginas.
    """

    ruta_salida = Path(ruta_salida)
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta_salida, 'w', encoding='utf-8') as archivo:
        for pagina in paginas:
            archivo.write(f"Página {pagina['pagina']}:\n")
            archivo.write(pagina['texto'])
            archivo.write("\n\n")  # Separador entre páginas    
