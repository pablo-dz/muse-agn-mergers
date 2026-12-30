# Gaussian emission-line models · tesis.ipynb
# Imports for the extracted definitions
import numpy as np
import pandas as pd
from lmfit import Model

# %% tesis.ipynb · cell 14

# C_KMS and FWHM_TO_SIGMA are assumed to be global constants.
C_KMS = 299792.458 
FWHM_TO_SIGMA = 2 * np.sqrt(2 * np.log(2))  # FWHM ↔ σ conversion (~2.355)
SIGMA_INST_ANG = 2.62/FWHM_TO_SIGMA

lines_dict = {
    "hbeta": 4861.333,
    "oiii_4959": 4958.911,
    "oiii_5007": 5006.843,
    "nii_6548": 6548.05,
    "halpha": 6562.819,
    "nii_6583": 6583.46,
    "sii_6716": 6716.0,
    "sii_6731": 6731.0
}

def guess_amplitudes_from_spectrum(wave, flux, initial_z=0.01):
    """
    Estimate initial amplitudes from the peak of the spectrum near
    each theoretical wavelength after correcting for redshift.
    """
    amplitudes = {}
    # Search window in angstroms (±10 Å is sufficient in most cases)
    window = 10.0 

    for line_name, w_rest in lines_dict.items():
        # Calculate the expected observed wavelength
        w_obs = w_rest * (1 + initial_z)
        
        # Mask the region around the line
        mask = (wave > w_obs - window) & (wave < w_obs + window)
        
        if np.any(mask):
            # The local peak provides a good initial estimate of the amplitude
            # Use max(..., 1.0) to ensure positive values
            amplitudes[line_name] = max(np.nanmax(flux[mask]), 1.0)
        else:
            # Default value if the line is out of range
            amplitudes[line_name] = 10.0
            
    return amplitudes



def gaussian(x, amplitude, center, sigma):
    return amplitude * np.exp(-((x - center) / sigma)**2 / 2)


    
# =========================================================================
# CORE MODEL CLASS
# =========================================================================

class CoreModel:
    
    # 1. Define the composite model using the lmfit Model class
    model = (
        Model(gaussian, prefix='halpha_') + Model(gaussian, prefix='nii_6583_') + 
        Model(gaussian, prefix='nii_6548_') + Model(gaussian, prefix='oiii_5007_') + 
        Model(gaussian, prefix='oiii_4959_') + Model(gaussian, prefix='hbeta_') + 
        Model(gaussian, prefix='sii_6716_') + Model(gaussian, prefix='sii_6731_')
    )

    @classmethod
    def setup_params(cls, wave, flux, initial_z=0.01):
        """
        Initialize the core model parameters with kinematic constraints
        and fixed atomic doublet ratios.
        """
        params = cls.model.make_params()
        amplitudes = guess_amplitudes_from_spectrum(wave, flux, initial_z)
        w = 20
        
        # --- A. DEFINE FREE PARAMETERS ---
        
        # 1. Kinematic reference line [OIII] 5007
        ltemplate = lines_dict['oiii_5007']
        params['oiii_5007_center'].set(value= ltemplate*(1+initial_z))
        params['oiii_5007_sigma'].set(
            value=SIGMA_INST_ANG + 1.0, 
            min=SIGMA_INST_ANG, 
            max=ltemplate * (500 / C_KMS)
        ) 
        
        params['oiii_5007_amplitude'].set(value=amplitudes['oiii_5007'], min=1.0)
    
        # 2. Remaining free reference amplitudes
        params['hbeta_amplitude'].set(value=amplitudes['hbeta'], min=1.0) 
        #params['hbeta_amplitude'].set(value=1000, min=1.0)  

        params['halpha_amplitude'].set(value=amplitudes['halpha'], min=1.0) 
        params['nii_6583_amplitude'].set(value=amplitudes['nii_6583'], min=1.0)  
        params['sii_6716_amplitude'].set(value=amplitudes['sii_6716'], min=1.0)  
        params['sii_6731_amplitude'].set(value=amplitudes['sii_6731'], min=1.0)
        #params['oiii_4959_amplitude'].set(value=amplitudes['oiii_4959'], min=10.0)
        #params['nii_6548_amplitude'].set(value=amplitudes['nii_6548'], min=10.0)
   
        
        # --- B. KINEMATIC CONSTRAINTS (shared sigma) ---
        
        for prefix, wlen in lines_dict.items():
            if prefix != 'oiii_5007': 
                wobs = wlen*(1+initial_z)
                params[prefix + '_sigma'].set(expr=f'oiii_5007_sigma')
                params[prefix + '_center'].set(value=wobs)


        # --- C. FLUX CONSTRAINTS (3:1 ratio only) ---
        params['oiii_4959_amplitude'].set(expr=f'oiii_5007_amplitude / 3.0')
        params['nii_6548_amplitude'].set(expr=f'nii_6583_amplitude /3.0')

        return params

    @classmethod
    def results_to_dataframe(cls, result):
        """Convert the lmfit.MinimizeResult object to a pandas DataFrame."""
        data = [
            {
                'name': name,
                'value': param.value,
                'stderr': param.stderr if param.stderr is not None else np.nan,
                'min': param.min,
                'max': param.max,
                'vary': param.vary,
                'expr': param.expr
            }
            for name, param in result.params.items()
        ]
        df = pd.DataFrame(data)

        # reshape 
        df[['line', 'parameter']] = df['name'].str.rsplit('_', n=1, expand=True)
        df['component'] = 'core'
        df = df[['component', 'line', 'parameter', 'value', 'stderr']]
        
        df_val = df.pivot_table(
            index=['component', 'line'],
            columns='parameter',
            values='value'
        )
        
        # Pivot errors
        df_err = df.pivot_table(
            index=['component', 'line'],
            columns='parameter',
            values='stderr'
        )
        
        df_err = df_err.add_suffix('_err')
        
        # Merge both tables
        df_final = pd.concat([df_val, df_err], axis=1).reset_index()
        
        # Optional column order
        wanted_cols = [
            'component', 'line',
            'amplitude', 'amplitude_err',
            'center', 'center_err',
            'sigma', 'sigma_err'
        ]
        df_final = df_final.reindex(columns=wanted_cols)
        df_final["flux"] = df_final["amplitude"] * df_final["sigma"] * np.sqrt(2*np.pi)

        df_final["flux_err"] = np.sqrt(
            (df_final["sigma"] * np.sqrt(2*np.pi) * df_final["amplitude_err"])**2 +
            (df_final["amplitude"] * np.sqrt(2*np.pi) * df_final["sigma_err"])**2
        )
        
        return df_final



