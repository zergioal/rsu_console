
from datetime import datetime
from . import storage

REC_TYPES = ['plastico','papel','vidrio','metal']

def _valid_date(s: str):
    datetime.strptime(s, '%Y-%m-%d')
    return s

def list_classifications():
    return storage.load('classifications')

def create_classification(fecha: str, planta: str, reciclables: dict):
    fecha = _valid_date(fecha)
    norm = {k: float(reciclables.get(k,0) or 0) for k in REC_TYPES}
    data = storage.load('classifications')
    obj = {'fecha': fecha, 'planta': planta.strip(), 'reciclables': norm}
    data.append(obj)
    storage.save('classifications', data)
    return obj

def delete_classification(fecha: str, planta: str):
    data = storage.load('classifications')
    new = [r for r in data if not (r['fecha']==fecha and r['planta']==planta)]
    storage.save('classifications', new)
    return len(new) != len(data)
