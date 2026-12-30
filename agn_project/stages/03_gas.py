# Nuclei, per-bin fits and emission maps · tesis.ipynb, cells 67–87
# Reading copy with shared session state. See docs/methodology.md.

# Import from tesis.ipynb · cell 67
from scripts.nuclei import fit_nuclei_from_row_flux, load_galaxy_data, circular_aperture_mask, compute_flux_error, plot_spectrum_with_models

# Import from tesis.ipynb · cell 68
from scripts.nuclei import swap_nuclei_list

# %% tesis.ipynb · cell 69
# --- Build a combined DataFrame of nuclei ---
nuclei_list = []
for galname in df['CName']:
    df_tmp = pd.read_csv(f'data/{galname}/fit_nuclei.csv')
    if 'galname' not in df_tmp.columns:
        df_tmp['galname'] = galname
    if 'nuclei' not in df_tmp.columns and 'nucleus' in df_tmp.columns:
        df_tmp = df_tmp.rename(columns={'nucleus':'nuclei'})
    nuclei_list.append(df_tmp)

df_nuclei_global = pd.concat(nuclei_list, ignore_index=True)


# %% tesis.ipynb · cell 70
df.columns

# %% tesis.ipynb · cell 71
to_change = ['2MASXJ01003490-4752033', 'Mrk975', '2MASXJ05081967+1721483', 'ESO121-28', 'LEDA1659236']
df_pos = df[['CName', 'x1', 'x2', 'y1', 'y2', 'BLR_1', 'BLR_2', 'sep_pix', 'sep_arcsec', 'sep_kpc']]

# --- Apply all swaps at once ---
df_pos_updated, df_nuclei_updated = swap_nuclei_list(df_pos, df_nuclei_global, to_change)

ratios = []
for galname in df_pos['CName']:
    print(galname)
    # --- Load data ---
    row_gal = df[df['CName'] == galname]
    nuclei_results_df = df_nuclei_updated[df_nuclei_updated['galname']==galname]




    # --- BPT ratios ---
    bpt_ratios_nuclei = get_bpt_ratios_from_df(nuclei_results_df)
    ratios.append(bpt_ratios_nuclei)


# --- Concatenate all ratios ---
df_all_ratios = pd.concat(ratios, ignore_index=True)

# %% tesis.ipynb · cell 72
to_change = ['2MASXJ01003490-4752033', 'Mrk975', '2MASXJ05081967+1721483', 'ESO121-28', 'LEDA1659236']
df_pos = df[['CName', 'x1', 'x2', 'y1', 'y2', 'BLR_1', 'BLR_2', 'sep_pix', 'sep_arcsec', 'sep_kpc']]

# --- Apply all swaps at once ---
df_pos_updated, df_nuclei_updated = swap_nuclei_list(df_pos, df_nuclei_global, to_change)



