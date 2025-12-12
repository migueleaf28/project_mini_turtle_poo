# mini-turtle-poo

Mini proyecto orientado a objetos que implementa una "tortuga" minimalista para mostrar movimientos en consola. Permite crear instancias independientes que mantienen su propia posición (x, y) y ejecutar métodos encadenables como `reiniciar()`, `adelante(pasos)` y `abajo(pasos)`.

## Para qué sirve
- Enseñar principios básicos de programación orientada a objetos en Python.
- Proveer una implementación simple de una tortuga que dibuja en la consola usando caracteres ASCII.
- Servir como ejemplo para empaquetado y pruebas de un paquete Python pequeño.

## Requisitos
- Python 3.8 o superior
- (Opcional) Entorno virtual recomendado

## Instalación (opcional)
Desde la raíz del proyecto:
- Crear y activar un entorno virtual (Linux):
  - python -m venv .venv
  - source .venv/bin/activate
- Instalar el paquete localmente (opcional):
  - pip install -e .

## Uso
Ejecutar el script principal:
- python main.py

Importar desde el paquete en otros módulos:
- from mini_turtle_poo import Turtle
- t = Turtle()
- t.reiniciar().adelante(5).abajo(2)

## Estructura del proyecto
- mini_turtle_poo/
  - __init__.py      (expone Turtle)
  - turtle_class.py  (clase Tortuga / Turtle)
- main.py            (ejemplo de uso)
- pyproject.toml
- README.md

## Licencia
MIT — ver fichero LICENSE (si aplica).
