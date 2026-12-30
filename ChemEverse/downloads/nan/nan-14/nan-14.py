# NAN14 · Structural and chemical characterization by diffraction and spectroscopy
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(obs, inst, shape, wave):
    if not 0.3 <= obs <= 2:
        raise ValueError('Observed FWHM in 2θ (deg) must be in [0.3, 2]')
    if not 0.05 <= inst <= 0.25:
        raise ValueError('Instrument FWHM in 2θ (deg) must be in [0.05, 0.25]')
    if not 0.8 <= shape <= 1.1:
        raise ValueError('Shape factor (1) must be in [0.8, 1.1]')
    if not 0.12 <= wave <= 0.18:
        raise ValueError('X-ray wavelength (nm) must be in [0.12, 0.18]')
    bcorr = sqrt(obs**2-inst**2)  # Corrected FWHM (deg)
    brad = bcorr*pi/180  # Corrected FWHM (rad)
    length = shape*wave/(brad*.9743700648)  # Coherent domain estimate (nm)
    lraw = shape*wave/((obs*pi/180)*.9743700648)  # Uncorrected estimate (nm)
    spacing = wave/(2*.2249510543)  # Bragg spacing (nm)
    return {
        'Corrected FWHM (deg)': bcorr,
        'Corrected FWHM (rad)': brad,
        'Coherent domain estimate (nm)': length,
        'Uncorrected estimate (nm)': lraw,
        'Bragg spacing (nm)': spacing,
    }

def model(obs, inst, shape, wave):
    # Ordered outputs for numerical sweeps
    return tuple(solve(obs, inst, shape, wave).values())

# obs: Observed FWHM in 2θ (deg) [0.3, 2]
# inst: Instrument FWHM in 2θ (deg) [0.05, 0.25]
# shape: Shape factor (1) [0.8, 1.1]
# wave: X-ray wavelength (nm) [0.12, 0.18]
CASE_A = [0.6, 0.15, 0.9, 0.154]
CASE_B = [0.35, 0.25, 0.9, 0.154]
CASE_C = [0.3, 0.25, 0.9, 0.154]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
