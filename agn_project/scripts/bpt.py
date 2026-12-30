# Line ratios, classification and BPT diagrams · tesis.ipynb
# Imports for the extracted definitions
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# %% tesis.ipynb · cell 12
# ==============================================================================
#  BPT ANALYSIS FUNCTIONS
# ==============================================================================


def classify_bpt(log_ratios, delta=0.1):
    """Classify a source using the NII/H-alpha BPT diagram."""
    y = log_ratios.get('oiii_5007_hb')
    x = log_ratios.get('nii_6583_ha')

    if y is None or x is None or np.isnan(y) or np.isnan(x):
        return 'Undefined'
    
    # BPT classification functions (Kauffmann, Kewley, etc.)
    Ka03 = lambda x_val: 0.61 / (x_val - 0.05) + 1.3 if x_val < 0.05 else -1e6
    Ke01 = lambda x_val: 0.61 / (x_val - 0.47) + 1.19 if x_val < 0.47 else -1e6
    LINER_curve = lambda x_val: 1.05 * x_val + 0.45
    ke_upper = Ke01(x) + delta
    ke_lower = Ke01(x) - delta

    if y < Ka03(x):
        return 'Star Formation'
    elif ke_lower <= y <= ke_upper:
        return 'Composite'
    elif y > ke_upper:
        # Choose Seyfert or LINER based on LINER_curve
        return 'Seyfert' if y > LINER_curve(x) else 'LINER'
    else:
        # Between Ka03 and ke_lower → SF or Composite?
        return 'Star Formation'



def get_bpt_ratios_from_df(df_combined: pd.DataFrame) -> pd.DataFrame:

    # --- Determine column names ---
    gal_col = "galname" if "galname" in df_combined.columns else "galaxy"
    region_col = "bin" if "bin" in df_combined.columns else "nuclei"

    # --- 1. Use ONLY the narrow component ---
    df_narrow = df_combined[df_combined["component"] == "core"]

    # --- 2. Sum the fluxes and combine errors in quadrature ---
    df_flux = (
        df_narrow
        .groupby([gal_col, region_col, 'line'])
        .agg(
            flux=('flux', 'sum'),
            flux_err=('flux_err', lambda x: np.sqrt(np.sum(x**2)))
        )
        .reset_index()
    )

    # --- 3. Pivot ---
    df_pivot = df_flux.pivot(
        index=[gal_col, region_col],
        columns='line',
        values=['flux', 'flux_err']
    )

    # Flatten the MultiIndex
    df_pivot.columns = [
        f"{val}_{line}" for val, line in df_pivot.columns
    ]
    df_pivot = df_pivot.reset_index()

    # --- 4. BPT ratios and uncertainties ---
    with np.errstate(divide='ignore', invalid='ignore'):

        # --- [OIII]/Hbeta ---
        OIII = df_pivot['flux_oiii_5007']
        Hb   = df_pivot['flux_hbeta']
        eOIII = df_pivot['flux_err_oiii_5007']
        eHb   = df_pivot['flux_err_hbeta']

        R1 = OIII / Hb
        df_pivot['oiii_5007_hb_log'] = np.log10(R1)

        df_pivot['oiii_5007_hb_log_err'] = (
            1.0 / np.log(10.0)
        ) * np.sqrt(
            (eOIII / OIII)**2 +
            (eHb / Hb)**2
        )

        # --- [NII]/Halpha ---
        NII = df_pivot['flux_nii_6583']
        Ha  = df_pivot['flux_halpha']
        eNII = df_pivot['flux_err_nii_6583']
        eHa  = df_pivot['flux_err_halpha']

        R2 = NII / Ha
        df_pivot['nii_6583_ha_log'] = np.log10(R2)

        df_pivot['nii_6583_ha_log_err'] = (
            1.0 / np.log(10.0)
        ) * np.sqrt(
            (eNII / NII)**2 +
            (eHa / Ha)**2
        )

    # --- 5. BPT classification using central values ---
    df_pivot['BPT_Class'] = df_pivot.apply(
        lambda row: classify_bpt({
            'oiii_5007_hb': row['oiii_5007_hb_log'],
            'nii_6583_ha': row['nii_6583_ha_log']
        }),
        axis=1
    )

    # --- 6. Output ---
    return df_pivot[
        [
            gal_col, region_col,
            'oiii_5007_hb_log', 'oiii_5007_hb_log_err',
            'nii_6583_ha_log', 'nii_6583_ha_log_err',
            'BPT_Class'
        ]
    ]


