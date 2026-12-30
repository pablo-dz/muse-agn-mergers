# Report figures and identification of nuclei · tesis.ipynb, cells 122–138
# Reading copy with shared session state. See docs/methodology.md.

# %% tesis.ipynb · cell 122
spectra= np.load(f'data/NGC1142/spectra.npy')
bin_num_cont = np.load(f'data/NGC1142/bin_num_cont.npy')
mask_sn = np.load(f'data/NGC1142/mask_sn.npy')
lam = np.load(f'data/NGC1142/lam.npy')
fits_cont = np.load(f'data/NGC1142/cont_fit.npy')
spectra_masked = spectra[:, mask_sn]
ppxf_fit = pd.read_csv(f'data/NGC1142/ppxf_fit.csv')

# %% tesis.ipynb · cell 123
# j=0, j=600
def cont_example(j):
    log_age = ppxf_fit.loc[j, "log_age"]
    age = 10**log_age / 1e9
    signal = np.nanmedian(spectra_masked[:, bin_num_cont==j], axis=1)
    norm = np.nanmedian(signal)
    return age, signal, norm
    
#530

j0 = 0
j1 = 525

age0, signal0, norm0 = cont_example(j0)
age1, signal1, norm1 = cont_example(j1)

offset = 0.5
plt.plot(lam, signal1/norm1, color='black', linestyle='solid', zorder=1)
plt.plot(lam, fits_cont[:, j1]/norm1, color='yellow', linestyle='dashed', zorder=2, label=f'Edad = {age1:.2f} Gyr') 
plt.plot(lam, fits_cont[:, j0]/norm0 + offset, color='red', linestyle='dashed', zorder=2, label=f'Edad = {age0:.2f} Gyr') 
plt.plot(lam, signal0/norm0 + offset, color='black', linestyle='solid', zorder=1)

plt.legend(fontsize=7, loc='upper center')
plt.ylabel(r'Flujo Normalizado')
plt.xlabel(r'Longitud de Onda (Å)')
plt.savefig(f'../TESIS_LICENCIATURA/figures/stellar_cont.pdf', bbox_inches='tight', pad_inches=0.2)


# %% tesis.ipynb · cell 125
df

# %% tesis.ipynb · cell 126
def extract_nucleus_halpha(gal_name, nucleus_id, df, data_dir='data'):
    # ------------------------
    # Load data
    # ------------------------
    spec = np.load(f'{data_dir}/{gal_name}/spectra_no_cont.npy')
    var = np.load(f'{data_dir}/{gal_name}/variance.npy')
    mask_sn = np.load(f'{data_dir}/{gal_name}/mask_sn.npy')
    lam = np.load(f'{data_dir}/{gal_name}/lam.npy')
    nuclei_fit = pd.read_csv(f'{data_dir}/{gal_name}/fit_nuclei.csv')

    # ------------------------
    # Geometric parameters
    # ------------------------
    row_gal = df[df['CName'] == gal_name].iloc[0]
    ny, nx = row_gal['ny'], row_gal['nx']

    if nucleus_id == 1:
        x, y = row_gal['x1'], row_gal['y1']
    elif nucleus_id == 2:
        x, y = row_gal['x2'], row_gal['y2']
    else:
        raise ValueError("nucleus_id must be 1 or 2")

    # Adaptive seeing
    fwhm_seeing = 1.0 if row_gal['sep_kpc'] > 2 else 0.8
    r_pix = fwhm_seeing / 0.2  # MUSE scale

    # ------------------------
    # Aperture mask
    # ------------------------
    aperture_mask = circular_aperture_mask(nx, ny, x, y, r_pix).flatten()
    aperture_mask = aperture_mask[mask_sn]

    # ------------------------
    # Flux and error
    # ------------------------
    variance_masked = var[:, mask_sn]
    flux, err = compute_flux_error(spec, variance_masked, aperture_mask)

    # ------------------------
    # Fits to the Hα complex
    # ------------------------
    halpha_lines = ['halpha', 'nii_6548', 'nii_6583']
    halpha_fits = nuclei_fit[
        (nuclei_fit['line'].isin(halpha_lines)) &
        (nuclei_fit['nuclei'] == nucleus_id)
    ]

    return flux, err, halpha_fits, lam

