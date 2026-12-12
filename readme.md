Proyecto Indiana Gold - Auditoría QA/QC y Exploración Geoquímica




Sistema de Auditoría QA/QC e Inteligencia Geoquímica para la validación de integridad de datos y evaluación de campañas de sondajes de oro y cobre en el prospecto Indiana Gold (Región de Atacama, Chile).
Procesa bases de datos crudas de sondajes (bd_indiana.xls) mediante un pipeline automatizado en Python (geo_process.py, audit_qaqc.py), generando tablas normalizadas (collar.csv, assay.csv, control_qaqc.csv) y desplegando un tablero ejecutivo de 3 páginas en Power BI con visualización espacial 3D y control estadístico de calidad.

Vistas del Tablero


1. Exploración Geoquímica y Control Geológico

• Alcance: 4 sondajes diamantinos (IND-20-01 a IND-20-04), 960,05 m perforados y 161,23 m muestreados.
• Leyes medias y máximas: Ley media de 0,151 g/t Au (máxima de 6,19 g/t Au) y 0,168 % Cu.
• Controles litológicos y de alteración: Correlación geoquímica Au vs Cu por mineralogía (óxidos, óxidos de hierro IOCG y sulfuros), distribución por tipo de roca (destacando vetas con 0,46 g/t Au y 0,79 % Cu) y perfil geoquímico en profundidad.

2. Auditoría QA/QC e Integridad de Datos

• Control de calidad: 13 muestras de control analizadas (8,50 % de tasa de inserción QA/QC) distribuidas entre Blancos, Duplicados y Estándares.
• Tasa de aprobación: 61,54 % de controles aprobados (8 muestras) frente a 38,46 % de alertas (5 desviaciones detectadas).
• Detección de anomalías: Evaluación automática de contaminación en blancos (> 30 ppm Cu), error relativo porcentual en duplicados (RPD > 30 %) y desviación respecto al valor certificado en estándares (CU158).

3. Modelo 3D, Planta y Avance Operativo

• Desempeño operativo: 23 días totales de perforación con un rendimiento medio de 43,90 m/día y profundidad máxima alcanzada de 332,15 m (IND-20-04, cota 1.522 m s.n.m.).
• Mineralogía dominante: Cuantificación de metros mapeados por especie mineral, liderada por Magnetita (94,56 m) y Pirita (36,48 m).
• Visualización espacial: Ubicación satelital de collares en planta y modelo tridimensional de trayectorias de sondajes coloreado por ley de oro (Au ppm).

Arquitectura del Flujo

1. Procesamiento Geológico (src/geo_process.py): Limpieza, estructuración de intervalos y generación de tablas relacionales (collar.csv, assay.csv) desde Excel (bd_indiana.xls).
2. Auditoría QA/QC (src/audit_qaqc.py): Validación automatizada de estándares, blancos y duplicados con cálculo de RPD y generación de alertas (control_qaqc.csv).
3. Visualización (powerbi/): Dashboard interactivo en Power BI Desktop (Proyecto Indiana.pbix) con medidas DAX, íconos personalizados SVG y exportación ejecutiva en PDF.

Estructura del Proyecto

text
AuGeo_Ind/
|-- assets/               # Capturas PNG del tablero (Control, Auditoria, 3D)
|-- data/

|   |-- processed/        # Tablas limpias listas para BI (assay.csv, collar.csv, control_qaqc.csv)
|   |-- raw/              # Base de datos cruda (bd_indiana.xls)
|-- powerbi/

|   |-- pdf/              # Exportación ejecutiva del dashboard en PDF
|   |-- resources/        # Íconos vectoriales SVG utilizados en el tablero
|   |-- Proyecto Indiana.pbix
|-- src/                  # Scripts de procesamiento y auditoría QA/QC en Python
|-- requirements.txt
|-- readme.md
Usa el código con precaución.

Instalación y Uso


1. Prerrequisitos

• Python 3.9+
• Power BI Desktop

2. Configuración del Entorno

Clona el repositorio e instala las dependencias necesarias:
bash
git clone https://github.com/rodrigosalas2026/AuGeo_Ind.git
cd AuGeo_Ind
pip install -r requirements.txt
Usa el código con precaución.

3. Ejecución del Pipeline

1. Procesamiento de sondajes: Ejecuta el script principal para limpiar la base cruda y generar las tablas de collares y ensayos:bash
python src/geo_process.py
Usa el código con precaución.
2. Auditoría QA/QC: Ejecuta el módulo de control de calidad para evaluar estándares, blancos y duplicados:bash
python src/audit_qaqc.py
Usa el código con precaución.
3. Visualización: Abre el archivo powerbi/Proyecto Indiana.pbix en Power BI Desktop y actualiza el origen de datos apuntando a la carpeta data/processed/.

Fuente de Datos y Nota Legal

• Fuente: Elaboración propia a partir de datos públicos de exploración extraídos de SIGEX - Sernageomin (Chile).
• Aviso: La identidad corporativa (Indiana Gold) fue creada exclusivamente con fines de portafolio técnico.