import pandas as pd
# 1.1
df_ventas = pd.read_csv('ventas.csv')
df_marketing = pd.read_csv('marketing.csv')

print(f'*ventas :{df_ventas.shape[0]} filas, {df_ventas.shape[1]} columnas') #tuplas *(filas, columnas)
print(f'*marketing :{df_marketing.shape[0]} filas, {df_marketing.shape[1]} columnas')

# 1.2
df_ventas_temp = df_ventas.copy()

df_ventas_temp['precio_num'] = (
    df_ventas_temp['precio']
    .str.replace('$', '')
    .str.replace(',', '')
    .astype(float)
)

df_ventas_temp['precio_num'] = pd.to_numeric(df_ventas_temp['precio_num'], errors='coerce')
df_ventas_temp['fecha_venta'] = pd.to_datetime(df_ventas_temp['fecha_venta'], format='%d/%m/%Y')
df_ventas_temp['monto_total'] = df_ventas_temp['precio_num'] * df_ventas_temp['cantidad']
df_ventas_temp['mes'] = df_ventas_temp['fecha_venta'].dt.month

ventas_enero = df_ventas_temp[df_ventas_temp['mes'] == 1]['monto_total'].sum()
ventas_febrero = df_ventas_temp[df_ventas_temp['mes'] == 2]['monto_total'].sum()
ventas_marzo = df_ventas_temp[df_ventas_temp['mes'] == 3]['monto_total'].sum()

# 1.3
# Estructuras de datos: almacenar los datos de ventas utilizando diccionarios dentro de una lista.
data_ventas = [
    {
        'producto': 'Producto A',
        'precio': 1500,
        'cantidad': 3
    },
    {
        'producto': 'Producto B',
        'precio': 2500,
        'cantidad': 2
    },
    {
        'producto': 'Producto C',
        'precio': 1000,
        'cantidad': 5
    }
]

# Calcular el ingreso total de cada venta
for venta in data_ventas:
    ingreso = venta['precio'] * venta['cantidad']
    print(
        f"Producto: {venta['producto']} | "
        f"Precio: ${venta['precio']} | "
        f"Cantidad: {venta['cantidad']} | "
        f"Ingreso: ${ingreso}"
    )


# 1.4 análisis exploratorio inicial

print("=== INFORMACIÓN DEL DATAFRAME DE VENTAS ===")
df_ventas.info()

print("\n=== PRIMERAS 5 FILAS DE VENTAS ===")
print(df_ventas.head())

print("\n=== ESTADÍSTICAS DESCRIPTIVAS DE VENTAS ===")
print(df_ventas.describe(include='all'))

print("\n=== INFORMACIÓN DEL DATAFRAME DE MARKETING ===")
df_marketing.info()

print("\n=== PRIMERAS 5 FILAS DE MARKETING ===")
print(df_marketing.head())

print("\n=== ESTADÍSTICAS DESCRIPTIVAS DE MARKETING ===")
print(df_marketing.describe(include='all'))

# 1.5 Calidad de datos

print("=== ESTADO INICIAL DE VENTAS ===")
print(f"Cantidad de filas: {len(df_ventas)}")
print(f"Cantidad de columnas: {len(df_ventas.columns)}")
print("\nValores nulos por columna:")
print(df_ventas.isnull().sum())
print(f"\nTotal de valores nulos: {df_ventas.isnull().sum().sum()}")
print(f"Filas duplicadas: {df_ventas.duplicated().sum()}")

print("\n=== ESTADO INICIAL DE MARKETING ===")
print(f"Cantidad de filas: {len(df_marketing)}")
print(f"Cantidad de columnas: {len(df_marketing.columns)}")
print("\nValores nulos por columna:")
print(df_marketing.isnull().sum())
print(f"\nTotal de valores nulos: {df_marketing.isnull().sum().sum()}")
print(f"Filas duplicadas: {df_marketing.duplicated().sum()}")

# Limpiar precio y cantidad antes de calcular el ingreso total
df_ventas_temp['precio'] = (
    df_ventas_temp['precio']
    .astype(str)
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .str.strip()
)
df_ventas_temp['precio'] = pd.to_numeric(df_ventas_temp['precio'], errors='coerce')
df_ventas_temp['cantidad'] = pd.to_numeric(df_ventas_temp['cantidad'], errors='coerce')

df_ventas_temp['ingreso_total'] = df_ventas_temp['precio'] * df_ventas_temp['cantidad']

promedio_general = df_ventas_temp['ingreso_total'].mean()
# print(f'El promedio general es: {promedio_general}')


tabla_alto_rendimiento = df_ventas_temp[df_ventas_temp['ingreso_total'] > promedio_general]

