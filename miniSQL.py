import csv
import re

# Base de datos en memoria:
# nombre de tabla -> columnas y filas
database = {}


def parse_values(text):
    return [value.strip() for value in next(csv.reader([text], skipinitialspace=True))]


def print_table(columns, rows):
    if not rows:
        print("(0 filas)")
        return

    widths = [
        max(len(str(column)), *(len(str(row[i])) for row in rows))
        for i, column in enumerate(columns)
    ]

    print(" | ".join(str(column).ljust(widths[i]) for i, column in enumerate(columns)))
    print("-+-".join("-" * width for width in widths))

    for row in rows:
        print(" | ".join(str(value).ljust(widths[i]) for i, value in enumerate(row)))

    print(f"({len(rows)} fila(s))")


def execute(command):
    command = command.strip().rstrip(";").strip()

    if not command:
        return

    # SHOW TABLES
    if command.upper() == "SHOW TABLES":
        if database:
            print("Tablas:", ", ".join(database))
        else:
            print("(No hay tablas)")
        return

    # CREATE TABLE nombre (columna1, columna2)
    match = re.fullmatch(
        r"CREATE\s+TABLE\s+(\w+)\s*\((.+)\)",
        command,
        re.IGNORECASE,
    )
    if match:
        table_name, raw_columns = match.groups()

        if table_name in database:
            raise ValueError(f"La tabla '{table_name}' ya existe.")

        columns = parse_values(raw_columns)

        if not columns or any(not re.fullmatch(r"\w+", column) for column in columns):
            raise ValueError("Usa nombres de columna simples, separados por comas.")

        if len(set(columns)) != len(columns):
            raise ValueError("No puede haber nombres de columna repetidos.")

        database[table_name] = {"columns": columns, "rows": []}
        print(f"Tabla '{table_name}' creada.")
        return

    # INSERT INTO nombre VALUES (valor1, valor2)
    match = re.fullmatch(
        r"INSERT\s+INTO\s+(\w+)\s+VALUES\s*\((.*)\)",
        command,
        re.IGNORECASE,
    )
    if match:
        table_name, raw_values = match.groups()

        if table_name not in database:
            raise ValueError(f"La tabla '{table_name}' no existe.")

        values = parse_values(raw_values)
        table = database[table_name]

        if len(values) != len(table["columns"]):
            raise ValueError(
                f"Se esperaban {len(table['columns'])} valores "
                f"y recibí {len(values)}."
            )

        table["rows"].append(values)
        print("Fila insertada.")
        return

    # SELECT * FROM nombre
    # SELECT columna1, columna2 FROM nombre
    match = re.fullmatch(
        r"SELECT\s+(.+?)\s+FROM\s+(\w+)",
        command,
        re.IGNORECASE,
    )
    if match:
        selection, table_name = match.groups()

        if table_name not in database:
            raise ValueError(f"La tabla '{table_name}' no existe.")

        table = database[table_name]

        if selection.strip() == "*":
            columns = table["columns"]
            rows = table["rows"]
        else:
            columns = parse_values(selection)
            missing = [column for column in columns if column not in table["columns"]]
            if missing:
                raise ValueError(f"Columna(s) desconocida(s): {', '.join(missing)}")

            indexes = [table["columns"].index(column) for column in columns]
            rows = [[row[index] for index in indexes] for row in table["rows"]]

        print_table(columns, rows)
        return

    # DESCRIBE nombre
    match = re.fullmatch(r"DESCRIBE\s+(\w+)", command, re.IGNORECASE)
    if match:
        table_name = match.group(1)

        if table_name not in database:
            raise ValueError(f"La tabla '{table_name}' no existe.")

        print("Columnas:", ", ".join(database[table_name]["columns"]))
        return

    # DROP TABLE nombre
    match = re.fullmatch(r"DROP\s+TABLE\s+(\w+)", command, re.IGNORECASE)
    if match:
        table_name = match.group(1)

        if table_name not in database:
            raise ValueError(f"La tabla '{table_name}' no existe.")

        del database[table_name]
        print(f"Tabla '{table_name}' eliminada.")
        return

    raise ValueError("Comando no reconocido o aún no implementado.")


print("MiniSQL de práctica. Escribe EXIT para salir.")
print("Comandos: CREATE TABLE, INSERT INTO, SELECT, DESCRIBE, SHOW TABLES, DROP TABLE")

while True:
    try:
        command = input("MiniSQL > ")
    except (EOFError, KeyboardInterrupt):
        print("\nHasta luego.")
        break

    if command.strip().upper() == "EXIT":
        print("Hasta luego.")
        break

    try:
        execute(command)
    except ValueError as error:
        print("Error:", error)
