# Individual and batch fits, stellar maps and continuum subtraction · tesis.ipynb, cells 26–64
# Reading copy with shared session state. See docs/methodology.md.

# %% tesis.ipynb · cell 26
# mrk975
galname = 'Mrk975'
bin_num_cont = np.load(f'data/{galname}/bin_num_cont.npy')
lam = np.load(f'data/{galname}/lam.npy')
mask_sn = np.load(f'data/{galname}/mask_sn.npy')
spectra = np.load(f'data/{galname}/spectra.npy')
variance = np.load(f'data/{galname}/variance.npy')
row_gal = df[df['CName']==galname]
velscale = row_gal['velscale'].iloc[0]
z = row_gal['z'].iloc[0]
mask_sy1, mask_sy19 = build_blr_masks(row_gal)
bins_sy1 = np.unique(bin_num_cont[mask_sy1[mask_sn]])
bins_sy19 = np.unique(bin_num_cont[mask_sy19[mask_sn]])



# %% tesis.ipynb · cell 27
path_template = "ppxf_data-main/spectra_emiles_9.0.npz"
sps = lib.sps_lib(path_template, velscale, 2.62, norm_range=[5070, 5950])
npix, *reg_dim = sps.templates.shape
#sps.templates = sps.templates.reshape(npix, -1)
#sps.templates /= np.median(sps.templates, axis=0)
lam_sps = np.exp(sps.ln_lam_temp)
lam_range_temp = lam_sps[[0, -1]]

# initial 
Vsys = c * np.log(1 + z)
start = [Vsys, 200.]
BOUNDS = [[Vsys - 500.0, Vsys + 500.0], [velscale/100, 250.0]] 

DEGREE=4
MDEGREE=0
REGUL = 0

# --- 2. INITIALIZE ARRAYS ---
nbins = np.unique(bin_num_cont).size
bins_list = np.unique(bin_num_cont) 

velbin= np.zeros(nbins)
sigbin = np.zeros(nbins)

lg_age_bin = np.zeros(nbins)
metalbin = np.zeros(nbins)
bestfits = np.zeros((spectra.shape[0], nbins))
light_weights = np.zeros((reg_dim[0], reg_dim[1], nbins))

# %% tesis.ipynb · cell 28
j = 6
ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=True, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=15000)
        

# %% tesis.ipynb · cell 29
for j in np.unique(bin_num_cont):
    plot = True if j%50==0 else False
    print(f'{j}/{nbins}')
    if j in bins_sy1 or j in bins_sy19 :
        V, sigV, lg_age, metal, bestfit, weights = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=15000)
    else:
        V, sigV, lg_age, metal, bestfit, weigths = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=False, REGUL_VAL=REGUL, MOMENTS_VAL=2)
        
    velbin[j], sigbin[j] = V, sigV
    bestfits[:, j] = bestfit
    lg_age_bin[j], metalbin[j] = lg_age, metal
    light_weights[:, :, j] = weights
    
results_df = pd.DataFrame({
'galaxy': [galname] * nbins,
'bin': np.unique(bin_num_cont),
'velocity': velbin,
'sigma': sigbin,
'log_age': lg_age_bin,
'metallicity': metalbin})

np.save(f'data/{galname}/cont_fit.npy', bestfits)
np.save(f'data/{galname}/weights.npy', light_weights)

results_df.to_csv(f'data/{galname}/ppxf_fit.csv', index=False)


# %% tesis.ipynb · cell 31
# Fairall9
galname = 'Fairall9'
bin_num_cont = np.load(f'data/{galname}/bin_num_cont.npy')
lam = np.load(f'data/{galname}/lam.npy')
mask_sn = np.load(f'data/{galname}/mask_sn.npy')
spectra = np.load(f'data/{galname}/spectra.npy')
variance = np.load(f'data/{galname}/variance.npy')
row_gal = df[df['CName']==galname]
velscale = row_gal['velscale'].iloc[0]
z = row_gal['z'].iloc[0]
mask_sy1, mask_sy19 = build_blr_masks(row_gal)
bins_sy1 = np.unique(bin_num_cont[mask_sy1[mask_sn]])
bins_sy19 = np.unique(bin_num_cont[mask_sy19[mask_sn]])