# sort_values
tabla_alto_rendimiento = tabla_alto_rendimiento.sort_values(by='ingreso_total', ascending=False)
print(tabla_alto_rendimiento)


# ETAPA 2.1
# Limpieza de datos

df_ventas_temp = df_ventas.copy()
df_marketing_temp = df_marketing.copy()

# Registrar el estado antes de limpiar
filas_antes = len(df_ventas_temp)
duplicados_antes = df_ventas_temp.duplicated().sum()
nulos_antes = df_ventas_temp.isnull().sum().sum()

# Eliminar filas duplicadas
df_ventas_temp = df_ventas_temp.drop_duplicates().copy()

# Limpiar el precio: eliminar el símbolo $ y las comas
df_ventas_temp['precio'] = (
    df_ventas_temp['precio']
    .astype('string')
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .str.strip()
)

# Convertir precio a número
df_ventas_temp['precio'] = pd.to_numeric(
    df_ventas_temp['precio'],
    errors='coerce'
)

# Convertir cantidad a número
df_ventas_temp['cantidad'] = pd.to_numeric(
    df_ventas_temp['cantidad'],
    errors='coerce'
)

# Completar valores numéricos faltantes usando la mediana
# de cada categoría de producto
for columna in ['precio', 'cantidad']:
    medianas = df_ventas_temp.groupby('categoria')[columna].transform('median')
    mediana_general = df_ventas_temp[columna].median()

    df_ventas_temp[columna] = (
        df_ventas_temp[columna]
        .fillna(medianas)
        .fillna(mediana_general)
    )

# Completar categorías faltantes
df_ventas_temp['categoria'] = (
    df_ventas_temp['categoria'].fillna('Sin categoría')
)

# Limpiar espacios innecesarios en los nombres de productos
df_ventas_temp['producto'] = (
    df_ventas_temp['producto']
    .astype('string')
    .str.strip()
)

# Eliminar registros que no tienen datos esenciales
df_ventas_temp = df_ventas_temp.dropna(
    subset=['producto', 'precio', 'cantidad', 'fecha_venta']
).copy()

# Limpiar los datos de marketing
df_marketing_temp = df_marketing_temp.drop_duplicates().copy()

df_marketing_temp['producto'] = (
    df_marketing_temp['producto']
    .astype('string')
    .str.strip()
)

df_marketing_temp['costo'] = (
    df_marketing_temp['costo']
    .astype('string')
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .str.strip()
)

df_marketing_temp['costo'] = pd.to_numeric(
    df_marketing_temp['costo'],
    errors='coerce'
)

# Documentar resultados
print("=== RESULTADOS DE LA LIMPIEZA ===")
print(f"Filas iniciales: {filas_antes}")
print(f"Duplicados detectados inicialmente: {duplicados_antes}")
print(f"Filas actuales: {len(df_ventas_temp)}")
print(f"Filas eliminadas en total: {filas_antes - len(df_ventas_temp)}")
print(f"Nulos iniciales: {nulos_antes}")
print(f"Nulos finales en ventas: {df_ventas_temp.isnull().sum().sum()}")
print(f"Duplicados finales en ventas: {df_ventas_temp.duplicated().sum()}")
print(f"Nulos finales en marketing: {df_marketing_temp.isnull().sum().sum()}")


# ETAPA 2.2
# Transformación de datos

# Convertir fecha de venta a formato datetime
df_ventas_temp['fecha_venta'] = pd.to_datetime(
    df_ventas_temp['fecha_venta'],
    format='%d/%m/%Y',
    errors='coerce'
)

# Calcular el ingreso total de cada venta
df_ventas_temp['ingreso_total'] = (
    df_ventas_temp['precio'] * df_ventas_temp['cantidad']
)

# Calcular el promedio general de ingresos
promedio_general = df_ventas_temp['ingreso_total'].mean()

# Filtrar ventas que superan el promedio
tabla_alto_rendimiento = df_ventas_temp[
    df_ventas_temp['ingreso_total'] > promedio_general
].copy()

# Ordenar de mayor a menor ingreso
tabla_alto_rendimiento = tabla_alto_rendimiento.sort_values(
    by='ingreso_total',
    ascending=False
)

print("Promedio general de ingresos:", round(promedio_general, 2))
print("\nVentas de alto rendimiento:")
print(tabla_alto_rendimiento[
    ['id_venta', 'producto', 'categoria',
     'precio', 'cantidad', 'ingreso_total']
].head(10))

print(
    "\nCantidad de ventas de alto rendimiento:",
    len(tabla_alto_rendimiento)
)