ratios = []
for galname in df_pos['CName']:
    print(galname)
    # --- Load data ---
    spectra, spectra_all, variance, lam, mask_sn, bin_num_hb, signal = load_galaxy_data(galname)
    row_gal = df[df['CName'] == galname]
    z = row_gal['z'].iloc[0]
    ny, nx = row_gal['ny'].iloc[0], row_gal['nx'].iloc[0]
    nuclei_results_df = df_nuclei_updated[df_nuclei_updated['galname']==galname]
    header = fits.getheader(f'data/{galname}/header.fits')
    wcs = WCS(header)

    # --- Positions and their correspondence to each nucleus ---
    row_pos = df_pos_updated[df_pos_updated['CName'] == galname].iloc[0]
    x1, y1 = row_pos['x1'], row_pos['y1']
    x2, y2 = row_pos['x2'], row_pos['y2']

    # --- Masks ---
    fwhm_seeing = 1.0 if row_gal['sep_kpc'].iloc[0] > 2 else 0.8
    r_pix = fwhm_seeing / 0.2
    mask1 = circular_aperture_mask(nx, ny, x1, y1, r_pix).flatten()
    mask2 = circular_aperture_mask(nx, ny, x2, y2, r_pix).flatten()

    # --- Fluxes ---
    variance_masked = variance[:, mask_sn]
    flux1, err1 = compute_flux_error(spectra, variance_masked, mask1[mask_sn])
    flux2, err2 = compute_flux_error(spectra, variance_masked, mask2[mask_sn])

    # --- BPT ratios ---
    bpt_ratios_nuclei = get_bpt_ratios_from_df(nuclei_results_df)
    ratios.append(bpt_ratios_nuclei)

    # --- Figure ---
    fig = plt.figure(figsize=(18,16))
    ax_map = fig.add_subplot(2,2,1, projection=wcs.celestial)
    ax_spec1 = fig.add_subplot(2,2,2)
    ax_bpt   = fig.add_subplot(2,2,3)
    ax_spec2 = fig.add_subplot(2,2,4)
    #fig, axes = plt.subplots(2, 2, figsize=(18, 16), gridspec_kw={'height_ratios': [1, 1]})
    #ax_map, ax_spec1, ax_bpt, ax_spec2 = axes[0,0], axes[0,1], axes[1,0], axes[1,1]
    length_arcsec = 10.0     # scale bar length in arcseconds
    kpc_per_arcsec = cosmo.kpc_proper_per_arcmin(z).value / 60.0
    length_kpc = length_arcsec * kpc_per_arcsec
    length_pix = length_arcsec /0.2
   

    white_map = np.where(np.isfinite(signal.reshape(ny,nx)) & (signal.reshape(ny,nx)>0),
                         signal.reshape(ny,nx), 1)
    im = ax_map.imshow(white_map, cmap='inferno', origin='lower', norm=LogNorm(vmin=5, vmax=1000))
    ax_map.plot([x1, x2], [y1, y2], 'k+', ms=15, mew=2.5)
    ax_map.add_patch(Circle((x1, y1), r_pix, edgecolor='blue', facecolor='blue', lw=2))
    ax_map.add_patch(Circle((x2, y2), r_pix, edgecolor='lime', facecolor='lime', lw=2))
    ax_map.text(0.05, 0.95, galname, transform=ax_map.transAxes, color='white', fontsize=25, fontweight='bold', ha='left', va='top')
    ax_map.tick_params(axis='both', which='major', labelsize=18)
    ax_map.set_xlabel("RA (J2000)", fontsize=20)
    ax_map.set_ylabel("Dec (J2000)", fontsize=20)
    # Scale bar
    # ------------------------------------------------------------------
    fontprops = fm.FontProperties(size=15)
    scalebar = AnchoredSizeBar(
    ax_map.transData,
    length_pix,
    f'{length_arcsec:.0f}" = {length_kpc:.2f} kpc',
    loc='lower right',
    pad=0.8,
    color='white',
    frameon=False,
    size_vertical=0.5,
    fontproperties=fontprops
    )
    ax_map.add_artist(scalebar)
    _plot_bpt_on_ax(ax_bpt, bpt_ratios_nuclei, title="BPT Diagram (Núcleos)", use_nuc_color=True)

    # --- Spectra ---
    mask_ha = (lam > (lines_dict['nii_6548']-150)*(1+z)) & (lam < (lines_dict['sii_6731']+150)*(1+z))
    mask_hb = (lam > (lines_dict['hbeta']-100)*(1+z)) & (lam < (lines_dict['oiii_5007']+100)*(1+z))

    plot_spectrum_with_models(ax_spec1, 1, lam, flux1, nuclei_results_df, color_spec='blue', z=z)
    plot_spectrum_with_models(ax_spec2, 2, lam, flux2, nuclei_results_df, color_spec='lime', z=z)

    plt.savefig(f'../TESIS_LICENCIATURA/figures/bpt/{galname}_nuclei_bpt.pdf', bbox_inches='tight', pad_inches=0.2)
    plt.close(fig)


# --- Concatenate all ratios ---
df_all_ratios = pd.concat(ratios, ignore_index=True)

# %% tesis.ipynb · cell 73
df_pos_updated


# %% tesis.ipynb · cell 74
from astropy.wcs import WCS
from astropy.io import fits
from astropy.coordinates import SkyCoord
import astropy.units as u

# --- Pivot df_all_ratios by BPT_Class ---
df_nuclei_pivot = df_all_ratios.pivot(index='galname', columns='nuclei', values='BPT_Class')
df_nuclei_pivot = df_nuclei_pivot.rename(columns={1: 'BPT_Class_1', 2: 'BPT_Class_2'}).reset_index()

# --- Merge with df_pos_updated ---
df_merged = df_pos_updated.merge(df_nuclei_pivot, left_on='CName', right_on='galname', how='left')
df_merged = df_merged.drop(columns=['galname'])