# %% tesis.ipynb · cell 32
path_template = "ppxf_data-main/spectra_emiles_9.0.npz"
sps = lib.sps_lib(path_template, velscale, 2.62, norm_range=[5070, 5950])
npix, *reg_dim = sps.templates.shape
#sps.templates = sps.templates.reshape(npix, -1)
#sps.templates /= np.median(sps.templates, axis=0)
lam_sps = np.exp(sps.ln_lam_temp)
lam_range_temp = lam_sps[[0, -1]]

# initial 
Vsys = c * np.log(1 + z)
start = [Vsys, 200.]
BOUNDS = [[Vsys - 500.0, Vsys + 500.0], [velscale/100, 250.0]] 

DEGREE=4
MDEGREE=0
REGUL = 0

# --- 2. INITIALIZE ARRAYS ---
nbins = np.unique(bin_num_cont).size
bins_list = np.unique(bin_num_cont) 

velbin= np.zeros(nbins)
sigbin = np.zeros(nbins)

lg_age_bin = np.zeros(nbins)
metalbin = np.zeros(nbins)
bestfits = np.zeros((spectra.shape[0], nbins))
light_weights = np.zeros((reg_dim[0], reg_dim[1], nbins))

# %% tesis.ipynb · cell 33
j = 8
ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=True, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=12000)
        

# %% tesis.ipynb · cell 34
for j in np.unique(bin_num_cont):
    plot = True if j%50==0 else False
    print(f'{j}/{nbins}')
    if j in bins_sy1 or j in bins_sy19 :
        V, sigV, lg_age, metal, bestfit, weights = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=12000)
    else:
        V, sigV, lg_age, metal, bestfit, weigths = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=False, REGUL_VAL=REGUL, MOMENTS_VAL=2)
        
    velbin[j], sigbin[j] = V, sigV
    bestfits[:, j] = bestfit
    lg_age_bin[j], metalbin[j] = lg_age, metal
    light_weights[:, :, j] = weights
    
results_df = pd.DataFrame({
'galaxy': [galname] * nbins,
'bin': np.unique(bin_num_cont),
'velocity': velbin,
'sigma': sigbin,
'log_age': lg_age_bin,
'metallicity': metalbin})

np.save(f'data/{galname}/cont_fit.npy', bestfits)
np.save(f'data/{galname}/weights.npy', light_weights)

results_df.to_csv(f'data/{galname}/ppxf_fit.csv', index=False)


# %% tesis.ipynb · cell 36

galname = 'RBS594'
bin_num_cont = np.load(f'data/{galname}/bin_num_cont.npy')
lam = np.load(f'data/{galname}/lam.npy')
mask_sn = np.load(f'data/{galname}/mask_sn.npy')
spectra = np.load(f'data/{galname}/spectra.npy')
variance = np.load(f'data/{galname}/variance.npy')
row_gal = df[df['CName']==galname]
velscale = row_gal['velscale'].iloc[0]
z = row_gal['z'].iloc[0]
mask_sy1, mask_sy19 = build_blr_masks(row_gal)
bins_sy1 = np.unique(bin_num_cont[mask_sy1[mask_sn]])
bins_sy19 = np.unique(bin_num_cont[mask_sy19[mask_sn]])



# %% tesis.ipynb · cell 37
path_template = "ppxf_data-main/spectra_emiles_9.0.npz"
sps = lib.sps_lib(path_template, velscale, 2.62, norm_range=[5070, 5950])
npix, *reg_dim = sps.templates.shape
#sps.templates = sps.templates.reshape(npix, -1)
#sps.templates /= np.median(sps.templates, axis=0)
lam_sps = np.exp(sps.ln_lam_temp)
lam_range_temp = lam_sps[[0, -1]]