flux1, err1, fits1, lam1 = extract_nucleus_halpha('CTS28',1, df)
flux2, err2, fits2, lam2 = extract_nucleus_halpha('CTS28',2, df)
flux3, err3, fits3, lam3 = extract_nucleus_halpha('2MASXJ01003490-4752033',2, df)

# Import from tesis.ipynb · cell 127
from scripts.halpha_components import evaluate_halpha_components

# %% tesis.ipynb · cell 128
halpha1 = evaluate_halpha_components(lam1, fits1)
halpha2 = evaluate_halpha_components(lam2, fits2)
halpha3 = evaluate_halpha_components(lam3, fits3)

z1 = df[df['CName']=='CTS28']['z'].iloc[0]
z2 = df[df['CName']=='2MASXJ01003490-4752033']['z'].iloc[0]

m1 = (lam1>6460*(1+z1)) & (lam1<6700*(1+z1))
m2 = (lam2>6460*(1+z1)) & (lam2<6700*(1+z1))
m3 = (lam3>6460*(1+z2)) & (lam3<6700*(1+z2))

norm1 = np.nanmax(flux1)
norm2 = np.nanmax(flux2)
norm3 = np.nanmax(flux3)

total1 = halpha1['core'] + halpha1['broad'] 
total3 = halpha3['core'] + halpha3['broad'] +  halpha3['wing']

fig, axs = plt.subplots(1, 3, sharey=True)
axs[1].plot(lam1[m1], flux1[m1]/norm1, linestyle='-', zorder=1, alpha=0.5, color='blue')
axs[1].plot(lam1[m1], total1[m1]/norm1, linestyle='--', zorder=30, color='black', label='Total', linewidth=0.5)
axs[1].plot(lam1[m1], halpha1['core'][m1]/norm1, color='red', zorder=5, label='Core', linestyle='-')
axs[1].plot(lam1[m1], halpha1['broad'][m1]/norm1, color='purple', zorder=5, label='Broad', linestyle='-')
axs[1].legend(loc='upper right', fontsize=4)
axs[1].set_title('Modelo Broad')
axs[1].set_xlabel(r'$\lambda$ (Å)')

axs[0].set_title('Modelo Core')
axs[0].plot(lam2[m2], halpha2['core'][m2]/norm2, color='red', zorder=10, label='Core', linestyle='-')
axs[0].plot(lam2[m2], halpha2['core'][m2]/norm2, linestyle='--', zorder=30, color='black', label='Total', linewidth=0.5)

axs[0].plot(lam2[m2], flux2[m2]/norm2, linestyle='-', zorder=1, alpha=0.5, color='blue')
axs[0].set_ylabel('Flujo Normalizado')
axs[0].set_xlabel(r'$\lambda$ (Å)')
axs[0].legend(loc='upper right', fontsize=4)

axs[2].set_title('Modelo Wing')
axs[2].plot(lam3[m3], flux3[m3]/norm3, linestyle='-', zorder=1, alpha=0.5, color='blue')
axs[2].plot(lam3[m3], halpha3['core'][m3]/norm3, color='red', zorder=10, label='Core', linestyle='-')
axs[2].plot(lam3[m3], halpha3['wing'][m3]/norm3, color='yellow', zorder=10, label='Wing', linestyle='-')
axs[2].plot(lam3[m3], total3[m3]/norm3, linestyle='--', zorder=30, color='black', label='Total', linewidth=0.5)
axs[2].legend(loc='upper right', fontsize=4)

axs[2].set_xlabel(r'$\lambda$ (Å)')

plt.savefig(f'../TESIS_LICENCIATURA/figures/models_fits.pdf', bbox_inches='tight', pad_inches=0.2)



# %% tesis.ipynb · cell 129
halpha1['core'].shape

# %% tesis.ipynb · cell 131
fig, ax = plt.subplots(1,1, figsize=(5,5))
x_ka = np.linspace(-2, 0.049, 100)
x_ke = np.linspace(-2, 0.469, 100)
x_liner = np.linspace(-0.2, 0.5, 100)
delta = 0.1
Ka03_line = lambda x: 0.61 / (x - 0.05) + 1.3
Ke01_line = lambda x: 0.61 / (x - 0.47) + 1.19
LINER_line = lambda x: 1.05 * x + 0.45

