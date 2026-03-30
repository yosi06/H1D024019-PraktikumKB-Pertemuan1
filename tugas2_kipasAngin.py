# Import library
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Variabel input
suhu = ctrl.Antecedent(np.arange(0, 41), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101), 'kelembapan')

# Variabel output
kipas = ctrl.Consequent(np.arange(0, 101), 'kipas')

# Himpunan fuzzy suhu
suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['Sedang'] = fuzz.trimf(suhu.universe, [10, 20, 30])
suhu['Panas'] = fuzz.trimf(suhu.universe, [20, 40, 40])

# Himpunan fuzzy kelembapan
kelembapan['Kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['Normal'] = fuzz.trimf(kelembapan.universe, [25, 50, 75])
kelembapan['Lembap'] = fuzz.trimf(kelembapan.universe, [50, 100, 100])

# Membership fuzzy kecepatan kipas
kipas['Lambat'] = fuzz.trimf(kipas.universe, [0, 0, 40])
kipas['Sedang'] = fuzz.trimf(kipas.universe, [20, 50, 80])
kipas['Cepat'] = fuzz.trimf(kipas.universe, [60, 100, 100])

# Aturan fuzzy
aturan1 = ctrl.Rule(suhu['Dingin'] & kelembapan['Kering'], kipas['Lambat'])
aturan2 = ctrl.Rule(suhu['Sedang'] | kelembapan['Normal'], kipas['Sedang'])
aturan3 = ctrl.Rule(suhu['Panas'] | kelembapan['Lembap'], kipas['Cepat'])

# Membuat sistem fuzzy
engine = ctrl.ControlSystem([aturan1, aturan2, aturan3])
system = ctrl.ControlSystemSimulation(engine)

# Input nilai
system.input['suhu'] = 30
system.input['kelembapan'] = 70

# Proses fuzzy
system.compute()

# Output hasil
print("Kecepatan kipas:", system.output['kipas'])

# Visualisasi
suhu.view()
kelembapan.view()
kipas.view(sim=system)

plt.show()