# ETAPA 2.3
# Resumir las ventas por categoría

resumen_categorias = df_ventas_temp.groupby('categoria').agg(
    ingreso_total=('ingreso_total', 'sum'),
    unidades_vendidas=('cantidad', 'sum'),
    total_transacciones=('id_venta', 'nunique'),
    ingreso_promedio=('ingreso_total', 'mean')
)

resumen_categorias = resumen_categorias.sort_values(
    by='ingreso_total',
    ascending=False
)

print("=== RESUMEN DE VENTAS POR CATEGORÍA ===")
print(resumen_categorias.round(2))

print("\nCategoría con mayores ingresos:")
print(resumen_categorias['ingreso_total'].idxmax())

print(
    "Ingreso generado:",
    round(resumen_categorias['ingreso_total'].max(), 2)
)


# ETAPA 2.4
# Integración de los datos de ventas y marketing

# Resumir las ventas por producto
resumen_ventas_producto = df_ventas_temp.groupby('producto').agg(
    ingresos_ventas=('ingreso_total', 'sum'),
    unidades_vendidas=('cantidad', 'sum'),
    cantidad_ventas=('id_venta', 'nunique')
).reset_index()

# Resumir las campañas de marketing por producto
resumen_marketing_producto = df_marketing_temp.groupby('producto').agg(
    cantidad_campanas=('id_campanha', 'nunique'),
    costo_total_marketing=('costo', 'sum'),
    canales_utilizados=('canal', 'nunique')
).reset_index()

# Combinar ambos resúmenes
df_ventas_marketing = pd.merge(
    resumen_ventas_producto,
    resumen_marketing_producto,
    on='producto',
    how='left'
)

# Completar con cero los productos que no tienen campañas registradas
df_ventas_marketing['cantidad_campanas'] = (
    df_ventas_marketing['cantidad_campanas'].fillna(0)
)

df_ventas_marketing['costo_total_marketing'] = (
    df_ventas_marketing['costo_total_marketing'].fillna(0)
)

df_ventas_marketing['canales_utilizados'] = (
    df_ventas_marketing['canales_utilizados'].fillna(0)
)

# Ordenar por ingresos de ventas
df_ventas_marketing = df_ventas_marketing.sort_values(
    by='ingresos_ventas',
    ascending=False
)

print("=== VENTAS INTEGRADAS CON MARKETING ===")
print(df_ventas_marketing.head(10))

# Identificar los productos con mayores ingresos
print("\n=== PRODUCTO CON MAYORES INGRESOS ===")
print(df_ventas_marketing.iloc[0])

# Cantidad de productos con campañas registradas
productos_con_marketing = (
    df_ventas_marketing['cantidad_campanas'] > 0
).sum()

print(
    "\nProductos con campañas registradas:",
    productos_con_marketing
)

print(
    "Productos sin campañas registradas:",
    (df_ventas_marketing['cantidad_campanas'] == 0).sum()
)


# ETAPA 3: análisis estadístico y exploratorio
# A partir de aquí se utilizan las tablas limpias de la etapa 2.

df_ventas_temp['fecha_venta'] = pd.to_datetime(
    df_ventas_temp['fecha_venta'], format='%d/%m/%Y', errors='coerce'
)
df_ventas_temp['precio'] = pd.to_numeric(df_ventas_temp['precio'], errors='coerce')
df_ventas_temp['cantidad'] = pd.to_numeric(df_ventas_temp['cantidad'], errors='coerce')
df_ventas_temp['ingreso_total'] = df_ventas_temp['precio'] * df_ventas_temp['cantidad']
df_ventas_temp['mes_periodo'] = (
    df_ventas_temp['fecha_venta'].dt.to_period('M').dt.to_timestamp()
)

# 3.1 Estadística descriptiva: tendencia central y dispersión.
columnas_numericas_ventas = ['precio', 'cantidad', 'ingreso_total']
estadisticas_ventas = df_ventas_temp[columnas_numericas_ventas].describe().T
estadisticas_ventas['mediana'] = df_ventas_temp[columnas_numericas_ventas].median()
estadisticas_ventas['moda'] = df_ventas_temp[columnas_numericas_ventas].mode().iloc[0]
estadisticas_ventas['rango'] = (
    df_ventas_temp[columnas_numericas_ventas].max()
    - df_ventas_temp[columnas_numericas_ventas].min()
)
print('\n=== ETAPA 3.1: ESTADÍSTICA DESCRIPTIVA ===')
print(estadisticas_ventas.round(2))

