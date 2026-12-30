# Exploratory analyses using other directories and prior session state · tesis.ipynb, cells 110–119
# Reading copy with shared session state. See docs/methodology.md.

# %% tesis.ipynb · cell 110
j= 0
ppxf_single_bin(j, bin_num_cont, spectra_masked, variance_masked, z, sps, 
                                                   velscale, lam, lam_range_temp, start, BOUNDS, 
                                                   DEGREE, MDEGREE, plot=True, is_sy1=False, REGUL_VAL=REGUL, MOMENTS_VAL=2)
        

# %% tesis.ipynb · cell 111
for i, j in enumerate(bins_list): 
    plot = True if j % 20 == 0 else False
    print(f'{j}/{nbins}')
    is_blr = j in bins_blr
    width_broad_val = 5000 if is_blr else None # Only used when is_sy1=True
    
    if is_blr:
        V, sigV, lg_age_ssp, metal_ssp, bestfit = ppxf_single_bin(j, bin_num_cont, spectra_masked, variance_masked, z, sps, 
                                                   velscale, lam, lam_range_temp, start, BOUNDS, 
                                                   DEGREE, MDEGREE, REGUL_VAL=REGUL, plot=plot, is_sy1=True, width_broad=width_broad_val)
    else:
        V, sigV, lg_age_ssp, metal_ssp, bestfit  = ppxf_single_bin(j, bin_num_cont, spectra_masked, variance_masked, z, sps, 
                                                   velscale, lam, lam_range_temp, start, BOUNDS, 
                                                   DEGREE, MDEGREE, REGUL_VAL=REGUL, plot=plot, is_sy1=False)
        
    velbin[i], sigbin[i] = V, sigV
    lg_age_bin_ssp[i], metalbin_ssp[i] = lg_age_ssp, metal_ssp
    bestfits_ssp[:, i] = bestfit

# 4.1. Build the final DataFrame with all results
results_final_df = pd.DataFrame({
    'galaxy': [galname] * nbins,
    'bin': bins_list,    
    'velocity': velbin,
    'sigma': sigbin,
    'log_age': lg_age_bin_ssp,
    'metallicity': metalbin_ssp
})


# 4.2. Save the DataFrame
results_final_df.to_csv(f'data/ppxf_params/{galname}.csv', index=False)


np.save(f'data/ppxf_params/{galname}_ssp_bestfits.npy', bestfits_ssp)


# %% tesis.ipynb · cell 112
stellar_kinematics(galname, row, col, mask_sn, v_ranges=[[-250, 250], [0, 140], [-0.5, 0.2], [0, 10]])

# %% tesis.ipynb · cell 113
base_dir_ppxf = 'data/ppxf_params/'
bin_num_cont = np.load(f"{base_dir_ppxf}{galname}_bin_num_cont.npy")
bestfits_cont = np.load(f"{base_dir_ppxf}{galname}_ssp_bestfits.npy")

spectra_no_cont = np.full_like(spectra_masked, np.nan) 

# --- Subtract the stellar model from each spaxel ---

for idx_spax in range(spectra_masked.shape[1]):
    nbin = bin_num_cont[idx_spax]
    bin_cont_model = bestfits_cont[:, nbin]
    
    # Calculate the scale factor alpha using the MEDIAN
    spax_flux_w_cont = spectra_masked[w_cont, idx_spax]
    model_flux_w_cont = bin_cont_model[w_cont]
    
    # Calculate alpha as the median flux ratio
    #alpha = np.mean(spax_flux_w_cont / model_flux_w_cont) 
    alpha= np.median(spectra_masked[:, idx_spax]/bin_cont_model)
    
    # Subtraction
    spectra_no_cont[:, idx_spax] = spectra_masked[:, idx_spax] - alpha * bin_cont_model
# Save the result
np.save(f'data/ppxf_params/{galname}_spectra_no_cont.npy', spectra_no_cont)

# %% tesis.ipynb · cell 114
spectra_no_cont = np.load(f'data/ppxf_params/{galname}_spectra_no_cont.npy')
mask_nuclei1 = ((xx - x1)**2 + (yy - y1)**2 <= r_pix**2).ravel()
mask_nuclei2 = ((xx - x2)**2 + (yy - y2)**2 <= r_pix**2).ravel()
nspax1 = np.sum(mask_nuclei1[mask_sn])
nspax2 = np.sum(mask_nuclei2[mask_sn])

flux1 = np.median(spectra_no_cont[:, mask_nuclei1[mask_sn]], axis=1)
flux2 = np.median(spectra_no_cont[:, mask_nuclei2[mask_sn]], axis=1)

