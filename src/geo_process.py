import pandas as pd
import numpy as np

### ===== CARGA DE LOS DATASETS ===== ###

ruta = "data/raw/bd_indiana.xls"

# Carga de los datasets
ds_collar = pd.read_excel(ruta, sheet_name="Collar")
ds_assay = pd.read_excel(ruta, sheet_name="Assay_LD")
ds_desviacion = pd.read_excel(ruta, sheet_name="Desviación")
ds_litogia = pd.read_excel(ruta, sheet_name="Litología")
ds_alteracion = pd.read_excel(ruta, sheet_name="Alteración")
ds_mineralizacion = pd.read_excel(ruta, sheet_name="Mineralización")

### ===== ANÁLISIS Y ESTANDARIZACIÓN DF COLLAR ===== ###

print(ds_collar)
print(ds_collar.info())

# Creación del DF Collar
columns = [
    "Nombre_sondaje", "Tipo", 
    "Este UTM PSAD56-Zona 19S", "Norte UTM PSAD56-Zona 19S", "Elev(Z)", "Azimut", "Dip", "Prof final",
    "Fecha Inicio", "Fecha Termino", "Contratista"  
]

df_collar = ds_collar[columns].loc[0:3].copy()
print(df_collar)

# Estandarización de columnas
nom_columns = {
    "Nombre_sondaje": "ID_Sondaje",
    "Este UTM PSAD56-Zona 19S": "Este", 
    "Norte UTM PSAD56-Zona 19S": "Norte", 
    "Elev(Z)": "Elevacion",
    "Prof final": "Prof_Final",
    "Fecha Inicio": "Fecha_Inicio", 
    "Fecha Termino": "Fecha_Termino"
}

df_collar = df_collar.rename(columns=nom_columns)

cols_num = df_collar.select_dtypes(include="float").columns
df_collar[cols_num] = df_collar[cols_num].round(2)


cols_text = df_collar.select_dtypes(include=["object", "string", "str"]).columns
df_collar[cols_text] = df_collar[cols_text].apply(lambda col: col.str.strip())

#print(df_collar)


# Cálculo tiempos de perforación y rendimiento
df_collar["Total_Dias"] = (df_collar["Fecha_Termino"] - df_collar["Fecha_Inicio"]).dt.days + 1
df_collar["Rend_Dia"] = (df_collar["Prof_Final"] / df_collar["Total_Dias"]).round(2)

# print(df_collar)

# Exporta DF Collar final a CSV
# df_collar.to_csv("data/processed/collar.csv", index=False, encoding="utf-8-sig", float_format="%.2f")


### ===== ANÁLISIS Y ESTANDARIZACIÓN DF ASSAY LD ===== ###

# Exploración de datos 
print(ds_assay.head(10))
print(ds_assay.columns.to_list())
print(ds_assay.info())

# Selección de columnas y creación del DF
columns_assay = [
    "Nombre_sondaje", "Sample", "From", "To", "Thicknes",
    "Au_ppm", "Cu_ppm", "Ag_ppm", "Mo_ppm", "Pb_ppm", "Zn_ppm", "As_ppm", "Fe_pct", "S_pct"
]

df_assay = ds_assay[columns_assay].copy()
#print(df_assay.head(10))

# Estandarización nombre columnas
assay_names = {
    "Nombre_sondaje": "ID_Sondaje", 
    "Sample": "ID_Muestra", 
    "From": "Desde", 
    "To": "Hasta", 
    "Thicknes": "Largo"
}

df_assay = df_assay[columns_assay].rename(columns=assay_names)
df_assay["Largo"] = df_assay["Largo"].round(2)
# print(df_assay.head(10))

# Eliminar espacios en columnas de texto
cols_text = df_assay.select_dtypes(include=["object", "string", "str"]).columns
df_assay[cols_text] = df_assay[cols_text].apply(lambda col: col.str.strip())

# Conversión de Cu ppm a Cu pct
df_assay["Cu_ppm"] = df_assay["Cu_ppm"] / 10000
df_assay = df_assay.rename(columns={"Cu_ppm": "Cu_pct"})
# print(df_assay.tail(10))

# Conversión de valores negativos a positivos y dividir los límites de detección

col_negativos = ["Au_ppm", "Cu_pct", "Ag_ppm", "Mo_ppm", "Pb_ppm", "Zn_ppm", "As_ppm", "Fe_pct", "S_pct"]
df_assay[col_negativos] = df_assay[col_negativos].astype(float)

for col in col_negativos:

    negativos = df_assay[col] < 0
    df_assay.loc[negativos, col] = (df_assay.loc[negativos, col].abs() / 2).round(4)

# print(df_assay.tail(10))

