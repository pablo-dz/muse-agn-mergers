# Figuras, métodos y código

[Portada](../README.md) · [Atlas](atlas.md) · [Índice de código](../agn_project/README.md) · [Informe](../report/README.md) · [Recorrido detallado de NGC1142](methodology.md#el-continuo-de-ngc1142)

El [atlas completo](atlas.md) reúne las figuras de los 14 sistemas. Las tablas siguientes profundizan en 32 paneles del informe. Cada enlace de la primera columna abre un PDF original. Una figura compuesta puede tener varios archivos. La segunda columna indica la figura y la página del PDF, contando desde la portada. Los números de celda son físicos, desde 1.

La evidencia más directa combina una entrada identificada, una operación de escritura y una referencia del informe. Cuando el nombre depende de un bucle, se indica qué permite vincularlo con la galaxia. Esta correspondencia documental no identifica la ejecución exacta que produjo cada PDF.

## Imágenes y método

| Figura y enlace | Figura en la tesis | Archivo y función | Celdas de tesis.ipynb | Evidencia y límites |
| --- | --- | --- | --- | --- |
| Imágenes blancas de [CTS28](../figures/CTS28_white_image.pdf), [Mrk975](../figures/Mrk975_white_image.pdf), [2MASXJ01003490-4752033](../figures/2MASXJ01003490-4752033_white_image.pdf) y [Fairall9](../figures/Fairall9_white_image.pdf) | [Figura 3.1 · pág. 26](../report/thesis.pdf#page=26) | [06 · plot_white_map](../agn_project/stages/06_figures.py#L191-L331) | 133–134 | Mediana sobre el eje espectral. El bucle recorre CName y guarda `{galname}_white_image.pdf`. Los cuatro nombres figuran en el capítulo. |
| [Identificación de núcleos de CTS28](../figures/nuclei_identification.pdf) | [Figura 4.1 · pág. 32](../report/thesis.pdf#page=32) | [06 · distance_kpc y paneles](../agn_project/stages/06_figures.py#L337-L586), [aperturas](../agn_project/scripts/nuclei.py#L69-L77) | 67, 137–138 | CTS28 explícita. Cuatro máximos A–D y espectros de B y C. Nombre de salida fijo. |
| [Continuo de NGC1142](../figures/stellar_cont.pdf) | [Figura 4.2 · pág. 35](../report/thesis.pdf#page=35) | [06 · cont_example y savefig](../agn_project/stages/06_figures.py#L4-L39) | 20, 23, 57, 122–123 | Directorio explícito de NGC1142, bins 0 y 525. Coinciden el nombre, las edades de la leyenda y el pie. |
| [Modelos de Hα](../figures/models_fits.pdf) | [Figura 4.3 · pág. 38](../report/thesis.pdf#page=38) | [06 · extract_nucleus_halpha y paneles](../agn_project/stages/06_figures.py#L46-L149), [evaluate_halpha_components](../agn_project/scripts/halpha_components.py#L7) | 126–128 | Los paneles Core, Broad y Wing usan, en ese orden, CTS28 núcleos 2 y 1 y 2MASXJ01003490-4752033 núcleo 2. Leen ajustes existentes. |
| [Regiones del diagrama BPT](../figures/bpt_example.pdf) | [Figura 4.4 · pág. 42](../report/thesis.pdf#page=42) | [06 · curvas y savefig](../agn_project/stages/06_figures.py#L157-L187) | 131 | Curvas de clasificación y banda de ±0.1 dex. Es un esquema sin puntos de la muestra. |

## Resultados

| Figura y enlace | Figura en la tesis | Archivo y función | Celdas de tesis.ipynb | Evidencia y límites |
| --- | --- | --- | --- | --- |
| NGC235A · [Hβ](../figures/fitting_lines/NGC235A/hbeta_flux.pdf), [O III](../figures/fitting_lines/NGC235A/oiii_5007_flux.pdf), [Hα](../figures/fitting_lines/NGC235A/halpha_flux.pdf), [N II](../figures/fitting_lines/NGC235A/nii_6583_flux.pdf) y [S II](../figures/fitting_lines/NGC235A/sii_6731_flux.pdf) | [Figura 5.1 · pág. 46](../report/thesis.pdf#page=46) | [01 · plot_line_maps](../agn_project/stages/01_preparation.py#L608-L677), [03 · bucles](../agn_project/stages/03_gas.py#L372-L441) | 14, 16, 83–84 | Las salidas de 83 y 84 nombran NGC235A. El archivo de S II lleva 6731 y la función suma el doblete. La 81 salta este objeto. |
| Mrk975 · [Hα](../figures/fitting_lines/Mrk975/halpha_flux.pdf) y [O III](../figures/fitting_lines/Mrk975/oiii_5007_flux.pdf) | [Figura 5.2 · pág. 48](../report/thesis.pdf#page=48) | [01 · escritura de flujo](../agn_project/stages/01_preparation.py#L677), [03 · mapas](../agn_project/stages/03_gas.py#L383) | 14, 16, 83–84 | Mrk975 figura en los registros de ambos bucles. El patrón es `fitting_lines/{galname}/{line_name}_flux.pdf`. La 81 también lo salta. |
| NGC235A · velocidades de [Hβ](../figures/fitting_lines/NGC235A/hbeta_velocity.pdf), [O III](../figures/fitting_lines/NGC235A/oiii_5007_velocity.pdf) y [Hα](../figures/fitting_lines/NGC235A/halpha_velocity.pdf), [dispersión de O III](../figures/fitting_lines/NGC235A/oiii_5007_sigma.pdf) | [Figura 5.3 · pág. 51](../report/thesis.pdf#page=51) | [01 · construct_bin_maps](../agn_project/stages/01_preparation.py#L533) y [plot_line_maps](../agn_project/stages/01_preparation.py#L721-L767) | 16, 83–84 | Sufijos `_velocity` y `_sigma`. Los mapas requieren los ajustes anteriores y la cabecera de cada objeto. |
| Mrk975 · [diagrama](../figures/bpt/Mrk975_bpt_diagram.pdf) y [mapa](../figures/bpt/Mrk975_bpt_map.pdf) | [Figura 5.4 · pág. 53](../report/thesis.pdf#page=53) | [bpt · _plot_bpt_on_ax](../agn_project/scripts/bpt.py#L205-L327), [03 · salidas](../agn_project/stages/03_gas.py#L477-L486) | 12, 16, 86 | El pie identifica a Mrk975. El mapa contiene su nombre. La 86 deriva las dos rutas de CName. |
| CTS28 · [diagrama](../figures/bpt/CTS28_bpt_diagram.pdf) y [mapa](../figures/bpt/CTS28_bpt_map.pdf) | [Figura 5.4 · pág. 53](../report/thesis.pdf#page=53) | [01 · plot_bpt_map](../agn_project/stages/01_preparation.py#L770), [03 · llamadas](../agn_project/stages/03_gas.py#L477-L486) | 12, 16, 86 | El pie y el mapa identifican CTS28. La clasificación por región se distingue del diagnóstico de las aperturas nucleares. |
| [Núcleos de 2MASXJ06054896-2754398](../figures/bpt/2MASXJ06054896-2754398_nuclei_bpt.pdf) | [Figura 5.5 · pág. 59](../report/thesis.pdf#page=59) | [03 · composición y guardado](../agn_project/stages/03_gas.py#L53-L141) | 12, 67–72 | La salida de 72 contiene el nombre completo. Lee los ajustes reunidos en 69. |
| [Núcleos de 2MASXJ05081967+1721483](../figures/bpt/2MASXJ05081967+1721483_nuclei_bpt.pdf) | [Figura 5.6 · pág. 60](../report/thesis.pdf#page=60) | [nuclei · swap_nuclei_list](../agn_project/scripts/nuclei.py#L146), [03 · panel](../agn_project/stages/03_gas.py#L53-L141) | 12, 67–72 | El identificador aparece en la salida y en la lista de intercambio de 72. |
| [Poblaciones estelares de NGC235A](../figures/ppxf/NGC235A_stellar_map.pdf) | [Figura 5.7 · pág. 64](../report/thesis.pdf#page=64) | [01 · stellar_kinematics](../agn_project/stages/01_preparation.py#L396-L521), [02 · objeto](../agn_project/stages/02_continuum.py#L601-L614) | 9, 60–61, 112 | Coincide el patrón de archivo. La 60 asigna NGC235A, la 61 lo reemplaza por ESO417-6 y la 112 depende de la sesión. No se identificó la llamada exacta para este PDF. |

### Diagramas del informe

| Figura original | Método descrito en el informe | Resultados y discusión |
| --- | --- | --- |
| [Formación estelar y masa](../figures/sfr_mstar.pdf) | [Luminosidad de Hα y masa estelar](../report/thesis.pdf#page=71) | [Los cuatro sistemas con brotes](../report/README.md#formación-estelar-y-separación-nuclear) |
| [Masa y dispersión estelar](../figures/mbh_sigma.pdf) | [Componente ancha de Hβ y dinámica del bulbo](../report/thesis.pdf#page=65) | [Comparación con galaxias aisladas y alcance de las mediciones](../agn_project/stages/04_scaling_relations.md#masa-del-agujero-negro-y-dispersión-estelar) |

## NGC1142 en los anexos

| Figura y enlace | Figura en la tesis | Archivo y función | Celdas de tesis.ipynb | Evidencia y límites |
| --- | --- | --- | --- | --- |
| [Imagen blanca](../figures/NGC1142_white_image.pdf) | [Figura A.8 · pág. 104](../report/thesis.pdf#page=104) | [06 · plot_white_map](../agn_project/stages/06_figures.py#L191-L331) | 133–134, 140–141 | El pie y el mapa nombran la galaxia. La 141 enumera los PDF ya existentes. |
| [Diagnóstico nuclear](../figures/bpt/NGC1142_nuclei_bpt.pdf) | [Figura B.5 · pág. 112](../report/thesis.pdf#page=112) | [03 · savefig](../agn_project/stages/03_gas.py#L141), [07 · texto](../agn_project/stages/07_appendices.py#L31) | 12, 67–72, 142 | NGC1142 aparece en la salida de 72. El destino es `bpt/`. La variante de 116 escribe en `fitting_lines/`. |
| [Diagrama](../figures/bpt/NGC1142_bpt_diagram.pdf) y [mapa por bin](../figures/bpt/NGC1142_bpt_map.pdf) | [Figura C.5 · pág. 124](../report/thesis.pdf#page=124) | [03 · guardado](../agn_project/stages/03_gas.py#L477-L486), [07 · paneles](../agn_project/stages/07_appendices.py#L53) | 12, 16, 86, 144 | Dos rutas distintas. El PDF combinado `NGC1142_bpt.pdf` de los intermedios tiene otra disposición. No se deduce ninguna transformación entre ellos. |

La [tabla del capítulo 3](../report/thesis.pdf#page=29) clasifica NGC1142 como Sy2. La [selección previa a la celda 81](../agn_project/stages/03_gas.py#L298-L310) deja fuera ese tipo. Por ello el origen de su `fit_bins.csv` sigue sin establecerse. Los mapas de flujo y cinemática de los anexos D y E, el diagnóstico nuclear y el ejemplo de continuo son productos diferentes.


## Otras series del atlas

| Serie | Referencia del informe | Alcance de la identificación |
| --- | --- | --- |
| Imágenes con aperturas | [Identificación nuclear](../report/thesis.pdf#page=30) | [plot_map_nuclei](../agn_project/stages/01_preparation.py#L97-L258) guarda el patrón de nombre que termina en `_map.pdf`. La llamada depende de cada objeto y de las condiciones de creación de la figura. |
| Mapas de líneas de los 14 sistemas | [Flujo](../report/thesis.pdf#page=129) y [cinemática](../report/thesis.pdf#page=143) | [plot_line_maps](../agn_project/stages/01_preparation.py#L608-L767) contempla ocho líneas y tres magnitudes. Los anexos muestran un subconjunto. |
| Mapas estelares | [Anexo F](../report/thesis.pdf#page=157) | El anexo reúne los mapas de cinemática y poblaciones estelares de ocho sistemas. |
| Otros paneles de nueve sistemas | [Serie complementaria](../figures/fitting_lines/bin_maps/) | Hay 108 mapas por línea y 18 paneles BPT adicionales. La [variante nuclear](../agn_project/stages/05_variants.py#L285) coincide con el patrón de los paneles nucleares en esa rama. No se determinó la ejecución de cada archivo ni una equivalencia con la serie principal. |
