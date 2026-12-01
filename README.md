# MiniSQL
Un simple simulador de SQL hecho en python
---
MiniSQL es un experimento sencillo hecho en python para comprender mejor el backend de un SQL real.

> NOTA🚧: Aún en construcción...

---
## Herramientas usadas:
* Python 3
* Vscode
* Claude (Como apoyo en dudas)

---
## Características:
* creación de tablas en forma de diccionarios de python.
* Reconocimiento de comandos básicos como:
- `CREATE TABLE X`
- `INSERT INTO X Y`
- `SHOW DATABASE`
- `DELETE TABLE X`
- `DELETE DATABASE`
- `ADD COLUMNS` _en desarrollo_

<img width="528" height="265" alt="image" src="https://github.com/user-attachments/assets/94cc7468-9e3b-4ba4-8589-6006b04e1540" />

## Intención:
* Servir como practica para memorizar los comandos de SQL desde un programa libre de internet, porque la verdad... a mí me costó 😄

## ¿Cómo lo uso?
### [CREATE TABLE]: Para crear una tabla, ingrese el comando, y responda al nombre de la Tabla y su contenido

### [DELETE TABLE]: Para eliminar una tabla, ingrese el comando seguida del nombre de la tabla a eliminar

### [SHOW DATABASE]: Para ver la BD, solo ingrese el comando
---
## Métodos usados:
* Guardado de archivos de diccionario en json.
* Identificador de comandos usando recorrido por `index`en forma de `list`.

---
## Próximas funciones:
* Expansión para capacidad de más comandos.
* Mejoras en el manejo de errores.
* Cuando el programa ya esté completo, sustituirlo por el método escalable.
---
### Hecho con emoción, disciplina y muchas ganas de aprender😁.