# Cálculo punto medio de los tramos de sondaje para cruzar con tablas litología, alterción y mineralización
df_assay["Pto_Medio"] = ((df_assay["Desde"] + df_assay["Hasta"]) / 2).round(2)
cols_final = [
    "ID_Sondaje", "ID_Muestra", "Desde", "Hasta", "Largo", "Pto_Medio",
    "Au_ppm", "Cu_pct", "Ag_ppm", "Mo_ppm", "Pb_ppm", "Zn_ppm", "As_ppm", "Fe_pct", "S_pct"
]

df_assay = df_assay[cols_final]
# print(df_assay.head(5))

### ===== ANÁLISIS Y ESTANDARIZACIÓN DF LITOLOGÍA ===== ###

# Exploración de datos 
print(ds_litogia.columns.to_list())
print(ds_litogia.head(10))
print(ds_litogia.info())

# Selección de columnas y creación del DF
colums_lito = [
    "Nombre_sondaje", "from", "to", "Length (m)", "Litho Code", "Litho name", "Rock_Description"
]

df_litologia = (ds_litogia[colums_lito]).copy()
# print(df_litologia)

# Estandarización nombre columnas
lito_names = {
    "Nombre_sondaje": "ID_Sondaje", 
    "from": "Desde", 
    "to": "Hasta", 
    "Length (m)": "Largo", 
    "Litho Code": "Codigo_Lito", 
    "Litho name": "Nom_Lito", 
    "Rock_Description": "Descripcion"
}

df_litologia = df_litologia[colums_lito].rename(columns=lito_names)
# print(df_litologia.head(10))

# Normalización columna Nom_lito
filtro_bxqz = df_litologia["Codigo_Lito"] == "BxQz"
df_litologia.loc[filtro_bxqz, "Nom_Lito"] = "Brecha de Cuarzo"

filtro_aplita = df_litologia["Nom_Lito"] == "Aplita"
df_litologia.loc[filtro_aplita, "Codigo_Lito"] = "AP"

filtro_sr = df_litologia["Codigo_Lito"] == "SR"
df_litologia.loc[filtro_sr, "Nom_Lito"] = "Sin Recuperacion"

# Eliminar espacios en columnas de texto
cols_text = df_litologia.select_dtypes(include=["object", "string", "str"]).columns
df_litologia[cols_text] = df_litologia[cols_text].apply(lambda col: col.str.strip())

# print(df_litologia.tail(10))

### ===== ANÁLISIS Y ESTANDARIZACIÓN DF ALTERACIÓN ===== ###

# Exploración de datos 
print(ds_alteracion.columns.to_list())
print(ds_alteracion.head(10))
print(ds_alteracion.info())

# Selección de columnas y creación del DF
colums_alt = [
    "Nombre_sondaje", "from", "to", "Length", 
    "Silicificación", "Argílica", "sericítica", "albitización", "Feld potásico", "clorita", "epidoto", "Actinolita", "Turmalina", "calcita"
]

df_alteracion = ds_alteracion[colums_alt].copy()
# print(df_alteracion.head(10))

# Estandarización nombre columnas
alt_names = {
    "Nombre_sondaje": "ID_Sondaje", 
    "from": "Desde", 
    "to": "Hasta", 
    "Length": "Largo", 
    "sericítica": "Sericítica", 
    "albitización": "Albitización", 
    "Feld potásico": "Feldespato Potásico", 
    "clorita": "Clorita", 
    "epidoto": "Epidota", 
    "calcita": "Calcita"
}

df_alteracion = df_alteracion[colums_alt].rename(columns=alt_names)
# print(df_alteracion.head(10))

# Limpieza de espacios en ID_Sondaje
df_alteracion["ID_Sondaje"] = df_alteracion["ID_Sondaje"].astype(str).str.strip()

# Lista columnas con elementos de alteración
columns_elementos_alt = [
    "Silicificación", "Argílica", "Sericítica", "Albitización", "Feldespato Potásico", "Clorita", "Epidota", "Actinolita", "Turmalina", "Calcita"
]

# Rellenar NaN con ceros y convertir a int
df_alteracion[columns_elementos_alt] = df_alteracion[columns_elementos_alt].fillna(0).astype(int)
# print(df_alteracion.head(10))

# Extraer la alteración dominante y su grado de intensidad
df_alteracion["Intensidad_Alt"] = df_alteracion[columns_elementos_alt].max(axis=1)
df_alteracion["Alt_Dominante"] = df_alteracion[columns_elementos_alt].idxmax(axis=1)
df_alteracion.loc[df_alteracion["Intensidad_Alt"] == 0, "Alt_Dominante"] = "Sin Alteración"