# --- Initialize celestial coordinate columns ---
for col in ['RA1_hms','Dec1_dms','RA2_hms','Dec2_dms']:
    df_merged[col] = ''

# --- Add celestial coordinates for each galaxy ---
for galname in df_merged['CName']:
    header = fits.getheader(f'data/{galname}/header.fits')
    wcs_full = WCS(header)
    wcs_spatial = wcs_full.celestial  # spatial dimensions only

    row = df_merged[df_merged['CName']==galname].iloc[0]
    x1, y1 = row['x1'], row['y1']
    x2, y2 = row['x2'], row['y2']

    ra1, dec1 = wcs_spatial.all_pix2world(x1, y1, 0)
    ra2, dec2 = wcs_spatial.all_pix2world(x2, y2, 0)

    c1 = SkyCoord(ra=ra1*u.deg, dec=dec1*u.deg, frame='icrs')
    c2 = SkyCoord(ra=ra2*u.deg, dec=dec2*u.deg, frame='icrs')

    df_merged.loc[df_merged['CName']==galname,'RA1_hms']  = c1.ra.to_string(unit=u.hour, sep=':', pad=True)
    df_merged.loc[df_merged['CName']==galname,'Dec1_dms'] = c1.dec.to_string(unit=u.deg, sep=':', alwayssign=True, pad=True)
    df_merged.loc[df_merged['CName']==galname,'RA2_hms']  = c2.ra.to_string(unit=u.hour, sep=':', pad=True)
    df_merged.loc[df_merged['CName']==galname,'Dec2_dms'] = c2.dec.to_string(unit=u.deg, sep=':', alwayssign=True, pad=True)



# %% tesis.ipynb · cell 75
cols = ['CName', 'RA1_hms', 'Dec1_dms', 'RA2_hms', 'Dec2_dms', 'sep_kpc', 'BPT_Class_1', 'BPT_Class_2']
df_merged[cols]

# %% tesis.ipynb · cell 76
from astropy.coordinates import Angle

# --- Replace "Star Formation" with LaTeX ---
def format_bpt(bpt_str):
    if bpt_str == "Star Formation":
        return r'$\text{H}_{\text{II}}$'
    else:
        return bpt_str

df_merged['BPT_Class_1_fmt'] = df_merged['BPT_Class_1'].apply(format_bpt)
df_merged['BPT_Class_2_fmt'] = df_merged['BPT_Class_2'].apply(format_bpt)

# --- Coordinate formatting functions ---
def format_ra_hms(ra_str):
    ra_angle = Angle(ra_str, unit='hourangle')
    return ra_angle.to_string(unit='hour', sep=':', precision=3, pad=True)

def format_dec_dms(dec_str):
    dec_angle = Angle(dec_str, unit='deg')
    return dec_angle.to_string(unit='deg', sep=':', precision=3, alwayssign=True, pad=True)

df_merged['RA1_hms_fmt'] = df_merged['RA1_hms'].apply(format_ra_hms)
df_merged['RA2_hms_fmt'] = df_merged['RA2_hms'].apply(format_ra_hms)
df_merged['Dec1_dms_fmt'] = df_merged['Dec1_dms'].apply(format_dec_dms)
df_merged['Dec2_dms_fmt'] = df_merged['Dec2_dms'].apply(format_dec_dms)

# --- Dictionary of LaTeX formatters ---
formatters_dict = {
    'RA1_hms_fmt': lambda x: f"${x}$",
    'RA2_hms_fmt': lambda x: f"${x}$",
    'Dec1_dms_fmt': lambda x: f"${x}$",
    'Dec2_dms_fmt': lambda x: f"${x}$",
    'sep_kpc': lambda x: f"${x:.2f}$",
    'BPT_Class_1_fmt': lambda x: x,
    'BPT_Class_2_fmt': lambda x: x
}

# --- Reorder and rename columns for LaTeX ---
cols_selected = ['CName', 'RA1_hms_fmt', 'Dec1_dms_fmt', 'RA2_hms_fmt', 'Dec2_dms_fmt',
                 'sep_kpc', 'BPT_Class_1_fmt', 'BPT_Class_2_fmt']

