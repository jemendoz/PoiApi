# PoiApi
_API del TFA de puntos de interés_

## Resumen

Este repositorio contiene una implementación básica parcial de la API del
trabajo de final de asignatura de Profesión de Ingeniero Informático de la
Universidad de La Rioja. El código que aquí se encuentra es parte del trabajo
de Sara Escalada, Jesús Mendoza, y Manuel Sánchez.

## Ejecución
Para ejecutar un entorno de developer localmente usando uv, puedes hacer lo siguiente:
```sh
# Opción 1: actualizar el lock
# Sincronizar dependencias
uv sync
# Correr de forma local en entorno de dev
uv run fastapi dev

# Opción 2: mantener el lock
uv run --locked fastapi dev
```

_Nota_: Este código no está destinado a un deploy para uso público.

## Licencia

Este repositorio tiene una licencia de software GNU AGPL 3.0.
