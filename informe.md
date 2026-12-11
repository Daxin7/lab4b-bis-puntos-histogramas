# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

| Nombre        |                                                      Github                                                      | Materia                                             |
| ------------- | :---------------------------------------------------------------------------------------------------------------: | --------------------------------------------------- |
| David Jácome | [github.com/Daxin7/lab4b-bis-puntos-histogramas.git](https://github.com/Daxin7/lab4b-bis-puntos-histogramas.git)  | Estadística y Porgamación para Cinecia de datos I |



**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 10/12/2026

## Resumen ejecutivo

El piloto RetailAndina Express muestra ventas diarias concentradas principalmente entre 1500 y 2700 USD, con un promedio global de 1868.3 USD y mediana de 1731.5 USD. Hay una separación clara entre tipos de día: los fines de semana venden aproximadamente 897 USD más que los laborables (mediana de 2470.5 vs 1573.5 USD), y existen días atípicos por ambos extremos (320 y 3781 USD). Antes de escalar el formato, gerencia debe revisar las causas operativas de esos valores extremos y planificar personal e inventario de forma diferenciada por tipo de día.

## 1. Datos y verificación

| Verificación          | Resultado |
| ---------------------- | --------- |
| Registros totales      | 120       |
| Tiendas                | 4         |
| Días por tienda       | 30        |
| Días laborables       | 80        |
| Días de fin de semana | 40        |
| Valores faltantes      | 0         |

4 tiendas × 30 días = 120, y 80 laborables + 40 fines de semana = 120. Que todas las tiendas tengan exactamente la misma cobertura permite comparar sus ventas de forma justa, sin que una tienda aparezca mejor o peor simplemente por tener más días registrados o una mezcla distinta de días laborables y fines de semana.

## 2. Tabla resumen

### Por tienda

| Tienda       |  n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
| ------------ | -: | ----------: | ------------: | ---------------: | ----------: | ----------: |
| Samborondón | 30 |      2115.3 |        1858.0 |            547.5 |        1566 |        3781 |
| Cumbayá     | 30 |      1999.3 |        1780.0 |            456.5 |        1445 |        2738 |
| El Inca      | 30 |      1789.0 |        1589.5 |            440.4 |        1274 |        2558 |
| El Batán    | 30 |      1569.7 |        1482.0 |            503.4 |         320 |        2472 |

### Por tipo de día

| Tipo de día    |   n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
| --------------- | --: | ----------: | ------------: | ---------------: | ----------: | ----------: |
| Laborable       |  80 |      1583.1 |        1573.5 |            242.7 |        1025 |        2534 |
| Fin de semana   |  40 |      2438.8 |        2470.5 |            473.3 |         320 |        3781 |
| **Todos** | 120 |      1868.3 |        1731.5 |            525.9 |         320 |        3781 |

Samborondón tiene la mediana más alta con 1858.0 USD, seguida de Cumbayá con 1780.0 USD. La mediana de fin de semana se separa 897.0 USD de la mediana laborable. La mediana es más estable que la media frente a días atípicos, porque la media es jalada hacia arriba por valores extremos como 3781 USD, mientras que la mediana solo depende del valor central.

## 3. Gráfico de puntos

### Puntos por tienda

![Puntos por tienda](figuras/puntos_ventas_tienda.png)

Se puede visualizar 120 puntos, uno por día y tienda, con tiendas ordenadas por mediana descendente: Samborondón, Cumbayá, El Inca y El Batán. Los puntos se concentran entre 1500 y 2700 USD en las tres primeras tiendas, mientras que El Batán tiene la mayoría de sus puntos entre 1000 y 2000 USD, excepto un punto muy bajo cerca de 320 USD y otro alto cerca de 2472 USD. La mediana marcada por tienda confirma la misma jerarquía de la tabla resumen.

### Puntos coloreados por tipo de día

![Puntos por tipo de día](figuras/puntos_ventas_tipo_dia.png)

Los puntos laborables marcados con color azul se concentran entre aproximadamente 1000 y 2000 USD, mientras que los fines de semana marcados con color oro se ubican entre aproximadamente 2000 USD y 2800 USD, salvo excepciones en ambos grupos. Además, la separación de los dos grupos es clara dado que prácticamente no hay solapamiento entre los clusters principales, lo que explica por qué el histograma general parece tener dos modos.

## 4. Histogramas y elección de intervalos

![Histograma 10 bins](figuras/hist_bins10.png)
![Histograma 20 bins](figuras/hist_bins20.png)
![Histograma 40 bins](figuras/hist_bins40.png)

Los tres histogramas usan los mismos límites de datos de 320 USD a 3781 USD y el mismo eje horizontal de 0 USD a 4000 USD.

| Bins | Lectura                                                                                                                                                          | Problema                                                                                                                                              |
| ---: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
|   10 | Muestra la estructura general con poca actividad debajo de 500, una gran masa entre 1000 y 2000, y otra entre 2000 y 3000, con valores aislados cercanos a 3500. | Se oculta el pico cerca de 1500 y la separación entre laborables y fines de semana, tiene intervalos vacíos y solo 5 barras con 2 o menos días.   |
|   20 | Permite distinguir dos zonas de concentración principales cerca de 1500 y cerca de 2500 USD sin fragmentar excesivamente la distribución.                      | Algunas barras quedan con pocos días, pero la lectura global es clara y estable.                                                                     |
|   40 | Revela huecos y barras con 1 o 2 días que pueden interpretarse como ruido.                                                                                      | Demasiados intervalos para solo 120 observaciones; 17 intervalos vacíos y 26 barras con 2 o menos días, lo que dificulta la interpretación visual. |

**Bins elegidos:** 20

* **Justificación con conteo:** con 20 intervalos los conteos son estables y se aprecian los dos modos principales sin que el ruido de 40 intervalos o el agregado excesivo de 10 intervalos distorsionen la lectura. Además, 20 bins es suficiente para observar el pico laboral alrededor de 1500 USD y el pico de fin de semana alrededor de 2500 USD.

En el histograma de 20 bins, la media de 1868.3 USD está a la derecha de la mediana de 1731.5 USD. Se separan porque la media es jalada hacia arriba por los valores atípicos altos con 3781 USD, 3377 USD, 2738 USD, 2534 USD, mientras que la mediana permanece más resistente cerca del centro de la mayoría de los días.

## 5. Histograma por tipo de día

![Histograma por tipo de día](figuras/hist_por_tipo_dia.png)

El gráfico usa dos paneles con los mismos 20 bins, el mismo rango de 320 USD a 3781 USD y la misma escala vertical, por lo que son directamente comparables.

- **Laborable:** distribución unimodal concentrada principalmente entre 1000 USD y 2000 USD, con una mediana de 1573.5 USD y un solo valor bajo aislado cerca de 1025 USD.
- **Fin de semana:** la distribución es más dispersa, centrada alrededor de 2400 USD–2500 USD, con una mediana de 2470.5 USD, pero con valores tanto muy bajos de 320 USD como muy altos de 3377 USD y 3781 USD.

La forma bimodal del histograma general no es una propiedad interna de cada grupo, es el resultado de mezclar dos grupos distintos como los días laborables con ventas bajas y fines de semana con ventas altas. Al separarlos, cada panel muestra una forma aproximadamente unimodal.

## 6. Días atípicos

| Fecha      | Día | Tienda       | Tipo de día  | Ventas (USD) | Explicación plausible                                             |
| ---------- | ---- | ------------ | ------------- | -----------: | ------------------------------------------------------------------ |
| 2026-11-15 | Dom  | El Batán    | Fin de semana |          320 | Cierre parcial, fallo de sistema o error de registro (8 clientes). |
| 2026-11-21 | Sáb | Samborondón | Fin de semana |         3781 | Promoción especial, evento local o día de pagos (103 clientes).  |
| 2026-11-06 | Vie  | Cumbayá     | Laborable     |         2534 | Promoción de viernes o campaña puntual (62 clientes).            |

Todas las fechas pertenecen al período del piloto (24/10–22/11/2026) y coinciden con el día de la semana indicado. Estas causas son hipótesis operativas por verificar; los datos por sí solos no las demuestran. Un valor puede parecer normal al mirar el total, pero es atípico dentro de su grupo porque entre los laborables es el máximo y el siguiente valor más alto es 2472 USD, separándolo claramente del resto de días laborables.

## 7. Interpretación para gerencia

Las ventas diarias del piloto se distribuyen principalmente entre 1500 USD y 2700 USD, con una diferencia clara de casi 900 USD entre fines de semana y laborables. Tres días se salen del patrón: una venta inusualmente baja de 320 USD y dos inusualmente altas de 3781 USD y 2534 USD. Se recomienda a gerencia verificar las causas operativas de estos extremos antes de escalar, diferenciar personal e inventario por tipo de día, y considerar que la mediana resume mejor el comportamiento típico que la media por la presencia de valores atípicos.

## Checklist antes de entregar

- [X] Las verificaciones cierran en 120, 30 por tienda y 80/40 por tipo.
- [X] La tabla resumen tiene n, media, mediana, desviación, mínimo y máximo.
- [X] Los puntos muestran **una observación por día**, no promedios.
- [X] El jitter es pequeño y no inventa categorías.
- [X] Los tres histogramas usan los mismos límites.
- [X] Los bins elegidos están justificados con los conteos.
- [X] El histograma por tipo de día usa los mismos bins y escala en ambos paneles.
- [X] Hay tres días atípicos con fecha y explicación plausible.
- [X] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [X] El código corre desde la raíz del repositorio y genera los gráficos como PNG en el directorio actual, listos para mover a `figuras/`.