cols_latex_names = ['Nombre del Objeto', r'$\text{RA}_1$ (J2000)', r'$\text{DEC}_1$ (J2000)', 
                    r'$\text{RA}_2$ (J2000)', r'$\text{DEC}_2$ (J2000)', 
                    r'$D_{12}$ (kpc)', r'Núcleo $1$', r'Núcleo $2$']

df_table = df_merged[cols_selected].copy()
df_table.columns = cols_latex_names

# --- Insert a row of column numbers ---
number_row = pd.DataFrame([['(1)', '(2)', '(3)', '(4)', '(5)', '(6)', '(7)', '(8)']], columns=df_table.columns)
df_table = pd.concat([number_row, df_table], ignore_index=True)

# --- Generate LaTeX ---
column_format_string = 'lccccccc'
latex_core = df_table.to_latex(
    index=False,
    escape=False,
    column_format=column_format_string
)

# --- Insert \midrule after the row of numbers ---
lines = latex_core.splitlines()
for i, line in enumerate(lines):
    if '(1)' in line:
        lines.insert(i + 1, r'\midrule')
        break
latex_core = '\n'.join(lines)

# --- Column notes at the end ---
column_notes = r"""\parbox{\textwidth}{
\footnotesize
\textbf{Nota de columnas:}
(1) Identificador SWIFT; 
(2),(3), (4) y (5) Ascensión recta y declinación en el sistema ecuatorial J2000 del núcleo 1 y núcleo 2 respectivamente; 
(6) Separación nuclear en kpc; 
(7) y (8) Mecanismo de ionización en los núcleos 1 y 2 respectivamente, utilizando la clasificación BPT discutida en la Sección \ref{sec:bpt_classification}. Núcleos etiquetados con el símbolo "-" en su clasificación corresponden a aquellos donde la clasificación BPT no es confiable, principalmente por la ausencia de gas ajustable en dicha región que se traduce en barras de error considerables dentro del diagrama.
La convención utilizada en este trabajo para definir las etiquetas 1 y 2 para cada núcleo se basa en fijar siempre el núcleo 1 como Seyfert confirmado, donde esta confirmación se realiza por el análisis BPT descrito más una inspección visual del espectro en cada apertura (ver \ref{fig:nuclei_identification} donde se realiza esta inspección) confirmando cualidades de un núcleo Seyfert (emisión ancha en líneas de Balmer o emisión elevada en [OIII].)
}"""

# --- Complete table with footnote ---
latex_table = f"""
\\begin{{table}}
\\caption{{Posición y clasificación BPT de cada núcleo.}}
\\label{{tab:nuclei_positions}}
\\resizebox{{\\textwidth}}{{!}}{{%
{latex_core}
}}
\\vspace{{2mm}}

{column_notes}
\\end{{table}}
"""

print(latex_table)


# %% tesis.ipynb · cell 78
df

# %% tesis.ipynb · cell 79
fitted = ['NGC235A', 'Mrk975']
m2 = df['Type']=='Sy2' # ready!

# %% tesis.ipynb · cell 80
df[~m2]

