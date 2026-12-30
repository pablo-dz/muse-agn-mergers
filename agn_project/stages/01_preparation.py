# Imports, session functions, catalog and spatial binning · tesis.ipynb, cells 4–23
# Reading copy with shared session state. See docs/methodology.md.

# %% tesis.ipynb · cell 4
import pandas as pd 
from matplotlib.patches import Circle
import numpy as np
import yaml
import matplotlib.pyplot as plt
import ppxf.sps_util as lib
from matplotlib.colors import LogNorm, PowerNorm
from astropy.io import fits
from ppxf.ppxf import ppxf, robust_sigma
import ppxf.ppxf_util as util
from vorbin.voronoi_2d_binning import voronoi_2d_binning
from astropy.wcs import WCS
from astropy.cosmology import Planck18 as cosmo
import matplotlib.font_manager as fm
from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar
from lmfit import Parameters, Model 
from scipy import signal, ndimage
import scienceplots
import os
plt.style.use(['science','ieee'])
from matplotlib.patches import FancyArrowPatch

# Cell 5 omitted because the origin of the SAURON color map is uncertain.

# read_data_cube omitted (lines 1–83). See docs/data-and-dependencies.md.
# %% tesis.ipynb · cell 7 · lines 84–390


            
def load_galaxy_cube(gal_name, df, config, lam_range=None, id_gal=None):
    if id_gal is not None:
        id_cond = df['ID'] == id_gal
        gal_name = df[id_cond]['CName'].values[0]
    df_filter = df['CName'] == gal_name
    z = df[df_filter]['z'].values[0]
    f_path = config['galaxies'][gal_name]
    print(f'Loading from {f_path}')
    cube = read_data_cube(f_path, z, gal_name, lam_range=lam_range)
    return cube

def build_blr_masks(row_gal, pixscale=0.2):
    """
    Build two masks.
    - mask_sy1:    True for spaxels inside a Sy1 nucleus
    - mask_sy19:   True for spaxels inside a Sy1.9 nucleus

    row_gal: DataFrame row for the galaxy
    shape: cube dimensions (ny, nx)
    pixscale: arcsec/pixel (MUSE = 0.2)
    """

    # --- Extract parameters ---
    x1, y1 = row_gal['x1'].iloc[0], row_gal['y1'].iloc[0]
    x2, y2 = row_gal['x2'].iloc[0], row_gal['y2'].iloc[0]
    blr1 = row_gal['BLR_1'].iloc[0]   # 1, 0 or -1
    blr2 = row_gal['BLR_2'].iloc[0]   # 1, 0 or -1
    ny, nx = row_gal['ny'].iloc[0], row_gal['nx'].iloc[0]

    sep_kpc = row_gal['sep_kpc'].iloc[0]

    # Seeing -> physical radius in pixels
    if sep_kpc > 2.0:
        fwhm_seeing = 1.0
    else:
        fwhm_seeing = 0.8

    r_pix = fwhm_seeing / pixscale
    # --- Coordinate grid ---
    yy, xx = np.indices((ny, nx))

    # --- Circular apertures for each nucleus ---
    aper1 = (xx - x1)**2 + (yy - y1)**2 <= r_pix**2
    aper2 = (xx - x2)**2 + (yy - y2)**2 <= r_pix**2
    # --- Sy1 and Sy1.9 masks ---
    mask_sy1 = np.zeros((ny, nx), dtype=bool)
    mask_sy19 = np.zeros((ny, nx), dtype=bool)

    #    Sy1
    if blr1 == 1:
        mask_sy1 |= aper1
    if blr2 == 1:
        mask_sy1 |= aper2

    #    Sy1.9
    if blr1 == -1:
        mask_sy19 |= aper1
    if blr2 == -1:
        mask_sy19 |= aper2

    # Return 1D arrays for use in the pipeline
    return mask_sy1.flatten(), mask_sy19.flatten()
    
