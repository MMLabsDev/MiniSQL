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
- `CREATE TABLE A (X,y)`
- `INSERT INTO A (X,Y)`
- `SHOW TABLES`
- `DESCRIBE A`
- `SELECT * FROM A` _en desarrollo_

<img width="528" height="265" alt="image" src="https://github.com/user-attachments/assets/94cc7468-9e3b-4ba4-8589-6006b04e1540" />

## Intención:
* Servir como practica para memorizar los comandos de SQL desde un programa libre de internet, porque la verdad... a mí me costó 😄

## ¿Cómo lo uso?
### Ahora con esta actualización, ya es posible usar comandos como:

- CREATE TABLE usuarios (id, nombre, edad)
- INSERT INTO usuarios VALUES (1, "Ana", 28)
- INSERT INTO usuarios VALUES (2, "Luis", 34)
- SELECT * FROM usuarios
- SELECT nombre, edad FROM usuarios
- DESCRIBE usuarios
- SHOW TABLES

- `aún no admite WHERE como comando` _pero estoy trabajando en eso..._
---
## Métodos usados:
* Guardado de datos `temporales` en diccionario.
* librerías `csv` y `re` para la optimización de funciones.

---
## Próximas funciones:
* Expansión para capacidad de más comandos.
* Mejoras en el manejo de errores.
* Cuando el programa ya esté completo, sustituirlo por el método escalable.
---
### Hecho con emoción, disciplina y muchas ganas de aprender😁.