# %% tesis.ipynb · cell 81
for galname in df[~m2]['CName']:
    if galname in fitted:
        continue
    print(galname)
    bin_num_hb = np.load(f'data/{galname}/bin_num_hb.npy')
    lam = np.load(f'data/{galname}/lam.npy')
    mask_sn = np.load(f'data/{galname}/mask_sn.npy')
    spectra = np.load(f'data/{galname}/spectra_no_cont.npy')
    variance = np.load(f'data/{galname}/variance.npy')
    variance_masked = variance[:, mask_sn]
    
    row_gal = df[df['CName']==galname]
    z = row_gal['z'].iloc[0]
    w_oiii = (lam > lines_dict['oiii_5007']*(1+z) - 15) & (lam < lines_dict['oiii_5007']*(1+z) + 15)
    
    mask1, mask19 = build_blr_masks(row_gal)
    bins_blr = np.unique(bin_num_hb[mask1[mask_sn]])
    
    nbins = np.unique(bin_num_hb)
    results_df = []
    for j in nbins:
        if j%10==0:
            print(f'{j}/{nbins.size}')
        mask_bin = bin_num_hb == j
        flux_bin = np.nansum(spectra[:, mask_bin], axis=1)
        err_bin = np.sqrt(np.sum(variance_masked[:, mask_bin], axis=1))
        weights = np.nan_to_num(1.0 / err_bin, nan=0.0, posinf=0.0)
    
        if j in bins_blr:
            
            params = CoreBroadModel.setup_params(lam, flux_bin, initial_z=z)
            result = CoreBroadModel.model.fit(data=flux_bin, params=params, x=lam, weights=weights)
            df_res = CoreBroadModel.results_to_dataframe(result)
            
        else:
            # Nucleus without a BLR
            params_core = CoreModel.setup_params(lam, flux_bin, initial_z=z)               
            result_core = CoreModel.model.fit(data=flux_bin, params=params_core, x=lam, weights=weights)
    
            # S/N in OIII
            S = np.sum(flux_bin[w_oiii])
            N = np.sqrt(np.sum(err_bin[w_oiii]**2))
            sn_oiii = S / N
    
            # Consider a wing if S/N is high
            result_to_use = result_core
            if sn_oiii > 20:
                params_wing = CoreWingModel.setup_params(lam, flux_bin, initial_z=z)
                result_wing = CoreWingModel.model.fit(data=flux_bin, params=params_wing, x=lam, weights=weights)
                if result_wing.bic < result_core.bic - 10:
                    result_to_use = result_wing
    
            df_res = (CoreWingModel.results_to_dataframe(result_to_use)
                      if result_to_use is not result_core
                      else CoreModel.results_to_dataframe(result_core))
    
        df_res['bin'] = j
        df_res['galname'] = galname
        results_df.append(df_res)

    print(f'{galname} complete. Total bins: {nbins.size}')
    df_fits = pd.concat(results_df, ignore_index=True)
    df_fits.to_csv(f"data/{galname}/fit_bins.csv", index=False)
    


# %% tesis.ipynb · cell 83
for galname in df['CName']:
    try:
        print(galname)
        row_gal = df[df['CName']==galname]
        maps = construct_bin_maps(row_gal)
        np.save(f'data/{galname}/maps.npy', maps)
    except FileNotFoundError:
        print(f'File for {galname} not found')
        continue

# %% tesis.ipynb · cell 84
for galname in df['CName']:
    try:
        print(galname)
        mask_sn = np.load(f'data/{galname}/mask_sn.npy')
        row_gal = df[df['CName']==galname]
        
        z = row_gal['z'].iloc[0]
        ny, nx = row_gal['ny'].iloc[0], row_gal['nx'].iloc[0]
        x1, y1 = row_gal['x1'].iloc[0], row_gal['y1'].iloc[0]
        x2, y2 = row_gal['x2'].iloc[0], row_gal['y2'].iloc[0]
        
        #row_pix, col_pix =  map(np.ravel, np.indices((ny, nx)))
        
        header = fits.getheader(f'data/{galname}/header.fits')
        wcs = WCS(header)
        sep_kpc = row_gal['sep_kpc'].iloc[0]
        
        if sep_kpc > 2.0:
            fwhm_seeing = 1.0
        else:
            fwhm_seeing = 0.8
        
        
        r_pix = fwhm_seeing / 0.2
        length_arcsec = 10.0     # scale bar length in arcseconds
        kpc_per_arcsec = cosmo.kpc_proper_per_arcmin(z).value / 60.0
        length_kpc = length_arcsec * kpc_per_arcsec
        length_pix = length_arcsec / 0.2
        
        labels = {'halpha': r'H$\alpha$', 'hbeta': r'H$\beta$', 'oiii_5007': r'$[\text{O}_{\text{III}}]\lambda 5007$',
                 'oiii_4959': r'$[\text{O}_{\text{III}}]\lambda 4959$', 'nii_6548': r'$[\text{N}_{\text{II}}]\lambda 6548$',
                'nii_6583': r'$[\text{N}_{\text{II}}]\lambda 6583$', 'sii_6716': r'$[\text{S}_{\text{II}}]\lambda 6716 + [\text{S}_{\text{II}}]\lambda 6731$',
                'sii_6731': r'$[\text{S}_{\text{II}}]\lambda 6731 + [\text{S}_{\text{II}}]\lambda 6716$'}
        
        maps = np.load(f'data/{galname}/maps.npy', allow_pickle=True).item()
        oiii_map = maps['flux']['oiii_5007']
        p5_oiii, p95_oiii = np.nanpercentile(oiii_map, 5), np.nanpercentile(oiii_map, 98.5)
        sii_6716_map = maps['flux']['sii_6716']
        sii_6731_map = maps['flux']['sii_6731']
        sii_map = sii_6716_map + sii_6731_map
        p5_sii, p95_sii = np.nanpercentile(sii_map, 5), np.nanpercentile(sii_map, 98.5)

        for line_name in lines_dict:
            if line_name != 'sii_6731' or line_name != 'sii_6716':
                plot_line_maps(galname, maps, line_name, wcs, 
                               x1, y1, x2, y2, r_pix, length_pix, 
                               length_arcsec, length_kpc, labels[line_name], 
                               fmin=p5_oiii, fmax=p95_sii)
            else:
                plot_line_maps(galname, maps, line_name, wcs, 
                    x1, y1, x2, y2, r_pix, length_pix, 
                    length_arcsec, length_kpc, labels[line_name], 
                    fmin=p5_sii, fmax=p95_sii)

    except FileNotFoundError:
        print(f'File for {galname} not found')
        continue