# initial 
Vsys = c * np.log(1 + z)
start = [Vsys, 200.]
BOUNDS = [[Vsys - 500.0, Vsys + 500.0], [velscale/100, 250.0]] 

DEGREE=6
MDEGREE=0
REGUL = 0

# --- 2. INITIALIZE ARRAYS ---
nbins = np.unique(bin_num_cont).size
bins_list = np.unique(bin_num_cont) 

velbin= np.zeros(nbins)
sigbin = np.zeros(nbins)

lg_age_bin = np.zeros(nbins)
metalbin = np.zeros(nbins)
bestfits = np.zeros((spectra.shape[0], nbins))
light_weights = np.zeros((reg_dim[0], reg_dim[1], nbins))

# %% tesis.ipynb · cell 38
bins_sy1

# %% tesis.ipynb · cell 39
j = 189

ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=True, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=8000)
    

# %% tesis.ipynb · cell 40
for j in np.unique(bin_num_cont):
    plot = True if j%50==0 else False
    print(f'{j}/{nbins}')
    if j in bins_sy1 or j in bins_sy19 :
        V, sigV, lg_age, metal, bestfit, weights = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=8000)
    else:
        V, sigV, lg_age, metal, bestfit, weigths = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=False, REGUL_VAL=REGUL, MOMENTS_VAL=2)
        
    velbin[j], sigbin[j] = V, sigV
    bestfits[:, j] = bestfit
    lg_age_bin[j], metalbin[j] = lg_age, metal
    light_weights[:, :, j] = weights
    
results_df = pd.DataFrame({
'galaxy': [galname] * nbins,
'bin': np.unique(bin_num_cont),
'velocity': velbin,
'sigma': sigbin,
'log_age': lg_age_bin,
'metallicity': metalbin})

np.save(f'data/{galname}/cont_fit.npy', bestfits)
np.save(f'data/{galname}/weights.npy', light_weights)

results_df.to_csv(f'data/{galname}/ppxf_fit.csv', index=False)


# %% tesis.ipynb · cell 42
galname = '2MASXJ06054896-2754398'
bin_num_cont = np.load(f'data/{galname}/bin_num_cont.npy')
lam = np.load(f'data/{galname}/lam.npy')
mask_sn = np.load(f'data/{galname}/mask_sn.npy')
spectra = np.load(f'data/{galname}/spectra.npy')
variance = np.load(f'data/{galname}/variance.npy')
row_gal = df[df['CName']==galname]
velscale = row_gal['velscale'].iloc[0]
z = row_gal['z'].iloc[0]
mask_sy1, mask_sy19 = build_blr_masks(row_gal)
bins_sy1 = np.unique(bin_num_cont[mask_sy1[mask_sn]])
bins_sy19 = np.unique(bin_num_cont[mask_sy19[mask_sn]])



# %% tesis.ipynb · cell 43
path_template = "ppxf_data-main/spectra_emiles_9.0.npz"
sps = lib.sps_lib(path_template, velscale, 2.62, norm_range=[5070, 5950])
npix, *reg_dim = sps.templates.shape
#sps.templates = sps.templates.reshape(npix, -1)
#sps.templates /= np.median(sps.templates, axis=0)
lam_sps = np.exp(sps.ln_lam_temp)
lam_range_temp = lam_sps[[0, -1]]

# initial 
Vsys = c * np.log(1 + z)
start = [Vsys, 200.]
BOUNDS = [[Vsys - 500.0, Vsys + 500.0], [velscale/100, 250.0]] 

DEGREE=6
MDEGREE=0
REGUL = 0

# --- 2. INITIALIZE ARRAYS ---
nbins = np.unique(bin_num_cont).size
bins_list = np.unique(bin_num_cont) 

velbin= np.zeros(nbins)
sigbin = np.zeros(nbins)

lg_age_bin = np.zeros(nbins)
metalbin = np.zeros(nbins)
bestfits = np.zeros((spectra.shape[0], nbins))
light_weights = np.zeros((reg_dim[0], reg_dim[1], nbins))

