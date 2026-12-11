# practica_puntos_histogramas.R — Práctica guiada 4b-bis (R)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R
#
# Requiere: ggplot2, dplyr.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"

guardar <- function(p, nombre, width = 7, height = 4.2) {
  ggsave(file.path("figuras", paste0(nombre, ".png")), p,
         width = width, height = height, dpi = 150, bg = "white")
}

# TODO 0: crea la carpeta figuras/ si no existe.
#         Pista: dir.create("figuras", showWarnings = FALSE)
dir.create("figuras", showWarnings = FALSE)

# ---------------------------------------------------------------------------
# TODO 1: carga data/ventas_express.csv en `ventas` e inspecciona la estructura
#         Pista: read.csv("data/ventas_express.csv"); str(ventas); head(ventas)
# ---------------------------------------------------------------------------
ventas <- read.csv("data/ventas_express.csv", stringsAsFactors = FALSE)
ventas$fecha <- as.Date(ventas$fecha)

cat("FORMA DEL DATAFRAME\n")
print(dim(ventas))
cat("\nTIPOS DE DATOS\n")
print(str(ventas))
cat("\nPRIMERAS FILAS\n")
print(head(ventas))

# ---------------------------------------------------------------------------
# TODO 2: tablas resumen por tienda y por tipo_dia
#         Columnas: n, media, mediana, desv, minimo, maximo.
#         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
#         Pista: group_by(...) |> summarise(n = n(), media = mean(ventas), ...)
# ---------------------------------------------------------------------------
medidas <- c("n", "media", "mediana", "desv", "minimo", "maximo")

resumen_tienda <- ventas |>
  group_by(tienda) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  arrange(desc(mediana))

resumen_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(
    n = n(),
    media = mean(ventas),
    mediana = median(ventas),
    desv = sd(ventas),
    minimo = min(ventas),
    maximo = max(ventas),
    .groups = "drop"
  ) |>
  mutate(tipo_dia = factor(tipo_dia, levels = c("Laborable", "Fin de semana"))) |>
  arrange(tipo_dia)

conteos_tienda <- ventas |> count(tienda)
conteos_tipo <- ventas |> count(tipo_dia)
total_faltantes <- sum(is.na(ventas))

stopifnot(nrow(ventas) == 120)
stopifnot(length(unique(ventas$tienda)) == 4)
stopifnot(all(conteos_tienda$n == 30))
stopifnot(conteos_tipo$n[conteos_tipo$tipo_dia == "Laborable"] == 80)
stopifnot(conteos_tipo$n[conteos_tipo$tipo_dia == "Fin de semana"] == 40)
stopifnot(total_faltantes == 0)

cat("\nVERIFICACIÓN\n")
cat(sprintf("Registros totales: %d\n", nrow(ventas)))
cat(sprintf("Tiendas: %d\n", length(unique(ventas$tienda))))
cat("Días por tienda:\n")
print(conteos_tienda)
cat("Registros por tipo de día:\n")
print(conteos_tipo)
cat(sprintf("Valores faltantes: %d\n", total_faltantes))

cat("\nRESUMEN POR TIENDA\n")
print(resumen_tienda)
cat("\nRESUMEN POR TIPO DE DÍA\n")
print(resumen_tipo)

# ---------------------------------------------------------------------------
# TODO 3: ordena las tiendas por mediana descendente y conviértelas en factor.
#         Pista: levels = resumen_tienda$tienda (después de arrange(desc(mediana)))
#         Convierte tipo_dia en factor con niveles c("Laborable", "Fin de semana").
# ---------------------------------------------------------------------------
niveles_tienda <- resumen_tienda$tienda
ventas$tienda <- factor(ventas$tienda, levels = niveles_tienda)
ventas$tipo_dia <- factor(ventas$tipo_dia, levels = c("Laborable", "Fin de semana"))

