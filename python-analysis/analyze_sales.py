from pathlib import Path
import pandas as pd

# Rutas relativas basadas en la ubicación de este script (ecommerce-analytics-pipeline/python-analysis)
BASE_DIR = Path(__file__).resolve().parent.parent
RUTA_RAW = BASE_DIR / "data" / "raw" / "ventas_sucias.csv"
RUTA_PROCESSED = BASE_DIR / "data" / "processed" / "ventas_limpias.xlsx"

# 1. Extracción: cargar datos crudos
df = pd.read_csv(RUTA_RAW)
total_inicial = len(df)
print(f"Registros iniciales cargados: {total_inicial}")

# Auditoría rápida de problemas antes de limpiar
cantidades_invalidas = (df["Cantidad"] <= 0).sum()
regiones_vacias = df["Region"].isna().sum(
) + (df["Region"].astype(str).str.strip() == "").sum()
print(f"Registros con Cantidad <= 0: {cantidades_invalidas}")
print(f"Registros sin Región especificada: {regiones_vacias}")

# 2. Limpieza de datos
# Eliminar filas con cantidad 0 o negativa
df_limpio = df[df["Cantidad"] > 0].copy()

# Limpiar espacios en blanco y reemplazar vacíos/nulos en Region por 'Sin Especificar'
df_limpio["Region"] = (
    df_limpio["Region"]
    .fillna("")
    .astype(str)
    .str.strip()
)
df_limpio.loc[df_limpio["Region"] == "", "Region"] = "Sin Especificar"

# Convertir Fecha a formato fecha estándar y crear columna Mes (AAAA-MM)
df_limpio["Fecha"] = pd.to_datetime(df_limpio["Fecha"], errors="coerce")
df_limpio = df_limpio.dropna(subset=["Fecha"])
df_limpio["Mes"] = df_limpio["Fecha"].dt.to_period("M").astype(str)

# 3. Transformación: calcular ingreso total por fila
df_limpio["Total_Venta"] = df_limpio["Cantidad"] * df_limpio["Precio_Unitario"]

# 4. Cálculo de KPIs / resúmenes útiles
kpis_producto = (
    df_limpio.groupby("Producto", as_index=False)
    .agg(
        Transacciones=("ID_Venta", "count"),
        Unidades_Vendidas=("Cantidad", "sum"),
        Ingresos_Totales=("Total_Venta", "sum"),
    )
    .sort_values(by="Ingresos_Totales", ascending=False)
)

kpis_region = (
    df_limpio.groupby("Region", as_index=False)
    .agg(
        Transacciones=("ID_Venta", "count"),
        Unidades_Vendidas=("Cantidad", "sum"),
        Ingresos_Totales=("Total_Venta", "sum"),
    )
    .sort_values(by="Ingresos_Totales", ascending=False)
)

kpis_mes = (
    df_limpio.groupby("Mes", as_index=False)
    .agg(
        Transacciones=("ID_Venta", "count"),
        Unidades_Vendidas=("Cantidad", "sum"),
        Ingresos_Totales=("Total_Venta", "sum"),
    )
    .sort_values(by="Mes", ascending=True)
)

# 5. Carga: exportar a Excel con múltiples hojas
RUTA_PROCESSED.parent.mkdir(parents=True, exist_ok=True)

with pd.ExcelWriter(RUTA_PROCESSED, engine="openpyxl") as writer:
    df_limpio.to_excel(writer, sheet_name="Base_Limpia", index=False)
    kpis_producto.to_excel(writer, sheet_name="KPIs_Producto", index=False)
    kpis_region.to_excel(writer, sheet_name="KPIs_Region", index=False)
    kpis_mes.to_excel(writer, sheet_name="KPIs_Mes", index=False)

print(f"Registros finales válidos: {len(df_limpio)}")
print(f"Archivo Excel generado en: {RUTA_PROCESSED}")
