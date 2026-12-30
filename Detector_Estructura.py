import re

from Normalizacion import normalizar_texto
from Catalogos import ORDINALES

def convertir_ordinal(valor):
    """
    Convierte un artículo ordinal a su representación numérica.
    
    Args:
        articulo (str): Artículo ordinal a convertir.
        
    Returns:
        int: Representación numérica del artículo ordinal, o None si no se encuentra.
    """
    valor = normalizar_texto(valor.strip())
    if valor.isdigit():
        return int(valor)
    
    return ORDINALES.get(valor)  # Retorna el valor original si no se encuentra en el diccionario


def identificar_articulo(linea):

    normalizada = normalizar_texto(linea).strip()

    coincidencia = re.match(
        r"^ARTICULO\s+([A-Z0-9]+(?:\s+[A-Z]+)*)\s*[.:]\s*(.*)$",
        normalizada
    )

    if not coincidencia:
        return None

    ordinal = coincidencia.group(1).strip()
    numero = convertir_ordinal(ordinal)

    if numero is None:
        return None

    # Extraer contenido desde la línea original
    coincidencia_original = re.match(
        r"^ART[IÍ]CULO\s+.+?[.:]\s*(.*)$",
        linea.strip(),
        re.IGNORECASE
    )

    contenido = ""

    if coincidencia_original:
        contenido = coincidencia_original.group(1).strip()

    return {
        "articulo": numero,
        "contenido": contenido
    }

#identificar elementos derivados de un articulo



def identificar_marcador(linea):

    normalizada = normalizar_texto(linea).strip()

    # Parágrafos: numéricos, ordinales o único
    coincidencia = re.match(
        r"^PARAGRAFO(?:\s+([A-Z0-9]+))?\s*(?:[.:]\s*(.*)|$)",
        normalizada
    )

    if coincidencia:

        ordinal = coincidencia.group(1) or "1"

        # Recuperar el contenido original, respetando mayúsculas
        coincidencia_original = re.match(
            r"^PAR[AÁ]GRAFO(?:\s+([A-Z0-9]+))?\s*(?:[.:]\s*(.*)|$)",
            linea.strip(),
            re.IGNORECASE
        )

        contenido = ""

        if coincidencia_original:
            contenido = coincidencia_original.group(2) or ""

        return {
            "tipo": "paragrafo",
            "valor": ordinal,
            "contenido": contenido.strip()
        }

    # Numerales: 1., 2., 3., etc.
    coincidencia = re.match(
        r"^(\d{1,2})[.)]\s+(.+)$",
        linea
    )

    if coincidencia:

        return {
            "tipo": "numeral",
            "valor": coincidencia.group(1),
            "contenido": coincidencia.group(2)
        }

    # Literales: a), b), c), etc.
    coincidencia = re.match(
        r"^([a-z])\)\s+(.+)$",
        linea,
        re.IGNORECASE
    )

    if coincidencia:

        return {
            "tipo": "literal",
            "valor": coincidencia.group(1).lower(),
            "contenido": coincidencia.group(2)
        }

    return None


#separa indices 
def separar_subindices(linea):

    patron = re.compile(
        r"(?<![A-Za-z0-9])"
        r"(xxviii|xxvii|xxiii|xviii|xxvi|xxiv|xxii|xxix|xvii|xiii|viii|xxx|xxv|xxi|xvi|xiv|xii|xix|vii|iii|xx|xv|xi|vi|iv|ii|ix|x|v|i)"
        r"[.)]\s+",
        re.IGNORECASE
    )

    coincidencias = list(patron.finditer(linea))

    if not coincidencias:
        return linea, []

    primera = coincidencias[0]
    prefijo = linea[:primera.start()].rstrip()

    # Validar que el primer romano tenga contexto de enumeración
    prefijo_limpio = re.sub(
        r"Página\s+\d+:\s*otras disposiciones[”\"]?\s*Página\s+\d+\s+de\s+\d+",
        "",
        prefijo,
        flags=re.IGNORECASE
    ).strip()

    contexto_valido = (
        not prefijo_limpio
        or prefijo_limpio.endswith((":", ";", "."))
        or re.search(r"\ba$", prefijo_limpio, re.IGNORECASE)
    )

    if not contexto_valido:
        return linea, []

    prefijo = prefijo_limpio
    subindices = []

    for i, coincidencia in enumerate(coincidencias):

        inicio = coincidencia.end()

        if i + 1 < len(coincidencias):
            fin = coincidencias[i + 1].start()
        else:
            fin = len(linea)

        contenido = linea[inicio:fin].strip()

        subindices.append({
            "valor": coincidencia.group(1).lower(),
            "contenido": contenido
        })

    return prefijo, subindices


def separar_marcadores_en_linea(linea):

    """
    Identifica numerales y literales dentro de una misma línea.

    Reconoce:
        1. Texto...
        2. Texto...
        a. Texto...
        b) Texto...

    Los marcadores deben aparecer al inicio de la línea
    o después de dos puntos, punto y coma o punto.
    """

    patron = re.compile(
        r"(?P<separador>^|[.:;]\s+)"
        r"(?P<valor>\d{1,2}|[a-z])[.)]\s+"
        r"(?=[A-ZÁÉÍÓÚÜÑ])",
        re.IGNORECASE
    )

    coincidencias = list(patron.finditer(linea))

    if not coincidencias:
        return None

    prefijo = linea[:coincidencias[0].start("valor")].strip()

    marcadores = []

    for i, coincidencia in enumerate(coincidencias):

        inicio = coincidencia.end()

        if i + 1 < len(coincidencias):
            fin = coincidencias[i + 1].start("valor")
        else:
            fin = len(linea)

        valor = coincidencia.group("valor").lower()

        tipo = "numeral" if valor.isdigit() else "literal"

        contenido = linea[inicio:fin].strip()

        marcadores.append({
            "tipo": tipo,
            "valor": valor,
            "contenido": contenido
        })

    return {
        "prefijo": prefijo,
        "marcadores": marcadores
    }