ax.plot(x_ka, Ka03_line(x_ka), color='blue', linestyle='-', label="Kauffmann+03 (SF)", zorder=200)
ax.plot(x_ke, Ke01_line(x_ke), color='black',  linestyle='-', label="Kewley+01 (LINER/AGN)", zorder=200)
ax.plot(x_liner, LINER_line(x_liner), color='red', linestyle='-', label="Seyfert/LINER", zorder=200)

ax.plot(x_ke, Ke01_line(x_ke) + delta, color='black', linestyle='--')
ax.plot(x_ke, Ke01_line(x_ke) - delta, color='black', linestyle='--')

# --- 3. Labels and styling ---
ax.set_xlabel(r"$\log([\text{N}_{\text{II}}] \lambda 6583 / \text{H}\alpha)$", fontsize=12)
ax.set_ylabel(r"$\log([\text{O}_{\text{III}}] \lambda 5007 / \text{H}\beta)$", fontsize=12)
ax.tick_params(axis='both', which='major', labelsize=12)
ax.set_ylim(-1.2 , 2.2)
ax.set_xlim(-1.7, 0.7)

ax.text(0.2, 0.35, "HII", transform=ax.transAxes, fontsize=16, color='black', weight='bold', zorder=200)
ax.text(0.3, 0.85, "Seyfert", transform=ax.transAxes, fontsize=16, color='black', weight='bold', zorder=200)
ax.text(0.80, 0.35, "LINER", transform=ax.transAxes, fontsize=16, color='black', weight='bold', zorder=200)

ax.text(-0.15, -0.9, "Ka03", fontsize=12, color='blue', weight='bold', zorder=200)
ax.text(0.25, -0.90, "Ke01", fontsize=12, color='black', weight='bold', zorder=200)

plt.savefig(f'../TESIS_LICENCIATURA/figures/bpt_example.pdf', bbox_inches='tight', pad_inches=0.2)


# %% tesis.ipynb · cell 133
def plot_white_map(galname):
    spec = np.load(f'data/{galname}/spectra.npy')
    lam = np.load(f'data/{galname}/lam.npy')
    
    # ------------------------
    # Geometric parameters
    # ------------------------
    row_gal = df[df['CName'] == galname].iloc[0]
    z = row_gal['z']
    ny, nx = row_gal['ny'], row_gal['nx']
    sep_pix = row_gal['sep_pix']
    sep_arcsec = row_gal['sep_arcsec']
    sep_kpc = row_gal['sep_kpc']
    
    if sep_kpc >2.0:
        fwhm_seeing = 1.0
    else: 
        fwhm_seeing = 0.8
        
    radius_aperture = fwhm_seeing  # arcsec
    r_pix = radius_aperture/0.2
    length_arcsec = 10.0     # scale bar length in arcseconds
    kpc_per_arcsec = cosmo.kpc_proper_per_arcmin(z).value / 60.0
    length_kpc = length_arcsec * kpc_per_arcsec
    length_pix = length_arcsec /0.2
    header = fits.getheader(f'data/{galname}/header.fits')
    wcs = WCS(header)
    npix = lam.shape[0]
    cube = spec.reshape(npix, ny, nx)
    white_map = np.nanmedian(cube, axis=0)
    white_map = np.where(np.isfinite(white_map) & (white_map > 0), white_map, 1)

    # ------------------------------------------------------------------
    # Create a figure and axes ONLY if no axes were supplied
    # ------------------------------------------------------------------
    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, projection=wcs.celestial)
    
    # ------------------------------------------------------------------
    # Base image
    # ------------------------------------------------------------------
    im = ax.imshow(
    white_map,
    cmap='gray',
    origin='lower',
    norm=LogNorm(vmin=1, vmax=2000)
    )
    
    
    
    
    # ------------------------------------------------------------------
    # Labels and ticks
    # ------------------------------------------------------------------
    ax.tick_params(axis='both', which='major', labelsize=20)
    ax.set_xlabel("RA (J2000)", fontsize=20)
    ax.set_ylabel("Dec (J2000)", fontsize=20)
    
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
    
    plt.savefig(f'../TESIS_LICENCIATURA/figures/{galname}_white_image.pdf',bbox_inches='tight',pad_inches=0.2)
    plt.close()


