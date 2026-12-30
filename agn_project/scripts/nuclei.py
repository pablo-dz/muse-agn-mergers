# Fitting, extraction and ordering of nuclei · tesis.ipynb
# Imports for the extracted definitions
import numpy as np
import pandas as pd
from scripts.emission_models import CoreModel, CoreWingModel, CoreBroadModel, CoreBroadHaModel, gaussian, lines_dict

# %% tesis.ipynb · cell 67

def fit_nuclei_from_row_flux(row_gal, flux_list, err_list, lam, w_oiii):
    galname = row_gal['CName'].iloc[0]
    z = row_gal['z'].iloc[0]
    BLR_flags = [row_gal['BLR_1'].iloc[0], row_gal['BLR_2'].iloc[0]]
    all_results = []

    # Loop over nuclei
    for i, (flux, err, BLR_flag) in enumerate(zip(flux_list, err_list, BLR_flags), start=1):
        weights = np.nan_to_num(1.0 / err, nan=0.0, posinf=0.0)
        #weights = 0
        # Model selection
        if BLR_flag == 1:
            # Nucleus with a BLR
            params = CoreBroadModel.setup_params(lam, flux, initial_z=z)
            result = CoreBroadModel.model.fit(data=flux, params=params, x=lam, weights=weights)
            df_res = CoreBroadModel.results_to_dataframe(result)
        elif BLR_flag == -1:
            params = CoreBroadHaModel.setup_params(lam, flux, initial_z=z)
            result = CoreBroadHaModel.model.fit(data=flux, params=params, x=lam, weights=weights)
            df_res = CoreBroadHaModel.results_to_dataframe(result)
        else:
            # Nucleus without a BLR
            params_core = CoreModel.setup_params(lam, flux, initial_z=z)               
            result_core = CoreModel.model.fit(data=flux, params=params_core, x=lam, weights=weights)

            # S/N in OIII
            S = np.sum(flux[w_oiii])
            N = np.sqrt(np.sum(err[w_oiii]**2))
            sn_oiii = S / N

            # Consider a wing if S/N is high
            result_to_use = result_core
            if sn_oiii > 20:
                params_wing = CoreWingModel.setup_params(lam, flux, initial_z=z)
                result_wing = CoreWingModel.model.fit(data=flux, params=params_wing, x=lam, weights=weights)
                if result_wing.bic < result_core.bic - 10:
                    result_to_use = result_wing

            df_res = (CoreWingModel.results_to_dataframe(result_to_use)
                      if result_to_use is not result_core
                      else CoreModel.results_to_dataframe(result_core))

        df_res['nuclei'] = i
        df_res['galname'] = galname
        all_results.append(df_res)

    df_combined = pd.concat(all_results, ignore_index=True)
    return df_combined

def load_galaxy_data(galname):
    spectra = np.load(f'data/{galname}/spectra_no_cont.npy')
    spectra_all = np.load(f'data/{galname}/spectra.npy')
    variance = np.load(f'data/{galname}/variance.npy')
    lam = np.load(f'data/{galname}/lam.npy')
    mask_sn = np.load(f'data/{galname}/mask_sn.npy')
    bin_num_hb = np.load(f'data/{galname}/bin_num_hb.npy')
    signal = np.nanmean(spectra_all, axis=0)
    #spectra_all, signal = None, None
    return spectra, spectra_all, variance, lam, mask_sn, bin_num_hb, signal

def circular_aperture_mask(nx, ny, x0, y0, r_pix):
    yy, xx = np.indices((ny, nx))
    return ((xx - x0)**2 + (yy - y0)**2) <= r_pix**2

def compute_flux_error(spectra, variance_masked, mask):
    flux = np.sum(spectra[:, mask], axis=1)
    err = np.sqrt(np.sum(variance_masked[:, mask], axis=1))
    return flux, err