def plot_map_nuclei(signal, ny, nx, x1, y1, x2, y2, r_pix,
                    length_pix, length_arcsec, length_kpc,
                    galname, wcs,
                    CONTOURS=False, VMIN=5, VMAX=1000,
                    SHOW=True, ax=None):

    white_map = signal.reshape(ny, nx)
    white_map = np.where(np.isfinite(white_map) & (white_map > 0), white_map, 1)

    # ------------------------------------------------------------------
    # Create a figure and axes ONLY if no axes were supplied
    # ------------------------------------------------------------------
    created_fig = False
    if ax is None:
        fig = plt.figure(figsize=(8, 8))
        ax = fig.add_subplot(111, projection=wcs.celestial)
        created_fig = True
    else:
        fig = ax.figure

    # ------------------------------------------------------------------
    # Base image
    # ------------------------------------------------------------------
    im = ax.imshow(
        white_map,
        cmap='inferno',
        origin='lower',
        norm=LogNorm(vmin=VMIN, vmax=VMAX)
    )

    if CONTOURS:
        levels = np.logspace(1.5, 3, 8)
        ax.contour(
            white_map,
            levels=levels,
            colors='white',
            linewidths=0.8,
            origin='lower',
            alpha=0.7
        )

    # ------------------------------------------------------------------
    # Color bar (one per axis)
    # ------------------------------------------------------------------
    cbar = fig.colorbar(im, ax=ax, fraction=0.045, pad=0.02)
    cbar.ax.tick_params(labelsize=20)
    cbar.set_label(
        r"Flux ($10^{-20}\ \mathrm{erg}\ \mathrm{s}^{-1}\ \mathrm{cm}^{-2}\ \mathrm{\AA}^{-1}$)",
        fontsize=20
    )

    # ------------------------------------------------------------------
    # Nuclei and apertures
    # ------------------------------------------------------------------
    ax.plot(x1, y1, marker='+', color='black', markersize=15, markeredgewidth=2.5)
    ax.plot(x2, y2, marker='+', color='black', markersize=15, markeredgewidth=2.5)

    ap1 = Circle((x1, y1), r_pix, edgecolor='cyan', facecolor='cyan', linewidth=2)
    ap2 = Circle((x2, y2), r_pix, edgecolor='lime', facecolor='lime', linewidth=2)

    ax.add_patch(ap1)
    ax.add_patch(ap2)

    # ------------------------------------------------------------------
    # Labels and ticks
    # ------------------------------------------------------------------
    ax.tick_params(axis='both', which='major', labelsize=20)
    ax.set_xlabel("RA (J2000)", fontsize=25)
    ax.set_ylabel("Dec (J2000)", fontsize=25)

    # ------------------------------------------------------------------
    # Scale bar
    # ------------------------------------------------------------------
    fontprops = fm.FontProperties(size=15)
    scalebar = AnchoredSizeBar(
        ax.transData,
        length_pix,
        f'{length_arcsec:.0f}" = {length_kpc:.2f} kpc',
        loc='lower right',
        pad=0.8,
        color='white',
        frameon=False,
        size_vertical=0.5,
        fontproperties=fontprops
    )
    ax.add_artist(scalebar)

    # ------------------------------------------------------------------
    # Galaxy name
    # ------------------------------------------------------------------
    ax.text(
        0.05, 0.95, galname,
        transform=ax.transAxes,
        color='white',
        fontsize=20,
        fontweight='bold',
        ha='left',
        va='top'
    )

    # ------------------------------------------------------------------
    # North and east arrows
    # ------------------------------------------------------------------
    x_pos, y_pos = 0.2, 0.1
    arrow_len = 0.15

    arrow_N = FancyArrowPatch(
        (x_pos, y_pos),
        (x_pos, y_pos + arrow_len),
        transform=ax.transAxes,
        arrowstyle='->',
        mutation_scale=20,
        color='white',
        linewidth=2
    )
    ax.add_patch(arrow_N)

    arrow_E = FancyArrowPatch(
        (x_pos, y_pos),
        (x_pos - arrow_len, y_pos),
        transform=ax.transAxes,
        arrowstyle='->',
        mutation_scale=20,
        color='white',
        linewidth=2
    )
    ax.add_patch(arrow_E)

    ax.text(
        x_pos, y_pos + arrow_len + 0.015, 'N',
        transform=ax.transAxes,
        color='white',
        fontsize=15,
        ha='center',
        va='center'
    )

    ax.text(
        x_pos - arrow_len - 0.015, y_pos, 'E',
        transform=ax.transAxes,
        color='white',
        fontsize=15,
        ha='center',
        va='center'
    )

    # ------------------------------------------------------------------
    # Save or display ONLY if the figure was created here
    # ------------------------------------------------------------------
    if created_fig:
        plt.savefig(
            f'../TESIS_LICENCIATURA/figures/{galname}_map.pdf',
            bbox_inches='tight',
            pad_inches=0.2
        )
        if SHOW:
            plt.show()
        else:
            plt.close(fig)

    return white_map


def select_galaxy_spaxels(sn, sn_min, x1, y1, x2, y2, 
                          bool_mask=True, plot=False):
    """
    Select the largest connected region with SN > sn_min and ensure that
    the final mask includes both nuclei (x1, y1) and (x2, y2).
    """
    ny, nx = sn.shape

    # 1) Preliminary S/N mask
    mask = signal.medfilt(sn, 3) > sn_min

    # 2) Label connected regions
    labels, nb = ndimage.label(mask)

    # 3) Identify the largest region
    if nb > 0:
        counts = np.bincount(labels.flat)[1:]   # exclude the background
        largest_blob = np.argmax(counts) + 1    # correct the offset
    else:
        # start with an empty mask if there are no connected regions
        largest_blob = None

    # cumulative final mask
    final_mask = np.zeros_like(mask, dtype=bool)

    if largest_blob is not None:
        final_mask |= (labels == largest_blob)

    # 4) Ensure that both nuclei are included -------------------------

    def include_nucleus(xn, yn):
        """Ensure that the mask includes the nuclear pixel (xn, yn)."""
        nonlocal final_mask

        xn_int, yn_int = int(xn), int(yn)

        # check image bounds
        if xn_int < 0 or xn_int >= nx or yn_int < 0 or yn_int >= ny:
            return  # nucleus outside the image, nothing to do

        # region containing this nucleus
        nuc_label = labels[yn_int, xn_int]

        if nuc_label > 0:
            # nucleus lies in a connected region
            if nuc_label != largest_blob:
                # merge the entire region into the mask
                final_mask |= (labels == nuc_label)
        else:
            # nucleus outside all regions → include the individual pixel
            final_mask[yn_int, xn_int] = True

    # include nucleus 1
    include_nucleus(x1, y1)
    # include nucleus 2
    include_nucleus(x2, y2)

    # ---------------------------------------------------------------

    # 5) Optional plot
    if plot:
        plt.figure(figsize=(6, 6))
        plt.imshow(final_mask, origin='lower', cmap='gray_r', interpolation='nearest')
        plt.scatter([x1, x2], [y1, y2], c='red', s=80, marker='x')
        plt.title(f"Spaxels seleccionados (S/N > {sn_min}) con núcleos incluidos")
        plt.xlabel("X (pix)")
        plt.ylabel("Y (pix)")
        plt.show()

    # 6) Output format
    if bool_mask:
        return final_mask
    else:
        return np.flatnonzero(final_mask.ravel())

