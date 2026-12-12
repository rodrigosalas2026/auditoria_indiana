# Auditoría QA/QC y Exploración Geoquímica - Indiana Gold

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![DAX](https://img.shields.io/badge/DAX-0078D4?style=for-the-badge)

Sistema de Auditoría QA/QC e Inteligencia Geoquímica para la validación de integridad de datos y evaluación de campañas de sondajes de oro y cobre en el prospecto Indiana Gold (Región de Atacama, Chile).

Integra DataSets de exploración (Collar, Survey, Lithology, Alteration, Assay y Control QA/QC) desde bases crudas en Excel (bd_indiana.xls) mediante un flujo automatizado con Python (geo_process.py, audit_qaqc.py), reconstruyendo trayectorias espaciales y desplegando un tablero ejecutivo en Power BI con visualización tridimensional y auditoría estadística de calidad.

---

## Vistas del Tablero

### 1. Exploración Geoquímica y Control Geológico
![Exploración Geoquímica](assets/Control.png)
* **Alcance:** `4` sondajes diamantinos (IND-20-01 a IND-20-04), `960,05` m perforados y `161,23` m muestreados.
* **Leyes medias y máximas:** Ley media de `0,151` g/t Au (máxima de `6,19` g/t Au) y `0,168` % Cu.
* **Controles litológicos y de alteración:** Correlación geoquímica Au vs Cu por mineralogía (óxidos, óxidos de hierro IOCG y sulfuros), distribución por tipo de roca (destacando vetas con `0,46` g/t Au y `0,79` % Cu) y perfil geoquímico en profundidad.

### 2. Auditoría QA/QC e Integridad de Datos
![Auditoría QA/QC](assets/Auditoria.png)
* **Control de calidad:** `13` muestras de control (`8,50` % de inserción QA/QC) entre Blancos, Duplicados y Estándares.
* **Tasa de aprobación:** `61,54` % aprobados (`8` muestras) y `38,46` % con alertas (`5` desviaciones).
* **Detección de anomalías:** Contaminación en blancos (`> 30` ppm Cu), error en duplicados (`RPD > 30 %`) y desviación en estándares (`CU158`).

### 3. Modelo 3D, Planta y Avance Operativo
![Modelo 3D y Avance](assets/3D.png)
* **Desempeño operativo:** `23` días totales de perforación con un rendimiento medio de `43,90` m/día, distribución en planta de collares y profundidad máxima alcanzada de `332,15` m (destacando IND-20-04 en cota 1.522 m s.n.m.).
* **Mineralogía dominante:** Cuantificación de metros mapeados por especie mineral, liderada por Magnetita (`94,56` m) y Pirita (`36,48` m).
* **Visualización espacial:** Modelo tridimensional de trayectorias de sondajes coloreado por ley de oro (`Au ppm`) sincronizado con el avance por sondaje.

---

## Arquitectura del Flujo

1. **Procesamiento Geológico (`src/geo_process.py`):** Limpieza y estructuración de los registros crudos (`bd_indiana.xls`) para generar las tablas relacionales (`collar.csv` y `assay.csv`).
2. **Auditoría QA/QC (src/audit_qaqc.py):** Evaluación estadística de blancos, duplicados y estándares certificados, calculando el error relativo porcentual (`RPD`) y exportando `control_qaqc.csv`.
3. **Visualización (powerbi/):** Tablero ejecutivo de 3 páginas en Power BI Desktop (`Proyecto Indiana.pbix`) con medidas `DAX`, `íconos vectoriales SVG` y `reporte en PDF`.

---

## Estructura del Proyecto

```text
auditoria_indiana/
|-- assets/          # Capturas PNG del tablero
|-- data/            # Bases crudas y procesadas locales
|-- powerbi/         # Archivo .pbix, recursos SVG y PDF
|-- src/             # Scripts Python (geo_process.py, audit_qaqc.py)
|-- requirements.txt
|-- readme.md
```

---

## Instalación y Uso

### 1. Prerrequisitos
* **Python 3.9+**
* **Power BI Desktop** (con soporte de scripting en Python habilitado)

### 2. Configuración del Entorno
Clona el repositorio e instala las dependencias necesarias:

```bash
git clone https://github.com/rodrigosalas2026/auditoria_indiana
cd auditoria_indiana
pip install -r requirements.txt
```

### 3. Ejecución del Pipeline
1. **Procesamiento de sondajes:** Corre `python src/geo_process.py` para limpiar la base cruda y exportar los archivos de collares y ensayos.
2. **Auditoría QA/QC:** Corre `python src/audit_qaqc.py` para evaluar blancos, duplicados y estándares, generando la tabla de control.
3. **Visualización:** Abre el archivo `powerbi/Proyecto Indiana.pbix` en Power BI Desktop y actualiza la ruta hacia `data/processed/`.

## Fuente de Datos y Nota Legal

* **Fuente:** Elaboración propia a partir de datos públicos extraídos de **SIGEX - Sernageomin (Chile)**.
* **Aviso:** La identidad corporativa (*Indiana Gold*) se creó exclusivamente con fines de portafolio técnico.