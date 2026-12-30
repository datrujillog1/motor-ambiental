

from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo


def exportar_excel(metadatos, estructura, ruta_salida):

    ruta_salida = Path(ruta_salida)
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)

    # Crear libro y hoja
    libro = Workbook()
    hoja = libro.active
    hoja.title = "Estructura normativa"

    # Encabezados
    encabezados = [
        "CC",
        "Autoridad Ambiental",
        "Acto Administrativo",
        "Fecha de Expedición",
        "Artículo",
        "Numeral",
        "Literal",
        "Subíndice",
        "Parágrafo",
        "Contenido"
    ]

    hoja.append(encabezados)

    # Incorporar registros
    for fila in estructura:

        registro = [
            1,
            metadatos["autoridad_ambiental"],
            metadatos["acto_administrativo"],
            metadatos["fecha_expedicion"],
            fila.get("articulo", ""),
            fila.get("numeral", ""),
            fila.get("literal", ""),
            fila.get("subindice", ""),
            fila.get("paragrafo", ""),
            fila.get("contenido", "")
        ]

        hoja.append(registro)

    # Formato de encabezados
    for celda in hoja[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )
        celda.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    # Ajustar anchos de columnas
    anchos = [8, 24, 28, 20, 12, 12, 12, 12, 12, 90]

    for numero, ancho in enumerate(anchos, start=1):
        hoja.column_dimensions[
            get_column_letter(numero)
        ].width = ancho

    # Ajustar contenido
    for fila in hoja.iter_rows(min_row=2):
        for celda in fila:
            celda.alignment = Alignment(
                vertical="top",
                wrap_text=True
            )

    # Filtros y tabla
    hoja.freeze_panes = "A2"

    if hoja.max_row >= 2:
        tabla = Table(
            displayName="TablaEstructura",
            ref=f"A1:J{hoja.max_row}"
        )

        estilo = TableStyleInfo(
            name="TableStyleMedium2",
            showFirstColumn=False,
            showLastColumn=False,
            showRowStripes=True,
            showColumnStripes=False
        )

        tabla.tableStyleInfo = estilo
        hoja.add_table(tabla)

    # Guardar archivo
    libro.save(ruta_salida)

    print("\nEXCEL GENERADO CORRECTAMENTE:")
    print(ruta_salida)