# Serie temporal mensual y resumen por categoría para explorar patrones.
ventas_mensuales = (
    df_ventas_temp.dropna(subset=['mes_periodo'])
    .groupby('mes_periodo', as_index=False)
    .agg(ingreso_total=('ingreso_total', 'sum'), unidades=('cantidad', 'sum'))
    .sort_values('mes_periodo')
)
resumen_categoria_etapa3 = (
    df_ventas_temp.groupby('categoria', dropna=False, as_index=False)
    .agg(ingresos=('ingreso_total', 'sum'), unidades=('cantidad', 'sum'),
         precio_promedio=('precio', 'mean'), transacciones=('id_venta', 'nunique'))
    .sort_values('ingresos', ascending=False)
)
print('\n=== ETAPA 3.2: VENTAS POR CATEGORÍA ===')
print(resumen_categoria_etapa3.round(2).to_string(index=False))

# Correlación: asociación descriptiva, no prueba causalidad.
correlacion_ventas = df_ventas_temp[
    ['precio', 'cantidad', 'ingreso_total']
].corr(numeric_only=True)
print('\n=== ETAPA 3.3: CORRELACIÓN DE VENTAS ===')
print(correlacion_ventas.round(3))

# 3.4 Consolidación por producto entre ventas y campañas de marketing.
dataset_final = df_ventas_marketing.copy()
dataset_final['ingreso_por_unidad_costo_marketing'] = (
    dataset_final['ingresos_ventas']
    / dataset_final['costo_total_marketing'].replace(0, float('nan'))
)
dataset_final = dataset_final.sort_values('ingresos_ventas', ascending=False)
print('\n=== ETAPA 3.4: DATASET CONSOLIDADO POR PRODUCTO ===')
print(dataset_final.head(10).round(2).to_string(index=False))

# Asociación exploratoria entre actividad/costo de marketing e ingresos.
# Estos agregados no controlan estacionalidad ni otros factores externos.
productos_con_campanas = dataset_final[
    dataset_final['cantidad_campanas'] > 0
]
correlacion_marketing = productos_con_campanas[
    ['ingresos_ventas', 'costo_total_marketing', 'cantidad_campanas',
     'canales_utilizados']
].corr(numeric_only=True)
print('\n=== RELACIÓN EXPLORATORIA ENTRE MARKETING Y VENTAS ===')
print(correlacion_marketing.round(3))

# Integrar clientes únicamente si existe una clave común en ambos archivos.
df_clientes = pd.read_csv('clientes.csv')
if 'id_cliente' in df_ventas_temp.columns and 'id_cliente' in df_clientes.columns:
    df_ventas_clientes = pd.merge(
        df_ventas_temp, df_clientes, on='id_cliente', how='left', validate='many_to_one'
    )
    print('\nVentas y clientes integrados mediante id_cliente.')
    print('Ventas sin cliente asociado:', df_ventas_clientes['nombre'].isna().sum())
else:
    df_ventas_clientes = None
    print('\nNo se unieron clientes con ventas: ventas.csv no contiene id_cliente.')
    print('Se resumen clientes por separado; no se atribuyen compras sin una clave.')
print('\n=== PERFIL DESCRIPTIVO DE CLIENTES ===')
print(df_clientes[['edad', 'ingresos']].describe().round(2))
print('\nClientes por ciudad (10 principales):')
print(df_clientes['ciudad'].value_counts().head(10).to_string())


# ETAPA 4: visualización de datos
# En Google Colab, instalar seaborn o plotly si el entorno lo solicita:
# %pip install seaborn plotly
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.graph_objects as go

sns.set_theme(style='whitegrid')

# 4.1 Matplotlib: evolución temporal de ingresos y unidades.
fig, ejes = plt.subplots(1, 2, figsize=(14, 5))
ejes[0].plot(ventas_mensuales['mes_periodo'], ventas_mensuales['ingreso_total'],
             marker='o', color='#2563eb')
ejes[0].set(title='Ingresos por mes', xlabel='Mes', ylabel='Ingresos')
ejes[0].tick_params(axis='x', rotation=45)
ejes[1].bar(ventas_mensuales['mes_periodo'].dt.strftime('%Y-%m'),
            ventas_mensuales['unidades'], color='#14b8a6')
ejes[1].set(title='Unidades vendidas por mes', xlabel='Mes', ylabel='Unidades')
ejes[1].tick_params(axis='x', rotation=45)
fig.tight_layout()
plt.show()

# 4.2 Seaborn: ingresos por categoría, dispersión y correlaciones.
fig, ejes = plt.subplots(1, 2, figsize=(14, 5))
sns.barplot(data=resumen_categoria_etapa3, x='ingresos', y='categoria',
            color='#6366f1', ax=ejes[0])