# fit nuclei
initial_params_core =CoreModel.setup_params(initial_z=z)
initial_params_wing =CoreWingModel.setup_params(initial_z=z)
#initial_params_broad =CoreBroadModel.setup_params(initial_z=z)

all_results = []
result1 = CoreWingModel.model.fit(data=flux1, params=initial_params_wing, x=lam, weights=1.0)
result2 = CoreModel.model.fit(data=flux2, params=initial_params_core, x=lam, weights=1.0)

df1 = CoreWingModel.results_to_dataframe(result1)
df2 = CoreModel.results_to_dataframe(result2)
df1['galaxy'] = galname
df2['galaxy'] = galname
df1['nuclei'] = 1
df2['nuclei'] = 2
all_results.append(df1)
all_results.append(df2)
nuclei_results_df = pd.concat(all_results, ignore_index=True)
nuclei_results_df.to_csv(f"data/fitting_lines/single/{galname}_nuclei_results.csv", index=False)

bpt_ratios_nuclei = get_bpt_ratios_from_df(nuclei_results_df)


# %% tesis.ipynb · cell 115
df_bpt_ratios

# %% tesis.ipynb · cell 116

# ----------------- LAYOUT AND FIGURE -----------------
fig = plt.figure(figsize=(18, 12))

# Panel A – White image (upper left)
ax_map = fig.add_axes([0.05, 0.55, 0.35, 0.40])  # left, bottom, width, height
im = ax_map.imshow(white_map, cmap='inferno', origin='lower',
                   norm=LogNorm(vmin=5, vmax=1000))

# Mark nuclei and apertures
ax_map.plot(x1, y1, "k+", ms=15, mew=2.5)
ax_map.plot(x2, y2, "k+", ms=15, mew=2.5)
ax_map.add_patch(Circle((x1, y1), r_pix, edgecolor='blue', facecolor='none', lw=2))
ax_map.add_patch(Circle((x2, y2), r_pix, edgecolor='lime', facecolor='none', lw=2))
ax_map.text(x1 + 5, y1 - 5, "1", color="blue", fontsize=18, weight="bold")
ax_map.text(x2 + 5, y2 + 5, "2", color="lime", fontsize=18, weight="bold")
ax_map.set_xlabel("RA (J2000)")
ax_map.set_ylabel("Dec (J2000)")
ax_map.text(0.05, 0.95, galname, transform=ax_map.transAxes, 
                color='white', fontsize=15, fontweight='bold', 
                ha='left', va='top')
fontprops = fm.FontProperties(size=15)
scalebar = AnchoredSizeBar(ax_map.transData,
                           length_pix,
                           f"{length_arcsec:.0f}\" = {length_kpc:.2f} kpc",
                           loc='lower right',
                           pad=0.8,
                           color='white',
                           frameon=False,
                           size_vertical=0.5,
                           fontproperties=fontprops)
ax_map.add_artist(scalebar)

# Color bar for the map (dedicated panel)
cax = fig.add_axes([0.37, 0.55, 0.015, 0.40])
fig.colorbar(im, cax=cax, label=r"Flux ($10^{-20}$ erg s$^{-1}$ cm$^{-2}$ Å$^{-1}$)")

# Panel B – BPT (lower left)
ax_bpt = fig.add_axes([0.05, 0.08, 0.35, 0.35])
_plot_bpt_on_ax(ax_bpt, bpt_ratios_nuclei, title="BPT Diagram (Núcleos)")



# Panel C1 – Spectrum of nucleus 1 (upper right)
mask_ha = (lam > (lines_dict['halpha'] - 50)*(1+z)) & (lam < (lines_dict['halpha'] + 50)*(1+z))
mask_hb = (lam > (lines_dict['hbeta'] - 20)*(1+z)) & (lam < (lines_dict['oiii_5007'] + 20)*(1+z))

ax_spec1 = fig.add_axes([0.50, 0.55, 0.45, 0.40])  # left, bottom, width, height
ax_spec1.step(lam, flux1, lw=1.2, color="blue", where='mid')
ax_spec1.set_xlabel(r"Wavelength [Å]")
ax_spec1.set_ylabel("Flux")
ax_spec1.grid(alpha=0.2)

ax_hb1 = fig.add_axes([0.53, 0.76, 0.18, 0.16])   # x, y, width, height (fig coords)
ax_hb1.step(lam[mask_hb], flux1[mask_hb], lw=1, color='blue', where='mid')
ax_hb1.set_title(r"H$\beta$", fontsize=14)
ax_hb1.set_xticks([])      # HIDE x-axis ticks
ax_hb1.tick_params(axis='y', which='both', labelsize=6)
#ax_hb1.set_facecolor('none')     # Transparent background
#ax_hb1.patch.set_alpha(0.0)

