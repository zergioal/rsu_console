
from dataclasses import dataclass
from typing import Dict

MATERIALS = ['organico','plastico','papel','vidrio','metal','otros']

@dataclass
class User:
    id: str
    nombre: str
    rol: str  # operario | supervisor | admin

@dataclass
class Collection:
    fecha: str     # YYYY-MM-DD
    ruta: str      # nombre o id de ruta
    kg: Dict[str, float]  # por material

@dataclass
class Classification:
    fecha: str
    planta: str
    # Por simplicidad, guardamos kg de reciclables ya clasificados
    reciclables: Dict[str, float]  # plastico, papel, vidrio, metal
