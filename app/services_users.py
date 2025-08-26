
from . import storage

def list_users():
    return storage.load('users')

def create_user(uid: str, nombre: str, rol: str):
    data = storage.load('users')
    if any(u['id'] == uid for u in data):
        raise ValueError('ID ya existe')
    obj = {'id': uid.strip(), 'nombre': nombre.strip(), 'rol': rol.strip()}
    data.append(obj)
    storage.save('users', data)
    return obj

def update_user(uid: str, **fields):
    data = storage.load('users')
    for u in data:
        if u['id'] == uid:
            for k,v in fields.items():
                if v is not None:
                    u[k] = v
            storage.save('users', data)
            return u
    raise KeyError('Usuario no encontrado')

def delete_user(uid: str):
    data = storage.load('users')
    new = [u for u in data if u['id'] != uid]
    storage.save('users', new)
    return len(new) != len(data)