def _plot_bpt_on_ax(ax, df_ratios, title="BPT Diagram (NII/Halpha)", s=100, delta=0.1, savepath=None, use_nuc_color=False):
    """
    Plot the BPT diagram on the supplied axes.
    If use_nuc_color=True, color the points by nucleus number (1 or 2).
    """
    # --- 1. Classification curves ---
          
    x_ka = np.linspace(-2, 0.049, 100)
    x_ke = np.linspace(-2, 0.469, 100)
    x_liner = np.linspace(-0.2, 0.5, 100)

    Ka03_line = lambda x: 0.61 / (x - 0.05) + 1.3
    Ke01_line = lambda x: 0.61 / (x - 0.47) + 1.19
    LINER_line = lambda x: 1.05 * x + 0.45

    ax.plot(x_ka, Ka03_line(x_ka), color='blue', linestyle='-', label="Kauffmann+03 (SF)", zorder=200)
    ax.plot(x_ke, Ke01_line(x_ke), color='black',  linestyle='-', label="Kewley+01 (LINER/AGN)", zorder=200)
    ax.plot(x_liner, LINER_line(x_liner), color='red', linestyle='-', label="Seyfert/LINER", zorder=200)

    ax.plot(x_ke, Ke01_line(x_ke) + delta, color='black', linestyle='--')
    ax.plot(x_ke, Ke01_line(x_ke) - delta, color='black', linestyle='--')

    # --- 2. Plot points ---
    if use_nuc_color and 'nuclei' in df_ratios.columns:
        nuc_colors = {1: 'blue', 2: 'lime'}  # adjust to match the colors of the nuclei
        for nuc_id, group in df_ratios.groupby('nuclei'):
            ax.errorbar(
                group['nii_6583_ha_log'],
                group['oiii_5007_hb_log'],
                label=f'Nuc {nuc_id}',
                color=nuc_colors.get(nuc_id, 'gray'),
                s=s,
                alpha=0.8,
                zorder=10,
                edgecolors='none',
                marker='o'
            )
    else:
        # color by BPT_Class as before
        class_colors = {
            'Star Formation': 'green',
            'Composite': 'purple',
            'Seyfert': 'blue',
            'LINER': 'red',
            'Undefined': 'gray'
        }
        for class_name, group in df_ratios.groupby('BPT_Class'):
            ax.scatter(
                group['nii_6583_ha_log'],
                group['oiii_5007_hb_log'],
                label=f'Class: {class_name} ({len(group)} pts)',
                color=class_colors.get(class_name, 'gray'),
                s=s,
                alpha=0.8,
                zorder=1,
                edgecolors='none',
                marker='o'
            )

    # --- 3. Labels and styling ---
    ax.set_xlabel(r"$\log([\text{N}_{\text{II}}] \lambda 6583 / \text{H}\alpha)$", fontsize=20)
    ax.set_ylabel(r"$\log([\text{O}_{\text{III}}] \lambda 5007 / \text{H}\beta)$", fontsize=20)
    ax.tick_params(axis='both', which='major', labelsize=18)
    ax.set_ylim(-1.2 , 2.2)
    ax.set_xlim(-1.7, 0.7)

    ax.text(0.2, 0.35, "HII", transform=ax.transAxes, fontsize=16, color='black', weight='bold', zorder=200)
    ax.text(0.3, 0.85, "Seyfert", transform=ax.transAxes, fontsize=16, color='black', weight='bold', zorder=200)
    ax.text(0.85, 0.35, "LINER", transform=ax.transAxes, fontsize=16, color='black', weight='bold', zorder=200)

    ax.text(-0.15, -0.9, "Ka03", fontsize=12, color='black', weight='bold', zorder=200)
    ax.text(0.25, -0.90, "Ke01", fontsize=12, color='black', weight='bold', zorder=200)

    if savepath is not None:
        plt.savefig(savepath, bbox_inches='tight', pad_inches=0.2)

