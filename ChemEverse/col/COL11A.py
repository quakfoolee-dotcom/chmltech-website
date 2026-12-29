from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 10  # Age (ms)
b = 0.5  # Monomer (mM)
c = 4  # Diffusivity (10⁻¹⁰ m²/s)
d = 3  # Saturation (µmol/m²)

# Integrate perfect-sink flux with millimolar numerically equal to mol per cubic metre.
e = 2*b*sqrt(c*1e-10*a/1000/pi)*1e6
print("Delivered (µmol/m²)", format(e, ".7g"))

# Stop filling at the stated capacity.
f = min(1,e/d)
print("Coverage (-)", format(f, ".7g"))

# Interpolate between the two assumed limiting tensions.
g = 72-40*f
print("Tension (mN/m)", format(g, ".7g"))

# Invert the uncapped delivery law.
h = 1000*pi*(d*1e-6/(2*b))**2/(c*1e-10)
print("Earliest fill (ms)", format(h, ".7g"))
