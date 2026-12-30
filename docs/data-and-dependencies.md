# Datos, dependencias y créditos

[Portada](../README.md) · [Metodología](methodology.md) · [Informe](../report/README.md)

## Procedencia de los datos

**Ezequiel Treister** solicitó el tiempo de observación con MUSE en el Very Large Telescope (VLT) del Observatorio Europeo Austral (ESO) como investigador principal del programa 114.27GQ. Él me proporcionó los cubos de datos que utilicé en esta práctica.

El identificador del programa se conserva tal como aparece en la tesis. [Guía de reconocimiento de ESO](https://www.eso.org/sci/observing/policies/publications.html).

## Qué representa la muestra

El [capítulo 3](../report/thesis.pdf#page=24) describe las observaciones de 45 galaxias con MUSE en el VLT en modo de campo amplio (*Wide Field Mode*). La reducción se atribuye al procesamiento estándar de MUSE. El cruce con la muestra de Troncoso et al. (2025) del catálogo BAT AGN Spectroscopic Survey (BASS) acota el estudio a 14 sistemas. Los nombres disponibles en un archivo de configuración abarcan un conjunto distinto.

Los cubos originales superan los 100 GB y no están disponibles. Faltan también el catálogo de trabajo, las cabeceras separadas, las matrices intermedias y los ajustes tabulados. Las imágenes y textos incrustados en el cuaderno se quedaron fuera del repositorio. El [atlas](atlas.md) reúne las figuras del informe, las series complementarias y tres [ilustraciones de contexto con sus créditos](atlas.md#ilustraciones-de-contexto).

## Archivos que intercambian las etapas

Las rutas se transcriben como aparecen en el código. En esta tabla `G` representa el valor de `galname`. La notación `data/G/` indica el subdirectorio de cada objeto.

| Recurso del trabajo | Contenido y uso |
| --- | --- |
| [config_cubes.yaml](../agn_project/config_cubes.yaml) | La celda 18 usa las 16 claves de `galaxies` como índice hacia `../../cubes/`. El lector busca las extensiones `data` y `stat` de los archivos FITS y usa `CRVAL3`, `CD3_3` y `CD2_2` para la escala espectral y espacial. |
| `data/df_matched.csv` | `CName`, `z`, tipo Seyfert, posiciones, separaciones, marcas BLR y columnas de catálogo. La celda 20 actualiza la tabla. La existencia de un cruce anterior en `sampling.ipynb` no identifica cada versión leída. |
| `data/G/header.fits` | Cabecera para el sistema de coordenadas celestes *World Coordinate System* (WCS). La creación de este archivo no se identificó en el cuaderno. |
| `data/G/spectra.npy`, `variance.npy`, `lam.npy`, `mask_sn.npy`, `bin_num_cont.npy` | Productos de la celda 20. Los dos primeros contienen espectros y varianzas por longitud de onda y posición. La máscara selecciona las columnas que se relacionan con los identificadores de bin. |
| `ppxf_data-main/spectra_emiles_9.0.npz` | Plantillas de poblaciones estelares E-MILES. El código usa `lib.sps_lib` y el intervalo de normalización 5070–5950 Å. |
| `data/G/ppxf_fit.csv`, `cont_fit.npy`, `weights.npy` | Parámetros por bin, continuos y pesos. La celda 63 usa el continuo para guardar `spectra_no_cont.npy`. |
| `data/G/bin_num_hb.npy`, `fit_nuclei.csv` | Entradas previas para los diagnósticos. No se identificó una escritura bajo estos nombres en el flujo principal. |
| `data/G/fit_bins.csv`, `maps.npy` | La 81 escribe ajustes para un subconjunto. La 83 prepara mapas. La 84 carga un diccionario NumPy con `allow_pickle=True`. La 86 lee directamente los ajustes. |
| `data/ppxf_params/` y `data/fitting_lines/` | Rutas de las variantes 110–119. El archivo de la 117 se llama `G_bin_num_hb.npy` y está en otro directorio. No se supone una conversión entre esquemas. |
| `../TESIS_LICENCIATURA/figures/` | Destino histórico de numerosas llamadas a `savefig`. Las copias de lectura se localizan en [figuras](../figures/). |

No se observó un cambio de directorio en las celdas. `agn_project/` es la referencia inferida para el YAML y los imports de la edición. El prefijo relativo que usaron las figuras no refleja la disposición actual de las carpetas. Las cadenas se conservaron sin redirigir escrituras. Los scripts incluyen operaciones de guardado y dependen de una sesión previa.

### Configuraciones complementarias

- `config.yaml`, usado por `inspect_cubes.ipynb`, es idéntico a `config_cubes.yaml` en el material conservado.
- `config_cubes_nocont.yaml` enlaza 15 objetos a un volumen local, sin ESO565-18. Lo consultan `fit_nuclei.py` y `fitting_lines.ipynb`. El cuaderno principal obtiene los espectros sin continuo por sustracción.
- Hay 15 archivos de región DS9. La referencia a `mask_regions/` de `scripts/utils.py` está comentada. Las máscaras activas de la práctica se construyen en el cuaderno.

## Bibliotecas observadas

| Uso | Evidencia en el código |
| --- | --- |
| Matrices, tablas y configuración | NumPy, pandas y PyYAML (`yaml`) |
| FITS, coordenadas, unidades y distancias | Astropy, incluido `Planck18 as cosmo`. La cosmología descrita en el [capítulo 2](../report/thesis.pdf#page=23) se mantiene en su fuente. |
| Selección espacial y teselación | SciPy (`signal`, `ndimage`) y VorBin (`voronoi_2d_binning`) |
| Continuo y emisión | `ppxf`, `ppxf_util`, `sps_util` y lmfit |
| Figuras | Matplotlib, `mpl_toolkits` y SciencePlots con los estilos `science` e `ieee` |
| Archivos | `os` y `pathlib` de la biblioteca estándar |

La [consulta histórica](snippets.md) y los metadatos del cuaderno indican Python 3.8.19. Los 546 PDF científicos identifican Matplotlib 3.7.2 como creador. La distribución de pPXF archivada declara 9.4.2. El cuaderno importa `ppxf` por nombre y no fija su ubicación. Ninguno de estos indicios determina por completo el entorno de ejecución.

## Procedencia del código

El trabajo integra preparación de cubos, ajustes por objeto, selección de modelos, diagnósticos y gráficos. Las definiciones extraídas proceden de `tesis.ipynb`. La [etapa 04](../agn_project/stages/04_scaling_relations.md) recoge la metodología y los resultados del informe. El repositorio no incluye los cálculos de esos dos diagramas. Los antiguos archivos de `scripts/` tienen implementaciones paralelas que el cuaderno no importa. Las conexiones `from scripts.…` de esta edición enlazan exclusivamente definiciones del propio cuaderno.

La [licencia de pPXF 9.4.2](https://pypi.org/project/ppxf/9.4.2/#license) de Michele Cappellari prohíbe redistribuir el código del paquete. Hay pasajes coincidentes con el ejemplo de campo integral y con `ppxf_util.py`. Se han omitido `read_data_cube` (7) y `clip_outliers`, `ppxf_fit_and_clean` y `determine_mask` (9). Los puntos de llamada se mantienen. El lector original reorganiza los espectros y las varianzas en escala logarítmica. El ajuste usa máscaras de líneas y un segundo ajuste tras el rechazo de valores atípicos. Las definiciones ausentes incluyen adaptaciones locales. La celda 5 registra una paleta SAURON de procedencia no establecida y también queda fuera.

## Créditos científicos

- **Agrupación espacial.** [VorBin](https://pypi.org/project/vorbin/) implementa la teselación de Cappellari y Copin (2003).
- **Ajuste espectral.** El método pPXF se debe a [Cappellari y Emsellem (2004)](https://ui.adsabs.harvard.edu/abs/2004PASP..116..138C), con actualizaciones de Cappellari en [2017](https://ui.adsabs.harvard.edu/abs/2017MNRAS.466..798C) y [2023](https://ui.adsabs.harvard.edu/abs/2023MNRAS.526.3273C).
- **Poblaciones estelares.** Las [plantillas E-MILES preparadas para pPXF](https://github.com/micappe/ppxf_data) corresponden a [Vazdekis et al. (2016)](https://ui.adsabs.harvard.edu/abs/2016MNRAS.463.3409V).

Para la ionización, véanse en el [índice bibliográfico](../report/references.md) Baldwin, Phillips y Terlevich (1981), Kewley et al. (2001), Kauffmann et al. (2003) y Schawinski et al. (2007). El informe describe la corrección de la atenuación por polvo de Calzetti et al. (2000). No se redistribuyen las bibliotecas, los ejemplos externos, las plantillas ni las tablas de colaboradores.

Los nombres de archivo, los comentarios, la documentación interna de Python y los mensajes de diagnóstico están en inglés. Los rótulos de figuras y el texto de las tablas y anexos conservan el idioma del informe. Las rutas de datos y los nombres de las columnas de entrada mantienen su grafía original.
