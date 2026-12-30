# Atlas de los 14 sistemas Seyfert

[Portada](../README.md) · [Discusión](../report/README.md) · [Diagramas](#comparaciones-de-la-muestra) · [Guía](#cómo-leer-los-mapas) · [Contexto](#ilustraciones-de-contexto)

<p align="center">
  <a href="#ngc235a"><img src="previews/NGC235A_map.png" width="34%" alt="Ver la fusión temprana de NGC235A"></a>
  <a href="#cts28"><img src="previews/bpt_CTS28_bpt_map.png" width="27%" alt="Ver el puente de formación estelar de CTS28"></a>
  <a href="#mrk975"><img src="previews/Mrk975_map.png" width="34%" alt="Ver el par de núcleos cercanos de Mrk975"></a>
</p>

*De izquierda a derecha, [NGC235A](#ngc235a), [CTS28](#cts28) y [Mrk975](#mrk975). Selecciona una imagen para abrir la ficha del sistema.*

Los mapas se basan en los datos de MUSE que me facilitó **Ezequiel Treister**, investigador principal del [programa ESO 114.27GQ](data-and-dependencies.md#procedencia-de-los-datos).

## Muestra

En cada ficha puedes abrir los PDF originales, comparar las aperturas nucleares con el mapa de ionización y desplegar los mapas de gas por línea espectral.

| Fase de la fusión | Sistemas |
| --- | --- |
| Previa al contacto (A) | [LEDA146662](#leda146662) · [2MASXJ05081967+1721483](#2masxj050819671721483) · [2MASXJ09410102-3847509](#2masxj09410102-3847509) |
| Temprana (B) | [NGC235A](#ngc235a) · [2MASXJ01003490-4752033](#2masxj01003490-4752033) · [Fairall9](#fairall9) · [ESO417-6](#eso417-6) · [ESO121-28](#eso121-28) · [LEDA1659236](#leda1659236) |
| Intermedia (C) | [Mrk975](#mrk975) · [NGC1142](#ngc1142) · [CTS28](#cts28) |
| Coalescencia (D) | [RBS594](#rbs594) · [2MASXJ06054896-2754398](#2masxj06054896-2754398) |

Las fases siguen la [clasificación morfológica de la muestra](../report/thesis.pdf#page=29). Las separaciones proyectadas proceden de las [posiciones nucleares medidas con MUSE](../report/thesis.pdf#page=61).

## Comparaciones de la muestra

| Pregunta | Figuras originales |
| --- | --- |
| ¿Qué relación hay entre la actividad nuclear y la formación de estrellas? | [Formación estelar y masa](../figures/sfr_mstar.pdf) · [Masa del agujero negro y dispersión estelar](../figures/mbh_sigma.pdf) |
| ¿Cómo se identifican los núcleos y se separa la luz de las estrellas? | [Aperturas en CTS28](../figures/nuclei_identification.pdf) · [Continuo estelar en NGC1142](../figures/stellar_cont.pdf) |
| ¿Qué fuente ioniza el gas? | [Componentes de las líneas](../figures/models_fits.pdf) · [Regiones del diagrama BPT](../figures/bpt_example.pdf) |

## Cómo leer los mapas

Las cruces señalan las aperturas de los dos núcleos. A la derecha, el mapa de ionización muestra la clasificación de cada región según el diagrama de Baldwin, Phillips y Terlevich (BPT). El **azul** indica predominio de un AGN, el **verde** señala formación estelar, el **morado** corresponde a regiones compuestas y el **rojo** identifica regiones de baja ionización (LINER).

<details>
<summary>Flujo, velocidad, dispersión y series complementarias</summary>

El **flujo** muestra dónde se concentra la emisión. La **velocidad** indica el movimiento en la línea de visión respecto del sistema. La **dispersión** mide el ancho de la línea en unidades de velocidad. Las escalas varían entre mapas. Consulta la barra de color y la escala física de cada figura.

Cada sistema tiene ocho filas de líneas espectrales. Las dos entradas de flujo de [S II] representan la suma del doblete según el procedimiento del informe. Se conservan los dos archivos. En nueve sistemas hay una serie complementaria con cuatro líneas y otros paneles BPT. Para ocho sistemas también se conservan mapas estelares de velocidad, dispersión, metalicidad y edad.

</details>

### LEDA146662

**Previa al contacto (A)** · Separación proyectada de 27,80 kpc

<p align="center">
  <a href="../figures/LEDA146662_map.pdf"><img src="previews/LEDA146662_map.png" width="53%" alt="LEDA146662. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/LEDA146662_bpt_map.pdf"><img src="previews/bpt_LEDA146662_bpt_map.png" width="43%" alt="LEDA146662. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/LEDA146662_white_image.pdf) · [Espectros nucleares](../figures/bpt/LEDA146662_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/LEDA146662_bpt_diagram.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/LEDA146662/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA146662/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA146662/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/LEDA146662/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA146662/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA146662/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/LEDA146662/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA146662/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA146662/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/LEDA146662/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA146662/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA146662/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/LEDA146662/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA146662/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA146662/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/LEDA146662/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA146662/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA146662/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/LEDA146662/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA146662/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA146662/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/LEDA146662/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA146662/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA146662/sii_6731_sigma.pdf) |

</details>

[Volver a la muestra](#muestra) · [Siguiente →](#2masxj050819671721483)

### 2MASXJ05081967+1721483

**Previa al contacto (A)** · Separación proyectada de 10,48 kpc

<p align="center">
  <a href="../figures/2MASXJ05081967+1721483_map.pdf"><img src="previews/2MASXJ05081967+1721483_map.png" width="53%" alt="2MASXJ05081967+1721483. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/2MASXJ05081967+1721483_bpt_map.pdf"><img src="previews/bpt_2MASXJ05081967+1721483_bpt_map.png" width="43%" alt="2MASXJ05081967+1721483. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/2MASXJ05081967+1721483_white_image.pdf) · [Espectros nucleares](../figures/bpt/2MASXJ05081967+1721483_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/2MASXJ05081967+1721483_bpt_diagram.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/2MASXJ05081967+1721483/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ05081967+1721483/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ05081967+1721483/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/2MASXJ05081967+1721483/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ05081967+1721483/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ05081967+1721483/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/2MASXJ05081967+1721483/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ05081967+1721483/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ05081967+1721483/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/2MASXJ05081967+1721483/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ05081967+1721483/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ05081967+1721483/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/2MASXJ05081967+1721483/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ05081967+1721483/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ05081967+1721483/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/2MASXJ05081967+1721483/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ05081967+1721483/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ05081967+1721483/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/2MASXJ05081967+1721483/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ05081967+1721483/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ05081967+1721483/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/2MASXJ05081967+1721483/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ05081967+1721483/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ05081967+1721483/sii_6731_sigma.pdf) |

</details>

[← Anterior](#leda146662) · [Volver a la muestra](#muestra) · [Siguiente →](#2masxj09410102-3847509)

### 2MASXJ09410102-3847509

**Previa al contacto (A)** · Separación proyectada de 14,14 kpc

<p align="center">
  <a href="../figures/2MASXJ09410102-3847509_map.pdf"><img src="previews/2MASXJ09410102-3847509_map.png" width="53%" alt="2MASXJ09410102-3847509. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/2MASXJ09410102-3847509_bpt_map.pdf"><img src="previews/bpt_2MASXJ09410102-3847509_bpt_map.png" width="43%" alt="2MASXJ09410102-3847509. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/2MASXJ09410102-3847509_white_image.pdf) · [Espectros nucleares](../figures/bpt/2MASXJ09410102-3847509_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/2MASXJ09410102-3847509_bpt_diagram.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/2MASXJ09410102-3847509/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ09410102-3847509/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ09410102-3847509/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/2MASXJ09410102-3847509/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ09410102-3847509/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ09410102-3847509/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/2MASXJ09410102-3847509/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ09410102-3847509/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ09410102-3847509/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/2MASXJ09410102-3847509/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ09410102-3847509/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ09410102-3847509/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/2MASXJ09410102-3847509/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ09410102-3847509/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ09410102-3847509/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/2MASXJ09410102-3847509/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ09410102-3847509/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ09410102-3847509/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/2MASXJ09410102-3847509/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ09410102-3847509/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ09410102-3847509/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/2MASXJ09410102-3847509/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ09410102-3847509/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ09410102-3847509/sii_6731_sigma.pdf) |

</details>

[← Anterior](#2masxj050819671721483) · [Volver a la muestra](#muestra) · [Siguiente →](#ngc235a)

### NGC235A

**Temprana (B)** · Separación proyectada de 9,76 kpc

<p align="center">
  <a href="../figures/NGC235A_map.pdf"><img src="previews/NGC235A_map.png" width="53%" alt="NGC235A. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/NGC235A_bpt_map.pdf"><img src="previews/bpt_NGC235A_bpt_map.png" width="43%" alt="NGC235A. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/NGC235A_white_image.pdf) · [Espectros nucleares](../figures/bpt/NGC235A_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/NGC235A_bpt_diagram.pdf) · [Poblaciones estelares](../figures/ppxf/NGC235A_stellar_map.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/NGC235A/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC235A/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC235A/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/NGC235A/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC235A/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC235A/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/NGC235A/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC235A/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC235A/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/NGC235A/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC235A/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC235A/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/NGC235A/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC235A/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC235A/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/NGC235A/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC235A/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC235A/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/NGC235A/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC235A/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC235A/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/NGC235A/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC235A/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC235A/sii_6731_sigma.pdf) |

</details>

<details>
<summary>Serie complementaria · Cuatro líneas y diagnósticos BPT</summary>

[Diagnóstico nuclear](../figures/fitting_lines/NGC235A_nuclei_bpt.pdf) · [Mapa de ionización](../figures/fitting_lines/NGC235A_bpt_map.pdf)

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/bin_maps/NGC235A_halpha_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/NGC235A_halpha_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/NGC235A_halpha_sigma_map.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/bin_maps/NGC235A_hbeta_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/NGC235A_hbeta_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/NGC235A_hbeta_sigma_map.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/bin_maps/NGC235A_oiii_5007_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/NGC235A_oiii_5007_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/NGC235A_oiii_5007_sigma_map.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/bin_maps/NGC235A_nii_6583_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/NGC235A_nii_6583_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/NGC235A_nii_6583_sigma_map.pdf) |

</details>

[← Anterior](#2masxj09410102-3847509) · [Volver a la muestra](#muestra) · [Siguiente →](#2masxj01003490-4752033)

### 2MASXJ01003490-4752033

**Temprana (B)** · Separación proyectada de 18,35 kpc

<p align="center">
  <a href="../figures/2MASXJ01003490-4752033_map.pdf"><img src="previews/2MASXJ01003490-4752033_map.png" width="53%" alt="2MASXJ01003490-4752033. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/2MASXJ01003490-4752033_bpt_map.pdf"><img src="previews/bpt_2MASXJ01003490-4752033_bpt_map.png" width="43%" alt="2MASXJ01003490-4752033. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/2MASXJ01003490-4752033_white_image.pdf) · [Espectros nucleares](../figures/bpt/2MASXJ01003490-4752033_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/2MASXJ01003490-4752033_bpt_diagram.pdf) · [Poblaciones estelares](../figures/ppxf/2MASXJ01003490-4752033_stellar_map.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/2MASXJ01003490-4752033/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ01003490-4752033/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ01003490-4752033/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/2MASXJ01003490-4752033/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ01003490-4752033/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ01003490-4752033/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/2MASXJ01003490-4752033/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ01003490-4752033/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ01003490-4752033/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/2MASXJ01003490-4752033/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ01003490-4752033/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ01003490-4752033/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/2MASXJ01003490-4752033/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ01003490-4752033/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ01003490-4752033/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/2MASXJ01003490-4752033/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ01003490-4752033/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ01003490-4752033/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/2MASXJ01003490-4752033/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ01003490-4752033/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ01003490-4752033/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/2MASXJ01003490-4752033/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ01003490-4752033/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ01003490-4752033/sii_6731_sigma.pdf) |

</details>

<details>
<summary>Serie complementaria · Cuatro líneas y diagnósticos BPT</summary>

[Diagnóstico nuclear](../figures/fitting_lines/2MASXJ01003490-4752033_nuclei_bpt.pdf) · [Mapa de ionización](../figures/fitting_lines/2MASXJ01003490-4752033_bpt_map.pdf)

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_halpha_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_halpha_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_halpha_sigma_map.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_hbeta_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_hbeta_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_hbeta_sigma_map.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_oiii_5007_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_oiii_5007_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_oiii_5007_sigma_map.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_nii_6583_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_nii_6583_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/2MASXJ01003490-4752033_nii_6583_sigma_map.pdf) |

</details>

[← Anterior](#ngc235a) · [Volver a la muestra](#muestra) · [Siguiente →](#fairall9)

### Fairall9

**Temprana (B)** · Separación proyectada de 25,51 kpc

<p align="center">
  <a href="../figures/Fairall9_map.pdf"><img src="previews/Fairall9_map.png" width="53%" alt="Fairall9. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/Fairall9_bpt_map.pdf"><img src="previews/bpt_Fairall9_bpt_map.png" width="43%" alt="Fairall9. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/Fairall9_white_image.pdf) · [Espectros nucleares](../figures/bpt/Fairall9_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/Fairall9_bpt_diagram.pdf) · [Poblaciones estelares](../figures/ppxf/Fairall9_stellar_map.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/Fairall9/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/Fairall9/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/Fairall9/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/Fairall9/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/Fairall9/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/Fairall9/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/Fairall9/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/Fairall9/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/Fairall9/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/Fairall9/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/Fairall9/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/Fairall9/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/Fairall9/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/Fairall9/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/Fairall9/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/Fairall9/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/Fairall9/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/Fairall9/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/Fairall9/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/Fairall9/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/Fairall9/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/Fairall9/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/Fairall9/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/Fairall9/sii_6731_sigma.pdf) |

</details>

<details>
<summary>Serie complementaria · Cuatro líneas y diagnósticos BPT</summary>

[Diagnóstico nuclear](../figures/fitting_lines/Fairall9_nuclei_bpt.pdf) · [Mapa de ionización](../figures/fitting_lines/Fairall9_bpt_map.pdf)

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/bin_maps/Fairall9_halpha_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/Fairall9_halpha_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/Fairall9_halpha_sigma_map.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/bin_maps/Fairall9_hbeta_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/Fairall9_hbeta_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/Fairall9_hbeta_sigma_map.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/bin_maps/Fairall9_oiii_5007_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/Fairall9_oiii_5007_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/Fairall9_oiii_5007_sigma_map.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/bin_maps/Fairall9_nii_6583_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/Fairall9_nii_6583_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/Fairall9_nii_6583_sigma_map.pdf) |

</details>

[← Anterior](#2masxj01003490-4752033) · [Volver a la muestra](#muestra) · [Siguiente →](#eso417-6)

### ESO417-6

**Temprana (B)** · Separación proyectada de 9,87 kpc

<p align="center">
  <a href="../figures/ESO417-6_map.pdf"><img src="previews/ESO417-6_map.png" width="53%" alt="ESO417-6. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/ESO417-6_bpt_map.pdf"><img src="previews/bpt_ESO417-6_bpt_map.png" width="43%" alt="ESO417-6. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/ESO417-6_white_image.pdf) · [Espectros nucleares](../figures/bpt/ESO417-6_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/ESO417-6_bpt_diagram.pdf) · [Poblaciones estelares](../figures/ppxf/ESO417-6_stellar_map.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/ESO417-6/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO417-6/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO417-6/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/ESO417-6/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO417-6/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO417-6/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/ESO417-6/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO417-6/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO417-6/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/ESO417-6/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO417-6/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO417-6/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/ESO417-6/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO417-6/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO417-6/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/ESO417-6/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO417-6/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO417-6/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/ESO417-6/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO417-6/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO417-6/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/ESO417-6/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO417-6/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO417-6/sii_6731_sigma.pdf) |

</details>

<details>
<summary>Serie complementaria · Cuatro líneas y diagnósticos BPT</summary>

[Diagnóstico nuclear](../figures/fitting_lines/ESO417-6_nuclei_bpt.pdf) · [Mapa de ionización](../figures/fitting_lines/ESO417-6_bpt_map.pdf)

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/bin_maps/ESO417-6_halpha_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/ESO417-6_halpha_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/ESO417-6_halpha_sigma_map.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/bin_maps/ESO417-6_hbeta_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/ESO417-6_hbeta_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/ESO417-6_hbeta_sigma_map.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/bin_maps/ESO417-6_oiii_5007_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/ESO417-6_oiii_5007_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/ESO417-6_oiii_5007_sigma_map.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/bin_maps/ESO417-6_nii_6583_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/ESO417-6_nii_6583_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/ESO417-6_nii_6583_sigma_map.pdf) |

</details>

[← Anterior](#fairall9) · [Volver a la muestra](#muestra) · [Siguiente →](#eso121-28)

### ESO121-28

**Temprana (B)** · Separación proyectada de 19,73 kpc

<p align="center">
  <a href="../figures/ESO121-28_map.pdf"><img src="previews/ESO121-28_map.png" width="53%" alt="ESO121-28. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/ESO121-28_bpt_map.pdf"><img src="previews/bpt_ESO121-28_bpt_map.png" width="43%" alt="ESO121-28. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/ESO121-28_white_image.pdf) · [Espectros nucleares](../figures/bpt/ESO121-28_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/ESO121-28_bpt_diagram.pdf) · [Poblaciones estelares](../figures/ppxf/ESO121-28_stellar_map.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/ESO121-28/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO121-28/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO121-28/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/ESO121-28/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO121-28/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO121-28/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/ESO121-28/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO121-28/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO121-28/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/ESO121-28/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO121-28/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO121-28/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/ESO121-28/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO121-28/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO121-28/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/ESO121-28/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO121-28/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO121-28/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/ESO121-28/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO121-28/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO121-28/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/ESO121-28/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/ESO121-28/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/ESO121-28/sii_6731_sigma.pdf) |

</details>

<details>
<summary>Serie complementaria · Cuatro líneas y diagnósticos BPT</summary>

[Diagnóstico nuclear](../figures/fitting_lines/ESO121-28_nuclei_bpt.pdf) · [Mapa de ionización](../figures/fitting_lines/ESO121-28_bpt_map.pdf)

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/bin_maps/ESO121-28_halpha_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/ESO121-28_halpha_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/ESO121-28_halpha_sigma_map.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/bin_maps/ESO121-28_hbeta_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/ESO121-28_hbeta_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/ESO121-28_hbeta_sigma_map.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/bin_maps/ESO121-28_oiii_5007_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/ESO121-28_oiii_5007_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/ESO121-28_oiii_5007_sigma_map.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/bin_maps/ESO121-28_nii_6583_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/ESO121-28_nii_6583_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/ESO121-28_nii_6583_sigma_map.pdf) |

</details>

[← Anterior](#eso417-6) · [Volver a la muestra](#muestra) · [Siguiente →](#leda1659236)

### LEDA1659236

**Temprana (B)** · Separación proyectada de 9,48 kpc

<p align="center">
  <a href="../figures/LEDA1659236_map.pdf"><img src="previews/LEDA1659236_map.png" width="53%" alt="LEDA1659236. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/LEDA1659236_bpt_map.pdf"><img src="previews/bpt_LEDA1659236_bpt_map.png" width="43%" alt="LEDA1659236. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/LEDA1659236_white_image.pdf) · [Espectros nucleares](../figures/bpt/LEDA1659236_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/LEDA1659236_bpt_diagram.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/LEDA1659236/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA1659236/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA1659236/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/LEDA1659236/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA1659236/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA1659236/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/LEDA1659236/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA1659236/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA1659236/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/LEDA1659236/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA1659236/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA1659236/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/LEDA1659236/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA1659236/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA1659236/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/LEDA1659236/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA1659236/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA1659236/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/LEDA1659236/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA1659236/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA1659236/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/LEDA1659236/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/LEDA1659236/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/LEDA1659236/sii_6731_sigma.pdf) |

</details>

<details>
<summary>Serie complementaria · Cuatro líneas y diagnósticos BPT</summary>

[Diagnóstico nuclear](../figures/fitting_lines/LEDA1659236_nuclei_bpt.pdf) · [Mapa de ionización](../figures/fitting_lines/LEDA1659236_bpt_map.pdf)

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/bin_maps/LEDA1659236_halpha_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/LEDA1659236_halpha_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/LEDA1659236_halpha_sigma_map.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/bin_maps/LEDA1659236_hbeta_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/LEDA1659236_hbeta_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/LEDA1659236_hbeta_sigma_map.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/bin_maps/LEDA1659236_oiii_5007_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/LEDA1659236_oiii_5007_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/LEDA1659236_oiii_5007_sigma_map.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/bin_maps/LEDA1659236_nii_6583_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/LEDA1659236_nii_6583_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/LEDA1659236_nii_6583_sigma_map.pdf) |

</details>

[← Anterior](#eso121-28) · [Volver a la muestra](#muestra) · [Siguiente →](#mrk975)

### Mrk975

**Intermedia (C)** · Separación proyectada de 2,47 kpc

<p align="center">
  <a href="../figures/Mrk975_map.pdf"><img src="previews/Mrk975_map.png" width="53%" alt="Mrk975. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/Mrk975_bpt_map.pdf"><img src="previews/bpt_Mrk975_bpt_map.png" width="43%" alt="Mrk975. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/Mrk975_white_image.pdf) · [Espectros nucleares](../figures/bpt/Mrk975_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/Mrk975_bpt_diagram.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/Mrk975/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/Mrk975/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/Mrk975/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/Mrk975/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/Mrk975/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/Mrk975/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/Mrk975/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/Mrk975/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/Mrk975/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/Mrk975/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/Mrk975/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/Mrk975/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/Mrk975/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/Mrk975/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/Mrk975/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/Mrk975/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/Mrk975/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/Mrk975/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/Mrk975/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/Mrk975/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/Mrk975/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/Mrk975/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/Mrk975/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/Mrk975/sii_6731_sigma.pdf) |

</details>

[← Anterior](#leda1659236) · [Volver a la muestra](#muestra) · [Siguiente →](#ngc1142)

### NGC1142

**Intermedia (C)** · Separación proyectada de 4,91 kpc

<p align="center">
  <a href="../figures/NGC1142_map.pdf"><img src="previews/NGC1142_map.png" width="53%" alt="NGC1142. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/NGC1142_bpt_map.pdf"><img src="previews/bpt_NGC1142_bpt_map.png" width="43%" alt="NGC1142. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/NGC1142_white_image.pdf) · [Espectros nucleares](../figures/bpt/NGC1142_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/NGC1142_bpt_diagram.pdf) · [Poblaciones estelares](../figures/ppxf/NGC1142_stellar_map.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/NGC1142/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC1142/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC1142/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/NGC1142/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC1142/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC1142/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/NGC1142/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC1142/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC1142/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/NGC1142/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC1142/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC1142/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/NGC1142/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC1142/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC1142/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/NGC1142/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC1142/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC1142/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/NGC1142/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC1142/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC1142/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/NGC1142/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/NGC1142/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/NGC1142/sii_6731_sigma.pdf) |

</details>

<details>
<summary>Serie complementaria · Cuatro líneas y diagnósticos BPT</summary>

[Diagnóstico nuclear](../figures/fitting_lines/NGC1142_nuclei_bpt.pdf) · [Mapa de ionización](../figures/fitting_lines/NGC1142_bpt_map.pdf)

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/bin_maps/NGC1142_halpha_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/NGC1142_halpha_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/NGC1142_halpha_sigma_map.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/bin_maps/NGC1142_hbeta_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/NGC1142_hbeta_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/NGC1142_hbeta_sigma_map.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/bin_maps/NGC1142_oiii_5007_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/NGC1142_oiii_5007_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/NGC1142_oiii_5007_sigma_map.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/bin_maps/NGC1142_nii_6583_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/NGC1142_nii_6583_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/NGC1142_nii_6583_sigma_map.pdf) |

</details>

[← Anterior](#mrk975) · [Volver a la muestra](#muestra) · [Siguiente →](#cts28)

### CTS28

**Intermedia (C)** · Separación proyectada de 8,40 kpc

<p align="center">
  <a href="../figures/CTS28_map.pdf"><img src="previews/CTS28_map.png" width="53%" alt="CTS28. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/CTS28_bpt_map.pdf"><img src="previews/bpt_CTS28_bpt_map.png" width="43%" alt="CTS28. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/CTS28_white_image.pdf) · [Espectros nucleares](../figures/bpt/CTS28_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/CTS28_bpt_diagram.pdf) · [Poblaciones estelares](../figures/ppxf/CTS28_stellar_map.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/CTS28/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/CTS28/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/CTS28/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/CTS28/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/CTS28/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/CTS28/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/CTS28/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/CTS28/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/CTS28/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/CTS28/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/CTS28/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/CTS28/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/CTS28/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/CTS28/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/CTS28/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/CTS28/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/CTS28/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/CTS28/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/CTS28/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/CTS28/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/CTS28/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/CTS28/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/CTS28/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/CTS28/sii_6731_sigma.pdf) |

</details>

<details>
<summary>Serie complementaria · Cuatro líneas y diagnósticos BPT</summary>

[Diagnóstico nuclear](../figures/fitting_lines/CTS28_nuclei_bpt.pdf) · [Mapa de ionización](../figures/fitting_lines/CTS28_bpt_map.pdf)

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/bin_maps/CTS28_halpha_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/CTS28_halpha_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/CTS28_halpha_sigma_map.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/bin_maps/CTS28_hbeta_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/CTS28_hbeta_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/CTS28_hbeta_sigma_map.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/bin_maps/CTS28_oiii_5007_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/CTS28_oiii_5007_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/CTS28_oiii_5007_sigma_map.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/bin_maps/CTS28_nii_6583_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/CTS28_nii_6583_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/CTS28_nii_6583_sigma_map.pdf) |

</details>

[← Anterior](#ngc1142) · [Volver a la muestra](#muestra) · [Siguiente →](#rbs594)

### RBS594

**Coalescencia (D)** · Separación proyectada de 2,45 kpc

<p align="center">
  <a href="../figures/RBS594_map.pdf"><img src="previews/RBS594_map.png" width="53%" alt="RBS594. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/RBS594_bpt_map.pdf"><img src="previews/bpt_RBS594_bpt_map.png" width="43%" alt="RBS594. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/RBS594_white_image.pdf) · [Espectros nucleares](../figures/bpt/RBS594_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/RBS594_bpt_diagram.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/RBS594/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/RBS594/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/RBS594/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/RBS594/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/RBS594/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/RBS594/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/RBS594/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/RBS594/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/RBS594/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/RBS594/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/RBS594/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/RBS594/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/RBS594/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/RBS594/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/RBS594/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/RBS594/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/RBS594/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/RBS594/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/RBS594/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/RBS594/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/RBS594/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/RBS594/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/RBS594/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/RBS594/sii_6731_sigma.pdf) |

</details>

[← Anterior](#cts28) · [Volver a la muestra](#muestra) · [Siguiente →](#2masxj06054896-2754398)

### 2MASXJ06054896-2754398

**Coalescencia (D)** · Separación proyectada de 2,97 kpc

<p align="center">
  <a href="../figures/2MASXJ06054896-2754398_map.pdf"><img src="previews/2MASXJ06054896-2754398_map.png" width="53%" alt="2MASXJ06054896-2754398. Localización de las dos aperturas nucleares."></a>
  <a href="../figures/bpt/2MASXJ06054896-2754398_bpt_map.pdf"><img src="previews/bpt_2MASXJ06054896-2754398_bpt_map.png" width="43%" alt="2MASXJ06054896-2754398. Distribución espacial de las regiones de ionización."></a>
</p>

[Imagen óptica](../figures/2MASXJ06054896-2754398_white_image.pdf) · [Espectros nucleares](../figures/bpt/2MASXJ06054896-2754398_nuclei_bpt.pdf) · [Diagrama BPT](../figures/bpt/2MASXJ06054896-2754398_bpt_diagram.pdf) · [Poblaciones estelares](../figures/ppxf/2MASXJ06054896-2754398_stellar_map.pdf)

<details>
<summary>Mapas de gas · Flujo, velocidad y dispersión en ocho líneas</summary>

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/2MASXJ06054896-2754398/halpha_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ06054896-2754398/halpha_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ06054896-2754398/halpha_sigma.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/2MASXJ06054896-2754398/hbeta_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ06054896-2754398/hbeta_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ06054896-2754398/hbeta_sigma.pdf) |
| [O III] λ4959 | [Flujo](../figures/fitting_lines/2MASXJ06054896-2754398/oiii_4959_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ06054896-2754398/oiii_4959_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ06054896-2754398/oiii_4959_sigma.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/2MASXJ06054896-2754398/oiii_5007_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ06054896-2754398/oiii_5007_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ06054896-2754398/oiii_5007_sigma.pdf) |
| [N II] λ6548 | [Flujo](../figures/fitting_lines/2MASXJ06054896-2754398/nii_6548_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ06054896-2754398/nii_6548_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ06054896-2754398/nii_6548_sigma.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/2MASXJ06054896-2754398/nii_6583_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ06054896-2754398/nii_6583_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ06054896-2754398/nii_6583_sigma.pdf) |
| [S II] λ6716 | [Flujo](../figures/fitting_lines/2MASXJ06054896-2754398/sii_6716_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ06054896-2754398/sii_6716_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ06054896-2754398/sii_6716_sigma.pdf) |
| [S II] λ6731 | [Flujo](../figures/fitting_lines/2MASXJ06054896-2754398/sii_6731_flux.pdf) | [Velocidad](../figures/fitting_lines/2MASXJ06054896-2754398/sii_6731_velocity.pdf) | [Dispersión](../figures/fitting_lines/2MASXJ06054896-2754398/sii_6731_sigma.pdf) |

</details>

<details>
<summary>Serie complementaria · Cuatro líneas y diagnósticos BPT</summary>

[Diagnóstico nuclear](../figures/fitting_lines/2MASXJ06054896-2754398_nuclei_bpt.pdf) · [Mapa de ionización](../figures/fitting_lines/2MASXJ06054896-2754398_bpt_map.pdf)

| Línea | Flujo | Velocidad | Dispersión |
| --- | --- | --- | --- |
| Hα | [Flujo](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_halpha_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_halpha_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_halpha_sigma_map.pdf) |
| Hβ | [Flujo](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_hbeta_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_hbeta_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_hbeta_sigma_map.pdf) |
| [O III] λ5007 | [Flujo](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_oiii_5007_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_oiii_5007_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_oiii_5007_sigma_map.pdf) |
| [N II] λ6583 | [Flujo](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_nii_6583_flux_map.pdf) | [Velocidad](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_nii_6583_vel_map.pdf) | [Dispersión](../figures/fitting_lines/bin_maps/2MASXJ06054896-2754398_nii_6583_sigma_map.pdf) |

</details>

[← Anterior](#rbs594) · [Volver a la muestra](#muestra)

## Ilustraciones de contexto

Estas ilustraciones ayudan a interpretar las líneas de emisión y el efecto del ángulo de visión. Los 546 PDF del atlas recogen los resultados y los gráficos del análisis.

- **[Espectros de galaxias activas](../figures/spectra.png).** El [montaje de William C. Keel](https://pages.astronomy.ua.edu/keel/agn/spectra.html), de la Universidad de Alabama, compara ocho espectros. En el panel superior derecho se distinguen las líneas anchas de NGC 4151 y las estrechas de NGC 4941. Véanse la [figura 1.1 de la tesis](../report/thesis.pdf#page=16) y las [condiciones de uso de la galería](https://pages.astronomy.ua.edu/keel/agn/).
- **[Modelo unificado de los núcleos activos](../figures/Emmaalexander_unified_agn.png).** [Emma Alexander](https://emmaalexander.github.io/resources.html), *Magnetic Fields Around Radio Galaxies* (Universidad de Manchester, 2022). La autora adaptó el esquema de Urry y Padovani (1995). Se conserva la captura de la [figura 1.2](../report/thesis.pdf#page=19) sin cambios en esta edición. [Ficha de la imagen](https://commons.wikimedia.org/wiki/File:Emmaalexander_unified_agn.png) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es).
- **[Espectros Seyfert de tipo I y II](../figures/seyfert_spectra.png).** La comparación destaca la anchura de Hα y Hβ. Los perfiles coinciden visualmente con los dos ejemplos Seyfert del montaje de Keel. Se desconoce la autoría de esta versión rotulada en nanómetros.

[Volver a la muestra](#muestra) · [Resultados y discusión](../report/README.md)