# %% tesis.ipynb · cell 134
for galname in df['CName']:
    plot_white_map(galname)

# %% tesis.ipynb · cell 136
df

# %% tesis.ipynb · cell 137
galname = 'CTS28'
spec = np.load(f'data/{galname}/spectra.npy')
lam = np.load(f'data/{galname}/lam.npy')
mask_sn = np.load(f'data/{galname}/mask_sn.npy')
variance = np.load(f'data/{galname}/variance.npy')
variance_masked = variance[:, mask_sn]



# ------------------------
# Geometric parameters
# ------------------------
row_gal = df[df['CName'] == galname].iloc[0]
z = row_gal['z']
ny, nx = row_gal['ny'], row_gal['nx']
sep_pix = row_gal['sep_pix']
sep_arcsec = row_gal['sep_arcsec']
sep_kpc = row_gal['sep_kpc']

if sep_kpc >2.0:
    fwhm_seeing = 1.0
else: 
    fwhm_seeing = 0.8

pixscale = 0.2
radius_aperture = fwhm_seeing  # arcsec
r_pix = radius_aperture/0.2
length_arcsec = 10.0     # scale bar length in arcseconds
kpc_per_arcsec = cosmo.kpc_proper_per_arcmin(z).value / 60.0
length_kpc = length_arcsec * kpc_per_arcsec
length_pix = length_arcsec /0.2
header = fits.getheader(f'data/{galname}/header.fits')
wcs = WCS(header)
npix = lam.shape[0]
cube = spec.reshape(npix, ny, nx)
white_map = np.nanmedian(cube, axis=0)
white_map = np.where(np.isfinite(white_map) & (white_map > 0), white_map, 1)




# %% tesis.ipynb · cell 138
from matplotlib.gridspec import GridSpec
import matplotlib.patheffects as pe

def distance_kpc(p1, p2, pixscale, kpc_per_arcsec):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    dist_pix = np.sqrt(dx**2 + dy**2)
    dist_arcsec = dist_pix * pixscale
    dist_kpc = dist_arcsec * kpc_per_arcsec
    return dist_pix, dist_kpc

fig = plt.figure(figsize=(10, 10))

gs = GridSpec(
    nrows=4,
    ncols=2,
    figure=fig,
    wspace=0.4,
    hspace=0.35
)

ax_img = fig.add_subplot(
    gs[0:2, 0],              # rows 0–1, column 0
    projection=wcs.celestial # ONLY here
)


pixscale = 0.2
x1, y1 = 135, 142
x2, y2 = 158, 149
x3, y3 = 234, 117
x4, y4 = 74, 211

mask1 = circular_aperture_mask(nx, ny, x2, y2, r_pix).flatten()
mask2 = circular_aperture_mask(nx, ny, x3, y3, r_pix).flatten()

flux1, err1 = compute_flux_error(spec[:, mask_sn], variance_masked, mask1[mask_sn])
flux2, err2 = compute_flux_error(spec[:, mask_sn], variance_masked, mask2[mask_sn])

font = 14
positions = [
    (x1, y1, 'A'),
    (x2, y2, 'B'),
    (x3, y3, 'C'),
    (x4, y4, 'D'),
]


# ------------------------------------------------------------------
# Base image
# ------------------------------------------------------------------
im = ax_img.imshow(
white_map,
cmap='inferno',
origin='lower',
norm=LogNorm(vmin=1, vmax=2000)
)

# ------------------------------------------------------------------
# Color bar (one per axis)
# ------------------------------------------------------------------
cbar = fig.colorbar(im, ax=ax_img, fraction=0.045, pad=0.02)
cbar.ax.tick_params(labelsize=font)
cbar.set_label(
    r"Flux ($10^{-20}\ \mathrm{erg}\ \mathrm{s}^{-1}\ \mathrm{cm}^{-2}\ \mathrm{\AA}^{-1}$)",
    fontsize=font
)

