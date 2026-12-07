# Gestión integral de flota vehicular

**Informe técnico · Actividad, costos y desempeño operativo**

Antonella Perotti · Curso de Análisis de Datos · Proyecto Final Integrador  
Comisión de los miércoles de 18 a 20 h · Diciembre de 2026

### Pregunta de negocio

¿Por qué los costos operativos de la empresa aumentan más rápidamente que su actividad y qué factores podrían estar afectando la eficiencia y el desempeño de la flota vehicular?

En el primer semestre de 2026, la flota recorrió un 18,03 % más de kilómetros que en el mismo período de 2025 y su gasto operativo aumentó un 22,64 %. Los importes de ambos períodos están expresados en pesos argentinos (ARS) de junio de 2026. En promedio, la empresa pasó de gastar 800,22 a 831,47 pesos por kilómetro recorrido. De los rubros analizados, el combustible registró el mayor aumento, con 65,28 pesos más por kilómetro. Los demás rubros, en conjunto, bajaron 34,03 pesos por kilómetro. Así, el aumento total fue de 31,25 pesos por kilómetro.

![Figura 1. Evolución de los primeros semestres y aporte por rubro al cambio de gasto por kilómetro.](figuras/figura-1.png)

Figura 1. Evolución de los primeros semestres y aporte por rubro al cambio de gasto por kilómetro. Fuente: tablero, página «Actividad y costos».

### Alcance del diagnóstico

Para analizar la evolución del gasto operativo y del kilometraje, se compararon los primeros seis meses de cada año entre 2023 y 2026. El diagnóstico se concentra en los dos períodos más recientes: enero a junio de 2025 y enero a junio de 2026. Para esos semestres se examinó qué rubros contribuyeron al cambio en el gasto por kilómetro, cómo se utilizaron los vehículos y cómo variaron la disponibilidad de la flota y la puntualidad de las entregas.

## 1. Herramientas utilizadas

| Herramienta | Función en el Proyecto |
| --- | --- |
| Visual Studio Code y Jupyter | En Visual Studio Code se abrió y ejecutó el notebook de Jupyter. Sus celdas permitieron reunir el código, los resultados, la interpretaciones y las decisiones tomadas durante el análisis. |
| Python y pandas | Se utilizó Python para leer los archivos del ZIP y pandas para preparar y analizar las tablas. Se convirtieron las fechas y los importes al formato necesario para operar con ellos, se unificaron categorías, se relacionaron tablas y se calcularon los indicadores. |
| NumPy y openpyxl | Al preparar la fuente del tablero, se utilizó NumPy para comprobar que los totales coincidieran con los del notebook. Por ejemplo, se verificó que, al agrupar las entregas por recorrido e incidencia, se conservaran las cantidades de entregas evaluables y en plazo de cada año. Con openpyxl se escribieron las seis hojas del archivo Fuente_flota.xlsx desde Python. |
| Excel y Power BI Desktop | El libro de Excel reunió las tablas preparadas. En Power BI Desktop se importó ese libro, se crearon las medidas DAX y se construyeron las tres páginas del tablero con sus indicadores, gráficos y filtros. |

## 2. Preparación e integración de los datos

El manual de procedimientos permitió distinguir qué representa cada registro: un servicio corresponde a una solicitud del cliente, un viaje al desplazamiento de un vehículo y una entrega al registro de lo entregado al cliente. El diccionario de datos permitió identificar los campos que vinculan esas operaciones y verificar que los archivos recibidos coincidieran con el inventario. Desde Python se cargaron directamente los 19 archivos CSV y los 2 archivos JSON del ZIP original. Las columnas de los CSV se leyeron inicialmente como texto para conservar los identificadores y controlar las conversiones posteriores.

