
from . import storage
from . import services_users as U
from . import services_collection as C
from . import services_classification as K
from . import reports as R
from .models import MATERIALS

def ask(s): return input(s).strip()

def ask_float(s):
    while True:
        t = input(s).strip().replace(',', '.')
        try:
            v = float(t or 0)
            if v < 0: print('Debe ser ≥ 0'); continue
            return v
        except: print('Número inválido.')

def menu():
    print('\n=== RSU Consola ===')
    print('1) Gestión de Usuarios')
    print('2) Recolección')
    print('3) Clasificación')
    print('4) Reportes')
    print('0) Salir')
    return ask('Opción: ')

def menu_users():
    while True:
        print('\n-- Usuarios --')
        print('1) Listar')
        print('2) Crear')
        print('3) Editar')
        print('4) Eliminar')
        print('0) Volver')
        op = ask('Opción: ')
        if op=='1':
            for u in U.list_users():
                print(f"- id={u['id']} | nombre={u['nombre']} | rol={u['rol']}")
        elif op=='2':
            try:
                U.create_user(ask('ID: '), ask('Nombre: '), ask('Rol (operario/supervisor/admin): '))
                print('Creado.')
            except Exception as e: print('Error:', e)
        elif op=='3':
            uid = ask('ID: ')
            nombre = ask('Nuevo nombre (Enter omite): ') or None
            rol = ask('Nuevo rol (Enter omite): ') or None
            try:
                U.update_user(uid, nombre=nombre, rol=rol); print('Actualizado.')
            except Exception as e: print('Error:', e)
        elif op=='4':
            print('Eliminado.' if U.delete_user(ask('ID: ')) else 'No encontrado.')
        elif op=='0': return
        else: print('Inválido.')

def menu_collection():
    while True:
        print('\n-- Recolección --')
        print('1) Listar')
        print('2) Registrar')
        print('3) Eliminar')
        print('0) Volver')
        op = ask('Opción: ')
        if op=='1':
            for c in C.list_collections():
                print(f"- fecha={c['fecha']} | ruta={c['ruta']} | kg={c['kg']}")
        elif op=='2':
            fecha = ask('Fecha (YYYY-MM-DD): ')
            ruta = ask('Ruta: ')
            print('KG por material (0 si no aplica):')
            kg = {m: ask_float(f'  {m}: ') for m in MATERIALS}
            try:
                C.create_collection(fecha, ruta, kg); print('Registrado.')
            except Exception as e: print('Error:', e)
        elif op=='3':
            print('Eliminado.' if C.delete_collection(ask('Fecha:'), ask('Ruta:')) else 'No encontrado.')
        elif op=='0': return
        else: print('Inválido.')

def menu_class():
    while True:
        print('\n-- Clasificación --')
        print('1) Listar')
        print('2) Registrar')
        print('3) Eliminar')
        print('0) Volver')
        op = ask('Opción: ')
        if op=='1':
            for r in K.list_classifications():
                print(f"- fecha={r['fecha']} | planta={r['planta']} | reciclables={r['reciclables']}")
        elif op=='2':
            fecha = ask('Fecha (YYYY-MM-DD): ')
            planta = ask('Planta: ')
            print('KG reciclables clasificados:')
            rec = {k: ask_float(f'  {k}: ') for k in ['plastico','papel','vidrio','metal']}
            try:
                K.create_classification(fecha, planta, rec); print('Registrado.')
            except Exception as e: print('Error:', e)
        elif op=='3':
            print('Eliminado.' if K.delete_classification(ask('Fecha:'), ask('Planta:')) else 'No encontrado.')
        elif op=='0': return
        else: print('Inválido.')

def menu_reports():
    while True:
        print('\n-- Reportes --')
        print('1) Totales por material (recolección)')
        print('2) Tasa de reciclaje (%)')
        print('3) Resumen de clasificación (kg)')
        print('0) Volver')
        op = ask('Opción: ')
        if op in ('1','2','3'):
            d = ask('Desde (YYYY-MM-DD, Enter=todo): ')
            h = ask('Hasta (YYYY-MM-DD, Enter=todo): ')
            if op=='1':
                t = R.totals_by_material(d,h)
                print('Totales (kg):')
                for m,v in t.items():
                    print(f'  {m:10s}: {v:.2f} kg')
            elif op=='2':
                rate = R.recycle_rate(d,h)
                print(f'Tasa de reciclaje: {rate:.2f}%')
            else:
                t = R.classifications_summary(d,h)
                print('Clasificación (kg):')
                for k,v in t.items():
                    print(f'  {k:10s}: {v:.2f} kg')
        elif op=='0': return
        else: print('Inválido.')

def main():
    storage.ensure()
    while True:
        op = menu()
        if op=='1': menu_users()
        elif op=='2': menu_collection()
        elif op=='3': menu_class()
        elif op=='4': menu_reports()
        elif op=='0':
            print('Hasta luego.'); break
        else: print('Inválido.')

if __name__ == '__main__':
    main()