# %% tesis.ipynb · cell 44
j = 20
ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=True, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=7000)
    

# %% tesis.ipynb · cell 45
for j in np.unique(bin_num_cont):
    plot = True if j%50==0 else False
    print(f'{j}/{nbins}')
    if j in bins_sy1 or j in bins_sy19 :
        V, sigV, lg_age, metal, bestfit, weights = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=7000)
    else:
        V, sigV, lg_age, metal, bestfit, weigths = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=False, REGUL_VAL=REGUL, MOMENTS_VAL=2)
        
    velbin[j], sigbin[j] = V, sigV
    bestfits[:, j] = bestfit
    lg_age_bin[j], metalbin[j] = lg_age, metal
    light_weights[:, :, j] = weights
    
results_df = pd.DataFrame({
'galaxy': [galname] * nbins,
'bin': np.unique(bin_num_cont),
'velocity': velbin,
'sigma': sigbin,
'log_age': lg_age_bin,
'metallicity': metalbin})

np.save(f'data/{galname}/cont_fit.npy', bestfits)
np.save(f'data/{galname}/weights.npy', light_weights)

results_df.to_csv(f'data/{galname}/ppxf_fit.csv', index=False)


# %% tesis.ipynb · cell 47
galname = 'LEDA1659236'
bin_num_cont = np.load(f'data/{galname}/bin_num_cont.npy')
lam = np.load(f'data/{galname}/lam.npy')
mask_sn = np.load(f'data/{galname}/mask_sn.npy')
spectra = np.load(f'data/{galname}/spectra.npy')
variance = np.load(f'data/{galname}/variance.npy')
row_gal = df[df['CName']==galname]
velscale = row_gal['velscale'].iloc[0]
z = row_gal['z'].iloc[0]
mask_sy1, mask_sy19 = build_blr_masks(row_gal)
bins_sy1 = np.unique(bin_num_cont[mask_sy1[mask_sn]])
bins_sy19 = np.unique(bin_num_cont[mask_sy19[mask_sn]])



# %% tesis.ipynb · cell 48
path_template = "ppxf_data-main/spectra_emiles_9.0.npz"
sps = lib.sps_lib(path_template, velscale, 2.62, norm_range=[5070, 5950])
npix, *reg_dim = sps.templates.shape
#sps.templates = sps.templates.reshape(npix, -1)
#sps.templates /= np.median(sps.templates, axis=0)
lam_sps = np.exp(sps.ln_lam_temp)
lam_range_temp = lam_sps[[0, -1]]

# initial 
Vsys = c * np.log(1 + z)
start = [Vsys, 200.]
BOUNDS = [[Vsys - 500.0, Vsys + 500.0], [velscale/100, 250.0]] 

DEGREE=5
MDEGREE=0
REGUL = 0

# --- 2. INITIALIZE ARRAYS ---
nbins = np.unique(bin_num_cont).size
bins_list = np.unique(bin_num_cont) 

velbin= np.zeros(nbins)
sigbin = np.zeros(nbins)

lg_age_bin = np.zeros(nbins)
metalbin = np.zeros(nbins)
bestfits = np.zeros((spectra.shape[0], nbins))
light_weights = np.zeros((reg_dim[0], reg_dim[1], nbins))

# %% tesis.ipynb · cell 49
j = 30
ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=True, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=8000)
    

# %% tesis.ipynb · cell 50
for j in np.unique(bin_num_cont):
    plot = True if j%50==0 else False
    print(f'{j}/{nbins}')
    if j in bins_sy1 or j in bins_sy19 :
        V, sigV, lg_age, metal, bestfit, weights = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=8000)
    else:
        V, sigV, lg_age, metal, bestfit, weigths = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=False, REGUL_VAL=REGUL, MOMENTS_VAL=2)
        
    velbin[j], sigbin[j] = V, sigV
    bestfits[:, j] = bestfit
    lg_age_bin[j], metalbin[j] = lg_age, metal
    light_weights[:, :, j] = weights
    
