# NAN13 · Electron and probe microscopy
# Synthetic teaching cases. Input and output units appear below.
from math import exp, log, log10, sqrt, pi, isfinite

def solve(radius, height, width, pitch):
    if not 10 <= radius <= 60:
        raise ValueError('AFM apex radius (nm) must be in [10, 60]')
    if not 0.5 <= height <= 8:
        raise ValueError('Ideal ridge height (nm) must be in [0.5, 8]')
    if not 20 <= width <= 300:
        raise ValueError('True ridge width (nm) must be in [20, 300]')
    if not 0.5 <= pitch <= 5:
        raise ValueError('Sample pitch (nm) must be in [0.5, 5]')
    extension = sqrt(2*radius*height-height**2)  # Extension per side (nm)
    broad = 2*extension  # Total broadening (nm)
    app = width+broad  # Apparent footprint width (nm)
    bias = 100*broad/width  # Width bias (%)
    pixels = app/pitch  # Width (pixel intervals)
    return {
        'Extension per side (nm)': extension,
        'Total broadening (nm)': broad,
        'Apparent footprint width (nm)': app,
        'Width bias (%)': bias,
        'Width (pixel intervals)': pixels,
    }

def model(radius, height, width, pitch):
    # Ordered outputs for numerical sweeps
    return tuple(solve(radius, height, width, pitch).values())

# radius: AFM apex radius (nm) [10, 60]
# height: Ideal ridge height (nm) [0.5, 8]
# width: True ridge width (nm) [20, 300]
# pitch: Sample pitch (nm) [0.5, 5]
CASE_A = [20, 4, 50, 1]
CASE_B = [40, 4, 50, 1]
CASE_C = [10, 4, 50, 1]

if __name__ == '__main__':
    for name, case in zip('ABC', [CASE_A, CASE_B, CASE_C]):
        print('Example', name)
        for label, value in solve(*case).items():
            print(f'{label}: {value:.9g}')