def plot_spectrum_with_models(ax_spec, n_nuclei, lam, flux, nuclei_results_df, color_spec, z):

    # --- Plot the main spectrum ---
    scale = 1/flux.max()   
    #scale = 1
    ax_spec.step(lam, flux*scale, lw=1.2, color=color_spec, where='mid')
    ax_spec.set_ylim(-0.3, 2)
    ax_spec.set_xlabel(r"Longitud de Onda [Å]", fontsize=20)
    ax_spec.set_ylabel(r"Flujo Normalizado", fontsize=20)
    ax_spec.tick_params(axis='both', which='major', labelsize=18)

    colors = {'core': 'red', 'wing': 'gold', 'broad': 'purple'}

    total_model = np.zeros_like(lam)
    for _, row in nuclei_results_df.iterrows():
        if row['nuclei']==n_nuclei:
            total_model += gaussian(lam, row['amplitude'], row['center'], row['sigma']) *scale

    
    ax_spec.plot(lam, total_model, color='black', linestyle='-')
    # --- Hβ and Hα zoom insets ---

    # define the Hbeta and Halpha regions
    ax_hb = ax_spec.inset_axes([0.05, 0.6, 0.5, 0.3]) 
    ax_ha = ax_spec.inset_axes([0.6, 0.6, 0.4, 0.3])
    ax_hb.set_xticks([]); ax_hb.set_yticks([])
    ax_ha.set_xticks([]); ax_ha.set_yticks([])
    
    mask_ha = (lam > (lines_dict['nii_6548']-180)*(1+z)) & (lam < (lines_dict['sii_6731']+180)*(1+z)) 
    mask_hb = (lam > (lines_dict['hbeta']-100)*(1+z)) & (lam < (lines_dict['oiii_5007']+100)*(1+z)) 
    
    ax_hb.set_title(r'H$\beta$', fontsize=20)
    ax_ha.set_title(r'H$\alpha$', fontsize=20)
    
    ax_hb.plot(lam[mask_hb], flux[mask_hb]*scale, color=color_spec)
    ax_ha.plot(lam[mask_ha], flux[mask_ha]*scale, color=color_spec)

    total_ha = np.zeros_like(lam[mask_ha])
    total_hb = np.zeros_like(lam[mask_hb])
    plotted_labels_hb = set()
    plotted_labels_ha = set()

    for _, row in nuclei_results_df.iterrows():
        if row['nuclei']==n_nuclei:
            if row['line'] in ['hbeta', 'oiii_4959', 'oiii_5007']:
                g = gaussian(lam[mask_hb], row['amplitude'], row['center'], row['sigma']) * scale
                total_hb += g
                lbl = row['component'] if row['component'] not in plotted_labels_hb else "_nolegend_"
                ax_hb.plot(lam[mask_hb], g, color=colors[row['component']], label=lbl, linestyle='--')
                plotted_labels_hb.add(row['component'])
            else:
                g = gaussian(lam[mask_ha], row['amplitude'], row['center'], row['sigma']) * scale
                total_ha += g
                lbl = row['component'] if row['component'] not in plotted_labels_ha else "_nolegend_"
                ax_ha.plot(lam[mask_ha], g, color=colors[row['component']], label=lbl, linestyle='--')
                plotted_labels_ha.add(row['component'])
        
    ax_ha.plot(lam[mask_ha], total_ha, linestyle='-.', color='black')
    ax_hb.plot(lam[mask_hb], total_hb, linestyle='-.', color='black')

    ax_ha.legend(fontsize=12)
    ax_hb.legend(fontsize=12)




# %% tesis.ipynb · cell 68
def swap_nuclei_list(df_pos, df_nuclei, galaxy_list):
    """
    Return copies of df_pos and df_nuclei with the nuclei swapped
    for every galaxy in galaxy_list.
    """
    df_pos_new = df_pos.copy()
    df_nuc_new = df_nuclei.copy()
    
    for galaxy_name in galaxy_list:
        # --- Swap positions ---
        mask_pos = df_pos_new['CName'] == galaxy_name
        if mask_pos.any():
            df_pos_new.loc[mask_pos, ['x1','x2']] = df_pos_new.loc[mask_pos, ['x2','x1']].values
            df_pos_new.loc[mask_pos, ['y1','y2']] = df_pos_new.loc[mask_pos, ['y2','y1']].values
            df_pos_new.loc[mask_pos, ['BLR_1','BLR_2']] = df_pos_new.loc[mask_pos, ['BLR_2','BLR_1']].values

        # --- Swap nuclei in the emission-line fit DataFrame ---
        mask_nuc = df_nuc_new['galname'] == galaxy_name
        if mask_nuc.any():
            df_nuc_new.loc[mask_nuc & (df_nuc_new['nuclei']==1), 'nuclei'] = 99
            df_nuc_new.loc[mask_nuc & (df_nuc_new['nuclei']==2), 'nuclei'] = 1
            df_nuc_new.loc[mask_nuc & (df_nuc_new['nuclei']==99), 'nuclei'] = 2

    return df_pos_new, df_nuc_new

