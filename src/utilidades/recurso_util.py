import sys
from pathlib import Path


# [Semana 31] Rutas de iconos válidas en VS Code y dentro del .exe compilado
def obtener_ruta_recurso(ruta_relativa: str) -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        base = Path(sys._MEIPASS)
    else:
        base = Path(__file__).resolve().parent.parent
    return base / ruta_relativa
