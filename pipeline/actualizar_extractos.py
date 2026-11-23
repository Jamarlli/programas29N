"""Vuelve a trocear un programa cuyo PDF ha cambiado sin perder los ids de sus extractos.

Uso: python pipeline/actualizar_extractos.py <id_partido> [--escribir]

Clasificación, marcas de «Dónde chocan» y traducciones van por id o por huella del texto. Si se volviera a
ejecutar segment.py, todos los ids posteriores a un extracto nuevo se desplazarían. Este script trocea el
Markdown nuevo con segment.py, lo alinea con los extractos actuales y:
- los extractos iguales o modificados conservan su id (se actualizan texto, página, ruta y orden);
- los nuevos reciben un id a partir de <id>-1001, con su «orden» en el sitio que les toca;
- los que desaparecen se quitan.
Sin --escribir solo informa de los cambios.
"""
import difflib, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import segment  # noqa: E402

RAIZ = segment.RAIZ


def plano(t):
    return re.sub(r'\s+', ' ', t).strip()


def emparejar(viejos, nuevos):
    """Pares (viejo, nuevo) de un bloque «replace»: uno a uno si tienen el mismo tamaño (la misma medida
    reescrita en su sitio); si no, por parecido, conservando el orden."""
    if len(viejos) == len(nuevos):
        return list(zip(viejos, nuevos))
    pares, j0 = [], 0
    for v in viejos:
        mejor, k = 0.0, None
        for j in range(j0, len(nuevos)):
            r = difflib.SequenceMatcher(None, plano(v['texto']), plano(nuevos[j]['texto'])).ratio()
            if r > mejor:
                mejor, k = r, j
        if k is not None and mejor >= 0.5:
            pares.append((v, nuevos[k]))
            j0 = k + 1
    return pares


def main(pid, escribir):
    partidos = json.loads((RAIZ / 'data' / 'partidos.json').read_text(encoding='utf-8'))
    pt = next(p for p in partidos if p['id'] == pid)
    ruta_ext = RAIZ / 'data' / 'extractos.json'
    todos = json.loads(ruta_ext.read_text(encoding='utf-8'))
    viejos = [e for e in todos if e['partido'] == pid]
    nuevos = segment.segmentar(RAIZ / 'markdown' / f"{pt['clave']}_2026_programa.md", RAIZ / pt['pdf'], pt['clave'])

    ids, cambios = {}, {'igual': 0, 'modificado': [], 'nuevo': [], 'quitado': [], 'pagina': [], 'ruta': []}
    sm = difflib.SequenceMatcher(None, [plano(e['texto']) for e in viejos], [plano(e['texto']) for e in nuevos], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            for v, n in zip(viejos[i1:i2], nuevos[j1:j2]):
                ids[id(n)] = v
                cambios['igual'] += 1
        elif op in ('replace', 'delete', 'insert'):
            pares = emparejar(viejos[i1:i2], nuevos[j1:j2])
            for v, n in pares:
                ids[id(n)] = v
                cambios['modificado'].append(v['id'])
            usados_v = {id(v) for v, _ in pares}
            cambios['quitado'] += [v['id'] for v in viejos[i1:i2] if id(v) not in usados_v]

    siguiente = max(1000, *(int(e['id'].split('-')[1]) for e in viejos)) + 1
    salida = []
    for orden, n in enumerate(nuevos, 1):
        v = ids.get(id(n))
        if v is None:
            n['id'] = f'{pid}-{siguiente:04d}'
            siguiente += 1
            cambios['nuevo'].append(n['id'])
        else:
            n['id'] = v['id']
            if v['pagina'] != n['pagina']:
                cambios['pagina'].append((v['id'], v['pagina'], n['pagina']))
            if v['ruta'] != n['ruta']:
                cambios['ruta'].append(v['id'])
        n['orden'] = orden
        salida.append(n)

    print(f"{pid}: {len(viejos)} → {len(salida)} extractos; iguales {cambios['igual']}")
    for k in ('modificado', 'nuevo', 'quitado'):
        print(f"  {k}: {cambios[k]}")
    print(f"  página cambiada: {len(cambios['pagina'])} {cambios['pagina'][:20]}")
    print(f"  ruta cambiada: {len(cambios['ruta'])} {cambios['ruta'][:30]}")
    for i in cambios['nuevo']:
        n = next(e for e in salida if e['id'] == i)
        print(f"  {i} (orden {n['orden']}, pág. {n['pagina']}): {n['texto'][:100]}")

    if escribir:
        pos = next(k for k, e in enumerate(todos) if e['partido'] == pid)
        resto = [e for e in todos if e['partido'] != pid]
        resto[pos:pos] = salida
        ruta_ext.write_text(json.dumps(resto, ensure_ascii=False, indent=1), encoding='utf-8')
        print(f'escrito {ruta_ext}')
    return cambios


if __name__ == '__main__':
    main(sys.argv[1], '--escribir' in sys.argv)
