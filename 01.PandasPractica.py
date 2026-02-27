import numpy as np   # Importa la librería para cálculos numéricos y manejo de valores nulos (np.nan).
import pandas as pd  # Importa la librería principal para manipular tablas de datos (DataFrames).
from pathlib import Path # Importa la herramienta para manejar rutas de archivos de forma eficiente.

# --- SECCIÓN 1: CARGA Y EXPLORACIÓN ---
entrada = Path("datos.csv") # Define la ruta del archivo usando un objeto Path.
df = pd.read_csv(entrada, nrows=1000, sep=",", encoding="utf-8") # Carga el CSV (primeras 1000 filas) con codificación universal.

df.head()    # Muestra las primeras 5 filas para una vista rápida de los datos.
df.tail()    # Muestra las últimas 5 filas para verificar el final del archivo.
df.info()    # Da un resumen técnico: nombres de columnas, datos no nulos y tipos de datos.
df.dtypes    # Muestra únicamente el tipo de dato de cada columna (int, float, object).
df.columns   # Devuelve una lista con los nombres de todas las columnas de la tabla.
df.values    # Convierte la tabla en una matriz de valores puros (Numpy array).

# --- SECCIÓN 2: LIMPIEZA DE NULOS Y DUPLICADOS ---
df.isnull().sum() # Cuenta cuántos valores vacíos (NaN) hay por cada columna.
df.dropna(subset=["ArrDelay"], inplace=True) # Elimina filas donde la columna "ArrDelay" sea nula y guarda el cambio.
df.drop_duplicates(inplace=True) # Elimina todas las filas que estén exactamente repetidas en la tabla.

# --- SECCIÓN 3: ANÁLISIS DE REDUNDANCIA (Comparación de Columnas) ---
df["col1"].equals(df["col2"]) # Compara si dos columnas son idénticas en contenido y tipo de dato.
df[["col1", "col2"]].sample(20) # Muestra 20 filas al azar de ambas para inspección visual.
# Compara textos de forma robusta: quita espacios, pone en mayúsculas y suma las coincidencias.
iguales = ((df["municipio1"].astype(str).str.strip().str.upper()) == 
           (df["municipio2"].astype(str).str.strip().str.upper())).sum()
df.drop(columns=["municipio2"], inplace=True) # Borra la columna redundante tras confirmar que es igual a la otra.

# --- SECCIÓN 4: SELECCIÓN Y FILTRADO (Lógica de Máscaras) ---
df.sample(frac=1, random_state=1) # Mezcla (baraja) las filas; 'random_state' asegura que el desorden sea reproducible.
df["Origin"].unique() # Devuelve los valores únicos (sin repetir) de una columna específica.
df[df["ArrDelay"] < 60].head() # Filtra y muestra filas donde el retraso sea menor a 60 minutos.
df[(df["ArrDelay"] == 60) | (df["Origin"] == "LAX")] # Filtra con lógica "O" (|): retraso de 60 min O origen en LAX.
df[df.Origin.isin(["LAX", "HOU"])] # Filtra registros cuyo origen esté en la lista (LAX o HOU).

# --- SECCIÓN 5: MANIPULACIÓN Y CIRUGÍA DE DATOS (.loc) ---
df["Horas"] = round(df["ArrDelay"] / 60) # Crea una columna nueva operando matemáticamente sobre otra.
df.drop(["Diverted", "Year"], axis=1, inplace=True) # Borra columnas; 'axis=1' indica que son columnas, no filas.
# El Francotirador: busca nulos en "ArrDelay" y les asigna el valor -1 directamente.
df.loc[df.ArrDelay.isnull(), "ArrDelay"] = -1 

# --- SECCIÓN 6: OPTIMIZACIÓN DE TIPOS (Casting avanzado) ---
# to_numeric con 'coerce' convierte errores en NaN; 'Int64' permite enteros con valores nulos.
df["codigo"] = pd.to_numeric(df["codigo"], errors="coerce").astype("Int64")
df["latitud"] = pd.to_numeric(df["latitud"], errors="coerce").astype("float32") # float32 ahorra memoria vs float64.
df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce") # Convierte texto a formato de fecha real (DateTime).

# Normalización de texto en lote usando un bucle
for col in ["entidad", "municipio"]:
    df[col] = df[col].str.strip() # Quita espacios en blanco accidentales al inicio y final del texto.

# Uso de accesores de fecha para ingeniería de variables
df["anio"] = df["fecha"].dt.year.astype("Int16") # Extrae el año y lo guarda como entero pequeño de 16 bits.
df["mes"] = df["fecha"].dt.month.astype("Int8")  # Extrae el mes y lo guarda como el entero más pequeño (8 bits).

# Conversión a categoría para optimización extrema de RAM
for col in ["entidad", "per_ocu"]:
    df[col] = df[col].astype("category") # Guarda textos repetidos como números internos para pesar menos.

# --- SECCIÓN 7: AGRUPACIONES Y EXPORTACIÓN ---
df.groupby(by="DayOfWeek")["ArrDelay"].max() # Agrupa por día y saca el retraso máximo de cada uno.
df.groupby(by="DayOfWeek")["ArrDelay"].describe() # Genera estadísticas completas (media, min, max) por grupo.
df.sort_values(["ArrDelay"], ascending=False, inplace=True) # Ordena la tabla de mayor a menor.

# Exportación final para Power BI
df.to_csv("archivo_limpio.csv", index=False) # Guarda el CSV sin la columna de índices.