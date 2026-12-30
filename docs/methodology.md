# Guía de lectura del análisis

[Portada](../README.md) · [Capítulo de metodología](../report/thesis.pdf#page=30) · [Figuras y código](traceability.md) · [Datos y créditos](data-and-dependencies.md) · [Índice de código](../agn_project/README.md)

Un cubo del instrumento Multi Unit Spectroscopic Explorer (MUSE) contiene dos ejes de posición y uno de longitud de onda. Cada elemento espacial, o *spaxel*, aporta un espectro. Para medir señales débiles se agrupan spaxels vecinos en un *bin*. La práctica usa agrupaciones para el continuo estelar y para las líneas de emisión. La correspondencia entre cada espectro y su posición permite volver del ajuste a un mapa.

Los números identifican celdas físicas de `tesis.ipynb`, contando títulos y vacías desde 1. Las etapas conservan el orden de lectura y las variables de una sesión compartida. Los contadores históricos retroceden, se repiten y a veces faltan. Las etapas no constituyen una secuencia de ejecución comprobada.

## El continuo de NGC1142

El espectro observado combina la luz de las estrellas y las líneas de emisión del gas. En esta figura, los trazos rojos y amarillos muestran el ajuste del continuo para dos regiones de NGC1142. Los picos de emisión sobresalen del modelo estelar.

<p align="center">
  <a href="../figures/stellar_cont.pdf"><img src="previews/stellar_cont.png" width="73%" alt="Espectros de dos regiones de NGC1142 con los modelos de continuo estelar en rojo y amarillo."></a>
</p>

[Figura original](../figures/stellar_cont.pdf) · [Pie y sección del informe](../report/thesis.pdf#page=35) · [Código de la figura](../agn_project/stages/06_figures.py#L4-L39)

<details>
<summary>Seguir el ajuste desde el cubo de MUSE hasta la figura</summary>

1. **Localizar el objeto.** La [tabla de la muestra](../report/thesis.pdf#page=29) identifica NGC1142 como Sy2. La [celda 18](../agn_project/stages/01_preparation.py#L820) lee `df_matched.csv` y el [índice de cubos](../agn_project/config_cubes.yaml). La [23](../agn_project/stages/01_preparation.py#L997) llama explícitamente a `loading_parameters_cube` para NGC1142 con objetivos 35 y 15. La salida almacenada menciona `../../cubes/NGC1142.fits`.
2. **Conservar la geometría.** La [celda 20](../agn_project/stages/01_preparation.py#L828) aplica la selección espacial, exige ruido finito y positivo en las dos ventanas y agrupa el continuo con teselación de Voronoi. Guarda los espectros, la varianza, las longitudes de onda, la máscara y los identificadores de bin. El parámetro `target_sn_line` figura en la firma. Aquí solo se ve la escritura de `bin_num_cont.npy`.
3. **Buscar el modelo.** NGC1142 abre la lista de ocho objetos de la [celda 57](../agn_project/stages/02_continuum.py#L522). Allí se configuran las plantillas E-MILES y se llama a [`ppxf_single_bin`](../agn_project/stages/01_preparation.py#L345). El código prevé guardar `cont_fit.npy`, `weights.npy` y `ppxf_fit.csv`. Las coincidencias de nombres documentan el intercambio previsto de archivos. El registro del bucle no permite certificar que terminara.
4. **Leer las curvas.** La [celda 122](../agn_project/stages/06_figures.py#L5) fija el directorio de NGC1142 y selecciona las columnas de `spectra` con `mask_sn`. En la 123, `cont_example(j)` toma la mediana por longitud de onda de las columnas asignadas al bin y calcula la edad en miles de millones de años como $10^{\mathrm{log\_age}}/10^9$. Observación y modelo se dividen por la misma mediana del espectro observado.
5. **Contrastar con el pie.** El bin 0 aparece arriba con desplazamiento 0.5 y ajuste rojo. El 525 aparece abajo con ajuste amarillo. El comentario inicial menciona 600, pero las asignaciones son 0 y 525. La [escritura](../agn_project/stages/06_figures.py#L39) termina en `figures/stellar_cont.pdf`. Tanto la leyenda como el pie indican 3.12 y 3.01 Gyr, respectivamente. Son cifras del trabajo original.

</details>

## 1. Preparación de la sesión y de los cubos

La [primera etapa](../agn_project/stages/01_preparation.py) reúne importaciones, estilos de Matplotlib, definiciones que leen variables globales y preparación del catálogo. El [fragmento de IPython](snippets.md) conserva la consulta de versión. El lector FITS y parte de la implementación de pPXF se describen en [dependencias](data-and-dependencies.md#procedencia-del-código).

La [selección de spaxels](../agn_project/stages/01_preparation.py#L260) filtra la relación señal a ruido, identifica regiones conectadas y conserva la mayor, incorporando las posiciones de ambos núcleos. La ventana de continuo es 5100–6000 Å, desplazada según el corrimiento al rojo. El [capítulo 4](../report/thesis.pdf#page=30) describe 4800–7500 Å para el recorte óptico. La celda 23 conserva `lam_range = (4500, 7500)`. Las llamadas comentadas siguen visibles.

Las celdas 7 y 20 definen `build_blr_masks`. Se conservan ambas versiones. Las máscaras de región de líneas anchas (BLR) distinguen las marcas 1 y −1 de cada núcleo. La condición del código asigna 1″ si la separación supera 2 kpc y 0.8″ en otro caso. La celda 20 también modifica `df` y vuelve a escribir el catálogo.

## 2. Estrellas y sustracción del continuo

[Etapa 02](../agn_project/stages/02_continuum.py) · [Sección de ajuste estelar](../report/thesis.pdf#page=31)

El ajuste mediante *Penalized Pixel-Fitting* (pPXF) usa el espectro mediano del bin, su ruido y las plantillas. Se registran velocidad, dispersión, edad, metalicidad, pesos y mejor ajuste. La forma de los pesos depende de `reg_dim` en la sesión. Los espectros con BLR requieren máscaras particulares y el informe advierte que las estimaciones de edad y metalicidad en esos núcleos son menos fiables.

| Objeto o lote | Celdas | Grados aditivo y multiplicativo | REGUL |
| --- | --- | --- | --- |
| Mrk975 y Fairall9 | 26–29 y 31–34 | 4 y 0 | 0 |
| RBS594 y 2MASXJ06054896-2754398 | 36–40 y 42–45 | 6 y 0 | 0 |
| LEDA1659236 | 47–50 | 5 y 0 | 0 |
| CTS28 | 52–55 | 12 y −1 | 0 |
| Otras ocho galaxias | 57 | 12 y 14 | 10 |

La celda 47 conserva en el cuaderno un error de clave `velscale`. Las inspecciones de un bin y los bucles completos se distinguen en el código. La [celda 61](../agn_project/stages/02_continuum.py#L605) fija ESO417-6 y usa `stellar_kinematics`, que también necesita `df`, `wcs` y, con contornos, `white_map`. En la [63](../agn_project/stages/02_continuum.py#L617) cada spaxel recupera el modelo de su bin. El cociente de medianas en la ventana del continuo fija el factor de escala antes de restarlo. El resultado es `spectra_no_cont.npy`.

## 3. Dos escalas para el gas

[Etapa 03](../agn_project/stages/03_gas.py) · [Modelos de emisión](../agn_project/scripts/emission_models.py) · [Diagnósticos BPT](../agn_project/scripts/bpt.py)

**Núcleos.** El [módulo nuclear](../agn_project/scripts/nuclei.py) contiene modelos para distintas marcas BLR, aperturas circulares y suma de flujo con errores en cuadratura. La 69 ya lee `fit_nuclei.csv` por galaxia. No se encontró una llamada a `fit_nuclei_from_row_flux` que produzca esos archivos. Las celdas 71 y 72 intercambian posiciones e identificadores en copias para cinco sistemas. La 72 vuelve a reunir las razones, carga las cabeceras y dibuja los paneles. Las 74–76 transforman píxeles en coordenadas celestes y preparan la tabla.

**Bins espaciales.** La [celda 81](../agn_project/stages/03_gas.py#L305) recorre el complemento de Sy2 y salta NGC235A y Mrk975. Usa `bin_num_hb.npy`, espectros sin continuo y varianzas. En la rama sin BLR compara un núcleo estrecho con un modelo que incorpora un ala si la señal a ruido de [O III] supera 20. Acepta el ala cuando el criterio de información bayesiano (BIC) disminuye más de 10. La selección del bucle limita qué archivos de ajuste pueden atribuirse a esta celda.

Las celdas 83–84 llaman a [`construct_bin_maps`](../agn_project/stages/01_preparation.py#L533) y [`plot_line_maps`](../agn_project/stages/01_preparation.py#L608). El flujo estrecho se divide por el número de spaxels del bin. Se reconstruyen también velocidad y dispersión en km/s. La primera función consulta `row_gal` además de su argumento.

**Ionización.** El diagrama de Baldwin, Phillips y Terlevich (BPT) compara los logaritmos de [O III] λ5007/Hβ y [N II] λ6583/Hα. La [celda 12](../agn_project/scripts/bpt.py#L41) agrupa la componente `core`, propaga errores y clasifica las razones. Contiene dos definiciones consecutivas de `_plot_bpt_on_ax`. La segunda incorpora barras de error. En la [86](../agn_project/stages/03_gas.py#L442), cada clase se dibuja sobre el mismo eje. [`plot_bpt_map`](../agn_project/stages/01_preparation.py#L770) depende de `ax`, `ny`, `nx`, `mask_sn` e `idx_good_spaxels` de la sesión. Las celdas 83, 84 y 86 continúan con el siguiente objeto si falta un archivo.

En el [diagrama de CTS28](../figures/bpt/CTS28_nuclei_bpt.pdf), los núcleos se sitúan cerca de la curva de Kewley, en la franja de ±0,1 dex que el estudio describe como compuesta. El [capítulo 5](../report/thesis.pdf#page=56) incluye a CTS28 entre los candidatos a AGN duales por la emisión compatible con actividad nuclear en ambas aperturas y señala la incertidumbre de esa interpretación.

## 4. Formación estelar y dinámica del bulbo

La [etapa 04](../agn_project/stages/04_scaling_relations.md) presenta los métodos descritos en el informe y los dos diagramas originales. El primero compara la tasa de formación estelar de los 14 sistemas con su masa estelar. El segundo relaciona las masas de ocho agujeros negros con la dispersión de velocidades de las estrellas que los rodean.

## 5. Variantes y figuras del informe

- [Etapa 05](../agn_project/stages/05_variants.py), celdas 110–119. Otras rutas para pPXF, aperturas y teselación de Hβ. Requiere objetos previos como `s`, `mask_blr` y `bestfits_ssp`. Mantiene las llamadas originales y el panel alternativo de la 116.
- [Etapa 06](../agn_project/stages/06_figures.py), celdas 122–138. Continuo de NGC1142, [componentes de Hα](../agn_project/scripts/halpha_components.py), curvas BPT, imágenes blancas e identificación de núcleos. En CTS28 la 138 fija cuatro posiciones, mide distancias y extrae los espectros de B y C.
- [Etapa 07](../agn_project/stages/07_appendices.py), celdas 140–146. Imprime texto LaTeX a partir de `df` y búsquedas de archivos. La 143 reutiliza `base_dir` de la 141. Estos bloques permiten cotejar nombres de paneles con los anexos.

<details>
<summary>Índice de los títulos del cuaderno original</summary>

Los 34 textos Markdown del cuaderno son títulos y una nota breve. Se agrupan por ubicación para encontrar cada bloque, conservando la grafía original. La nota de la celda 22 se transcribe sin interpretar su alcance.

| Lectura | Celda y texto |
| --- | --- |
| Preparación | 1 TESIS DE LICENCIATURA · 3 Imports · 6 Opening and cube analysis · 8 ppxf · 10 BPT analisys · 13 Models · 15 Bin maps · 17 Table · 19 Cargando cada cubo · 22 sy checked |
| Ajustes | 24 PPXF · 25 mrk975 · 30 fairall9 · 35 rbs594 · 41 2MASXJ06054896-2754398 · 46 LEDA1659236 · 51 CTS28 · 56 Otras galaxias |
| Mapas y sustracción | 58 mapas estelares · 62 Cubo sin continuo |
| Gas | 65 Fitting Lines · 66 Fitting En Nucleos + Plots · 77 Fit en galaxias · 82 Generate Line Maps · 85 BPT Maps |
| Relaciones y variantes | 88 Cálculo de SFR · 101 Cálculo de $M_{\text{BH}}$ |
| Figuras | 120 Figuras extra · 121 continuo estelar · 124 fit models · 130 regiones BPT · 132 white images · 135 identificacion de nucleos |
| Anexos | 139 anexos |

</details>

[Volver al código](../agn_project/README.md) · [Explorar NGC1142](atlas.md#ngc1142)