class CoreWingModel(CoreModel):
    
    wing_model = (Model(gaussian, prefix='oiii_5007_w_') + Model(gaussian, prefix='oiii_4959_w_') + 
                 Model(gaussian, prefix='halpha_w_') + Model(gaussian, prefix='nii_6583_w_') + 
                 Model(gaussian, prefix='nii_6548_w_') + Model(gaussian, prefix='hbeta_w_') + 
                 Model(gaussian, prefix='sii_6716_w_') + Model(gaussian, prefix='sii_6731_w_')
    )
    
    model = CoreModel.model + wing_model 


    @classmethod
    def setup_params(cls, wave, flux, initial_z=0.01):
        ltemplate = lines_dict['oiii_5007']
        
        params = cls.model.make_params() 
        core_params_template = CoreModel.setup_params(wave, flux, initial_z=initial_z)
        for name, param in core_params_template.items():
             params[name].set(
                 value=param.value,
                 min=param.min,
                 max=param.max,
                 vary=param.vary,
                 expr=param.expr
             )
        
        amplitudes = guess_amplitudes_from_spectrum(wave, flux, initial_z=initial_z)
        delta_v = +200  # km/s
        delta_lambda = ltemplate * delta_v / C_KMS
        
        # DEFINE FREE WING PARAMETERS (M2)
        params['oiii_5007_w_center'].set(value=ltemplate * (1 + initial_z) - delta_lambda) # Initialize with a blueshift (outflow)
        params['oiii_5007_w_sigma'].set(
            value=params['oiii_5007_sigma'].value + 2.0, 
            min=params['oiii_5007_sigma'].value * 2.5,   
            max=ltemplate * (1000 / C_KMS)               
        )
        params['oiii_5007_w_amplitude'].set(value=amplitudes['oiii_5007']*0.4, min=0.0) 
        # Remaining free wing amplitudes
        params['halpha_w_amplitude'].set(value=amplitudes['halpha']*0.4, min=0.0) 
        params['nii_6583_w_amplitude'].set(value=amplitudes['nii_6583']*0.4, min=0.0) 
        params['hbeta_w_amplitude'].set(value=amplitudes['hbeta']*0.4, min=0.0)
        params['sii_6716_w_amplitude'].set(value=amplitudes['sii_6716']*0.4, min=0.0)  
        params['sii_6731_w_amplitude'].set(value=amplitudes['sii_6731']*0.4, min=0.0)      

        #  WING CONSTRAINTS 

        for line, wlen in lines_dict.items():
            prefix_w = f'{line}_w' # Wing prefix (e.g. halpha_w)

            if line != 'oiii_5007':
                # Sigma constraint 
                params[f'{prefix_w}_sigma'].set(expr='oiii_5007_w_sigma') 
                # Center constraint
                delta_lambda = wlen * delta_v / C_KMS
                params[f'{prefix_w}_center'].set(value=wlen * (1 + initial_z) - delta_lambda)
        
        # Wing flux constraints (3:1 ratio)

        params['oiii_4959_w_amplitude'].set(expr='oiii_5007_w_amplitude / 3.0')
        params['nii_6548_w_amplitude'].set(expr='nii_6583_w_amplitude / 3.0')

        return params
        
    @classmethod
    def results_to_dataframe(cls, result):
        data = [
            {
                'name': name,
                'value': param.value,
                'stderr': param.stderr if param.stderr is not None else np.nan,
                'min': param.min,
                'max': param.max,
                'vary': param.vary,
                'expr': param.expr
            }
            for name, param in result.params.items()
        ]
        df = pd.DataFrame(data)
               
        df[['line_component', 'parameter']] = df['name'].str.rsplit('_', n=1, expand=True)
        df['component'] = np.where(df['line_component'].str.endswith('_w'), 'wing', 'core')
        df['line'] = df['line_component'].str.replace('_w', '')
        
        df_final = df[['component', 'line', 'parameter', 'value', 'stderr']]
        
        # Pivot values
        df_val = df.pivot_table(
            index=['component', 'line'],
            columns='parameter',
            values='value'
        )
    
        # Pivot errors
        df_err = df.pivot_table(
            index=['component', 'line'],
            columns='parameter',
            values='stderr'
        )
    
        # Rename error columns
        df_err = df_err.add_suffix('_err')
    
        # Merge both tables
        df_final = pd.concat([df_val, df_err], axis=1).reset_index()
    
        # Order columns if present
        ordered_cols = [
            'component', 'line',
            'amplitude', 'amplitude_err',
            'center', 'center_err',
            'sigma', 'sigma_err'
        ]
    
        df_final = df_final.reindex(columns=ordered_cols)
        
        df_final["flux"] = df_final["amplitude"] * df_final["sigma"] * np.sqrt(2*np.pi)

        df_final["flux_err"] = np.sqrt(
            (df_final["sigma"] * np.sqrt(2*np.pi) * df_final["amplitude_err"])**2 +
            (df_final["amplitude"] * np.sqrt(2*np.pi) * df_final["sigma_err"])**2
        )   
        return df_final


