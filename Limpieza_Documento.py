import re
from Normalizacion import normalizar_texto

def limpiar_lineas(texto):

    """
    Limpia el texto eliminando líneas vacías,
    encabezados y pies de página.
    También une subíndices romanos aislados
    con el contenido de la línea siguiente.
    """

    lineas = texto.splitlines()
    resultado = []

    for linea in lineas:

        linea_normalizada = normalizar_texto(linea).strip()

        if not linea_normalizada:
            continue

        # Encabezados y pies de página
        if re.match(r"^PAGINA\s+\d+", linea_normalizada):
            continue

        if re.search(r"AUTO\s*\.?\s*NO\.?\s*\d+.*HOJA\s*NO\.?\s*\d+\s*DE\s*\d+", linea_normalizada):
            continue

        if re.match(r"^OTRAS DISPOSICIONES[”\"]?$", linea_normalizada):
            continue

        if re.match(r"^HOJA\s*NO\.?\s*\d+", linea_normalizada):
            continue

        if re.match(r"^RESOLUCION\s+NO\.", linea_normalizada):
            continue

        # Títulos de actos administrativos
        if linea.strip().startswith("“"):
            continue

        if linea_normalizada.endswith("DISPOSICION”"):
            continue

        # Unir subíndices romanos aislados con la siguiente línea
        if re.fullmatch(
            r"(xxviii|xxvii|xxiii|xviii|xxvi|xxiv|xxii|xxix|xvii|xiii|viii|xxx|xxv|xxi|xvi|xiv|xii|xix|vii|iii|xx|xv|xi|vi|iv|ii|ix|x|v|i)[.)]",
            linea_normalizada,
            re.IGNORECASE
        ):

            resultado.append(linea.strip())
            continue

        resultado.append(linea.strip())

    # Unir marcador romano con la siguiente línea de contenido
    lineas_unidas = []

    i = 0

    while i < len(resultado):

        if re.fullmatch(
            r"(xxviii|xxvii|xxiii|xviii|xxvi|xxiv|xxii|xxix|xvii|xiii|viii|xxx|xxv|xxi|xvi|xiv|xii|xix|vii|iii|xx|xv|xi|vi|iv|ii|ix|x|v|i)[.)]",
            resultado[i],
            re.IGNORECASE
        ):

            if i + 1 < len(resultado):

                lineas_unidas.append(
                    resultado[i] + " " + resultado[i + 1]
                )

                i += 2
                continue

        lineas_unidas.append(resultado[i])
        i += 1

    return lineas_unidas



#limpieza de lo ultimo del contenido del documento
def limpiar_contenido_final(contenido):

    marcadores_cierre = [
        "NOTIFÍQUESE, COMUNÍQUESE, PUBLÍQUESE Y CÚMPLASE",
        "NOTIFÍQUESE Y CÚMPLASE",
        "COMUNÍQUESE Y CÚMPLASE",
        "PUBLÍQUESE Y CÚMPLASE"
    ]

    posiciones = [
        contenido.upper().find(marcador)
        for marcador in marcadores_cierre
        if contenido.upper().find(marcador) != -1
    ]

    if posiciones:
        contenido = contenido[:min(posiciones)].strip()

    return contenido