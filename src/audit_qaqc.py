import pandas as pd
import numpy as np

### ===== CARGA DE LOS DATASETS ===== ###

ruta = "data/raw/bd_indiana.xls"

# Carga de los datasets
ds_qaqc = pd.read_excel(ruta, sheet_name="QAQC")
ds_assay_ld = pd.read_excel(ruta, sheet_name="Assay_LD")

### ===== ANÁLISIS Y ESTANDARIZACIÓN TABLA QAQC ===== ###

# Análisis del dataset qaqc
print(ds_qaqc.shape)
print(ds_qaqc.head(5))
print(ds_qaqc.columns)
print(ds_qaqc.info())

# Creación del DataFrame de trabajo
cols = ["Qty Spl", "Nombre_sondaje", "TYPE", "SAMPLER", "Reporte", "Sample.1", 
        "Cu_ppm", "Au_ppm", "Ag_ppm", "Mo_ppm", "Pb_ppm", "Zn_ppm", "As_ppm", "Fe_pct", "S_pct"]

df_qaqc = ds_qaqc[cols].copy()
print(df_qaqc)

# Estandarización nombres de columnas
name_col = {
    "Qty Spl": "Qty_Sample", 
    "Nombre_sondaje": "ID_Sondaje", 
    "TYPE": "Tipo", 
    "SAMPLER": "Sampler",
    "Sample.1": "ID_Muestra"
}

df_qaqc = df_qaqc.rename(columns=name_col)
print(df_qaqc.columns)

# Eliminación de espacios en blanco en str
col_texto = ["Qty_Sample", "ID_Sondaje", "Tipo", "Sampler", "ID_Muestra"]

for col in col_texto:
    df_qaqc[col] = df_qaqc[col].astype(str).str.strip()

# Convertir valores de elementos químicos negativos a positivos
col_elementos = ["Cu_ppm", "Au_ppm", "Ag_ppm", "Mo_ppm", 
                 "Pb_ppm", "Zn_ppm", "As_ppm", "Fe_pct", "S_pct"]

for col in col_elementos:
    df_qaqc[col] = df_qaqc[col].abs()

# Atomizar datos de la columna tipo para mejorar el análisis
df_qaqc["Categoria_QAQC"] = df_qaqc["Tipo"].str.extract("(DUPLICADO|ESTANDAR|BLANCO)", expand=False)
df_qaqc["Subtipo_QAQC"] = df_qaqc["Tipo"].str.extract("(GRUESO|FINO)", expand=False)
df_qaqc["Referencia_QAQC"] = df_qaqc["Tipo"].str.split().str[-1].str.replace("DH00", "DH", regex=False)

# Actualización del DataFrame QAQC
col_final = [
    "Qty_Sample", "Categoria_QAQC", "Subtipo_QAQC", "Referencia_QAQC", "ID_Sondaje", "Sampler", "ID_Muestra",
    "Cu_ppm", "Au_ppm", "Ag_ppm", "Mo_ppm", "Pb_ppm", "Zn_ppm", "As_ppm", "Fe_pct", "S_pct"
]

df_qaqc = df_qaqc[col_final].copy()

print(df_qaqc.head(15))

### ===== ANÁLISIS Y ESTANDARIZACIÓN TABLA ASSAY_LD ===== ###

# Análisis del dataset Assay_LD
print(ds_assay_ld.shape)
print(ds_assay_ld.head(5))
print(ds_assay_ld.columns)
print(ds_assay_ld.info())

# Creación del DataFrame de trabajo
cols_assay = [
    "SAMPLE", "Cu_ppm", "Au_ppm", "Ag_ppm", "Mo_ppm", "Pb_ppm", "Zn_ppm", "As_ppm", "Fe_pct", "S_pct"
]

df_assay = ds_assay_ld[cols_assay].copy()
print(df_assay)

