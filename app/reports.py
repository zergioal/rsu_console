
from . import storage
from .models import MATERIALS

def totals_by_material(desde='', hasta=''):
    data = storage.load('collections')
    totals = {m: 0.0 for m in MATERIALS}
    def ok(f):
        if desde and f < desde: return False
        if hasta and f > hasta: return False
        return True
    for c in data:
        if ok(c['fecha']):
            for m,v in c['kg'].items():
                totals[m] += float(v)
    return totals

def recycle_rate(desde='', hasta=''):
    t = totals_by_material(desde, hasta)
    reciclables = t['plastico'] + t['papel'] + t['vidrio'] + t['metal']
    total = reciclables + t['organico'] + t['otros']
    return (reciclables/total*100) if total>0 else 0.0

def classifications_summary(desde='', hasta=''):
    data = storage.load('classifications')
    sums = {'plastico':0.0,'papel':0.0,'vidrio':0.0,'metal':0.0}
    def ok(f):
        if desde and f < desde: return False
        if hasta and f > hasta: return False
        return True
    for r in data:
        if ok(r['fecha']):
            for k,v in r['reciclables'].items():
                sums[k] += float(v)
    return sums