results_df = pd.DataFrame({
'galaxy': [galname] * nbins,
'bin': np.unique(bin_num_cont),
'velocity': velbin,
'sigma': sigbin,
'log_age': lg_age_bin,
'metallicity': metalbin})

np.save(f'data/{galname}/cont_fit.npy', bestfits)
np.save(f'data/{galname}/weights.npy', light_weights)

results_df.to_csv(f'data/{galname}/ppxf_fit.csv', index=False)


# %% tesis.ipynb · cell 52
galname = 'CTS28'
bin_num_cont = np.load(f'data/{galname}/bin_num_cont.npy')
lam = np.load(f'data/{galname}/lam.npy')
mask_sn = np.load(f'data/{galname}/mask_sn.npy')
spectra = np.load(f'data/{galname}/spectra.npy')
variance = np.load(f'data/{galname}/variance.npy')
row_gal = df[df['CName']==galname]
velscale = row_gal['velscale'].iloc[0]
z = row_gal['z'].iloc[0]
mask_sy1, mask_sy19 = build_blr_masks(row_gal)
bins_sy1 = np.unique(bin_num_cont[mask_sy1[mask_sn]])
bins_sy19 = np.unique(bin_num_cont[mask_sy19[mask_sn]])



# %% tesis.ipynb · cell 53
path_template = "ppxf_data-main/spectra_emiles_9.0.npz"
sps = lib.sps_lib(path_template, velscale, 2.62, norm_range=[5070, 5950])
npix, *reg_dim = sps.templates.shape
#sps.templates = sps.templates.reshape(npix, -1)
#sps.templates /= np.median(sps.templates, axis=0)
lam_sps = np.exp(sps.ln_lam_temp)
lam_range_temp = lam_sps[[0, -1]]

# initial 
Vsys = c * np.log(1 + z)
start = [Vsys, 200.]
BOUNDS = [[Vsys - 500.0, Vsys + 500.0], [velscale/100, 250.0]] 

DEGREE=12
MDEGREE=-1
REGUL = 0

# --- 2. INITIALIZE ARRAYS ---
nbins = np.unique(bin_num_cont).size
bins_list = np.unique(bin_num_cont) 

velbin= np.zeros(nbins)
sigbin = np.zeros(nbins)

lg_age_bin = np.zeros(nbins)
metalbin = np.zeros(nbins)
bestfits = np.zeros((spectra.shape[0], nbins))
light_weights = np.zeros((reg_dim[0], reg_dim[1], nbins))

# %% tesis.ipynb · cell 54
j = 10
ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=True, is_sy1=False, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=7000)
    

# %% tesis.ipynb · cell 55
for j in np.unique(bin_num_cont):
    plot = True if j%50==0 else False
    print(f'{j}/{nbins}')
    if j in bins_sy1 or j in bins_sy19 :
        V, sigV, lg_age, metal, bestfit, weights = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=7000)
    else:
        V, sigV, lg_age, metal, bestfit, weights = ppxf_single_bin(j, bin_num_cont, spectra[:, mask_sn], variance[:, mask_sn], z, sps, 
                                                   velscale, lam, lam_range_temp, start, None, 
                                                   DEGREE, MDEGREE, plot=plot, is_sy1=False, REGUL_VAL=REGUL, MOMENTS_VAL=2)
        
    velbin[j], sigbin[j] = V, sigV
    bestfits[:, j] = bestfit
    lg_age_bin[j], metalbin[j] = lg_age, metal
    light_weights[:, :, j] = weights
    
results_df = pd.DataFrame({
'galaxy': [galname] * nbins,
'bin': np.unique(bin_num_cont),
'velocity': velbin,
'sigma': sigbin,
'log_age': lg_age_bin,
'metallicity': metalbin})

np.save(f'data/{galname}/cont_fit.npy', bestfits)
np.save(f'data/{galname}/weights.npy', light_weights)

results_df.to_csv(f'data/{galname}/ppxf_fit.csv', index=False)