Para preparar las tablas se convirtieron los kilómetros, los kilos y los importes a valores numéricos. Se interpretaron los dos formatos de fecha presentes en las fuentes y se conservó la hora cuando era necesaria para evaluar la puntualidad. También se unificaron variantes de escritura como «SIN_CARGA» y «sin carga» en una nueva columna, conservando el dato original. Para comparar gastos de distintos años, se aplicó a cada importe el factor de actualización correspondiente a su mes y se expresaron los resultados en pesos de junio de 2026.

### Control de las relaciones

Los 101.348 viajes tienen identificadores únicos. La tabla de asignaciones registra 123.536 pares servicio–viaje: 35.967 viajes atendieron más de un servicio y 9.360 servicios requirieron dos viajes. Una unión directa habría repetido kilómetros. Se contaron los servicios distintos por viaje antes de unir las tablas y se controlaron la cantidad de viajes y la suma de kilómetros antes y después del cruce.

Para estudiar puntualidad y taller se identificaron las entregas con al menos una incidencia de taller vinculada a su identificador. Cada entrega conservó una sola fila aunque tuviera varias novedades. La categoría del vehículo y la base de origen se incorporaron a través del viaje.

### Del notebook al tablero

El script exportar.py genera Fuente_flota.xlsx con seis hojas. Evolucion y Cascada alimentan los indicadores monetarios y sus variaciones. Utilizacion conserva los viajes y kilómetros por año, base de origen, categoría y unidad. Tecnico, Inmovilizacion y Entregas reúnen las horas, los conteos preventivos y las entregas evaluables y en plazo. Conservar numeradores y denominadores permite recalcular tasas al filtrar.

## 3. Metodología de análisis

### Períodos, indicadores y procedimientos de cálculo

En Python se agruparon los registros de enero a junio de cada año para comparar períodos de igual duración. Se utilizó la fecha correspondiente a cada operación: la salida real para los viajes, la solicitud para los servicios y la fecha comprometida para las entregas. La evolución histórica abarcó los primeros semestres de 2023 a 2026. Para el diagnóstico detallado se compararon los de 2025 y 2026. Los indicadores se calcularon a partir de los totales de cada período y, cuando correspondía, se desagregaron por rubro, base, categoría de vehículo o tipo de recorrido.

| Indicador | Criterio aplicado |
| --- | --- |
| Actividad | Viajes por fecha real de salida y servicios por fecha de solicitud y estado registrado. Para comparar la evolución del gasto y del kilometraje, se asignó el valor 100 a cada indicador en el primer semestre de 2023. El índice de cada semestre se calculó dividiendo su valor por el del primer semestre de 2023 y multiplicando por 100. |
| Gasto total y por km | Importe nominal de cada gasto × factor interno de su mes a junio de 2026. Se suma el gasto actualizado y se divide por los km registrados del mismo semestre. Para el aporte de cada rubro se usa el kilometraje total de la flota en cada año. |
| Precio y abastecimiento | El precio real promedio por litro se ponderó por los litros de las cargas con precio válido. Para calcular el abastecimiento por cada 100 km, se dividieron los litros cargados por los kilómetros registrados de la flota y se multiplicó por 100. Para estimar el consumo, se identificaron dos cargas completas consecutivas del mismo vehículo dentro del semestre. Se sumaron los litros de las segundas cargas y se dividieron por la distancia total recorrida entre esas cargas completas, según el odómetro. El resultado se multiplicó por 100. Solo se incluyeron intervalos con distancia y litros positivos. |
| Utilización | Km clasificados «Sin carga» / km registrados. Capacidad aprovechada = kg transportados / suma de la capacidad de los vehículos por viaje evaluable. Incluye viajes con carga cero y usa los mismos viajes en ambas sumas. |
| Disponibilidad<br> | Primero se calcularon las horas disponibles, restando de las horas programadas aquellas en que el vehículo estuvo inmovilizado dentro de su jornada. Luego se dividieron las horas disponibles por el total de horas programadas y se multiplicó por 100. El porcentaje obtenido indica qué proporción del tiempo previsto estuvo disponible la flota para operar.  |
| Preventivos | Tareas con orden preventiva del vehículo abierta hasta la fecha objetivo inclusive / total de tareas programadas para el semestre. El corte al 30 de junio permite identificar aperturas pendientes de verificación. |
| Cumplimiento comercial | Una entrega evaluable tiene fecha comprometida y fecha efectiva interpretables. Se asigna al semestre de compromiso y cumple el plazo si se realizó hasta la fecha y hora acordadas. Para kilos, se reconoce como máximo la cantidad prevista por entrega antes de sumar. |

