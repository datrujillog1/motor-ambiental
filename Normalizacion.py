import unicodedata

def normalizar_texto(texto):
    """
    Normaliza el texto eliminando acentos y caracteres especiales.
    
    Args:
        texto (str): Texto a normalizar.
        
    Returns:
        str: Texto normalizado.
    """

    texto = texto.upper()  # Convertir a mayúsculas
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn" )  # Eliminar acentos

    return texto
