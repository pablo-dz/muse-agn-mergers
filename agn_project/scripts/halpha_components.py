# Hα fit components · tesis.ipynb
# Imports for the extracted definitions
import numpy as np

# %% tesis.ipynb · cell 127

def evaluate_halpha_components(lam, halpha_fits):
    """
    Evaluate the Hα components (core, broad, wing) using the fitted parameters.

    Parameters
    ----------
    lam : array
        Wavelengths (Å).
    halpha_fits : DataFrame
        Contains the columns ['line', 'component', 'amplitude', 'center', 'sigma'].

    Returns
    -------
    dict
        Arrays evaluated for each component {'core': ..., 'broad': ..., 'wing': ...}
    """
    comps = ['core', 'broad', 'wing']
    out = {c: np.zeros_like(lam) for c in comps}

    for _, row in halpha_fits.iterrows():
        comp = row['component'].lower()
        if comp in comps:
            A = row['amplitude']
            mu = row['center']
            sigma = row['sigma']
            out[comp] += A * np.exp(-0.5 * ((lam - mu)/sigma)**2)

    return out