ax_ha1 = fig.add_axes([0.75, 0.76, 0.18, 0.16])
ax_ha1.step(lam[mask_ha], flux1[mask_ha], lw=1, color='blue', where='mid')
ax_ha1.set_title(r"H$\alpha$", fontsize=14)
ax_ha1.set_xticks([])      # HIDE x-axis ticks
ax_ha1.tick_params(axis='y', which='both', labelsize=6)
#ax_ha1.set_facecolor('none')     # Transparent background
#ax_ha1.patch.set_alpha(0.0)

# Panel C2 – Spectrum of nucleus 2 (lower right)
ax_spec2 = fig.add_axes([0.50, 0.08, 0.45, 0.35])
ax_spec2.step(lam, flux2, lw=1.2, color="lime", where='mid')
ax_spec2.set_xlabel("Wavelength (Å)")
ax_spec2.set_ylabel("Flux")
ax_spec2.grid(alpha=0.2)

# Hβ and Hα insets for nucleus 2
ax_hb2 = fig.add_axes([0.53, 0.24, 0.18, 0.16])
ax_hb2.step(lam[mask_hb], flux2[mask_hb], lw=1, color='lime', where='mid')
ax_hb2.set_title(r"H$\beta$", fontsize=14)
ax_hb2.set_xticks([])      # HIDE x-axis ticks
ax_hb2.tick_params(axis='y', which='both', labelsize=6)

ax_ha2 = fig.add_axes([0.75, 0.24, 0.18, 0.16])
ax_ha2.step(lam[mask_ha], flux2[mask_ha], lw=1, color='lime', where='mid')
ax_ha2.set_title(r"H$\alpha$", fontsize=14)
ax_ha2.set_xticks([])      # HIDE x-axis ticks
ax_ha2.tick_params(axis='y', which='both', labelsize=6)

colors = {'core': 'red', 'wing': 'gold', 'broad': 'purple'}

# Map each region to its axes
axes_map = {
    (1, "hb"): ax_hb1,
    (1, "ha"): ax_ha1,
    (2, "hb"): ax_hb2,
    (2, "ha"): ax_ha2,
}

# Dictionary for accumulating total models
total_models = {
    (1, "hb"): np.zeros_like(lam[mask_hb]),
    (1, "ha"): np.zeros_like(lam[mask_ha]),
    (2, "hb"): np.zeros_like(lam[mask_hb]),
    (2, "ha"): np.zeros_like(lam[mask_ha]),
}

# ---------------------------------------------------------------
# 1) PLOT EACH INDIVIDUAL COMPONENT
# ---------------------------------------------------------------
for _, row in nuclei_results_df.iterrows():

    # 1. Identify whether the line lies in the Hα or Hβ region
    if row['line'] in ['oiii_5007', 'oiii_4959', 'hbeta']:
        group = "hb"
        mask = mask_hb
    else:
        group = "ha"
        mask = mask_ha

    nuc = row['nuclei']                    # Nucleus 1 or 2
    ax = axes_map[(nuc, group)]

    # 2. Individual Gaussian model
    model = gaussian(lam[mask], row['amplitude'], row['center'], row['sigma'])

    # 3. Plot the component
    ax.plot(
        lam[mask], 
        model,
        lw=1.0,
        color=colors[row['component']],
        label=row['component']
    )

    # 4. Add to the total model
    total_models[(nuc, group)] += model


# ---------------------------------------------------------------
# 2) PLOT THE TOTAL MODEL FOR EACH NUCLEUS AND REGION
# ---------------------------------------------------------------
for (nuc, group), total_model in total_models.items():
    
    ax = axes_map[(nuc, group)]
    mask = mask_hb if group == "hb" else mask_ha

    ax.plot(
        lam[mask],
        total_model,
        lw=1.5,
        color="k",
        linestyle="--",
        label="total"
    )


# ---------------------------------------------------------------
# 3) CLEAN UP AND ADD A SINGLE LEGEND TO EACH INSET
# ---------------------------------------------------------------
for ax in [ax_hb1, ax_hb2, ax_ha1, ax_ha2]:
    handles, labels = ax.get_legend_handles_labels()
    uniq = dict(zip(labels, handles))   # Remove duplicates
    ax.legend(
        uniq.values(),
        uniq.keys(),
        fontsize=8,
        loc="upper left"
    )

