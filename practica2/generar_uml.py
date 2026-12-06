"""Genera UML desde Python y anota decoradores, visibilidad y propiedades.

Uso (con el entorno de Pylint activo):
    python generar_uml.py time.py
No importa ni ejecuta el archivo analizado. Requiere Pyreverse y PlantUML.
"""
import argparse
import ast
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


def visibilidad(nombre):
    if nombre.startswith('__') and not nombre.endswith('__'):
        return '-'
    if nombre.startswith('_') and not nombre.startswith('__'):
        return '#'
    return '+'


def completar(texto, arbol, titulo):
    clases = {n.name: n for n in arbol.body if isinstance(n, ast.ClassDef)}
    salida = ['@startuml ' + titulo, 'set namespaceSeparator none',
              'skinparam classAttributeIconSize 0', 'skinparam monochrome true',
              'hide circle']
    actual = None
    operaciones = {}
    compartidos = set()
    setters = set()
    for linea in texto.splitlines():
        if linea.startswith(('@startuml', '@enduml', 'set namespaceSeparator')):
            continue
        cabecera = re.match(r'class "([^"]+)" as .+\{', linea)
        if cabecera:
            actual = clases.get(cabecera.group(1))
            operaciones, compartidos, setters = {}, set(), set()
            if actual is not None:
                for n in actual.body:
                    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        if any(isinstance(d, ast.Attribute) and d.attr == 'setter' for d in n.decorator_list):
                            setters.add(n.name)
                        else:
                            operaciones[n.name] = n
                    elif isinstance(n, ast.Assign):
                        compartidos.update(t.id for t in n.targets if isinstance(t, ast.Name))
                    elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
                        compartidos.add(n.target.id)
            salida.append(linea)
            continue
        if linea.strip() == '}':
            actual = None
            salida.append(linea)
            continue
        if actual is None:
            salida.append(linea)
            continue
        miembro = linea.strip()
        coincidencia = re.match(r'(\w+)', miembro)
        if not coincidencia:
            salida.append(linea)
            continue
        nombre = coincidencia.group(1)
        funcion = operaciones.get(nombre)
        decoradores = {d.id for d in funcion.decorator_list if isinstance(d, ast.Name)} if funcion else set()
        prefijo = visibilidad(nombre) + ' '
        if 'property' in decoradores:
            tipo = ast.unparse(funcion.returns) if funcion.returns else 'Any'
            readonly = '' if nombre in setters else ' {readOnly}'
            salida.append('  {field} ' + prefijo + nombre + ': ' + tipo + readonly + ' <<property>>')
        elif funcion is not None and '(' in miembro:
            miembro = miembro.replace(' -> ', ': ')
            # Las etiquetas son anotaciones Python; el subrayado expresa alcance de clase.
            if 'classmethod' in decoradores:
                salida.append('  {static} ' + prefijo + miembro + ' <<classmethod>>')
            elif 'staticmethod' in decoradores:
                salida.append('  {static} ' + prefijo + miembro + ' <<staticmethod>>')
            else:
                salida.append('  ' + prefijo + miembro + ' <<instancia>>')
        else:
            salida.append('  ' + ('{static} ' if nombre in compartidos else '') + prefijo + miembro)
    salida += ['legend bottom',
               '  + publico | - privado | # protegido (convencion Python)',
               '  Subrayado: miembro de clase.',
               '  <<instancia>> recibe self; <<classmethod>> recibe cls.',
               '  <<staticmethod>> no recibe self ni cls automaticamente.',
               '  <<property>>: acceso como atributo; {readOnly}: sin setter.',
               'endlegend', '@enduml']
    return '\n'.join(salida) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archivo', type=Path)
    parser.add_argument('--proyecto', default='Practica2')
    parser.add_argument('--salida', type=Path, default=Path('.'))
    args = parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_]+', args.proyecto):
        parser.error('El proyecto solo admite letras ASCII, numeros y guiones bajos.')
    archivo = args.archivo.resolve()
    arbol = ast.parse(archivo.read_text(encoding='utf-8'), filename=str(archivo))
    salida = args.salida.resolve()
    salida.mkdir(parents=True, exist_ok=True)
    # Preferir Pyreverse del mismo entorno que ejecuta este script.
    candidato = Path(sys.executable).parent / 'pyreverse'
    pyreverse = str(candidato) if candidato.is_file() else shutil.which('pyreverse')
    plantuml = shutil.which('plantuml')
    if not pyreverse or not plantuml:
        parser.error('Activa el entorno con Pylint y comprueba que plantuml esta instalado.')
    with tempfile.TemporaryDirectory(prefix='time_uml_') as temporal:
        subprocess.run([pyreverse, '-o', 'puml', '-f', 'ALL', '-L', '-p', args.proyecto,
                        '-d', temporal, str(archivo)], check=True)
        base = Path(temporal) / ('classes_' + args.proyecto + '.puml')
        nombre = 'classes_' + args.proyecto + '_completo'
        destino = salida / (nombre + '.puml')
        destino.write_text(completar(base.read_text(encoding='utf-8'), arbol, nombre), encoding='utf-8')
    subprocess.run([plantuml, '-tpng', str(destino)], check=True)
    print('PlantUML:', destino)
    print('Imagen:  ', destino.with_suffix('.png'))


if __name__ == '__main__':
    main()