# Estandarización nombres de columnas
df_assay = df_assay.rename(columns={"SAMPLE": "ID_Muestra"})
print(df_assay.columns)

# Eliminación de espacios en blanco en str
df_assay["ID_Muestra"] = df_assay["ID_Muestra"].astype(str).str.strip()

# Convertir valores de elementos químicos negativos a positivos
num_col = [
    "Cu_ppm", "Au_ppm", "Ag_ppm", "Mo_ppm", "Pb_ppm", "Zn_ppm", "As_ppm", "Fe_pct", "S_pct"
]

for col in num_col:
    df_assay[col] = df_assay[col].abs()

print(df_assay.head(5))

### ===== PREPARACIÓN PARA ALERTAS ===== ###

# Inspeccionar duplicados en QAQC
print(df_qaqc[df_qaqc["Categoria_QAQC"] == "DUPLICADO"])

# Preparación df_assay para Merge (Para que al hacer merge no tenga conflicto con columnas del mismo nombre)
column_nuevas = {
    "ID_Muestra": "ID_Muestra_merge",
    "Cu_ppm": "Cu_ppm_merge",
    "Au_ppm": "Au_ppm_merge",

}

assay_merge = df_assay[["ID_Muestra", "Cu_ppm", "Au_ppm"]].rename(columns=column_nuevas).copy()
print(assay_merge)

# Merge entre df_qaqc y assay_merge
df_qaqc = pd.merge(
    df_qaqc,
    assay_merge,
    left_on="Referencia_QAQC",
    right_on="ID_Muestra_merge",
    how="left"
)

df_qaqc = df_qaqc.drop(columns="ID_Muestra_merge")
print(df_qaqc)

# Cálculo del RPD de los controles duplicados

diferencia = abs((df_qaqc["Cu_ppm"]) - df_qaqc["Cu_ppm_merge"])
promedio = (df_qaqc["Cu_ppm"] + df_qaqc["Cu_ppm_merge"]) / 2
df_qaqc["RPD_Cu_pct"] = ((diferencia / promedio) * 100).round(2) 

print(df_qaqc)

### ===== ALERTA CONTROL DE CALIDAD ===== ###

# Creación de alerta de control de calidad Estándares
condiciones = [
    # regla para estándares
    (df_qaqc["Categoria_QAQC"] == "ESTANDAR") & ((df_qaqc["Cu_ppm"] < 4500) | (df_qaqc["Cu_ppm"] > 5500)),
    # regla para blancos
    (df_qaqc["Categoria_QAQC"] == "BLANCO") & (df_qaqc["Cu_ppm"] > 30),
    # regla para duplicados
    (df_qaqc["Categoria_QAQC"] == "DUPLICADO") & (df_qaqc["RPD_Cu_pct"] > 30)

]

resultados = [
    "ALERTA",
    "ALERTA",
    "ALERTA"
]

df_qaqc["Estado_QAQC"] = np.select(condiciones, resultados, default="APROBADO")
print(df_qaqc)

obs_cond = [
    (df_qaqc["Categoria_QAQC"] == "ESTANDAR") & (df_qaqc["Estado_QAQC"] == "ALERTA"),
    (df_qaqc["Categoria_QAQC"] == "BLANCO") & (df_qaqc["Estado_QAQC"] == "ALERTA"),
    (df_qaqc["Categoria_QAQC"] == "DUPLICADO") & (df_qaqc["Estado_QAQC"] == "ALERTA")
]

obs_result = [
    "Estándar fuera de rango certificado",
    "Blanco con rango mayor al permitido (contaminación)",
    "Duplicado con variación RPD > 30%"
]

df_qaqc["Observación"] = np.select(obs_cond, obs_result, default="")
print(df_qaqc)

### ===== EXPORTAR DF FINAL ===== ###

df_qaqc.to_csv("data/processed/control_qaqc.csv", index=False, encoding="utf-8-sig")
print("¡Archivo exportado con éxito!")