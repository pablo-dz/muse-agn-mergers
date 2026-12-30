# LaTeX generation for the appendices · tesis.ipynb, cells 140–146
# Reading copy with shared session state. See docs/methodology.md.

# %% tesis.ipynb · cell 140
def latex_white_image(fig_path, caption, label, width=1):
    return rf"""
\begin{{figure}}[h]
    \begin{{center}}
        \includegraphics[width={width}\textwidth]{{{fig_path}}}
        \caption{{{caption}}}
        \label{{{label}}}
    \end{{center}}
\end{{figure}}
"""

# %% tesis.ipynb · cell 141
from pathlib import Path

base_dir = Path('../TESIS_LICENCIATURA/figures/')

for path in base_dir.rglob('*white_image.pdf'):
    galaxy = path.stem.replace('_white_image', '')
    fig_path = f"figures/{path.name}"
    caption = f'White image óptica utilizada para la identificación de núcleos en {galaxy}.'
    label = f'fig:{galaxy}_white_image'

    print(latex_white_image(fig_path, caption, label, width=0.48))


# %% tesis.ipynb · cell 142
for galname in df['CName']:
    print(f'''
\\begin{{figure}}[h]
    \\begin{{center}}
        \\includegraphics[width=1\\textwidth]{{figures/bpt/{galname}_nuclei_bpt.pdf}}
        \\caption{{Diagramas BPT utilizados para la clasificación nuclear en {galname}.}}
        \\label{{fig:{galname}_nuclei_bpt}}
    \\end{{center}}
\\end{{figure}}
''')


# %% tesis.ipynb · cell 143
for path in base_dir.rglob('*nuclei_bpt*'):
    galaxy = path.stem.replace('_nuclei_bpt', '')
    fig_path = f"figures/bpt/{path.name}"
    caption = f'Diagramas BPT utilizados para la clasificación nuclear en {galaxy}.'
    label = f'fig:{galaxy}_nuclei_bpt'

    print(latex_white_image(fig_path, caption, label))

# %% tesis.ipynb · cell 144
for galname in df['CName']:
    print(f'''
\\begin{{figure}}[htbp]
    \\centering
    \\begin{{minipage}}{{0.40\\textwidth}}
        \\centering
        \\includegraphics[width=\\linewidth]{{figures/bpt/{galname}_bpt_diagram.pdf}}
        \\vspace{{-0.5em}}
    \\end{{minipage}}%
    \\begin{{minipage}}{{0.40\\textwidth}}
        \\centering
        \\includegraphics[width=\\linewidth]{{figures/bpt/{galname}_bpt_map.pdf}}
        \\vspace{{-0.5em}}
    \\end{{minipage}}
    \\caption[Mapa BPT resuelto para {galname}]{{Mapa BPT resuelto para {galname}, junto clasificación de ionización a nivel de bin.}}
    \\label{{fig:{galname}_bpt_map}}
\\end{{figure}}
''')


# %% tesis.ipynb · cell 145
for galname in df['CName']:
    print(f'''
\\begin{{figure}}[h]
\\centering
\\includegraphics[width=0.35\\textwidth]{{figures/fitting_lines/{galname}/hbeta_flux.pdf}}
\\includegraphics[width=0.35\\textwidth]{{figures/fitting_lines/{galname}/oiii_5007_flux.pdf}}
\\includegraphics[width=0.35\\textwidth]{{figures/fitting_lines/{galname}/halpha_flux.pdf}}
\\includegraphics[width=0.35\\textwidth]{{figures/fitting_lines/{galname}/nii_6583_flux.pdf}}
\\includegraphics[width=0.35\\textwidth]{{figures/fitting_lines/{galname}/sii_6731_flux.pdf}}
\\caption[Flujo de Gas para {galname}]{{Mapas de flujo de la componente estrecha para {galname}.}}
\\label{{fig:{galname}_flux_maps}}
\\end{{figure}}
''')


# %% tesis.ipynb · cell 146
for galname in df['CName']:
    print(f'''
\\begin{{figure}}[h]
\\centering
\\includegraphics[width=0.48\\textwidth]{{figures/fitting_lines/{galname}/hbeta_velocity.pdf}}
\\includegraphics[width=0.48\\textwidth]{{figures/fitting_lines/{galname}/oiii_5007_velocity.pdf}}

\\includegraphics[width=0.48\\textwidth]{{figures/fitting_lines/{galname}/halpha_velocity.pdf}}
\\includegraphics[width=0.48\\textwidth]{{figures/fitting_lines/{galname}/oiii_5007_sigma.pdf}}
\\caption[Cinemática del gas ionizado para {galname}]{{Cinemática del gas ionizado para {galname}.}}
\\label{{fig:{galname}_kinematic_maps}}
\\end{{figure}}
''')