Las tasas se expresan en porcentaje. La diferencia entre dos tasas se informa en puntos porcentuales. Los aportes monetarios se calculan con precisión completa y se redondean al presentar los resultados.

A partir de estos indicadores, se seleccionaron los resultados que permiten explicar el aumento del gasto por kilómetro e identificar cambios en la utilización de la flota, su disponibilidad y la puntualidad de las entregas.

## Resultados que explican la brecha de costos

Entre los primeros semestres de 2025 y 2026, el gasto operativo total pasó de 1.221,04 a 1.497,44 millones de pesos, a precios de junio de 2026. El aumento total fue de 276,40 millones.
Si la flota hubiera recorrido los kilómetros de 2026 con el mismo gasto por kilómetro que en 2025, el gasto total habría aumentado en 220,12 millones de pesos. Por lo tanto, el 79,64 % del aumento correspondió a la mayor distancia recorrida. Los 56,28 millones restantes (20,36 %) correspondieron al mayor gasto por kilómetro.

### Combustible: subió el precio por litro

El combustible fue el rubro que más contribuyó al aumento del gasto por kilómetro. Su aporte fue de 65,28 pesos por kilómetro. Las bajas en otros rubros, principalmente en mantenimiento preventivo y reparación correctiva, compensaron parte de esa suba. Así, el gasto operativo total por kilómetro aumentó en 31,25 pesos.
Entre ambos semestres, el precio real promedio del combustible, ponderado por los litros cargados, pasó de 2.283,24 a 2.577,43 pesos por litro, un aumento del 12,88 %. En el mismo período, los litros cargados por cada 100 kilómetros recorridos apenas variaron: pasaron de 22,38 a 22,31. El principal cambio observado en el abastecimiento fue, por lo tanto, el encarecimiento del litro.

Como comprobación complementaria, se estimó el consumo en los tramos comprendidos entre dos cargas completas consecutivas de un mismo vehículo dentro de cada semestre. En esos tramos, el consumo estimado pasó de 21,35 a 20,73 litros por cada 100 km. Esta comparación se limita a los tramos que cumplieron las condiciones de medición.

### Utilización de la flota: más kilómetros por servicio completado

Entre los primeros semestres de 2025 y 2026, la cantidad de viajes pasó de 15.737 a 17.657 (+12,20 %), mientras que las solicitudes de servicio completadas pasaron de 17.338 a 18.036 (+4,03 %). El kilometraje total creció un 18,03 %. Así, por cada servicio completado, la flota recorrió en conjunto unos 100 km en 2026, frente a 88 km en 2025. Este indicador incluye todos los kilómetros de la flota, incluso los de viajes sin una solicitud de servicio asignada.

En el mismo período, la proporción de kilómetros sin carga pasó del 19,35 % al 22,40 %. Esto significa que, por cada 100 km recorridos, la flota hizo aproximadamente 3 km más en vacío que un año antes.

![Figura 2. Utilización en el primer semestre de 2026, con todas las bases y categorías seleccionadas.](figuras/figura-2.png)

Figura 2. Utilización en el primer semestre de 2026, con todas las bases y categorías seleccionadas. Fuente: tablero, página «Utilización de la flota».

En el primer semestre de 2026, Mar del Plata registró la mayor proporción de kilómetros sin carga (25,65 %). El aprovechamiento de la capacidad fue similar en las tres categorías de vehículos, entre el 51,58 % y el 52,08 %. Para decidir en qué base revisar primero los recorridos, conviene considerar tanto el porcentaje de kilómetros sin carga como la cantidad de kilómetros que ese porcentaje representa.