cont_range = (5100, 6000)
sn_min = 1.0
c = 299792.458  # speed of light in km/s


# %% tesis.ipynb · cell 9 · lines 1–46

#### PPXF FUNCTIONS 


def ppxf_single_bin(j, bin_num_cont, spectra, variance, z, sps, velscale, lam,
                    lam_range_temp, start, BOUNDS, DEGREE, MDEGREE, plot=False, width_narrow=1000, width_intermediate=2000,
                    width_broad=3000, is_sy1=False, is_sy19=False, extra_narrow_lines=None, MOMENTS_VAL=2, REGUL_VAL=0):
    
    mask_bin = bin_num_cont == j
    #N_spaxels = mask_bin.sum()
    
    spectra_bin = np.nanmedian(spectra[:, mask_bin], axis=1)
    noise_bin = np.sqrt(np.nanmedian(variance[:, mask_bin], axis=1))
    mask_nan = np.isnan(spectra_bin)
    if np.sum(mask_nan) > 0:
        return np.nan, np.nan, np.nan, np.nan, np.zeros(spectra.shape[0])
    #variance_mean = np.nanmean(variance[:, mask_bin], axis=1)
    
   
    is_blr = is_sy1 or is_sy19
    mask0 = determine_mask(np.log(lam), lam_range_temp, redshift=z, width=width_narrow, blr=is_blr,  blr_width=width_broad)

    pp = ppxf_fit_and_clean(sps.templates, spectra_bin, velscale, start, mask0, lam, sps.lam_temp, z,
                            plot=plot, quiet=True, noise=noise_bin,
                            moments=MOMENTS_VAL, degree=DEGREE, mdegree=MDEGREE,
                            regul=REGUL_VAL, bounds=BOUNDS)
    
    # 3. Retrieve physical parameters
    V_kin = pp.sol[0]
    sig_kin = pp.sol[1]
    
    
    # Use the dimensions of the SSP grid
    try:
        light_weights = pp.weights.reshape(reg_dim)
    except NameError:
        # This happens if reg_dim has not been defined. Define it first.
        print("WARNING: 'reg_dim' is undefined. The stellar population estimate may be incorrect.")
        light_weights = pp.weights 

    V_sys = start[0]
    lg_age, metal = sps.mean_age_metal(light_weights, quiet=True)
    
    # Full return including h3 and h4, corrected velocity, sigma, age and metallicity.
    return V_kin - V_sys, sig_kin, lg_age, metal, pp.bestfit, light_weights



# clip_outliers, ppxf_fit_and_clean and determine_mask omitted (lines 47–155).
# %% tesis.ipynb · cell 9 · lines 156–289





