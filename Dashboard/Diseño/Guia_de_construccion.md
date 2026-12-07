# Gestión de flota · Diseño del informe ejecutivo

## Preparación

Ubicá la carpeta Dashboard junto al notebook. Fuente_flota.xlsx ya está generado. Para reproducirlo en VS Code, agregá una última celda de código con `%run -i Dashboard/exportar.py` y ejecutá el notebook desde el comienzo. El exportador usa pandas, numpy y openpyxl. Si tu entorno carece de este último, instalalo en el mismo kernel con `%pip install openpyxl`. Cerrá el Excel antes de actualizarlo.

En Power BI Desktop elegí Inicio → Obtener datos → Libro de Excel, seleccioná Fuente_flota.xlsx y cargá sus seis hojas. En la vista Modelo, dejá las seis tablas independientes. Si Power BI creó relaciones automáticamente entre ellas, eliminá esas relaciones antes de armar los gráficos. Cada página usa resúmenes con un nivel de detalle diferente. El cruce entre recorrido e incidencia ya está resuelto dentro de Entregas.

## Diseño común

Lienzo panorámico 16:9, fondo #F5F7F9, texto #172F40, tarjetas blancas. Usá Segoe UI, títulos de página de 24 puntos, títulos de gráficos de 14 y etiquetas de 11 o más. Dejá un margen de 24 px. Alineá títulos arriba, indicadores en una fila debajo y comparaciones en la zona central. Usá azul petróleo #176B79 para el período actual y gris azulado #74869A para el anterior, con leyendas explícitas. Reservá naranja oscuro #B45227 para aumentos de gasto o un foco de atención. Mostrá signo y unidad además del color. En el gráfico índice, el color distingue las dos series: gasto en azul petróleo y km en gris azulado.

## 1. Actividad y costos

Encabezado: «¿Por qué creció el gasto más que el kilometraje?». Subtítulo: «Primeros semestres · Importes en pesos de junio de 2026».

- Tres tarjetas con gasto_actualizado_ars, km_registrados y ars_por_km de Evolucion. Filtrá cada tarjeta por año = 2026 y usá variacion_gasto, variacion_km y variacion_ars_km como referencias porcentuales. Para una única fila sirven Máximo o Valor único.
- Izquierda: gráfico de líneas. Eje categórico año y valores indice_gasto e indice_km de Evolucion. Conservá los cuatro años, con base 100 en 2023. En la información sobre herramientas, incluí el gasto y el kilometraje originales.
- Derecha: cascada. En Cascada seleccioná paso → Ordenar por columna → orden. Usá paso como categoría y suma de ars_por_km como valor; ordená por paso ascendente. El inicio es S1 2025 y el total automático representa S1 2026. Se espera 800,22 → 831,47 ARS/km. Título «Qué rubros explican el cambio en ARS/km».
- Al pie: «El precio por litro en pesos comparables subió 12,88 %. Los litros cargados por cada 100 km pasaron de 22,38 a 22,31».

## 2. Utilización de la flota

Encabezado: «¿Dónde revisar recorridos y capacidad?». Ubicá segmentaciones de año (selección única, 2026 al abrir), base_origen y categoria en una fila. Usá exclusivamente Utilizacion para esta página.

Creá cada medida por separado y formateala como porcentaje con dos decimales.

```dax
Km sin carga % = DIVIDE(SUM(Utilizacion[km_sin_carga]), SUM(Utilizacion[km_registrados]))
```

```dax
Aprovechamiento % = DIVIDE(SUM(Utilizacion[kg_transportados]), SUM(Utilizacion[kg_capacidad]))
```

- Arriba: una tarjeta para cada medida.
- Centro izquierda: barras horizontales por base_origen con Km sin carga %. Agregá al tooltip las sumas de km_sin_carga y km_registrados.
- Centro derecha: barras por categoria con Aprovechamiento %.
- Abajo: matriz con id_vehiculo y categoria en filas, suma de viajes, suma de km_registrados y Km sin carga % en valores. Ordená por km descendente. Las selecciones de barras deben filtrar la matriz. Conservá «Sin informar» para que el total de flota cuadre.

## 3. Disponibilidad y cumplimiento

Encabezado: «¿Dónde se pierde disponibilidad y qué entregas requieren atención?». Comparación fija de los primeros semestres de 2025 y 2026.

```dax
Disponibilidad % = 1 - DIVIDE(SUM(Tecnico[horas_inmovilizadas]), SUM(Tecnico[horas_programadas]))
```

```dax
Preventivo en término % = DIVIDE(SUM(Tecnico[preventivos_en_termino]), SUM(Tecnico[preventivos_programados]))
```