# %% tesis.ipynb · cell 57
names = ['NGC1142', '2MASXJ01003490-4752033', 'NGC235A', 'ESO417-6', 'LEDA146662','2MASXJ05081967+1721483', 'ESO121-28', '2MASXJ09410102-3847509']
for galname in names:
    bin_num_cont = np.load(f'data/{galname}/bin_num_cont.npy')
    lam = np.load(f'data/{galname}/lam.npy')
    mask_sn = np.load(f'data/{galname}/mask_sn.npy')
    spectra = np.load(f'data/{galname}/spectra.npy')
    variance = np.load(f'data/{galname}/variance.npy')
    spectra_masked = spectra[:, mask_sn]
    variance_masked = variance[:, mask_sn]

    row_gal = df[df['CName']==galname]
    velscale = row_gal['velscale'].iloc[0]
    z = row_gal['z'].iloc[0]
    mask_sy1, mask_sy19 = build_blr_masks(row_gal)
    bins_sy1 = np.unique(bin_num_cont[mask_sy1[mask_sn]])
    bins_sy19 = np.unique(bin_num_cont[mask_sy19[mask_sn]])

    path_template = "ppxf_data-main/spectra_emiles_9.0.npz"
    sps = lib.sps_lib(path_template, velscale, 2.62, norm_range=[5070, 5950])
    npix, *reg_dim = sps.templates.shape
    #sps.templates = sps.templates.reshape(npix, -1)
    #sps.templates /= np.median(sps.templates, axis=0)
    lam_sps = np.exp(sps.ln_lam_temp)
    lam_range_temp = lam_sps[[0, -1]]
    
    # initial 
    Vsys = c * np.log(1 + z)
    start = [Vsys, 200.]
    BOUNDS = [[Vsys - 500.0, Vsys + 500.0], [velscale/100, 250.0]] 
    
    DEGREE=12
    MDEGREE=14
    REGUL = 10
    
    nbins = np.unique(bin_num_cont).size
    bins_list = np.unique(bin_num_cont) 
    
    velbin= np.zeros(nbins)
    sigbin = np.zeros(nbins)
    
    lg_age_bin = np.zeros(nbins)
    metalbin = np.zeros(nbins)
    bestfits = np.zeros((spectra.shape[0], nbins))
    light_weights = np.zeros((reg_dim[0], reg_dim[1], nbins))
    for j in np.unique(bin_num_cont):
        plot = False
        print(f'{j}/{nbins}')
        if j in bins_sy1 or j in bins_sy19 :
            V, sigV, lg_age, metal, bestfit, weights = ppxf_single_bin(j, bin_num_cont, spectra_masked, variance_masked, z, sps, 
                                                       velscale, lam, lam_range_temp, start, BOUNDS, 
                                                       DEGREE, MDEGREE, plot=plot, is_sy19=True, REGUL_VAL=REGUL, MOMENTS_VAL=2, width_broad=1500)
        else:
            V, sigV, lg_age, metal, bestfit, weights = ppxf_single_bin(j, bin_num_cont, spectra_masked, variance_masked, z, sps, 
                                                       velscale, lam, lam_range_temp, start, BOUNDS, 
                                                       DEGREE, MDEGREE, plot=plot, is_sy1=False, REGUL_VAL=REGUL, MOMENTS_VAL=2)
            
        velbin[j], sigbin[j] = V, sigV
        bestfits[:, j] = bestfit
        lg_age_bin[j], metalbin[j] = lg_age, metal
        light_weights[:, :, j] = weights
    
    results_df = pd.DataFrame({
    'galaxy': [galname] * nbins,
    'bin': np.unique(bin_num_cont),
    'velocity': velbin,
    'sigma': sigbin,
    'log_age': lg_age_bin,
    'metallicity': metalbin})
    
    np.save(f'data/{galname}/cont_fit.npy', bestfits)
    np.save(f'data/{galname}/weights.npy', light_weights)
    
    results_df.to_csv(f'data/{galname}/ppxf_fit.csv', index=False)