def stellar_kinematics(galname, row, col, mask_sn, v_ranges=None, contour=False):
    
        df_stellar = pd.read_csv(f"data/{galname}/ppxf_fit.csv")
        bin_num = np.load(f"data/{galname}/bin_num_cont.npy")
        row_gal = df[df['CName']==galname]
        z = row_gal['z'].iloc[0]
        x1 = row_gal['x1'].iloc[0]
        y1 = row_gal['y1'].iloc[0]
        x2 = row_gal['x2'].iloc[0]
        y2 = row_gal['y2'].iloc[0]
        sep_kpc = row_gal['sep_kpc'].iloc[0]
    
        if sep_kpc >2.0:
            fwhm_seeing = 1.0
        else: 
            fwhm_seeing = 0.8
            
        radius_aperture = fwhm_seeing  # arcsec
        r_pix = radius_aperture/0.2
        length_arcsec = 10.0     # scale bar length in arcseconds
        kpc_per_arcsec = cosmo.kpc_proper_per_arcmin(z).value / 60.0
    
        length_kpc = length_arcsec * kpc_per_arcsec
        length_pix = length_arcsec / 0.2

    
        
        # --- 1. Extract properties ---
        velbin = df_stellar['velocity'].values
        sigmabin = df_stellar['sigma'].values
        metal_bin = df_stellar['metallicity'].values
        lg_age_bin = df_stellar['log_age'].values
        age_gyr_bin = 10**lg_age_bin / 1e9
    
        
        properties = [velbin, sigmabin, metal_bin, age_gyr_bin]
        
        # --- 2. Plot settings ---
        titles = ['Velocidad (V)', 'Dispersión de Velocidad ($\\sigma$)', 'Metalicidad ([M/H])', 'Edad (Gyr)']
        cmaps = ['turbo', 'inferno', 'coolwarm', 'coolwarm']
        cbar_labels = ['V (km/s)', '$\\sigma$ (km/s)', '[M/H]', 'Edad (Gyr)']
        
            # --- 3. Determine Vmin/Vmax ---
        if v_ranges is None:
            vmin_list = []
            vmax_list = []
            
            for p in properties:
                # Ignore NaNs in the calculation
                valid_data = p[~np.isnan(p)] 
                
                if valid_data.size > 0:
                    mean = np.median(valid_data)
                    std = np.std(valid_data)
                    
                    # Limits at the median +/- 3 * standard deviation
                    vmin_calc = mean - 1 * std
                    vmax_calc = mean + 1 * std
                    
                    vmin_list.append(vmin_calc)
                    vmax_list.append(vmax_calc)
                else:
                    vmin_list.append(np.nanmin(p) if p.size > 0 and not np.all(np.isnan(p)) else 0)
                    vmax_list.append(np.nanmax(p) if p.size > 0 and not np.all(np.isnan(p)) else 1)
                    
        else:
            vmin_list = [r[0] for r in v_ranges]
            vmax_list = [r[1] for r in v_ranges]
    
        ny = int(np.max(row)) + 1
        nx = int(np.max(col)) + 1
        x_pix_idx = col[mask_sn]
        y_pix_idx = row[mask_sn]
        
        fig, axes = plt.subplots(2, 2, figsize=(12, 10), subplot_kw={'projection': wcs.celestial}, sharex=True, sharey=True)
        axes = axes.ravel()    
        
        for i, ax in enumerate(axes):
            map_2d = np.full((ny, nx), np.nan)
            current_values = properties[i][bin_num]
            map_2d[y_pix_idx, x_pix_idx] = current_values
            
            im = ax.imshow(
                map_2d,
                origin='lower',
                cmap=cmaps[i],
                interpolation='gaussian',
                aspect='auto',
                vmin=vmin_list[i],  
                vmax=vmax_list[i]
            )

            if contour:
                ax.tricontour(
                    col, row,
                    -2.5 * np.log10(white_map.ravel() / np.max(white_map).ravel()),
                    levels=np.arange(8),
                    colors='black',
                    linewidths=0.9
                )
        
            ax.plot(x1, y1, marker='+', color='black', markersize=10, markeredgewidth=2.5)
            ax.plot(x2, y2, marker='+', color='black', markersize=10, markeredgewidth=2.5)
            #r_pix = 0.8 / pixsize  # seeing example
            #ax.add_patch(Circle((x1, y1), r_pix, edgecolor='cyan', facecolor='none', linewidth=2))
            #ax.add_patch(Circle((x2, y2), r_pix, edgecolor='lime', facecolor='none', linewidth=2))
            
            # Scale bar
            fontprops = fm.FontProperties(size=12)
            scalebar = AnchoredSizeBar(ax.transData, length_pix, f"{length_arcsec:.0f}\" = {length_kpc:.2f} kpc",
                                       loc='lower right', pad=0.5, color='black', frameon=False, size_vertical=0.5, fontproperties=fontprops)
            ax.add_artist(scalebar)
            
            ax.set_title(titles[i], fontsize=14)
          
            ax.set_xlabel("RA (J2000)", fontsize=20)
            ax.set_ylabel("Dec (J2000)", fontsize=20)
            cbar = plt.colorbar(im, ax=ax, orientation='vertical', pad=0.04)
            cbar.set_label(cbar_labels[i], fontsize=12)
            ax.text(0.05, 0.95, galname, transform=ax.transAxes, 
                color='black', fontsize=15, fontweight='bold', 
                ha='left', va='top')
            ax.tick_params(axis="both", which="major", labelsize=17)

        fig.tight_layout()
        plt.savefig(f'../TESIS_LICENCIATURA/figures/ppxf/{galname}_stellar_map.pdf', bbox_inches='tight', pad_inches=0.2)
        
        #plt.close(fig)
        plt.show()

# Import from tesis.ipynb · cell 12
from scripts.bpt import classify_bpt, get_bpt_ratios_from_df, _plot_bpt_on_ax, plot_bpt_from_df

# Import from tesis.ipynb · cell 14
from scripts.emission_models import C_KMS, FWHM_TO_SIGMA, SIGMA_INST_ANG, lines_dict, guess_amplitudes_from_spectrum, gaussian, CoreModel, CoreWingModel, CoreBroadModel, CoreBroadHaModel

