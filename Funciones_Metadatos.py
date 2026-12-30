# Módulo de identificación de metadatos

import re

from Normalizacion import normalizar_texto    

#2. Identificación de autoridad ambiental

def identificar_autoridad(texto):
    """
    Identifica la autoridad ambiental en el texto.
    
    Args:
        texto (str): Texto a analizar.
        
    Returns:
        str: Autoridad ambiental identificada o 'No identificada'.
    """

    # Normalizar el texto para facilitar la búsqueda
    texto_busqueda = normalizar_texto(texto)
    
    # Lista de autoridades ambientales conocidas
    autoridades = {
        "ANLA": [
            "AUTORIDAD NACIONAL DE LICENCIAS AMBIENTALES",
            "ANLA"
        ],
        "MINISTERIO DE AMBIENTE Y DESARROLLO SOSTENIBLE": [
            "MINISTERIO DE AMBIENTE Y DESARROLLO SOSTENIBLE"
        ],
        "CORPORACIÓN AUTÓNOMA REGIONAL": [
            "CORPORACION AUTONOMA REGIONAL"
        ],
        "CORPORACIÓN PARA EL DESARROLLO SOSTENIBLE": [
            "CORPORACION PARA EL DESARROLLO SOSTENIBLE"
        ]
    }

    for autoridad, nombres in autoridades.items():
        for nombre in nombres:
            if nombre in texto_busqueda:
                return autoridad

    return "No identificada"


#3. Identificación de acto administrativo

def identificar_acto(texto):

    texto_busqueda = normalizar_texto(texto)

    patrones_actos = (
        r"\b(RESOLUCION|AUTO|ACTA)"
        r"\s*(?:NUMERO|NUM|N|NO|#)?"
        r"\s*[N°º.]?\s*"
        r"([0-9][0-9./-]*)"
    )

    coincidencias = re.search(patrones_actos, texto_busqueda, re.IGNORECASE)

    if coincidencias:
        tipo = coincidencias.group(1).upper()
        numero = coincidencias.group(2).strip(" .-/")
        return f"{tipo} {numero}"

    return "No identificado"

#4. Identificación de fecha

def identificar_fecha(texto):

    texto_busqueda = normalizar_texto(texto)

    meses = {
        "ENE": "01", "ENERO": "01",
        "FEB": "02", "FEBRERO": "02",
        "MAR": "03", "MARZO": "03",
        "ABR": "04", "ABRIL": "04",
        "MAY": "05", "MAYO": "05",
        "JUN": "06", "JUNIO": "06",
        "JUL": "07", "JULIO": "07",
        "AGO": "08", "AGOSTO": "08",
        "SEP": "09", "SEPT": "09", "SEPTIEMBRE": "09",
        "OCT": "10", "OCTUBRE": "10",
        "NOV": "11", "NOVIEMBRE": "11",
        "DIC": "12", "DICIEMBRE": "12"
    }

    # Patrones de fecha
    # Buscar fecha inmediatamente después del encabezado del acto
    patron_encabezado = (
        r"(?:RESOLUCION|AUTO|ACTA)\s*(?:N|NO|NUMERO|N°|Nº)?"
        r"\s*[\w\-\.]+\s*\(\s*"
        r"(\d{1,2})\s+([A-Z]+)\.?\s+(\d{4})\s*\)"
    )


    coincidencias = re.search(patron_encabezado, texto_busqueda)

    # Formato: 10 DIC. 2025
    if coincidencias:
        dia, mes_texto, ano = coincidencias.groups()
        mes = meses.get(mes_texto)

        if mes:
            return f"{int(dia):02d}/{mes}/{ano}"

# Alternativa: fecha en formato "10 DE DICIEMBRE DE 2025"
    patron_fecha = (
        r"\b(\d{1,2})\s+DE\s+([A-Z]+)\s+DE\s+(\d{4})\b"
    )

    coincidencia = re.search(patron_fecha, texto)

    if coincidencia:
        dia, mes_texto, anio = coincidencia.groups()
        mes = meses.get(mes_texto)

        if mes:
            return f"{dia.zfill(2)}/{mes}/{anio}"

# Alternativa: fecha numérica

    patron_numerico = r"\b(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})\b"

    coincidencia = re.search(patron_numerico, texto)

    if coincidencia:
        dia, mes, anio = coincidencia.groups()
        return f"{dia.zfill(2)}/{mes.zfill(2)}/{anio}"

    return "No identificada"


#5.Función principal de metadatos

def extraer_metadatos(texto):
    """
    Extrae metadatos del texto proporcionado.
    
    Args:
        texto (str): Texto del cual extraer metadatos.
        
    Returns:
        dict: Diccionario con los metadatos extraídos.
    """

    metadatos = {
        "autoridad_ambiental": identificar_autoridad(texto),
        "acto_administrativo": identificar_acto(texto),
        "fecha_expedicion": identificar_fecha(texto)
    }

    return metadatos