# Clasificación por Zona Hidrotermal
mapa_zonas = {
    "Feldespato Potásico": "Potásica/Calco-sódica",
    "Albitización": "Potásica/Calco-sódica",
    "Actinolita": "Potásica/Calco-sódica",
    "Silicificación": "Fílica/Silícea",
    "Sericítica": "Fílica/Silícea",
    "Turmalina": "Fílica/Silícea",
    "Clorita": "Propilítica",
    "Epidota": "Propilítica",
    "Calcita": "Propilítica",
    "Argílica": "Argílica",
    "Sin Alteración": "Sin Alteración"
}

df_alteracion["Zona_Alt"] = df_alteracion["Alt_Dominante"].map(mapa_zonas)
# print(df_alteracion.head(10))

# DataFrame final
columns_df_alt = [
    "ID_Sondaje", "Desde", "Hasta", "Alt_Dominante", "Intensidad_Alt", "Zona_Alt"
]

df_alteracion = df_alteracion[columns_df_alt]
# print(df_alteracion.tail(10))

### ===== ANÁLISIS Y ESTANDARIZACIÓN DF MINERALIZACIÓN ===== ###

print(ds_mineralizacion.columns.to_list())
print(ds_mineralizacion.head(10))
print(ds_mineralizacion.info())

# Selección de columnas y creación del DF
columns_mine = [
    "Nombre_sondaje", "from", "to", "Length", 
    "Oxcu (%)", "lim (%)", "Goe (%)", 
    "Magnetita (%)", "Py (%)", "Cpy (%)"
]

df_mine = ds_mineralizacion[columns_mine].copy()
# print(df_mine.head(10))

# Estandarización nombre columnas
nom_col_mine = {
    "Nombre_sondaje": "ID_Sondaje", 
    "from": "Desde", 
    "to": "Hasta", 
    "Length": "Largo", 
    "Oxcu (%)": "Oxido Cu", 
    "lim (%)": "Limonita",  
    "Goe (%)": "Goethita", 
    "Magnetita (%)": "Magnetita",
    "Py (%)": "Pirita", 
    "Cpy (%)": "Calcopirita"
}

df_mine = df_mine[columns_mine].rename(columns=nom_col_mine)
# print(df_mine.tail(10))

# Limpieza de espacios en ID_Sondaje
df_mine["ID_Sondaje"] = df_mine["ID_Sondaje"].astype(str).str.strip()

# Lista columnas con elementos de alteración
columns_elementos_min = [
    "Oxido Cu", "Limonita", "Goethita", "Magnetita", "Pirita", "Calcopirita"
]

# Rellenar NaN con ceros y convertir a int
df_mine[columns_elementos_min] = df_mine[columns_elementos_min].fillna(0).astype(float)
# print(df_mine.tail(10))

# Extraer la mineralización dominante y su porcentaje observado
df_mine["Pct_Min_Dom"] = df_mine[columns_elementos_min].max(axis=1).round(2)
df_mine["Min_Dominante"] = df_mine[columns_elementos_min].idxmax(axis=1)
df_mine.loc[df_mine["Pct_Min_Dom"] == 0, "Min_Dominante"] = "Sin Mineralización"

mapa_zona_min = {
    "Oxido Cu": "Óxidos", 
    "Limonita": "Óxidos", 
    "Goethita": "Óxidos", 
    "Magnetita": "Óxidos de Hierro (IOCG)", 
    "Pirita": "Súlfuros", 
    "Calcopirita": "Súlfuros",
    "Sin Mineralización": "Sin Mineralización" 
}

df_mine["Zona_Min"] = df_mine["Min_Dominante"].map(mapa_zona_min)
# print(df_mine.tail(10))

# DataFrame final
columns_df_mine = [
    "ID_Sondaje", "Desde", "Hasta", "Min_Dominante", "Pct_Min_Dom", "Zona_Min"
]

df_mine = df_mine[columns_df_mine]

# print(df_mine.tail(10))

### ===== ANÁLISIS Y ESTANDARIZACIÓN DF DESVIACIÓN ===== ###

print(ds_desviacion.columns.to_list())
print(ds_desviacion.head(10))
print(ds_desviacion.info())

# Selección de columnas y creación del DF
columns_desv = [
    "Nombre_sondaje", "Dip", "Azimut"
]

df_desviacion = ds_desviacion[columns_desv].copy()
# print(df_desviacion.head(10))

# Estandarización nombre columnas
nom_col_desv = {
    "Nombre_sondaje": "ID_Sondaje",
    "Dip": "Azimut_Real", # Encabezado de columna invertido con Azimut en el ds 
    "Azimut": "Dip_Real" # Encabezado de columna invertido con Dip en el ds
}

df_desviacion = df_desviacion.rename(columns=nom_col_desv)

# Limpieza de espacios en ID_Sondaje
df_desviacion["ID_Sondaje"] = df_desviacion["ID_Sondaje"].astype(str).str.strip()
# print(df_desviacion)

