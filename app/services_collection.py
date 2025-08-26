
from datetime import datetime
from . import storage
from .models import MATERIALS

def _valid_date(s: str):
    datetime.strptime(s, '%Y-%m-%d')
    return s

def list_collections():
    return storage.load('collections')

def create_collection(fecha: str, ruta: str, kg: dict):
    fecha = _valid_date(fecha)
    norm = {m: float(kg.get(m, 0) or 0) for m in MATERIALS}
    data = storage.load('collections')
    obj = {'fecha': fecha, 'ruta': ruta.strip(), 'kg': norm}
    data.append(obj)
    storage.save('collections', data)
    return obj

def delete_collection(fecha: str, ruta: str):
    data = storage.load('collections')
    new = [c for c in data if not (c['fecha']==fecha and c['ruta']==ruta)]
    storage.save('collections', new)
    return len(new) != len(data)