# %% tesis.ipynb · cell 86
for galname in df['CName']:  
    try:
        
        mask_sn = np.load(f'data/{galname}/mask_sn.npy')
        bin_num_hb = np.load(f'data/{galname}/bin_num_hb.npy')
        row_gal = df[df['CName']==galname]
        idx_good_spaxels = np.flatnonzero(mask_sn)
        df_fits =  pd.read_csv(f"data/{galname}/fit_bins.csv", sep=',')
        hdul = fits.open(f'data/{galname}/header.fits')
        z = row_gal['z'].iloc[0]
        ny, nx = row_gal['ny'].iloc[0], row_gal['nx'].iloc[0]
        x1, y1 = row_gal['x1'].iloc[0], row_gal['y1'].iloc[0]
        x2, y2 = row_gal['x2'].iloc[0], row_gal['y2'].iloc[0]
        ny, nx = row_gal['ny'].iloc[0], row_gal['nx'].iloc[0]
        row_pix, col_pix =  map(np.ravel, np.indices((ny, nx)))
        
        header = fits.getheader(f'data/{galname}/header.fits')
        wcs = WCS(header)
        sep_kpc = row_gal['sep_kpc'].iloc[0]
        
        if sep_kpc > 2.0:
            fwhm_seeing = 1.0
        else:
            fwhm_seeing = 0.8
        
        
        r_pix = fwhm_seeing / 0.2
        length_arcsec = 10.0     # scale bar length in arcseconds
        kpc_per_arcsec = cosmo.kpc_proper_per_arcmin(z).value / 60.0
        length_kpc = length_arcsec * kpc_per_arcsec
        length_pix = length_arcsec / 0.2
        
        df_bpt_ratios = get_bpt_ratios_from_df(df_fits)
        fig = plt.figure(figsize=(6,6))
        ax = fig.add_subplot(111) 
        _plot_bpt_on_ax(ax, df_bpt_ratios, s=30, savepath=f'../TESIS_LICENCIATURA/figures/bpt/{galname}_bpt_diagram.pdf')
        plt.close()
        fig = plt.figure(figsize=(6, 6))
        ax = fig.add_subplot(111, projection=wcs.celestial)
        
        plot_bpt_map(df_bpt_ratios, df_fits, bin_num_hb,  'Seyfert',         'oiii_5007', 'Blues',   5, 5000, length_pix, length_arcsec, length_kpc, galname, [x1, y1, x2, y2])
        plot_bpt_map(df_bpt_ratios, df_fits, bin_num_hb,  'Star Formation', 'halpha',    'Greens',  5, 2000, length_pix, length_arcsec, length_kpc, galname, [x1, y1, x2, y2])
        plot_bpt_map(df_bpt_ratios, df_fits, bin_num_hb,  'Composite',      'halpha',    'Purples', 5, 2000, length_pix, length_arcsec, length_kpc, galname, [x1, y1, x2, y2])
        plot_bpt_map(df_bpt_ratios, df_fits, bin_num_hb,  'LINER',          'halpha',    'Reds',    5, 2000, length_pix, length_arcsec, length_kpc, galname, [x1, y1, x2, y2])
        plt.savefig(f'../TESIS_LICENCIATURA/figures/bpt/{galname}_bpt_map.pdf', bbox_inches='tight', pad_inches=0.2)
        plt.close()

    except FileNotFoundError:
        print(f'File for {galname} not found')
        continue                


# %% tesis.ipynb · cell 87
df