plt.savefig(f'../TESIS_LICENCIATURA/figures/fitting_lines/{galname}_nuclei_bpt.pdf', bbox_inches='tight', pad_inches=0.2)



# %% tesis.ipynb · cell 117
w_hb = (lam > 4920) & (lam < 4960)
spectra_hb = s.spectra[w_hb, :]
variance_hb = s.variance[w_hb, :]
signal_hb = np.median(spectra_hb, axis=0)
noise_hb = np.sqrt(np.median(variance_hb, axis=0))
invalid_noise = (noise_hb <= 0) | np.isnan(noise_hb) | np.isinf(noise_hb)
NOISE_INFLATED = 1e2 # Inflated noise
noise_hb[invalid_noise] = NOISE_INFLATED

# The signal also needs to be cleaned
signal_hb[np.isnan(signal_hb) | np.isinf(signal_hb)] = 0.0
mask_sn_hbeta = mask_sn & (signal_hb/noise_hb >0)
spectra_hb_masked = spectra_hb[:, mask_sn]
 # VORONOI BINNING
plt.figure(figsize=(4, 5))
bin_num_hb = voronoi_2d_binning(x[mask_sn], y[mask_sn], signal_hb[mask_sn], noise_hb[mask_sn], target_sn=10, plot=1, quiet=1, pixelsize=pixsize)[0]
plt.tight_layout()
plt.show()
np.save(f'data/fitting_lines/{galname}_bin_num_hb.npy', bin_num_hb)

# %% tesis.ipynb · cell 118
bin_num_hb= np.load(f'data/fitting_lines/{galname}_bin_num_hb.npy')
spectra_no_cont = np.load(f'data/ppxf_params/{galname}_spectra_no_cont.npy')
spectra_no_cont = spectra_no_cont
nbins = np.unique(bin_num_hb)
# measure the signal and noise in OIII to assess the wings
w_oiii = (lam > lines_dict['oiii_5007']*(1+z) - 10) & (lam < lines_dict['oiii_5007']*(1+z) + 10) # for wing detection
spectra_oiii = s.spectra[w_oiii, :]
variance_oiii = s.variance[w_oiii, :]
signal_oiii = np.median(spectra_oiii, axis=0)
noise_oiii = np.sqrt(np.median(variance_oiii, axis=0))

# %% tesis.ipynb · cell 119
all_results_df = []
bins_blr = np.unique(bin_num_hb[mask_blr[mask_sn]])
nbins = np.unique(bin_num_hb)
for b in nbins:
    if b%200==0:
        print(f'{b}/{nbins.size}')
    mask = bin_num_hb == b
    signal_bin_oiii = np.nanmean(signal_oiii[mask_sn][mask])
    noise_bin_oiii = np.nanmean(noise_oiii[mask_sn][mask])
    sn_oiii = signal_bin_oiii/noise_bin_oiii
    signal_bin_nocont = np.nanmean(spectra_no_cont[:, mask], axis=1)
    if b in bins_blr:
        # fit a broad component
        initial_params_broad =CoreBroadModel.setup_params(initial_z=z)
        result_broad = CoreBroadModel.model.fit(data=signal_bin_nocont, params=initial_params_broad, x=lam, weights=1.0)
        df_result = CoreBroadModel.results_to_dataframe(result_broad)
    else:
        initial_params_core = CoreModel.setup_params(initial_z=z)
        result_core = CoreModel.model.fit(data=signal_bin_nocont, params=initial_params_core, x=lam, weights=1.0)
        result_to_use = result_core
        j = 1
        if sn_oiii > 20.0:
            # assess the wing by comparing its BIC with that of the core model
            initial_params_wing =CoreWingModel.setup_params(initial_z=z)
            result_wing = CoreWingModel.model.fit(data=signal_bin_nocont, params=initial_params_wing, x=lam, weights=1.0)
            bic_core = result_core.bic
            bic_wing = result_wing.bic
            # Use a preference threshold of 10 (Kass & Raftery 1995) 
            if bic_wing < bic_core - 10.0:
                j = 0
                result_to_use = result_wing
        if j==0:
            df_result = CoreWingModel.results_to_dataframe(result_to_use)
        else: 
            df_result = CoreModel.results_to_dataframe(result_to_use)
        

    df_result['galaxy'] = galname
    df_result['bin'] = b
    all_results_df.append(df_result)

df_fits = pd.concat(all_results_df, ignore_index=True)
df_fits.to_csv(f"data/fitting_lines/single/{galname}_fit_bins.csv", index=False)

    

