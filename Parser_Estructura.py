import re

from Limpieza_Documento import (
    limpiar_lineas,
    limpiar_contenido_final
)

from Detector_Estructura import (
    identificar_articulo,
    identificar_marcador,
    separar_subindices,
    separar_marcadores_en_linea
)

def extraer_estructura_articulos(texto):

    
    lineas = limpiar_lineas(texto)

    registros = []

    articulo_actual = None
    fila_actual = None
    en_resuelve = False

    def guardar_fila():

        nonlocal fila_actual

        if fila_actual is None:
            return

        contenido = " ".join(
            parte.strip()
            for parte in fila_actual["partes"]
            if parte.strip()
        )

        contenido = re.sub(r"\s+", " ", contenido).strip()
        contenido = limpiar_contenido_final(contenido)

        if contenido:
            # Procesar numerales y literales dentro del contenido
            if (
                not fila_actual["literal"]
                and not fila_actual["subindice"]
                and not fila_actual["paragrafo"]
            ):

                segmentos = procesar_marcadores_contenido(contenido, fila_actual["numeral"])

                if segmentos:

                    for segmento in segmentos:

                        registros.append({
                            "articulo": articulo_actual,
                            "numeral": segmento["numeral"],
                            "literal": segmento["literal"],
                            "subindice": "",
                            "paragrafo": "",
                            "contenido": segmento["contenido"]
                        })

                    fila_actual = None
                    return

            # Verificar si hay subíndices dentro del contenido completo
            if (
                not fila_actual["numeral"]
                and not fila_actual["literal"]
                and not fila_actual["subindice"]
                and not fila_actual["paragrafo"]
            ):

                prefijo, subindices = separar_subindices(contenido)

                if subindices:

                # Guardar el contenido introductorio
                    if prefijo:
                        registros.append({
                            "articulo": articulo_actual,
                            "numeral": "",
                            "literal": "",
                            "subindice": "",
                            "paragrafo": "",
                            "contenido": prefijo
                        })

                # Guardar cada subíndice
                    for subindice in subindices:

                        registros.append({
                            "articulo": articulo_actual,
                            "numeral": "",
                            "literal": "",
                            "subindice": subindice["valor"],
                            "paragrafo": "",
                            "contenido": subindice["contenido"]
                    })

                else:

                    registros.append({
                        "articulo": articulo_actual,
                        "numeral": fila_actual["numeral"],
                        "literal": fila_actual["literal"],
                        "subindice": fila_actual["subindice"],
                        "paragrafo": fila_actual["paragrafo"],
                        "contenido": contenido
                    })

            else:

                registros.append({
                    "articulo": articulo_actual,
                    "numeral": fila_actual["numeral"],
                    "literal": fila_actual["literal"],
                    "subindice": fila_actual["subindice"],
                    "paragrafo": fila_actual["paragrafo"],
                    "contenido": contenido
                })

        fila_actual = None

    def crear_fila():

        return {
            "numeral": "",
            "literal": "",
            "subindice": "",
            "paragrafo": "",
            "partes": []
        }

    def procesar_marcadores_contenido(contenido, numeral_padre=""):

        segmentos = separar_marcadores_en_linea(contenido)

        if not segmentos:
            return None

        resultado = []

        if segmentos["prefijo"]:
            resultado.append({
                "numeral": numeral_padre,
                "literal": "",
                "contenido": segmentos["prefijo"]
            })

        for marcador in segmentos["marcadores"]:

            # No crear numerales nuevos dentro de otro numeral
            if numeral_padre and marcador["tipo"] == "numeral":
                continue

            if marcador["tipo"] == "numeral":

                resultado.append({
                    "numeral": marcador["valor"],
                    "literal": "",
                    "contenido": marcador["contenido"]
                })

            elif marcador["tipo"] == "literal":

                resultado.append({
                    "numeral": numeral_padre,
                    "literal": marcador["valor"],
                    "contenido": marcador["contenido"]
                })

        return resultado

    for linea in lineas:

        # Comenzar únicamente después de RESUELVE
        if not en_resuelve:

            encabezado = re.sub(
                r"[^A-ZÁÉÍÓÚÜÑ]",
                "",
                linea.upper()
            )

            if encabezado == "RESUELVE" or encabezado == "DISPONE":
                en_resuelve = True

            continue

        articulo = identificar_articulo(linea)

        if articulo:

            guardar_fila()

            articulo_actual = articulo["articulo"]
            fila_actual = crear_fila()

            if articulo["contenido"]:

                prefijo, subindices = separar_subindices(articulo["contenido"])

                if subindices:

                    # Guardar el contenido introductorio del artículo
                    if prefijo:
                        fila_actual["partes"].append(prefijo)

                    guardar_fila()

                    # Crear registros para los subíndices
                    for subindice in subindices:

                        fila_actual = crear_fila()

                        fila_actual["subindice"] = subindice["valor"]

                        if subindice["contenido"]:
                            fila_actual["partes"].append(
                                subindice["contenido"]
                            )

                        guardar_fila()

                    fila_actual = None

                else:
                    fila_actual["partes"].append(
                        articulo["contenido"]
                    )

            continue

        if articulo_actual is None:
            continue

        # Detectar subíndices romanos
        prefijo, subindices = separar_subindices(linea)

        if subindices:

            # Guardar el contenido introductorio del padre
            if prefijo and fila_actual is not None:
                fila_actual["partes"].append(prefijo)

            # Conservar la jerarquía del elemento padre
            padre = {
                "numeral": fila_actual["numeral"] if fila_actual else "",
                "literal": fila_actual["literal"] if fila_actual else "",
                "paragrafo": fila_actual["paragrafo"] if fila_actual else ""
            }

            for subindice in subindices:

                guardar_fila()

                fila_actual = crear_fila()

                fila_actual["numeral"] = padre["numeral"]
                fila_actual["literal"] = padre["literal"]
                fila_actual["paragrafo"] = padre["paragrafo"]

                fila_actual["subindice"] = subindice["valor"]

                if subindice["contenido"]:
                    fila_actual["partes"].append(
                        subindice["contenido"]
                    )

            continue

                # Detectar numerales y literales dentro de una misma línea
        segmentos = separar_marcadores_en_linea(linea)

        if segmentos:

            prefijo = segmentos["prefijo"]

            # Conservar el contenido introductorio
            if prefijo:

                if fila_actual is None:
                    fila_actual = crear_fila()

                fila_actual["partes"].append(prefijo)

            for marcador in segmentos["marcadores"]:

                # Conservar el numeral padre cuando aparece un literal
                numeral_padre = (
                    fila_actual["numeral"]
                    if fila_actual is not None
                    else ""
                )

                guardar_fila()

                fila_actual = crear_fila()

                if marcador["tipo"] == "numeral":

                    fila_actual["numeral"] = marcador["valor"]

                elif marcador["tipo"] == "literal":

                    fila_actual["numeral"] = numeral_padre
                    fila_actual["literal"] = marcador["valor"]

                if marcador["contenido"]:

                    fila_actual["partes"].append(
                        marcador["contenido"]
                    )

            continue

        # Detectar marcadores al comienzo de una línea
        marcador = identificar_marcador(linea)

        if marcador:

            guardar_fila()

            fila_actual = crear_fila()

            if marcador["tipo"] == "paragrafo":
                fila_actual["paragrafo"] = marcador["valor"]

            elif marcador["tipo"] == "numeral":
                fila_actual["numeral"] = marcador["valor"]

            elif marcador["tipo"] == "literal":
                fila_actual["literal"] = marcador["valor"]

            if marcador["contenido"]:
                fila_actual["partes"].append(
                    marcador["contenido"]
                )

            continue

        # Continuación del contenido
        if fila_actual is not None:
            fila_actual["partes"].append(linea)

    guardar_fila()

    return registros