# %% tesis.ipynb · cell 16
def construct_bin_maps(row_galname):
    
    galname = row_galname['CName'].iloc[0]
    df_fits = pd.read_csv(f'data/{galname}/fit_bins.csv')
    bin_num_hb = np.load(f'data/{galname}/bin_num_hb.npy')
    mask_sn = np.load(f'data/{galname}/mask_sn.npy')
    idx_good_spaxels = np.flatnonzero(mask_sn)
    ny, nx = row_gal['ny'].iloc[0], row_gal['nx'].iloc[0] 
    z = row_gal['z'].iloc[0]
    
    narrow_comps = ['core']
    
    maps = {
        'flux': {lname: np.full(mask_sn.shape, np.nan) for lname in lines_dict},
        'velocity': {lname: np.full(mask_sn.shape, np.nan) for lname in lines_dict},
        'sigma': {lname: np.full(mask_sn.shape, np.nan) for lname in lines_dict},
    }
    
    
    bin_spaxels = {}
    nbins = np.unique(bin_num_hb)
    for b in nbins:
        mask_bin = (bin_num_hb == b)
        bin_spaxels[b] = idx_good_spaxels[mask_bin]  # global indices for each bin
    

          
    
    for b in nbins:
        idx_spaxels = bin_spaxels[b]
        n_spax = len(idx_spaxels)

    
        for lname in lines_dict:
            df_mask = df_fits[(df_fits['line'] == lname) & (df_fits['bin'] == b)]
            # --- FLUX ---
            narrow_flux = df_mask[df_mask['component'].isin(narrow_comps)]['flux'].sum()
            # DIVIDE BY THE NUMBER OF SPAXELS IN THIS BIN TO GET THE MEAN
            narrow_flux /= n_spax
            maps['flux'][lname][idx_spaxels] = narrow_flux
    
            # --- VELOCITY ---
            df_core = df_mask[df_mask['component'] == 'core']
            center_core = df_core['center'].iloc[0]
            
            #vrad = C_KMS * (center_core / lines_dict[lname] - 1)
            lambda_rest = lines_dict[lname]
            lambda_sys  = lambda_rest * (1 + z)
            vrad = C_KMS * (center_core / lambda_sys - 1.0)
            maps['velocity'][lname][idx_spaxels] = vrad    
            # --- SIGMA ---
            sigma_core = df_core['sigma'].iloc[0]
            sigma_v = C_KMS * sigma_core / center_core
            maps['sigma'][lname][idx_spaxels] = sigma_v
    
    for prop in maps:
        for lname in lines_dict:
            maps[prop][lname] = maps[prop][lname].reshape(ny, nx)
            
    #np.save(f'data/fitting_lines/{galname}_maps.npy', maps)
    return maps
    
def flux_limits_percentile_hi(flux_map, mask=None,
                              pmin=0, pmax=98):
    data = flux_map.copy()
    if mask is not None:
        data = data[mask]
    data = data[np.isfinite(data)]
    if data.size < 10:
        return None, None

    fmin = np.nanpercentile(data, pmin)
    fmax = np.nanpercentile(data, pmax)
    return fmin, fmax
    
