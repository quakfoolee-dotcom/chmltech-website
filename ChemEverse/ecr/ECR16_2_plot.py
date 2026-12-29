from math import log, log10, exp, sqrt

# B labels match the Excel cells. Use the stated input units.
B1 = 250  # Current (A)
B2 = 100  # Series cells
B3 = 1.75  # Cell voltage (V)
B4 = 96  # Faradaic yield (%)
B5 = 95  # Rectifier efficiency (%)
B6 = 5  # Auxiliary power (kW)
B7 = 99  # Collection recovery (%)
B8 = B1 * B2 * 3600 / 192970  # Ideal hydrogen (mol/h)
B9 = B8 * B4 / 100  # Hydrogen formed (mol/h)
B10 = B9 * 2.016 / 1000  # Mass formed (kg/h)
B11 = B10 * B7 / 100  # Mass delivered (kg/h)
B12 = B1 * B2 * B3 / 1000  # DC power (kW)
B13 = B12 * 100 / B5 + B6  # AC power (kW)
B14 = B13 / B11  # Specific electricity (kWh/kg)

print('Ideal hydrogen (mol/h) = ', format(B8, '.8g'), sep='')
print('Hydrogen formed (mol/h) = ', format(B9, '.8g'), sep='')
print('Mass formed (kg/h) = ', format(B10, '.8g'), sep='')
print('Mass delivered (kg/h) = ', format(B11, '.8g'), sep='')
print('DC power (kW) = ', format(B12, '.8g'), sep='')
print('AC power (kW) = ', format(B13, '.8g'), sep='')
print('Specific electricity (kWh/kg) = ', format(B14, '.8g'), sep='')

def response(B1):
    B8 = B1 * B2 * 3600 / 192970
    B9 = B8 * B4 / 100
    B10 = B9 * 2.016 / 1000
    B11 = B10 * B7 / 100
    B12 = B1 * B2 * B3 / 1000
    B13 = B12 * 100 / B5 + B6
    B14 = B13 / B11
    return B14
xs = [100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330, 340, 350, 360, 370, 380, 390, 400, 410, 420, 430, 440, 450, 460, 470, 480, 490, 500, 510, 520, 530, 540, 550, 560, 570, 580, 590, 600, 610, 620, 630, 640, 650, 660, 670, 680, 690, 700, 710, 720, 730, 740, 750, 760, 770, 780, 790, 800, 810, 820, 830, 840, 850, 860, 870, 880, 890, 900, 910, 920, 930, 940, 950, 960, 970, 980, 990, 1000]
ys = [response(z) for z in xs]
import matplotlib.pyplot as plt
plt.plot(xs, ys, color='#174BBC')
plt.scatter([B1], [response(B1)], color='#BC4B18')
plt.xlabel('Current (A)')
plt.ylabel('Specific electricity (kWh/kg)')
plt.tight_layout()
plt.show()