# ------------------------------------------------------------------
# Nuclei and apertures
# ------------------------------------------------------------------
offset = 7 # label offset in pixels

for x, y, label in positions:
    # Cross
    ax_img.plot(x, y, marker='+', color='black',
            markersize=15, markeredgewidth=1)

    # Aperture
    ap = Circle((x, y), r_pix, edgecolor='black',
                linewidth=1, fill=False)
    ax_img.add_patch(ap)

    # Label
    ax_img.text(
        x + offset, y + offset,
        label,
        color='white',
        fontsize=12,
        fontweight='bold',
        ha='left',
        va='bottom'
    )

# ------------------------------------------------------------------
# Connections between ALL apertures and distances in kpc
# ------------------------------------------------------------------
n = len(positions)

offset_pix = 0  # gap between the text and the line

for i in range(n):
    for j in range(i + 1, n):
        xi, yi, labi = positions[i]
        xj, yj, labj = positions[j]
        if {labi, labj} == {'A', 'B'}:
            continue

        # Calculate distance
        dist_pix, dist_kpc = distance_kpc(
            (xi, yi), (xj, yj),
            pixscale, kpc_per_arcsec
        )

        # Draw line
        ax_img.plot(
            [xi, xj],
            [yi, yj],
            color='yellow',
            linewidth=0.7,
            linestyle='--',
            alpha=0.4
        )

        # Midpoint
        xm = 0.5 * (xi + xj)
        ym = 0.5 * (yi + yj)

        # Connecting vector
        dx = xj - xi
        dy = yj - yi
        length = np.sqrt(dx**2 + dy**2)

        # Line angle in degrees
        angle = np.degrees(np.arctan2(dy, dx))

        # Keep the text upright
        if angle > 90:
            angle -= 180
        elif angle < -90:
            angle += 180

        # Normal vector to move the text down
        nx_ = -dy / length
        ny_ = dx / length

        # Final text position just below the line
        xt = xm - offset_pix * nx_
        yt = ym - offset_pix * ny_

        # Distance label
        ax_img.text(
            xt, yt,
            f"{dist_kpc:.2f} kpc",
            color='white',
            fontsize=6,
            ha='center', fontweight='bold',
            va='center',
            rotation=angle,
            rotation_mode='anchor', path_effects=[
        pe.Stroke(linewidth=0.8, foreground='black'),
        pe.Normal()
    ]
        )
# ------------------------------------------------------------------
# Labels and ticks
# ------------------------------------------------------------------
ax_img.tick_params(axis='both', which='major', labelsize=font)
ax_img.set_xlabel("RA (J2000)", fontsize=font)
ax_img.set_ylabel("Dec (J2000)", fontsize=font)


ax_spec_B = fig.add_subplot(gs[0, 1])  # row 0, column 1
ax_spec_C = fig.add_subplot(gs[1, 1])  # row 1, column 1


ax_spec_B.plot(lam, flux1/np.nanmax(flux1))
ax_spec_C.plot(lam, flux2/np.nanmax(flux2))

ax_spec_B.set_xlabel(r'Longitud de Onda (Å)', fontsize=font)
ax_spec_C.set_xlabel(r'Longitud de Onda (Å)', fontsize=font)
ax_spec_B.set_ylabel(r'Flujo Normalizado', fontsize=font)
ax_spec_C.set_ylabel(r'Flujo Normalizado', fontsize=font)

ax_spec_B.text(
    0.02, 0.95,
    'B',
    transform=ax_spec_B.transAxes,
    fontsize=18,
    fontweight='bold',
    ha='left',
    va='top'
)

ax_spec_C.text(
    0.02, 0.95,
    'C',
    transform=ax_spec_C.transAxes,
    fontsize=18,
    fontweight='bold',
    ha='left',
    va='top'
)

#ax.set_xlim(60, 300)
ax.set_ylim(40, 200)

plt.savefig(f'../TESIS_LICENCIATURA/figures/nuclei_identification.pdf',bbox_inches='tight',pad_inches=0.2)



