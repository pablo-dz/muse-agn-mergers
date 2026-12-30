# Análisis de fusiones de galaxias cercanas con núcleos activos usando datos de MUSE

**Pablo Díaz** · Práctica de Licenciatura en Astronomía · Pontificia Universidad Católica de Chile · 2025

**[Tesis en PDF](report/thesis.pdf)** · [Leer por páginas](report/pages/README.md) · [Atlas](docs/atlas.md) · [Discusión](report/README.md) · [Método y código](agn_project/README.md)

**¿Cuándo coinciden la actividad de dos núcleos galácticos y un brote de formación estelar?** Estudié 14 sistemas Seyfert cercanos ($z < 0.1$) en distintas etapas de fusión con el espectrógrafo MUSE del Very Large Telescope. Identifiqué [cinco candidatos a sistemas con dos núcleos galácticos activos (AGN)](report/README.md#cinco-candidatos-a-agn-duales). Solo dos de ellos presentan también un brote de formación estelar.

<p align="center">
  <a href="figures/Mrk975_map.pdf"><img src="docs/previews/Mrk975_map.png" width="49%" alt="Mrk975. Las dos aperturas se sitúan en el centro de la galaxia."></a>
  <a href="figures/CTS28_map.pdf"><img src="docs/previews/CTS28_map.png" width="47%" alt="CTS28. Las aperturas señalan dos núcleos separados en la imagen óptica."></a>
</p>

*Las cruces marcan los núcleos donde extraje los espectros. En [Mrk975](docs/atlas.md#mrk975) la separación proyectada es de 2,47 kilopársecs (kpc) y en [CTS28](docs/atlas.md#cts28), de 8,40 kpc. Cada imagen abre la figura original.*

## ¿Dónde se forman las estrellas?

En [Mrk975](figures/bpt/Mrk975_nuclei_bpt.pdf), el núcleo sur es activo y en el norte predomina la ionización por estrellas jóvenes. En [CTS28](figures/bpt/CTS28_bpt_map.pdf), las regiones de formación estelar se extienden hasta unos 10 kpc y trazan un puente entre los núcleos. A pesar de la extensión del puente, la tasa global de formación estelar de CTS28 es la esperada para su masa.

Los [cuatro sistemas con brotes](report/README.md#formación-estelar-y-separación-nuclear) tienen separaciones proyectadas inferiores a unos 5 kpc. Dos de ellos, Mrk975 y [RBS594](figures/bpt/RBS594_nuclei_bpt.pdf), presentan separaciones casi iguales, de unos 2,5 kpc. De esos dos sistemas, solo RBS594 muestra indicios de actividad en ambos núcleos.

## Dos historias estelares en NGC235A

<p align="center">
  <a href="figures/ppxf/NGC235A_stellar_map.pdf"><img src="docs/previews/ppxf_NGC235A_stellar_map.png" width="81%" alt="NGC235A. Velocidad y dispersión estelar arriba, metalicidad y edad abajo. Las cruces indican ambos núcleos."></a>
</p>

En el panel superior izquierdo, las estrellas del núcleo sur se apartan del patrón de rotación del disco centrado en el norte. El panel inferior derecho muestra el contraste entre las poblaciones estelares. El [informe](report/pages/page-062.md) estima edades de unos 3 mil millones de años en el norte y 10 mil millones en el sur.

[Explorar NGC235A](docs/atlas.md#ngc235a) · [Interpretar el movimiento del gas y las estrellas](report/README.md#el-gas-y-las-estrellas-de-ngc235a)

## Del espectro al mapa

En Python ajusté el continuo estelar con pPXF y las líneas de emisión del gas con lmfit. Al conservar la posición de cada espectro pude cartografiar el movimiento del gas y distinguir regiones ionizadas por estrellas jóvenes de las dominadas por un núcleo activo.

[Seguir el ajuste de NGC1142](docs/methodology.md#el-continuo-de-ngc1142) · [Consultar las figuras y sus métodos](docs/traceability.md)

---

## Agradecimientos

Agradezco a **Ezequiel Treister**, investigador principal del programa 114.27GQ del Observatorio Europeo Austral (ESO), por solicitar el tiempo de observación con MUSE y facilitarme los datos que analicé en esta práctica.

Realicé esta investigación bajo la guía de Ignacio del Moral Castro y la co-guía de Gaspar Galaz. Seleccioné la muestra a partir del trabajo de Troncoso et al. (2025).

**Instituto de Astrofísica · Diciembre de 2025**

## Edición para GitHub

Con la ayuda de **Codex de OpenAI**, reorganicé el código de mi práctica, preparé el atlas de figuras y adapté la documentación para facilitar la lectura de la tesis en GitHub. El análisis científico, los resultados y las conclusiones proceden de mi trabajo original.

Esta edición reúne las figuras originales y una selección del código con fines exclusivamente académicos. La [formación estelar y la dinámica del bulbo](agn_project/stages/04_scaling_relations.md) se presentan a partir del informe. Los datos originales superan los 100 GB y no están disponibles. El análisis no se volvió a ejecutar para esta edición.

[Datos y créditos](docs/data-and-dependencies.md) · [Referencias](report/references.md) · [Conclusiones](report/pages/page-078.md)