# ---------------------------------------------------------------------------
# TODO 4: gráfico de puntos por tienda
#         - geom_jitter(width = 0.16, height = 0, alpha = 0.65, color = AZUL)
#         - mediana de cada tienda: stat_summary(fun = median, fun.min = median,
#           fun.max = median, geom = "errorbar", width = 0.5, color = ORO)
#         - labs(title, x = "Tienda", y = "Ventas diarias (USD)")
#         - coord_cartesian(ylim = c(0, 4000)) + theme_minimal()
#         - Guardar "puntos_ventas_tienda".
# ---------------------------------------------------------------------------
p_tienda <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.65, color = AZUL) +
  stat_summary(
    fun = median, fun.min = median, fun.max = median,
    geom = "errorbar", width = 0.5, color = ORO, linewidth = 1
  ) +
  labs(
    title = "Ventas diarias del piloto Express por tienda",
    x = "Tienda",
    y = "Ventas diarias (USD)"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()

guardar(p_tienda, "puntos_ventas_tienda")

# ---------------------------------------------------------------------------
# TODO 5: los mismos puntos, coloreados por tipo_dia
#         - aes(color = tipo_dia) + scale_color_manual(values = c("Laborable" = AZUL,
#           "Fin de semana" = ORO))
#         - Leyenda con labs(color = "Tipo de día").
#         - Guardar "puntos_ventas_tipo_dia".
# ---------------------------------------------------------------------------
p_tipo <- ggplot(ventas, aes(x = tienda, y = ventas, color = tipo_dia)) +
  geom_jitter(width = 0.16, height = 0, alpha = 0.65) +
  scale_color_manual(values = c("Laborable" = AZUL, "Fin de semana" = ORO)) +
  labs(
    title = "Ventas diarias por tienda y tipo de día",
    x = "Tienda",
    y = "Ventas diarias (USD)",
    color = "Tipo de día"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()

guardar(p_tipo, "puntos_ventas_tipo_dia")

# ---------------------------------------------------------------------------
# TODO 6: histogramas de 10 y 40 intervalos
#         - geom_histogram(bins = b, boundary = limites[1], fill = AZUL, color = "white")
#         - limites <- range(ventas$ventas) para que todos los gráficos sean comparables.
#         - coord_cartesian(xlim = c(0, 4000)).
#         - Guardar "hist_bins10" y "hist_bins40".
# ---------------------------------------------------------------------------
limites <- range(ventas$ventas)

for (b in c(10, 40)) {
  p <- ggplot(ventas, aes(x = ventas)) +
    geom_histogram(bins = b, boundary = limites[1], fill = AZUL, color = "white") +
    labs(
      title = paste("Distribución de ventas diarias", b, "intervalos"),
      x = "Ventas diarias (USD)",
      y = "Días"
    ) +
    coord_cartesian(xlim = c(0, 4000)) +
    theme_minimal()

  nombre <- paste0("hist_bins", b)
  guardar(p, nombre)
}

# ---------------------------------------------------------------------------
# TODO 7: histograma elegido (20 intervalos) con media y mediana
#         - geom_vline(xintercept = media, color = ORO) y otra discontinua para la mediana.
#         - subtitle que explique qué línea es cuál.
#         - Guardar "hist_bins20".
# ---------------------------------------------------------------------------
media <- mean(ventas$ventas)
mediana <- median(ventas$ventas)

p20 <- ggplot(ventas, aes(x = ventas)) +
  geom_histogram(bins = 20, boundary = limites[1], fill = AZUL, color = "white") +
  geom_vline(xintercept = media, color = ORO, linewidth = 1) +
  geom_vline(xintercept = mediana, color = "black", linetype = "dashed", linewidth = 1) +
  labs(
    title = "Distribución de ventas diarias (20 intervalos)",
    subtitle = paste0("Línea sólida: media (", round(media, 1), " USD) | Línea discontinua: mediana (", round(mediana, 1), " USD)"),
    x = "Ventas diarias (USD)",
    y = "Días"
  ) +
  coord_cartesian(xlim = c(0, 4000)) +
  theme_minimal()

guardar(p20, "hist_bins20")

# ---------------------------------------------------------------------------
# TODO 8: histograma por tipo de día (dos paneles)
#         - aes(x = ventas, fill = tipo_dia) + geom_histogram(bins = 20, ...)
#         - facet_wrap(~ tipo_dia, ncol = 2)
#         - geom_vline con la mediana de cada grupo (data = medianas por tipo).
#         - coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)).
#         - Guardar "hist_por_tipo_dia" (width = 9.2, height = 4).
# ---------------------------------------------------------------------------
medianas_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(mediana = median(ventas), .groups = "drop")

p_tipo_dia <- ggplot(ventas, aes(x = ventas, fill = tipo_dia)) +
  geom_histogram(bins = 20, boundary = limites[1], color = "white") +
  geom_vline(
    data = medianas_tipo,
    aes(xintercept = mediana),
    color = "black", linetype = "dashed", linewidth = 1
  ) +
  facet_wrap(~ tipo_dia, ncol = 2) +
  labs(
    title = "Distribución de ventas diarias por tipo de día",
    x = "Ventas diarias (USD)",
    y = "Días",
    fill = "Tipo de día"
  ) +
  coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)) +
  theme_minimal() +
  theme(legend.position = "none")

guardar(p_tipo_dia, "hist_por_tipo_dia", width = 9.2, height = 4)

# ---------------------------------------------------------------------------
# TODO 9: verificación final
#         - Imprime los conteos por bin para 10, 20 y 40 con hist(..., plot = FALSE).
#         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
#         - Confirma que hay 6 gráficos en figuras/.
# ---------------------------------------------------------------------------
cat("\nCONTEOS POR BIN\n")
for (b in c(10, 20, 40)) {
  h <- hist(ventas$ventas, breaks = b, xlim = limites, plot = FALSE)
  cat(sprintf("%d bins (suma=%d): %s\n", b, sum(h$counts), paste(h$counts, collapse = ", ")))
}

columnas_extremos <- c("fecha", "dia_semana", "tienda", "tipo_dia", "ventas", "clientes")

mas_bajos <- ventas[order(ventas$ventas)[1:3], columnas_extremos]
mas_altos <- ventas[order(ventas$ventas, decreasing = TRUE)[1:3], columnas_extremos]
laborable_mas_alto <- ventas[ventas$tipo_dia == "Laborable", ]
laborable_mas_alto <- laborable_mas_alto[order(laborable_mas_alto$ventas, decreasing = TRUE)[1], columnas_extremos]

cat("\n3 VALORES MÁS BAJOS\n")
print(mas_bajos, row.names = FALSE)
cat("\n3 VALORES MÁS ALTOS\n")
print(mas_altos, row.names = FALSE)
cat("\nLABORABLE MÁS ALTO\n")
print(laborable_mas_alto, row.names = FALSE)

figuras_esperadas <- c(
  "puntos_ventas_tienda.png",
  "puntos_ventas_tipo_dia.png",
  "hist_bins10.png",
  "hist_bins20.png",
  "hist_bins40.png",
  "hist_por_tipo_dia.png"
)
figuras_existentes <- list.files("figuras", pattern = "\\.png$")

stopifnot(all(figuras_esperadas %in% figuras_existentes))
cat(sprintf("\nConfirmación: se generaron los %d gráficos esperados.\n", length(figuras_esperadas)))
cat(figuras_existentes, sep = "\n")
cat("\nListo: revisa los gráficos en figuras/\n")