```dax
Puntualidad % = DIVIDE(SUM(Entregas[entregas_en_plazo]), SUM(Entregas[entregas_evaluables]))
```

- Arriba: tres tarjetas con estas medidas. Para cada tarjeta usá medidas por año: por ejemplo, `Puntualidad 2026 = CALCULATE([Puntualidad %], Entregas[año] = 2026)`. Repetí para 2025 y mostrá ese resultado como referencia. Para las dos medidas técnicas usá Tecnico[año]. Formato porcentaje.
- Centro izquierda: barras agrupadas de Inmovilizacion. Eje estado, valor suma de horas y leyenda año. Indicá que son horas dentro de la jornada.
- Centro derecha: barras agrupadas de Entregas. Eje recorrido_normalizado, valor Puntualidad %, leyenda año y tooltip suma de entregas_evaluables.
- Abajo: barras agrupadas de Entregas, con grupo de incidencia como eje, Puntualidad % como valor y año como leyenda. Permití que la selección de recorrido filtre este gráfico. Mantené las tres tarjetas como referencia global con Editar interacciones. Usá escala de 0 a 100 % en ambos gráficos de puntualidad. Aclaración: «La vinculación con una incidencia identifica una asociación; atribuir una demora requiere revisar su secuencia temporal».

## Controles de apertura

Con el primer semestre de 2026 y toda la flota: 1.497.440.937,44 ARS, 1.800.951,36 km, 831,47 ARS/km, 22,40 % de km sin carga, 89,12 % de disponibilidad y 86,61 % de puntualidad. Con incidencia de taller vinculada: 40,41 % de puntualidad. Utilizá porcentajes calculados sobre las sumas de los grupos seleccionados. Guardá el informe como Gestion_de_flota.pbix dentro de Dashboard.

## Montaje sobre los fondos aprobados

Usá un lienzo de 1280 × 720. Los PNG tienen el doble de resolución para conservar nitidez. En Fondo del lienzo, cargá el PNG de la página, ajuste Ajustar y transparencia 0 %. Cada fondo contiene el encabezado y los recuadros vacíos. Para cada objeto visual, usá fondo transparente, borde y sombra desactivados. En Formato del objeto visual → General → Propiedades, cargá estas posiciones. Las coordenadas ya incluyen una pequeña separación con el marco.

| Página y objeto | X | Y | Ancho | Alto |
|---|---:|---:|---:|---:|
| 1 · Tarjeta gasto | 38 | 144 | 385 | 82 |
| 1 · Tarjeta km | 448 | 144 | 385 | 82 |
| 1 · Tarjeta ARS/km | 857 | 144 | 385 | 82 |
| 1 · Líneas | 39 | 259 | 502 | 336 |
| 1 · Cascada | 572 | 259 | 669 | 336 |
| 1 · Texto de combustible | 48 | 631 | 1180 | 44 |
| 2 · Segmentador semestre | 36 | 140 | 273 | 34 |
| 2 · Segmentador base | 331 | 140 | 425 | 34 |
| 2 · Segmentador categoría | 779 | 140 | 464 | 34 |
| 2 · Tarjeta km sin carga | 39 | 191 | 587 | 81 |
| 2 · Tarjeta capacidad | 653 | 191 | 587 | 81 |
| 2 · Barras por base | 39 | 298 | 587 | 188 |
| 2 · Barras por categoría | 653 | 298 | 587 | 188 |
| 2 · Matriz de vehículos | 39 | 511 | 1202 | 183 |
| 3 · Tarjetas técnica, preventivos, puntualidad | 38 / 448 / 857 | 143 | 385 | 82 |
| 3 · Horas por estado | 39 | 268 | 587 | 196 |
| 3 · Puntualidad por recorrido | 653 | 268 | 587 | 196 |
| 3 · Puntualidad por taller | 39 | 495 | 1202 | 190 |

Para los segmentadores, usá listas desplegables compactas. En la página 1, aplicá año 2026 solo en los filtros de cada tarjeta para conservar los cuatro años del gráfico de líneas. Usá títulos alineados a la izquierda, Segoe UI, texto #172F40 y valores principales #176B79. Si una etiqueta aparece cortada, reducí el relleno interno o el tamaño de fuente. En página 3 asigná #74869A a 2025 y #176B79 a 2026 en cada gráfico; el fondo ya trae la leyenda común.

### Navegación

Sobre las tres etiquetas superiores, insertá botones en blanco. Poné relleno transparente y desactivá texto, icono y borde. Activá Acción → Navegación de página y elegí la página de destino correspondiente. Posiciones aproximadas X = 447, 687 y 944, Y = 3, altos = 40 y anchos = 210, 244 y 295. Copiá los tres botones en las otras páginas. Probá las acciones con Ctrl + clic en el modo de edición.