def plot_line_maps(
    galname,
    map_2d, 
    line_name,
    wcs, x1, y1, x2, y2, r_pix, length_pix, length_arcsec, 
    length_kpc, label_line, fmin, fmax, white_map=None, row_pix=None, col_pix=None):
    # Extract arrays
    prefix = f'../TESIS_LICENCIATURA/figures/fitting_lines/{galname}/'
    os.makedirs(prefix, exist_ok=True)

    if line_name in ['sii_6716', 'sii_6731']:
        flow_map = map_2d['flux']['sii_6716'] + map_2d['flux']['sii_6731']
    else:
        flow_map = map_2d['flux'][line_name]
    #flow_map = np.where(np.isfinite(flow_map) & (flow_map > 0), flow_map, 1.0)
    flow_map[flow_map <= 0] = np.nan
    fmin, fmax = flux_limits_percentile_hi(flow_map)
    vel_map = map_2d['velocity'][line_name]
    sigma_map = map_2d['sigma'][line_name]
    # --- 1. FLUX MAP ---
    fig = plt.figure(figsize=(6,6))
    ax = fig.add_subplot(111, projection=wcs.celestial) 

    im = ax.imshow(flow_map, origin='lower', cmap='inferno', norm=PowerNorm(gamma=0.3, vmin=fmin, vmax=fmax))
    #ax.set_xlim(xlim[0], xlim[1])
    #ax.set_ylim(ylim[0], ylim[1])
    cbar = fig.colorbar(im, ax=ax, label=r"Flux ($10^{-20}\ \mathrm{erg}\ \mathrm{s}^{-1}\ \mathrm{cm}^{-2}$)", fraction=0.045, pad=0.02)
    cbar.set_label(
        r"Flux ($10^{-20}\ \mathrm{erg}\ \mathrm{s}^{-1}\ \mathrm{cm}^{-2}$)",
        fontsize=20
    )

    ax.plot(x1, y1, marker='+', color='black', markersize=15, markeredgewidth=2.5)
    ax.plot(x2, y2, marker='+', color='black', markersize=15, markeredgewidth=2.5)
    #ap1 = Circle((x1, y1), r_pix, edgecolor='cyan', facecolor='none', linewidth=2)
    #ap2 = Circle((x2, y2), r_pix, edgecolor='lime', facecolor='none', linewidth=2)
    
    #ax.add_patch(ap1)
    #ax.add_patch(ap2)
    
    ax.set_xlabel("RA (J2000)", fontsize=20)
    ax.set_ylabel("Dec (J2000)", fontsize=20)
    fontprops = fm.FontProperties(size=15)
    scalebar = AnchoredSizeBar(ax.transData,
                               length_pix,
                               f"{length_arcsec:.0f}\" = {length_kpc:.2f} kpc",
                               loc='lower right',
                               pad=0.8,
                               color='black',
                               frameon=False,
                               size_vertical=0.5,
                               fontproperties=fontprops)
    ax.add_artist(scalebar)
    
    ax.text(0.02, 0.02, label_line, transform=ax.transAxes, 
        color='black', fontsize=16, weight='bold', va='bottom', ha='left')
    ax.text(0.05, 0.95, galname, transform=ax.transAxes, 
        color='black', fontsize=20, fontweight='bold', 
        ha='left', va='top')

    if white_map is not None:
        
        ax.tricontour(
            col_pix, row_pix,
            -2.5 * np.log10(white_map.ravel() / np.max(white_map).ravel()),
            levels=np.arange(8),
            colors='white',
            linewidths=0.9
        )
    plt.savefig(prefix + f'{line_name}_flux.pdf', bbox_inches='tight', pad_inches=0.2)
    plt.close(fig)

    # --- 2. VELOCITY MAP ---
    fig = plt.figure(figsize=(6,6))
    ax = fig.add_subplot(111, projection=wcs.celestial) 

    im = ax.imshow(vel_map, origin='lower', cmap='RdBu_r', vmin=-250,
    vmax=250)

    #ax.set_xlim(xlim[0], xlim[1])
    #ax.set_ylim(ylim[0], ylim[1])
    cbar = fig.colorbar(im, ax=ax, fraction=0.045, pad=0.02)

    cbar.set_label(
        r"Velocity (km/s)",
        fontsize=20
    )
    ax.plot(x1, y1, marker='+', color='black', markersize=15, markeredgewidth=2.5)
    ax.plot(x2, y2, marker='+', color='black', markersize=15, markeredgewidth=2.5)
    #ap1 = Circle((x1, y1), r_pix, edgecolor='cyan', facecolor='none', linewidth=2)
    #ap2 = Circle((x2, y2), r_pix, edgecolor='lime', facecolor='none', linewidth=2)
    
    #ax.add_patch(ap1)
    #ax.add_patch(ap2)
    
    ax.set_xlabel("RA (J2000)", fontsize=20)
    ax.set_ylabel("Dec (J2000)", fontsize=20)
    fontprops = fm.FontProperties(size=15)
    scalebar = AnchoredSizeBar(ax.transData,
                               length_pix,
                               f"{length_arcsec:.0f}\" = {length_kpc:.2f} kpc",
                               loc='lower right',
                               pad=0.8,
                               color='black',
                               frameon=False,
                               size_vertical=0.5,
                               fontproperties=fontprops)
    ax.add_artist(scalebar)
    ax.text(0.02, 0.02, label_line, transform=ax.transAxes, 
        color='black', fontsize=16, weight='bold', va='bottom', ha='left')
    ax.text(0.05, 0.95, galname, transform=ax.transAxes, 
    color='black', fontsize=20, fontweight='bold', 
    ha='left', va='top')
    plt.savefig(prefix + f'{line_name}_velocity.pdf', bbox_inches='tight', pad_inches=0.2)
    plt.close(fig)


    # --- 3. DISPERSION MAP ---
    fig = plt.figure(figsize=(6,6))
    ax = fig.add_subplot(111, projection=wcs.celestial) 

    im = ax.imshow(sigma_map, origin='lower', cmap='magma', vmin=0,
    vmax=250)

    #ax.set_xlim(xlim[0], xlim[1])
    #ax.set_ylim(ylim[0], ylim[1])
    cbar = fig.colorbar(im, ax=ax, fraction=0.045, pad=0.02)
    cbar.set_label(
    r"Velocity dispersion (km/s)",
    fontsize=20
    )


    ax.plot(x1, y1, marker='+', color='black', markersize=15, markeredgewidth=2.5)
    ax.plot(x2, y2, marker='+', color='black', markersize=15, markeredgewidth=2.5)
    #ap1 = Circle((x1, y1), r_pix, edgecolor='cyan', facecolor='cyan', linewidth=2)
    #ap2 = Circle((x2, y2), r_pix, edgecolor='lime', facecolor='lime', linewidth=2)
    
    #ax.add_patch(ap1)
    #ax.add_patch(ap2)
    
    ax.set_xlabel("RA (J2000)", fontsize=20)
    ax.set_ylabel("Dec (J2000)", fontsize=20)
    fontprops = fm.FontProperties(size=15)
    scalebar = AnchoredSizeBar(ax.transData,
                               length_pix,
                               f"{length_arcsec:.0f}\" = {length_kpc:.2f} kpc",
                               loc='lower right',
                               pad=0.8,
                               color='black',
                               frameon=False,
                               size_vertical=0.5,
                               fontproperties=fontprops)
    ax.add_artist(scalebar)
    ax.text(0.02, 0.02, label_line, transform=ax.transAxes, 
        color='black', fontsize=16, weight='bold', va='bottom', ha='left')
    ax.text(0.05, 0.95, galname, transform=ax.transAxes, 
    color='black', fontsize=20, fontweight='bold', 
    ha='left', va='top')
    plt.savefig(prefix + f'{line_name}_sigma.pdf', bbox_inches='tight', pad_inches=0.2)
    plt.close(fig)

def plot_bpt_map(df_bpt, df_fits, bin_num_hb, class_name, line_name, cmap, vmin, vmax,
                length_pix, length_arcsec, length_kpc, galname, coords):

    map1d = np.full(mask_sn.shape, np.nan)
    bins = df_bpt.loc[df_bpt['BPT_Class'] == class_name, 'bin']
    x1,y1,x2,y2 = coords

    for b in bins:
        spax_mask = (bin_num_hb == b)
        mask_flux = (
            (df_fits['component'] == 'core') &
            (df_fits['line'] == line_name) &
            (df_fits['bin'] == b)
        )
        if mask_flux.any():
            flux = df_fits.loc[mask_flux, 'flux'].values[0]
            map1d[idx_good_spaxels[spax_mask]] = flux

    map2d = map1d.reshape(ny, nx)
    fmin = np.nanpercentile(map2d, 1)
    fmax = np.nanpercentile(map2d, 98)

    ax.imshow(
        map2d,
        origin='lower',
        cmap=cmap,
        norm=PowerNorm(vmin=fmin, vmax=fmax, gamma=0.5), interpolation='nearest'
    )
    ax.plot(x1, y1, marker='+', color='black', markersize=15, markeredgewidth=2.5)
    ax.plot(x2, y2, marker='+', color='black', markersize=15, markeredgewidth=2.5)
    ax.set_xlabel("RA (J2000)", fontsize=20)
    ax.set_ylabel("Dec (J2000)", fontsize=20)
    fontprops = fm.FontProperties(size=15)
    scalebar = AnchoredSizeBar(ax.transData,
                           length_pix,
                           f"{length_arcsec:.0f}\" = {length_kpc:.2f} kpc",
                           loc='lower right',
                           pad=0.8,
                           color='black',
                           frameon=False,
                           size_vertical=0.5,
                           fontproperties=fontprops)
    ax.add_artist(scalebar)
    ax.text(0.05, 0.95, galname, transform=ax.transAxes, 
        color='black', fontsize=20, fontweight='bold', 
        ha='left', va='top')