### Hipótesis y decisión operativa

Una posible explicación del aumento de la proporción de kilómetros sin carga es que la flota haya realizado más regresos vacíos o traslados para retirar el siguiente pedido. Para evaluar esta hipótesis, se propone reconstruir la secuencia de viajes de cada vehículo a partir de sus horarios, orígenes y destinos, y consultar con el equipo de operaciones el motivo de los tramos vacíos cuando sea necesario.

Si se identifican regresos vacíos frecuentes y pedidos compatibles con esos recorridos, se recomienda probar la asignación de cargas de regreso en un grupo acotado de trayectos. La decisión de ampliar la prueba dependerá de dos resultados: que disminuya la proporción de kilómetros sin carga y que se mantenga o mejore el porcentaje de entregas en plazo.

## Disponibilidad y cumplimiento comercial

En los primeros semestres de 2025 y 2026 se programaron 306.720 horas de operación por semestre. Las horas de inmovilización dentro de la jornada programada aumentaron de 29.790 a 33.378, por lo que la disponibilidad de la flota bajó del 90,29 % al 89,12 %. De las 3.588 horas adicionales de inmovilización, 3.408 se registraron bajo el estado «fuera de servicio». El historial permite medir la duración de esas inmovilizaciones, aunque no detalla sus motivos.

En el primer semestre de 2026, el 51,04 % de los mantenimientos preventivos programados se inició en término, frente al 46,28 % en el mismo período de 2025. La frecuencia de incidencias de taller fue similar en ambos períodos, con alrededor de 5,6 incidencias por cada 100 viajes.

Ante el aumento del 18,03 % en el kilometraje de la flota, se recomienda revisar si la programación de los mantenimientos preventivos acompañó el mayor uso de los vehículos. Para ello, conviene comenzar por las unidades que más kilómetros recorrieron y comparar la distancia acumulada desde su último mantenimiento con el intervalo previsto para cada una.

![Figura 3. Horas de inmovilización y puntualidad por recorrido y por incidencia vinculada.](figuras/figura-3.png)

Figura 3. Horas de inmovilización y puntualidad por recorrido y por incidencia vinculada. Fuente: tablero, página «Disponibilidad y cumplimiento».

### Dónde revisar las demoras

Entre los primeros semestres de 2025 y 2026, las entregas evaluables aumentaron de 19.037 a 20.235. Se entregaron 937 pedidos más en plazo y 261 más fuera de plazo. En distribución urbana, las entregas aumentaron de 7.567 a 8.317 y la puntualidad bajó del 92,18 % al 90,09 %. En los recorridos regionales, la puntualidad mejoró levemente, del 83,75 % al 84,01 %. Aun así, en el primer semestre de 2026 este grupo concentró 11.707 entregas y quedó por debajo de la puntualidad general de la flota (86,61 %).

En el primer semestre de 2026, llegaron en plazo 379 de las 938 entregas con una incidencia de taller vinculada (40,41 %). Entre las entregas sin incidencia vinculada, el 88,86 % llegó en plazo. Para determinar en qué casos la incidencia contribuyó a la demora, se propone revisar cuándo ocurrió en relación con la salida prevista y la entrega, y si obligó a reprogramar el viaje.

En distribución urbana, se recomienda identificar las rutas y franjas horarias con muchas entregas y una proporción alta de atrasos. Conviene empezar por ellas porque una mejora en su programación podría beneficiar a más pedidos. Si se ajustan los horarios de salida o la asignación de viajes, se propone comparar el porcentaje de entregas en plazo antes y después del cambio.

## 4. Dificultades encontradas

Los datos combinaban dos formatos de fecha, variantes como «SIN_CARGA» y «sin carga», y valores sin informar. Los servicios, viajes, entregas y gastos tenían distintos niveles de detalle. También había importes faltantes y registros de abastecimiento que permitían estimar consumo solo para algunos intervalos.

## 5. Soluciones aplicadas