class CoreBroadModel(CoreModel):
    
    broad_model = (
                 Model(gaussian, prefix='halpha_b_') + Model(gaussian, prefix='hbeta_b_'))
    
    model = CoreModel.model + broad_model 


    @classmethod
    def setup_params(cls, wave, flux, initial_z=0.01):
        ltemplate = lines_dict['oiii_5007']
        
        params = cls.model.make_params() 
        core_params_template = CoreModel.setup_params(wave, flux, initial_z=initial_z)
        for name, param in core_params_template.items():
             params[name].set(
                 value=param.value,
                 min=param.min,
                 max=param.max,
                 vary=param.vary,
                 expr=param.expr
             )
 
        
        amplitudes = guess_amplitudes_from_spectrum(wave, flux, initial_z=initial_z)

        for line, wlen in lines_dict.items():
            prefix_b= f'{line}_b' # Broad component prefix (e.g. halpha_b)
            
            if line == 'halpha' or line == 'hbeta':
                
                # Free sigma
                params[f'{prefix_b}_sigma'].set(value=25.0, min=wlen * (1000 / C_KMS), max=wlen * (10000 / C_KMS)) 
                # Free center
                params[f'{prefix_b}_center'].set(value= wlen * (1 + initial_z))
                # Free amplitude
                params[f'{prefix_b}_amplitude'].set(value=amplitudes[line]*0.25, min=0.0) 

        return params
        
    @classmethod
    def results_to_dataframe(cls, result):
        data = [
            {
                'name': name,
                'value': param.value,
                'stderr': param.stderr if param.stderr is not None else np.nan,
                'min': param.min,
                'max': param.max,
                'vary': param.vary,
                'expr': param.expr
            }
            for name, param in result.params.items()
        ]
        df = pd.DataFrame(data)
               
        df[['line_component', 'parameter']] = df['name'].str.rsplit('_', n=1, expand=True)
        df['component'] = np.where(df['line_component'].str.endswith('_b'), 'broad', 'core')
        df['line'] = df['line_component'].str.replace('_b', '')
        
        df_final = df[['component', 'line', 'parameter', 'value', 'stderr']]
        
        # Pivot values
        df_val = df.pivot_table(
            index=['component', 'line'],
            columns='parameter',
            values='value'
        )
    
        # Pivot errors
        df_err = df.pivot_table(
            index=['component', 'line'],
            columns='parameter',
            values='stderr'
        )
    
        # Rename error columns
        df_err = df_err.add_suffix('_err')
    
        # Merge both tables
        df_final = pd.concat([df_val, df_err], axis=1).reset_index()
    
        # Order columns if present
        ordered_cols = [
            'component', 'line',
            'amplitude', 'amplitude_err',
            'center', 'center_err',
            'sigma', 'sigma_err'
        ]
    
        df_final = df_final.reindex(columns=ordered_cols)
        
        df_final["flux"] = df_final["amplitude"] * df_final["sigma"] * np.sqrt(2*np.pi)

        df_final["flux_err"] = np.sqrt(
            (df_final["sigma"] * np.sqrt(2*np.pi) * df_final["amplitude_err"])**2 +
            (df_final["amplitude"] * np.sqrt(2*np.pi) * df_final["sigma_err"])**2
        )    
        return df_final


