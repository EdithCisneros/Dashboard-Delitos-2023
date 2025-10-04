import pandas as pd
import sqlite3

# 1. Leer el Excel
df = pd.read_excel("data\delitos_2023.xlsx")

# 2. Conectar (si no existe, se crea el archivo delitos.db)
conexion = sqlite3.connect("data\delitos.db")

# 3. Guardar en la base (tabla 'delitos')
df.to_sql("delitos", conexion, if_exists="replace", index=False)

# 4. Verificar
consulta = pd.read_sql("SELECT * FROM delitos LIMIT 5", conexion)
print(consulta)

# 5. Cerrar conexión
conexion.close()