Se interpretaron por separado los formatos año-mes-día y día/mes/año, conservando la hora para puntualidad. Se mantuvo el recorrido original y se agregó una categoría normalizada. Los faltantes de clasificación quedaron como «Sin informar». En gastos se sumaron los importes disponibles y se documentaron los faltantes: 24 en el primer semestre de 2025 y 25 en el de 2026.

Para evitar duplicaciones al relacionar las fuentes, los kilómetros se sumaron por viaje, los gastos se sumaron por registro de gasto y la puntualidad se calculó por entrega. De este modo, un viaje con varias entregas aporta su distancia una sola vez al kilometraje total.

Para el tablero se conservaron por separado los valores necesarios para calcular cada porcentaje. Por ejemplo, al seleccionar una base o una categoría de vehículo, el porcentaje de kilómetros sin carga se recalcula dividiendo los kilómetros sin carga de esa selección por el total de kilómetros recorridos en ella.

## 6. Utilización de inteligencia artificial

Utilicé ChatGPT como apoyo para escribir y revisar código en Python y medidas DAX, organizar los hallazgos del diagnóstico y diseñar los fondos de las tres páginas del tablero. También lo utilicé para revisar el informe contrastándolo con el notebook y los gráficos, verificar cifras y reformular interpretaciones cuando fue necesario.

## 7. Evaluación del procedimiento

Métodos elegidos. Primero analicé la evolución del gasto operativo y del kilometraje en los primeros semestres de 2023 a 2026. Tomé el primer semestre de 2023 como base 100 para comparar cuánto había crecido cada indicador desde un mismo punto de partida.

Luego concentré el análisis por rubro en los primeros semestres de 2025 y 2026 para explicar el cambio más reciente. Comparé los mismos meses de ambos años y expresé los importes en pesos de junio de 2026 para descontar el efecto de la inflación. El gasto por kilómetro permitió comprobar que la empresa, además de recorrer más distancia, gastó más por cada kilómetro recorrido. Al desglosar ese aumento por rubro, identifiqué al combustible como el principal contribuyente.

Decisiones técnicas. Calculé los kilómetros por viaje, la puntualidad por entrega y los gastos a partir de sus propios registros. Así evité que la distancia de un viaje se contara varias veces cuando incluía más de una entrega. Organicé los datos preparados en Python en un libro de Excel con seis hojas, que utilicé como fuente para Power BI. Esta estructura me permitió conservar el nivel de detalle necesario para cada análisis.

Para los indicadores que responden a filtros, conservé los valores necesarios para recalcular cada porcentaje. Por ejemplo, al seleccionar una base, el tablero divide los kilómetros sin carga de esa base por el total de kilómetros recorridos por sus vehículos. Por último, contrasté los indicadores de Power BI con los resultados del notebook para el mismo período.

Aspectos que mejoraría. Si repitiera el análisis, presentaría para cada base tanto el porcentaje de kilómetros sin carga como la distancia total recorrida en vacío. En el primer semestre de 2026, Mar del Plata tuvo la mayor proporción (25,65 %), mientras que Campana acumuló el mayor volumen, con aproximadamente 121.620 km sin carga. Usaría ambos criterios para seleccionar los trayectos prioritarios y reconstruiría la secuencia de viajes por vehículo. Luego contrastaría esos recorridos con el equipo de Operaciones para identificar cuáles admiten una carga de regreso.

También evaluaría cuántas horas de la jornada programada corresponden a intervalos sin estado informado y cómo podrían afectar la estimación de disponibilidad. Para los períodos registrados como «fuera de servicio», propondría documentar el motivo de cada inmovilización. Para estudiar su impacto en la operación, cruzaría los horarios de inmovilización de cada vehículo con las salidas previstas y reales de sus viajes. En los casos en que una unidad seguía inmovilizada a la hora prevista de salida, revisaría con el equipo de Operaciones si fue necesario demorar el viaje, reasignarlo o reprogramar la entrega.