def _plot_bpt_on_ax(ax, df_ratios, title="BPT Diagram (NII/Halpha)", s=100, delta=0.1, savepath=None, use_nuc_color=False):
             
    x_ka = np.linspace(-2, 0.049, 100)
    x_ke = np.linspace(-2, 0.469, 100)
    x_liner = np.linspace(-0.2, 0.5, 100)
           

    Ka03_line = lambda x: 0.61 / (x - 0.05) + 1.3
    Ke01_line = lambda x: 0.61 / (x - 0.47) + 1.19
    LINER_line = lambda x: 1.05 * x + 0.45

    ax.plot(x_ka, Ka03_line(x_ka), color='blue',  lw=2, label="Kauffmann+03", zorder=200)
    ax.plot(x_ke, Ke01_line(x_ke), color='black', lw=2, label="Kewley+01",    zorder=200)
    ax.plot(x_liner, LINER_line(x_liner), color='red', lw=2, label="Seyfert/LINER", zorder=200)

    ax.plot(x_ke, Ke01_line(x_ke) + delta, color='black', linestyle='--')
    ax.plot(x_ke, Ke01_line(x_ke) - delta, color='black', linestyle='--')

    # =========================================================
    # 2. Separate points with and without errors
    # =========================================================
    has_err = (
        df_ratios['nii_6583_ha_log_err'].notna() &
        df_ratios['oiii_5007_hb_log_err'].notna()
    )

    df_err = df_ratios[has_err]
    df_noerr = df_ratios[~has_err]

    # =========================================================
    # 3. Plot points
    # =========================================================
    if use_nuc_color and 'nuclei' in df_ratios.columns:

        nuc_colors = {1: 'blue', 2: 'lime'}

        # --- With errors ---
        for nuc_id, group in df_err.groupby('nuclei'):
            ax.errorbar(
                group['nii_6583_ha_log'],
                group['oiii_5007_hb_log'],
                xerr=group['nii_6583_ha_log_err'],
                yerr=group['oiii_5007_hb_log_err'],
                fmt='o',
                color=nuc_colors.get(nuc_id, 'gray'),
                markersize=np.sqrt(s),
                alpha=0.8,
                zorder=20
            )

        # --- Without errors ---
        for nuc_id, group in df_noerr.groupby('nuclei'):
            ax.scatter(
                group['nii_6583_ha_log'],
                group['oiii_5007_hb_log'],
                color=nuc_colors.get(nuc_id, 'gray'),
                s=s,
                alpha=0.5,
                zorder=5,
                marker='o'
            )

    else:
        # --- Color by BPT class ---
        class_colors = {
            'Star Formation': 'green',
            'Composite': 'purple',
            'Seyfert': 'blue',
            'LINER': 'red',
            'Undefined': 'gray'
        }

        for class_name, group in df_ratios.groupby('BPT_Class'):
            g_err = group[
                group['nii_6583_ha_log_err'].notna() &
                group['oiii_5007_hb_log_err'].notna()
            ]
            g_noerr = group.drop(g_err.index)

            # --- With errors ---
            if len(g_err) > 0:
                ax.errorbar(
                    g_err['nii_6583_ha_log'],
                    g_err['oiii_5007_hb_log'],
                    xerr=g_err['nii_6583_ha_log_err'],
                    yerr=g_err['oiii_5007_hb_log_err'],
                    fmt='o',
                    color=class_colors.get(class_name, 'gray'),
                    markersize=np.sqrt(s),
                    alpha=0.8,
                    zorder=10,
                    label=f'{class_name} (err)'
                )

            # --- Without errors ---
            if len(g_noerr) > 0:
                ax.scatter(
                    g_noerr['nii_6583_ha_log'],
                    g_noerr['oiii_5007_hb_log'],
                    color=class_colors.get(class_name, 'gray'),
                    s=s,
                    alpha=0.4,
                    zorder=1,
                    marker='o',
                    label=f'{class_name} (no err)'
                )

    # =========================================================
    # 4. Labels and styling
    # =========================================================
    ax.set_xlabel(r"$\log([\mathrm{NII}]\,6583/\mathrm{H}\alpha)$", fontsize=20)
    ax.set_ylabel(r"$\log([\mathrm{OIII}]\,5007/\mathrm{H}\beta)$", fontsize=20)

    ax.tick_params(axis='both', which='major', labelsize=18)
    ax.set_xlim(-1.7, 0.7)
    ax.set_ylim(-1.2, 2.2)

    ax.text(0.20, 0.35, "HII",      transform=ax.transAxes, fontsize=16, weight='bold')
    ax.text(0.30, 0.85, "Seyfert",  transform=ax.transAxes, fontsize=16, weight='bold')
    ax.text(0.85, 0.35, "LINER",    transform=ax.transAxes, fontsize=16, weight='bold')

    if savepath is not None:
        plt.savefig(savepath, bbox_inches='tight', pad_inches=0.2)



def plot_bpt_from_df(df_ratios: pd.DataFrame, title, save) :
    """
    Plot the NII/H-alpha BPT diagram from a DataFrame of logarithmic ratios.
    """
    fig_bpt = plt.figure(figsize=(8, 7)) # Create the original figure
    ax = fig_bpt.add_subplot(111) # Add a single subplot

    _plot_bpt_on_ax(ax, df_ratios, title) # Call the plotting routine on the new axes
    
    if save:
        plt.savefig('figures/fitting_lines/bpt_diagram_nuclei.pdf')
    plt.show()


