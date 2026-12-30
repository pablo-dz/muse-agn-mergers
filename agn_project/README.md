# Análisis espectroscópico con MUSE

[Portada](../README.md) · [Atlas](../docs/atlas.md) · [Resultados](../report/README.md) · [Datos y dependencias](../docs/data-and-dependencies.md)

Cada posición en el campo de MUSE aporta un espectro. Para saber qué ioniza el gas, primero hay que separar la luz de las estrellas. El [ejemplo de NGC1142](../docs/methodology.md#el-continuo-de-ngc1142) muestra cómo se ajustó esa luz y cómo se conservó la posición de cada región para reconstruir los mapas.

## Del cubo a las figuras

| Etapa | Entrada | Método | Producto |
| --- | --- | --- | --- |
| 01 · Preparación | Cubos FITS y catálogo | [Selección espacial y teselación de Voronoi](stages/01_preparation.py) | Espectros agrupados por región |
| 02 · Estrellas | Espectros y plantillas E-MILES | [Ajuste del continuo con pPXF](stages/02_continuum.py) | [Continuo estelar](../figures/stellar_cont.pdf) y espectros del gas |
| 03 · Gas | Líneas de emisión | [Ajustes y diagnóstico BPT](stages/03_gas.py) | [Mapas de ionización y cinemática](../docs/atlas.md#cómo-leer-los-mapas) |
| 04 · Comparación | Mediciones de la muestra | [Método descrito en el informe](stages/04_scaling_relations.md) | [Formación estelar](../figures/sfr_mstar.pdf) y [dinámica del bulbo](../figures/mbh_sigma.pdf) |
| 05 · Variantes | Ajustes y agrupaciones alternativas | [Exploraciones de la práctica](stages/05_variants.py) | Paneles complementarios |
| 06 · Figuras | Espectros y mapas | [Preparación de figuras](stages/06_figures.py) | [Identificación de los núcleos de CTS28](../figures/nuclei_identification.pdf) |
| 07 · Anexos | Figuras por sistema | [Organización de paneles](stages/07_appendices.py) | [Anexos del informe](../report/README.md#anexos) |

## Métodos por tema

- [Espectros nucleares](scripts/nuclei.py) y [componentes de Hα](scripts/halpha_components.py)
- [Modelos de líneas de emisión](scripts/emission_models.py) y [clasificación de la ionización](scripts/bpt.py)

Los archivos en Python conservan el orden de lectura de una sesión de trabajo y comparten variables. Esta selección permite examinar el análisis sin los cubos originales. La etapa 04 se presenta como lectura del informe. Para conocer las entradas ausentes y los límites de ejecución, consulta [datos y dependencias](../docs/data-and-dependencies.md).

[Localizar el código de una figura](../docs/traceability.md) · [Consultar la metodología completa](../docs/methodology.md)
