from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 10  # Right molality (mmol/kg)
B2 = 1  # Left molality (mmol/kg)
B3 = 0.8  # Coefficient ratio R/L (1)
B4 = 300  # Temperature (K)
B5 = B1 / B2  # Molality ratio
B6 = B3 * B5  # Activity ratio
B7 = log(B6)  # Log activity ratio
B8 = 8.314462618 * B4 * B7  # Chemical work (J/mol)
B9 = -1000 * 8.314462618 * B4 * log(B5) / 96485.33212  # Concentration-only voltage (mV)
B10 = -1000 * 8.314462618 * B4 * log(B3) / 96485.33212  # Activity correction (mV)
B11 = -1000 * B8 / 96485.33212  # Equilibrium voltage (mV)

print('Molality ratio = ', format(B5, '.8g'), sep='')
print('Activity ratio = ', format(B6, '.8g'), sep='')
print('Log activity ratio = ', format(B7, '.8g'), sep='')
print('Chemical work (J/mol) = ', format(B8, '.8g'), sep='')
print('Concentration-only voltage (mV) = ', format(B9, '.8g'), sep='')
print('Activity correction (mV) = ', format(B10, '.8g'), sep='')
print('Equilibrium voltage (mV) = ', format(B11, '.8g'), sep='')
