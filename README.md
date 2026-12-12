# 📊 Pipeline de Análisis de Ventas E-Commerce

![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Excel](https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)

Proyecto End-to-End de ingeniería y análisis de datos que simula la extracción de registros transaccionales con anomalías, su limpieza automatizada (ETL) y la visualización de KPIs ejecutivos para la toma de decisiones comerciales.

## 🏗️ Arquitectura del Proyecto
`[Java: Generación de Datos Sucios]` ➔ `[Python: Limpieza ETL]` ➔ `[Excel: Dashboard Ejecutivo]`

* **`Java-Generator/`**: Simulación y generación de dataset crudo (`ventas_crudas.csv`) con inyección intencional de datos sucios (cantidades negativas y regiones nulas).
* **`python-analysis/`**: Script de limpieza y transformación (`pandas` y `openpyxl`) que depura anomalías, estandariza fechas y calcula métricas de negocio.
* **`data/`**: Almacenamiento de datos crudos y procesados (`ventas_limpias.xlsx`).
* **`dashboard/`**: Reporte ejecutivo en Excel (`Dashboard_Ejecutivo.xlsx`) con KPIs y gráficos dinámicos.
* **`images/`**: Recursos visuales del proyecto.

## 🖼️ Vista Previa del Dashboard
![Dashboard Ejecutivo](images/dashboard_preview.png)

## 💡 Hallazgos Principales (Insights de Negocio)
1. **Liderazgo en Facturación:** De los **$4.211.926** en ingresos totales y **13.521** unidades vendidas (ticket promedio de **$903,07**), la **Laptop Pro** genera más de $3M, consolidándose como el motor financiero del negocio.
2. **Impacto de la Calidad de Datos:** El pipeline en Python detectó y depuró automáticamente un ~5% de registros corruptos, evitando distorsiones en los indicadores financieros.
3. **Oportunidad en Captura Regional:** La región **Norte** lidera las ventas (~$930k), pero la categoría *"Sin Especificar"* ocupa el tercer lugar en ingresos (~$830k), lo que evidencia la necesidad de hacer obligatorio el campo de región en el sistema de ventas.
