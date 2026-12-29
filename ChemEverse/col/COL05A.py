from math import pi, sqrt, log, exp, sin, cos, asin, acos, atanh, tanh

a = 3  # Gap (nm)
b = 4  # Salt (mM)
c = 20  # Surface potential magnitude (mV)
d = 400  # Radius (nm)
e = 7  # Hamaker constant (zJ)

# Use a symmetric monovalent electrolyte.
f = 0.304/sqrt(b/1000)
print("Debye length (nm)", format(f, ".7g"))

# Compute the prefactor K with water permittivity 6.95 × 10⁻¹⁰ F/m, radius a in metres, surface potential in volts and thermal energy 4.1164 × 10⁻²¹ J. Use gap h and screening length λ in nm in the logarithm.
g = 2*pi*6.95e-10*d*1e-9*(c*0.001)**2*log(1+exp(-a/f))/4.1164e-21
print("Repulsion (thermal units)", format(g, ".7g"))

# Assign attraction a negative sign relative to infinite separation.
h = -e*d/(12*a*4.1164)
print("Attraction (thermal units)", format(h, ".7g"))

# Add at the same gap before locating any barrier.
i = g+h
print("Net energy (thermal units)", format(i, ".7g"))

# Differentiate both terms. R is the repulsive slope magnitude in thermal units per nm. Add the signed attraction divided by gap. Positive force acts toward greater separation.
j = 4.1164*(2*pi*6.95e-10*d*1e-9*(c*0.001)**2/4.1164e-21/(f*(1+exp(a/f)))+h/a)
print("Outward force (pN)", format(j, ".7g"))