class CoreBroadHaModel(CoreModel):
    """
    Model for Sy 1.9 galaxies.
    - Narrow component (core) for all lines
    - Broad component ONLY for Halpha
    """

    broad_model = Model(gaussian, prefix='halpha_b_')

    model = CoreModel.model + broad_model

    @classmethod
    def setup_params(cls, wave, flux, initial_z=0.01):
        ltemplate = lines_dict['halpha']

        params = cls.model.make_params()

        # --- Copy the core settings ---
        core_params_template = CoreModel.setup_params(
            wave, flux, initial_z=initial_z
        )
        for name, param in core_params_template.items():
            params[name].set(
                value=param.value,
                min=param.min,
                max=param.max,
                vary=param.vary,
                expr=param.expr
            )

        amplitudes = guess_amplitudes_from_spectrum(
            wave, flux, initial_z=initial_z
        )

        # --- Broad component ONLY for Halpha ---
        params['halpha_b_center'].set(
            value=ltemplate * (1 + initial_z)
        )

        params['halpha_b_sigma'].set(
            value=25.0,                                # initial value ~1200 km/s
            min=ltemplate * (1000 / C_KMS),            # 1000 km/s
            max=ltemplate * (10000 / C_KMS)            # 10000 km/s
        )

        params['halpha_b_amplitude'].set(
            value=amplitudes['halpha'] * 0.3,
            min=0.0
        )

        return params

    @classmethod
    def results_to_dataframe(cls, result):
        data = [
            {
                'name': name,
                'value': param.value,
                'stderr': param.stderr if param.stderr is not None else np.nan,
                'min': param.min,
                'max': param.max,
                'vary': param.vary,
                'expr': param.expr
            }
            for name, param in result.params.items()
        ]
        df = pd.DataFrame(data)

        df[['line_component', 'parameter']] = (
            df['name'].str.rsplit('_', n=1, expand=True)
        )

        df['component'] = np.where(
            df['line_component'].str.endswith('_b'),
            'broad',
            'core'
        )

        df['line'] = df['line_component'].str.replace('_b', '')

        df_final = df[['component', 'line', 'parameter', 'value', 'stderr']]

        # Pivot values
        df_val = df_final.pivot_table(
            index=['component', 'line'],
            columns='parameter',
            values='value'
        )

        # Pivot errors
        df_err = df_final.pivot_table(
            index=['component', 'line'],
            columns='parameter',
            values='stderr'
        ).add_suffix('_err')

        df_final = pd.concat([df_val, df_err], axis=1).reset_index()

        ordered_cols = [
            'component', 'line',
            'amplitude', 'amplitude_err',
            'center', 'center_err',
            'sigma', 'sigma_err'
        ]

        df_final = df_final.reindex(columns=ordered_cols)

        df_final["flux"] = (
            df_final["amplitude"] *
            df_final["sigma"] *
            np.sqrt(2 * np.pi)
        )

        df_final["flux_err"] = np.sqrt(
            (df_final["sigma"] * np.sqrt(2*np.pi) * df_final["amplitude_err"])**2 +
            (df_final["amplitude"] * np.sqrt(2*np.pi) * df_final["sigma_err"])**2
        )

        return df_final