# %% tesis.ipynb · cell 18
df = pd.read_csv("data/df_matched.csv", sep=',')

with open("config_cubes.yaml", "r") as file:
    config = yaml.safe_load(file)
    
df

# %% tesis.ipynb · cell 20
def loading_parameters_cube(galname, df, config, cont_range, lam_range, target_sn_cont=20, target_sn_line=10):
    s = load_galaxy_cube(galname, df, config, lam_range=lam_range)
    row_gal = df[df['CName']==galname]
    z = row_gal['z'].iloc[0]
    x1 = row_gal['x1'].iloc[0]
    y1 = row_gal['y1'].iloc[0]
    x2 = row_gal['x2'].iloc[0]
    y2 = row_gal['y2'].iloc[0]
    blr1 = row_gal['BLR_1'].iloc[0]
    blr2 = row_gal['BLR_2'].iloc[0]
    sep_pix = row_gal['sep_pix'].iloc[0]
    sep_arcsec = row_gal['sep_arcsec'].iloc[0]
    sep_kpc = row_gal['sep_kpc'].iloc[0]
    npix, ny, nx = s.cube.shape
    
    
    signal_map = np.nanmedian(s.cube, axis=0)       
    noise_map  = np.sqrt(np.nanmedian(s.cubevar, axis=0))
    sn_map = signal_map/noise_map

    
    # 3) Apply select_galaxy_spaxels
    mask_blob = select_galaxy_spaxels(sn_map, 1, x1, y1, x2, y2)
    
    # 4) Final 1D mask
    mask_sn = mask_blob.flatten()
    
    
    #print('shape: ', s.cube.shape)

    lam = np.exp(s.ln_lam_gal)
    npix, ny, nx = s.cube.shape
    w_cont = (lam > cont_range[0]*(1+z)) & (lam < cont_range[1]*(1+z))
    
    spectra_cont = s.spectra[w_cont, :]
    variance_cont = s.variance[w_cont, :]
    signal_cont = np.nanmedian(spectra_cont, axis=0)
    noise_cont = np.sqrt(np.nanmedian(variance_cont, axis=0))
    noise_cont[~np.isfinite(noise_cont)] = np.nan
    noise_cont[noise_cont <= 0] = np.nan
    

    w_hb = (lam > lines_dict['hbeta']*(1+z) - 10) & (lam < lines_dict['hbeta']*(1+z) + 10)
    spectra_hb = s.spectra[w_hb, :]
    variance_hb = s.variance[w_hb, :]
    signal_hb = np.nansum(spectra_hb, axis=0)
    noise_hb = np.sqrt(np.nansum(variance_hb, axis=0))
    noise_hb[~np.isfinite(noise_hb)] = np.nan
    noise_hb[noise_hb <= 0] = np.nan

    if sep_kpc >2.0:
        fwhm_seeing = 1.0
    else: 
        fwhm_seeing = 0.8
        
    radius_aperture = fwhm_seeing  # arcsec
    r_pix = radius_aperture/s.pixsize
    length_arcsec = 10.0     # scale bar length in arcseconds
    kpc_per_arcsec = cosmo.kpc_proper_per_arcmin(z).value / 60.0

    length_kpc = length_arcsec * kpc_per_arcsec
    length_pix = length_arcsec / s.pixsize
    
    # plot map
    plot_map_nuclei(s.signal, ny, nx, x1, y1, x2, y2, r_pix, length_pix, length_arcsec, 
                    length_kpc, galname, s.wcs, CONTOURS=False, VMIN=5, VMAX=1000, SHOW=True)
    

    
    mask_sn &= np.isfinite(noise_cont)
    mask_sn &= noise_cont > 0
    mask_sn &= np.isfinite(noise_hb)
    mask_sn &= noise_hb > 0
    
    # VORONOI CONT

    plt.figure(figsize=(4, 5))
    bin_num_cont = voronoi_2d_binning(s.x[mask_sn], s.y[mask_sn], signal_cont[mask_sn], noise_cont[mask_sn], target_sn=target_sn_cont, plot=1, quiet=1, pixelsize=s.pixsize)[0]
    nbins = np.unique(bin_num_cont)
    print(f'Final bins cont: {nbins.size}')
    plt.tight_layout()
    plt.show()

    # VORONOI HB
    
    #plt.figure(figsize=(4, 5))
    ##bin_num_hb = voronoi_2d_binning(s.x[mask_sn], s.y[mask_sn], signal_hb[mask_sn], noise_hb[mask_sn], target_sn=target_sn_line, plot=1, quiet=1, pixelsize=s.pixsize)[0]
    #nbins = np.unique(bin_num_hb)
    #print(f'Final bins hbeta: {nbins.size}')
    #plt.tight_layout()
    #plt.show()
  
    
    # --- ADD INFORMATION TO THE DATAFRAME ---
    df.loc[df['CName'] == galname, 'velscale'] = s.velscale
    df.loc[df['CName'] == galname, 'ny'] = ny
    df.loc[df['CName'] == galname, 'nx'] = nx
    df.loc[df['CName'] == galname, 'r_pix'] = r_pix
    
    # save the key parameters
    df.to_csv('data/df_matched.csv', index=False)

    output_directory = f'data/{galname}'
    os.makedirs(output_directory, exist_ok=True)
    
    #np.save(f'data/{galname}/bin_num_hb.npy', bin_num_hb)
    np.save(f'data/{galname}/bin_num_cont.npy', bin_num_cont)
    np.save(f'data/{galname}/lam.npy', lam)
    np.save(f'data/{galname}/spectra.npy', s.spectra)
    np.save(f'data/{galname}/variance.npy', s.variance)
    np.save(f'data/{galname}/mask_sn.npy', mask_sn)

