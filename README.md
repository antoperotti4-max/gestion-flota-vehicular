# Gestión integral de flota vehicular

**Antonella Perotti** · Proyecto Final Integrador · Curso de Análisis de Datos · Comisión de los miércoles de 18 a 20 h · Diciembre de 2026

¿Por qué el gasto operativo creció más que el kilometraje y qué aspectos de la operación conviene revisar? El proyecto analiza los primeros semestres de 2023 a 2026 y compara en detalle enero–junio de 2025 con enero–junio de 2026. Los importes se expresan en pesos de junio de 2026.

## Consultar el proyecto

- [Informe técnico con gráficos](Informe/INFORME_TECNICO.md)
- [Informe en PDF](Informe/Perotti_Antonella_Informe_Tecnico_Flota.pdf)
- [Notebook de análisis](gestion_flota_vehicular.ipynb)
- [Tablero para abrir en Power BI Desktop](Dashboard/Gestión_de_flota.pbix)
- [Datos preparados para el tablero](Dashboard/Fuente_flota.xlsx)

## Hallazgos principales

Entre los primeros semestres de 2025 y 2026, el gasto operativo aumentó un 22,64 % y el kilometraje creció un 18,03 %. Al valorar los kilómetros adicionales al costo por kilómetro de 2025, la mayor distancia recorrida explica el 79,64 % del aumento del gasto. El 20,36 % restante corresponde al encarecimiento de cada kilómetro, que pasó de 800,22 a 831,47 pesos. El combustible fue el rubro que más contribuyó a esa suba, con un aporte de 65,28 pesos por kilómetro, parcialmente compensado por bajas en otros rubros.

El gasto operativo aumentó un 22,64 % y los kilómetros recorridos un 18,03 %. El gasto por kilómetro pasó de 800,22 a 831,47 pesos. El combustible aportó 65,28 pesos por kilómetro al aumento, parcialmente compensados por bajas en otros rubros.

La proporción de kilómetros sin carga pasó del 19,35 % al 22,40 %. La disponibilidad bajó del 90,29 % al 89,12 % y las entregas en plazo pasaron del 87,14 % al 86,61 %. El informe identifica oportunidades de revisión por base y tipo de recorrido y explica qué datos adicionales permitirían investigar las causas.

## Explorar el tablero

Descargar el archivo de Power BI y abrirlo en Power BI Desktop. Los botones superiores permiten navegar entre **Actividad y costos**, **Utilización de la flota** y **Disponibilidad y cumplimiento**. En la página de utilización se pueden seleccionar el año, la base de origen y la categoría de vehículo.

## Reproducir el análisis y generar el Excel

1. Abrir la carpeta raíz del proyecto en Visual Studio Code con Jupyter y un entorno de Python con pandas, NumPy y openpyxl.
2. Ubicar el ZIP original del curso en `Documentos_Proyecto_4/Flota Vehicular Datasets.zip`. El notebook lee directamente ese archivo comprimido.
3. Abrir `gestion_flota_vehicular.ipynb` y ejecutar sus celdas en orden desde la raíz del proyecto.
4. Desde una celda del notebook, en el mismo kernel y con el Excel cerrado, ejecutar `%run -i Dashboard/exportar.py`. El script usa los resultados del análisis, verifica los totales y genera `Dashboard/Fuente_flota.xlsx` con seis hojas.
5. Para actualizar el tablero en otra computadora, configurar el origen de datos de Power BI con la ubicación local de ese Excel y actualizar.
