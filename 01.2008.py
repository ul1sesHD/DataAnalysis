import numpy as np   # Importa la librería para cálculos numéricos avanzados (vectores, matrices).
import pandas as pd  # Importa la librería principal para manipular tablas de datos (DataFrames).
from pathlib import Path # Importa la herramienta para manejar rutas de archivos de forma eficiente en cualquier sistema operativo.

# --- SECCIÓN 1: CARGA Y EXPLORACIÓN INICIAL ---
# Carga el archivo CSV. 'nrows=1000' lee solo las primeras 1000 filas para ahorrar memoria.
df = pd.read_csv("2008.csv", nrows=1000) 

df.head()    # Muestra las primeras 5 filas para una vista rápida de los datos.
df.tail()    # Muestra las últimas 5 filas para verificar el final del archivo.
df.info()    # Da un resumen técnico: nombres de columnas, cuántos datos no son nulos y el tipo de dato.
df.dtypes    # Muestra únicamente el tipo de dato de cada columna (ej. int64, float64, object).
df.columns   # Devuelve una lista con los nombres de todas las columnas de la tabla.
df.values    # Convierte la tabla en una matriz de valores (formato Numpy), perdiendo los nombres de columnas.

# --- SECCIÓN 2: LIMPIEZA DE NULOS Y REDUNDANCIAS ---
df.isnull().sum() 			# Cuenta cuántos valores vacíos (NaN) hay en cada columna de la tabla.
dfok = df["ArrDelay"].dropna()		# Crea una nueva variable 'dfok' que contiene solo la columna "ArrDelay", eliminando sus valores nulos.
df_no_duplicates = df.drop_duplicates()	# Crea una copia de la tabla original eliminando todas las filas que estén exactamente repetidas.

# Comparación de columnas espejo (Caso DENUE)
df["cod_postal"].equals(df["cod_postal0"]) # Compara si dos columnas son exactamente iguales en contenido y tipo.
df[["cod_postal", "cod_postal0"]].sample(20) # Muestra 20 filas al azar de ambas columnas para compararlas visualmente.
df = df.drop(columns=["cod_postal0"]) # Elimina la columna redundante para limpiar el dataset.

# Comparación avanzada con normalización de texto
# Convierte a texto, quita espacios y pone en mayúsculas para contar cuántas filas coinciden realmente.
iguales = ((df["D_mnpio"].astype(str).str.strip().str.upper()) ==
          (df["municipio"].astype(str).str.strip().str.upper())).sum()

# --- SECCIÓN 3: SELECCIÓN Y FILTRADO (Lógica de Máscaras) ---
df.sample(frac=1, random_state=1)	# Mezcla (baraja) todas las filas de la tabla. 'random_state=1' hace que el desorden sea siempre el mismo.
df["Origin"].unique()			# Devuelve una lista de los valores únicos (sin repetir) de la columna "Origin".
df[df["ArrDelay"] < 60].head()		# Filtra y muestra filas donde el retraso sea menor a 60 minutos.
df[(df["ArrDelay"] == 60) | (df["Origin"] == "LAX")] # Filtra usando lógica "O" (|): retraso de 60 min O que salgan de LAX.
df[df.Origin.isin(["LAX","HOU"])]	# Filtra filas cuyo origen esté dentro de la lista (LAX o HOU).

# --- SECCIÓN 4: MANIPULACIÓN Y CIRUGÍA DE DATOS ---
df["Horas"] = round(df["ArrDelay"] / 60) 			# Crea una columna nueva operando matemáticamente sobre otra columna existente.
# Borra columnas específicas. 'axis=1' indica columnas, 'inplace=True' aplica el cambio permanentemente.
df.drop(["Diverted", "Cancelled", "Year"], axis=1, inplace=True) 

# El "Francotirador" (.loc)
df.loc[df.ArrDelay.isnull(), "ArrDelay"] = -1 			# Busca nulos en una columna y les asigna un valor específico (como -1).

# Ingeniería de fechas (Caso DENUE)
df["fecha_alta"] = pd.to_datetime(df["fecha_alta"], errors="coerce") # Convierte texto a formato Fecha real.
df["anio_alta"] = df["fecha_alta"].dt.year # Extrae el año de la fecha.
df["mes_alta"] = df["fecha_alta"].dt.month # Extrae el número del mes de la fecha.

# --- SECCIÓN 5: OPTIMIZACIÓN Y CONVERSIÓN DE TIPOS ---
# Conversión numérica con manejo de errores (coerce convierte errores en NaN)
df["codigo_act"] = pd.to_numeric(df["codigo_act"], errors="coerce").astype("Int64")
df["latitud"] = pd.to_numeric(df["latitud"], errors="coerce").astype("float32") # float32 usa menos memoria que el estándar float64.

# Normalización de strings en lote
cols_texto = ["entidad","municipio","localidad"]
for col in cols_texto:
    df[col] = df[col].str.strip() # Recorre la lista y quita espacios en blanco al inicio y final de cada celda.

# Conversión a Categoría (Optimización extrema para Power BI)
cols_cat = ["entidad","municipio","per_ocu"]
for col in cols_cat:
    df[col] = df[col].astype("category") # Reduce drásticamente el peso del archivo al guardar textos repetidos como números internos.

# --- SECCIÓN 6: AGRUPACIONES Y SALIDA ---
df.groupby(by="DayOfWeek")["ArrDelay"].max() 		# Agrupa por día y saca el valor máximo de retraso de cada grupo.
df.groupby(by="DayOfWeek")["ArrDelay"].describe() 	# Genera estadísticas completas (media, desviación, cuartiles) por grupo.
df.sort_values(["ArrDelay"], ascending=False)	# Ordena la tabla de mayor a menor según la columna indicada.

# Exportación final
df.to_csv("archivo_limpio.csv", index=False) # Guarda el resultado en un CSV nuevo sin incluir la columna de índices.