ejes[0].set(title='Ingresos por categoría', xlabel='Ingresos', ylabel='Categoría')
sns.scatterplot(data=df_ventas_temp, x='precio', y='cantidad', hue='categoria',
                alpha=0.65, ax=ejes[1])
ejes[1].set(title='Precio y cantidad vendida', xlabel='Precio', ylabel='Cantidad')
ejes[1].legend(title='Categoría', bbox_to_anchor=(1.02, 1), loc='upper left')
fig.tight_layout()
plt.show()

plt.figure(figsize=(6, 4))
sns.heatmap(correlacion_ventas, annot=True, cmap='coolwarm', center=0,
            fmt='.2f', square=True)
plt.title('Correlación entre variables de venta')
plt.tight_layout()
plt.show()

# 4.3 Plotly: dashboard interactivo con ventas, categorías y marketing.
fig_dashboard = make_subplots(
    rows=2, cols=2,
    subplot_titles=('Ingresos mensuales', 'Ingresos por categoría',
                    'Precio y cantidad por venta', 'Ventas y costo de marketing'),
    specs=[[{'type': 'scatter'}, {'type': 'bar'}],
           [{'type': 'scatter'}, {'type': 'bar'}]]
)
fig_dashboard.add_trace(
    go.Scatter(x=ventas_mensuales['mes_periodo'], y=ventas_mensuales['ingreso_total'],
               mode='lines+markers', name='Ingresos'), row=1, col=1)
fig_dashboard.add_trace(
    go.Bar(x=resumen_categoria_etapa3['categoria'], y=resumen_categoria_etapa3['ingresos'],
           name='Ingresos por categoría'), row=1, col=2)
fig_dashboard.add_trace(
    go.Scatter(x=df_ventas_temp['precio'], y=df_ventas_temp['cantidad'], mode='markers',
               marker={'color': df_ventas_temp['ingreso_total'], 'colorscale': 'Viridis',
                       'showscale': True}, text=df_ventas_temp['producto'],
               name='Ventas (color = ingreso)'), row=2, col=1)
productos_dashboard = dataset_final.head(15).sort_values('ingresos_ventas')
fig_dashboard.add_trace(
    go.Bar(x=productos_dashboard['producto'], y=productos_dashboard['ingresos_ventas'],
           name='Ingresos de ventas'), row=2, col=2)
fig_dashboard.add_trace(
    go.Bar(x=productos_dashboard['producto'], y=productos_dashboard['costo_total_marketing'],
           name='Costo de marketing'), row=2, col=2)
fig_dashboard.update_layout(title='Dashboard de ventas y marketing', barmode='group',
                            height=800, template='plotly_white')
fig_dashboard.update_xaxes(title_text='Mes', row=1, col=1)
fig_dashboard.update_yaxes(title_text='Ingresos', row=1, col=1)
fig_dashboard.update_xaxes(title_text='Categoría', row=1, col=2)
fig_dashboard.update_yaxes(title_text='Ingresos', row=1, col=2)
fig_dashboard.update_xaxes(title_text='Precio', row=2, col=1)
fig_dashboard.update_yaxes(title_text='Cantidad', row=2, col=1)
fig_dashboard.update_xaxes(title_text='Producto', row=2, col=2, tickangle=45)
fig_dashboard.update_yaxes(title_text='Monto', row=2, col=2)
fig_dashboard.show()

# Relación exploratoria entre inversión y ventas por producto.
fig_marketing = px.scatter(
    dataset_final, x='costo_total_marketing', y='ingresos_ventas',
    size='cantidad_campanas', color='canales_utilizados', hover_name='producto',
    title='Costo de marketing e ingresos por producto',
    labels={'costo_total_marketing': 'Costo total de marketing',
            'ingresos_ventas': 'Ingresos de ventas',
            'cantidad_campanas': 'Cantidad de campañas',
            'canales_utilizados': 'Canales utilizados'}
)
fig_marketing.show()

# 4.4 Hallazgos para preparar la presentación final.
print('\n=== RESUMEN PARA LA PRESENTACIÓN ===')
print('Ingresos totales:', round(df_ventas_temp['ingreso_total'].sum(), 2))
print('Categoría líder:', resumen_categoria_etapa3.iloc[0]['categoria'])
print('Producto con más ingresos:', dataset_final.iloc[0]['producto'])
print('Mes con más ingresos:', ventas_mensuales.loc[
    ventas_mensuales['ingreso_total'].idxmax(), 'mes_periodo'
].strftime('%Y-%m'))
print('Las correlaciones son asociaciones y no demuestran causalidad.')