### ===== CREACIÓN DF FINAL Y MERGE DE ASSAY CON LITOLOGÍA. ALTERACIÓN Y MINERALIZACIÓN POR PTO. MEDIO (SONDAJE) ===== ###

# Creación DataFrame maestro
df_maestro = df_assay.copy()

# Merge DF Maestro y Litología por Pto. Medio
lito_merge = pd.merge(df_maestro[["ID_Sondaje", "ID_Muestra", "Pto_Medio"]], df_litologia, on="ID_Sondaje")
# print(df_litologia.head(5))
# print(lito_merge.head(5))

lito_merge = lito_merge[(lito_merge["Pto_Medio"] >= lito_merge["Desde"]) & (lito_merge["Pto_Medio"] <= lito_merge["Hasta"])]
# print(lito_merge.head(10))

lito_merge = lito_merge[["ID_Muestra", "Codigo_Lito", "Nom_Lito", "Descripcion"]]
# print(lito_merge.tail(20))

# Merge DF Maestro y Alteración por Pto. Medio
alt_merge = pd.merge(df_maestro[["ID_Sondaje", "ID_Muestra", "Pto_Medio"]], df_alteracion, on="ID_Sondaje")
alt_merge = alt_merge[(alt_merge["Pto_Medio"] >= alt_merge["Desde"]) & (alt_merge["Pto_Medio"] <= alt_merge["Hasta"])]
alt_merge = alt_merge[["ID_Muestra", "Alt_Dominante", "Intensidad_Alt", "Zona_Alt"]]
# print(alt_merge.head(10))

# Merge DF Maestro y Mineralización por Pto. Medio
mine_merge = pd.merge(df_maestro[["ID_Sondaje", "ID_Muestra", "Pto_Medio"]], df_mine, on="ID_Sondaje")
mine_merge = mine_merge[(mine_merge["Pto_Medio"] >= mine_merge["Desde"]) & (mine_merge["Pto_Medio"] <= mine_merge["Hasta"])]
mine_merge = mine_merge[["ID_Muestra", "Min_Dominante", "Pct_Min_Dom", "Zona_Min"]]
# print(mine_merge.head(10))

# Unión de DataFrames
df_maestro = pd.merge(df_maestro, lito_merge, on="ID_Muestra", how="left")
df_maestro = pd.merge(df_maestro, alt_merge, on="ID_Muestra", how="left")
df_maestro = pd.merge(df_maestro, mine_merge, on="ID_Muestra", how="left")

# print(df_maestro.head(10))

# Obtención de las coordenadas 3D con Collar y Desviación

angulos_reales = df_desviacion.groupby("ID_Sondaje")[["Azimut_Real", "Dip_Real"]].mean().reset_index()
base_3d = pd.merge(df_collar[["ID_Sondaje", "Este", "Norte", "Elevacion"]], angulos_reales, on="ID_Sondaje")
df_maestro = pd.merge(df_maestro, base_3d, on="ID_Sondaje", how="left")

# print(df_maestro.head(10))

# Obtención de las coordenadas X1, Y1, Z1 y X2, Y2, Z2
az = np.radians(df_maestro["Azimut_Real"])
dip = np.radians(df_maestro["Dip_Real"].abs())

df_maestro["X1"] = (df_maestro["Este"] + df_maestro["Desde"] * np.cos(dip) * np.sin(az)).round(2)
df_maestro["Y1"] = (df_maestro["Norte"] + df_maestro["Desde"] * np.cos(dip) * np.cos(az)).round(2)
df_maestro["Z1"] = (df_maestro["Elevacion"] - df_maestro["Desde"] * np.sin(dip)).round(2)

df_maestro["X2"] = (df_maestro["Este"] + df_maestro["Hasta"] * np.cos(dip) * np.sin(az)).round(2)
df_maestro["Y2"] = (df_maestro["Norte"] + df_maestro["Hasta"] * np.cos(dip) * np.cos(az)).round(2)
df_maestro["Z2"] = (df_maestro["Elevacion"] - df_maestro["Hasta"] * np.sin(dip)).round(2)

# Eliminación de columnas auxiliares
df_maestro = df_maestro.drop(columns=["Este", "Norte", "Elevacion", "Azimut_Real", "Dip_Real"])
print(df_maestro.columns.to_list())
print(df_maestro.head(10))
print(df_maestro.tail(10))
print(df_maestro.info())

# Exportar csv's finales

df_collar.to_csv("data/processed/collar.csv", index=False, encoding="utf-8-sig", float_format="%.2f")
df_maestro.to_csv("data/processed/assay.csv", index=False, encoding="utf-8-sig")
print("¡DataFrames exportados con éxito!")