# %% tesis.ipynb · cell 59
df['CName']

# %% tesis.ipynb · cell 60
galname = 'NGC235A'


# %% tesis.ipynb · cell 61
galname='ESO417-6'
not_include = ['Mrk975', 'Fairall9']
ranges = {'NGC235A':[[-250, 250], [0, 140], [-0.5, -0.18], [0, 8]], 
         '2MASXJ01003490-4752033': [[-250, 250], [0, 140], [-0.22, -0.15], [0, 8]]}
mask_sn = np.load(f'data/{galname}/mask_sn.npy')
row_gal = df[df['CName']==galname]
ny, nx = row_gal['ny'].iloc[0], row_gal['nx'].iloc[0]
row, col = map(np.ravel, np.indices((ny,nx)))
stellar_kinematics(galname, row, col, mask_sn, v_ranges=[[-250, 250], [50, 250], [-0.22, -0.15], [0, 10]])


# %% tesis.ipynb · cell 63

for galname in df['CName']:
    print(galname)
    z = df[df['CName']==galname]['z'].iloc[0]
    bin_num_cont = np.load(f'data/{galname}/bin_num_cont.npy')
    lam = np.load(f'data/{galname}/lam.npy')
    bestfits_cont = np.load(f'data/{galname}/cont_fit.npy')

    spectra  = np.load(f'data/{galname}/spectra.npy')
    mask_sn = np.load(f'data/{galname}/mask_sn.npy')

    spectra_masked = spectra[:, mask_sn]
    spectra_no_cont = np.full_like(spectra_masked, np.nan)

    w_cont = (lam > cont_range[0]*(1+z)) & (lam < cont_range[1]*(1+z))
    signal_cont = np.median(spectra[w_cont, :], axis=0)
    
    print('nbins ', np.unique(bin_num_cont).size)
    
    for idx_spax in range(spectra_masked.shape[1]):
        nbin = bin_num_cont[idx_spax]
        bin_cont_spax = bestfits_cont[:, nbin]
        alpha = signal_cont[mask_sn][idx_spax]/np.median(bin_cont_spax[w_cont])  # include alpha to account for inhomogeneous bins
        spectra_no_cont[:, idx_spax] = spectra_masked[:, idx_spax] - alpha * bin_cont_spax
    check = np.median(spectra_no_cont[w_cont, :], axis=0)
    print(np.nanmedian(check), np.nanstd(check))

    # --- Reference spaxel ---
    mask_bin0 = bin_num_cont == 0
    idx_ref = np.where(mask_bin0)[0][0]   # first spaxel in bin 0
    
    nbin_ref = 0
    
    bin_cont_ref = bestfits_cont[:, nbin_ref]
    alpha_ref = signal_cont[mask_sn][idx_ref] / np.median(bin_cont_ref[w_cont])
    
    spec_obs = spectra_masked[:, idx_ref]
    spec_cont = alpha_ref * bin_cont_ref
    spec_no_cont = spectra_no_cont[:, idx_ref]
    
    # --- plot ---
    plt.figure(figsize=(8, 4))
    
    plt.plot(lam, spec_obs, color='k', lw=1, label='Espectro observado')
    plt.plot(lam, spec_cont, color='crimson', lw=2, label='Continuo escalado')
    plt.plot(lam, spec_no_cont, color='steelblue', lw=1, alpha=0.8,
             label='Espectro sin continuo')
    
    plt.axvspan(
        cont_range[0] * (1 + z),
        cont_range[1] * (1 + z),
        color='gray', alpha=0.2, label='Ventana continuo'
    )
    
    plt.xlabel(r'$\lambda_{\rm obs}$')
    plt.ylabel('Flujo')
    plt.title(f'{galname} – spaxel de referencia (bin {nbin_ref})')
    
    plt.legend(fontsize=9)
    plt.tight_layout()
    plt.show()
    print('saving...')
    np.save(f'data/{galname}/spectra_no_cont.npy', spectra_no_cont)

# %% tesis.ipynb · cell 64
bin_num_hb