def build_blr_masks(row_gal, pixscale=0.2):
    """
    Build two masks.
    - mask_sy1:    True for spaxels inside a Sy1 nucleus
    - mask_sy19:   True for spaxels inside a Sy1.9 nucleus

    row_gal: DataFrame row for the galaxy
    shape: cube dimensions (ny, nx)
    pixscale: arcsec/pixel (MUSE = 0.2)
    """

    # --- Extract parameters ---
    x1, y1 = row_gal['x1'].iloc[0], row_gal['y1'].iloc[0]
    x2, y2 = row_gal['x2'].iloc[0], row_gal['y2'].iloc[0]
    blr1 = row_gal['BLR_1'].iloc[0]   # 1, 0 or -1
    blr2 = row_gal['BLR_2'].iloc[0]   # 1, 0 or -1
    ny, nx = row_gal['ny'].iloc[0], row_gal['nx'].iloc[0]

    sep_kpc = row_gal['sep_kpc'].iloc[0]

    # Seeing -> physical radius in pixels
    if sep_kpc > 2.0:
        fwhm_seeing = 1.0
    else:
        fwhm_seeing = 0.8

    r_pix = fwhm_seeing / pixscale
    # --- Coordinate grid ---
    yy, xx = np.indices((ny, nx))

    # --- Circular apertures for each nucleus ---
    aper1 = (xx - x1)**2 + (yy - y1)**2 <= r_pix**2
    aper2 = (xx - x2)**2 + (yy - y2)**2 <= r_pix**2
    # --- Sy1 and Sy1.9 masks ---
    mask_sy1 = np.zeros((ny, nx), dtype=bool)
    mask_sy19 = np.zeros((ny, nx), dtype=bool)

    #    Sy1
    if blr1 == 1:
        mask_sy1 |= aper1
    if blr2 == 1:
        mask_sy1 |= aper2

    #    Sy1.9
    if blr1 == -1:
        mask_sy19 |= aper1
    if blr2 == -1:
        mask_sy19 |= aper2

    # Return 1D arrays for use in the pipeline
    return mask_sy1.flatten(), mask_sy19.flatten()
 

# %% tesis.ipynb · cell 21
df

# %% tesis.ipynb · cell 23
lam_range = (4500, 7500)
#loading_parameters_cube('NGC235A', df, config, cont_range, lam_range, target_sn_cont=50, target_sn_line=25)
#loading_parameters_cube('2MASXJ01003490-4752033', df, config, cont_range, lam_range, target_sn_cont=30, target_sn_line=10)
#loading_parameters_cube('Mrk975', df, config, cont_range, lam_range, target_sn_cont=30, target_sn_line=10)
#loading_parameters_cube('Fairall9', df, config, cont_range, lam_range, target_sn_cont=35, target_sn_line=20)
loading_parameters_cube('NGC1142', df, config, cont_range, lam_range, target_sn_cont=35, target_sn_line=15)
loading_parameters_cube('ESO417-6', df, config, cont_range, lam_range, target_sn_cont=30, target_sn_line=10)
#loading_parameters_cube('RBS594', df, config, cont_range, lam_range, target_sn_cont=20, target_sn_line=10)
loading_parameters_cube('LEDA146662', df, config, cont_range, lam_range, target_sn_cont=20, target_sn_line=10)
#loading_parameters_cube('2MASXJ05081967+1721483', df, config, cont_range, lam_range, target_sn_cont=30, target_sn_line=15)
#loading_parameters_cube('2MASXJ06054896-2754398', df, config, cont_range, lam_range, target_sn_cont=20, target_sn_line=10)
loading_parameters_cube('ESO121-28', df, config, cont_range, lam_range, target_sn_cont=35, target_sn_line=10)
#loading_parameters_cube('LEDA1659236', df, config, cont_range, lam_range, target_sn_cont=20, target_sn_line=10)
#loading_parameters_cube('CTS28', df, config, cont_range, lam_range, target_sn_cont=40, target_sn_line=20)
loading_parameters_cube('2MASXJ09410102-3847509', df, config, cont_range, lam_range, target_sn_cont=20, target_sn_line=10)

