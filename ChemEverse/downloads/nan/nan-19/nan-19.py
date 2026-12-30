# NAN19 · Digital twins, uncertainty and model-based decisions
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(yc, tm, obs, sd):
    if not 0.15 <= yc <= 0.85:
        raise ValueError('Calibration removal fraction (1) must be in [0.15, 0.85]')
    if not 0.2 <= tm <= 7:
        raise ValueError('Independent observation time (h) must be in [0.2, 7]')
    if not 0.01 <= obs <= 0.99:
        raise ValueError('Measured removal fraction (1) must be in [0.01, 0.99]')
    if not 0.005 <= sd <= 0.1:
        raise ValueError('Assay standard deviation (1) must be in [0.005, 0.1]')
    kr = -log(1-yc)/2  # Apparent removal coefficient (h⁻¹)
    yp = 1-exp(-kr*tm)  # Predicted removed fraction (1)
    jac = (tm/2)*(1-yc)**(tm/2-1)  # Calibration sensitivity (1)
    unc = sqrt(sd**2+(jac*sd)**2)  # Discrepancy standard deviation (1)
    res = abs(obs-yp)/unc  # Absolute standardized discrepancy (1)
    return {
        'Apparent removal coefficient (h⁻¹)': kr,
        'Predicted removed fraction (1)': yp,
        'Calibration sensitivity (1)': jac,
        'Discrepancy standard deviation (1)': unc,
        'Absolute standardized discrepancy (1)': res,
    }

def model(yc, tm, obs, sd):
    # Ordered outputs for numerical sweeps
    return tuple(solve(yc, tm, obs, sd).values())

# yc: Calibration removal fraction (1) [0.15, 0.85]
# tm: Independent observation time (h) [0.2, 7]
# obs: Measured removal fraction (1) [0.01, 0.99]
# sd: Assay standard deviation (1) [0.005, 0.1]
CASE_A = [0.6, 4, 0.82, 0.025]
CASE_B = [0.6, 4, 0.65, 0.025]
CASE_C = [0.6, 4, 0.65, 0.1]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
