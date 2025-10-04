# Dashboard de Delitos 2023
Este proyecto carga un dataset de delitos en CABA 2023, lo almacena en una base de datos SQLite y construye un dashboard interactivo con Plotly en Jupyter Notebook.
1. Consulta del dataset
La fuente de los datos es un archivo Excel descargable desde la página del Gobierno de la Ciudad:
https://data.buenosaires.gob.ar/dataset/delitos/resource/b759a00c-ce18-46d2-914b-eab3fc774bdc en la cual se detalla fecha, hora y ubicación de los homicidios, hurtos (sin violencia), lesiones y robos (con violencia) que ocurrieron en el ámbito de la Ciudad de Buenos Aires durante el 2023.
nombre del archivo: delitos_2023.xlsx

2. Almacenamiento en base de datos
motor: sqlite3
una unica tabla: delitos
por medio del scripts "cargar_db.py" de python se cargan los datos en la base
por medio del scripts "ConsultaBD.py" se corrobora la carga de estos datos

3. Construcción del dashboard
se creó un notebook base en Jupyter "Dashboard_Delitos.ipynb" que:
- Se conecta a la base delitos.db.
- Lanza tres consultas SQL:
	Delitos por tipo.
	Delitos por barrio.
	Delitos por año y mes.
- Crea tres gráficos con Plotly:
	Un gráfico de barras para tipos de delito.
	Un gráfico de barras para los barrios con más delitos.
	Una línea temporal con evolución mensual.
---

## Estructura
- **data/** → Contiene el Excel original y la base de datos SQLite.
- **scripts/** → Scripts de Python para cargar y consultar la base.
- **notebooks/** → Jupyter Notebook con el dashboard.
- **README.md** → Documentación del proyecto.

---

## Requisitos
Instalar dependencias:
```bash
pip install pandas openpyxl plotly notebook
