import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# zmienne wejsciowe (pancerz, przebicie, kat)
armor = ctrl.Antecedent(np.arange(10, 301, 1), 'armor_thickness')
penetration = ctrl.Antecedent(np.arange(10, 301, 1), 'penetration')
angle = ctrl.Antecedent(np.arange(0, 91, 1), 'impact_angle')

# zmienne wyjsciowe (szansa na przebicie)
penetration_chance = ctrl.Consequent(np.arange(0, 101, 1), 'penetration_chance')

# funckje przynaleznosci do zmiennej wej pancerz
armor['THIN'] = fuzz.trapmf(armor.universe, [10, 10, 40, 80])
armor['MEDIUM'] = fuzz.trimf(armor.universe, [60, 150, 190])
armor['THICK'] = fuzz.trapmf(armor.universe, [160, 200, 300, 300])

# funckje przynaleznosci do zmiennej wej przebicie
penetration['LOW'] = fuzz.trapmf(penetration.universe, [0, 0, 50, 120])
penetration['MEDIUM'] = fuzz.trimf(penetration.universe, [90, 170, 260])
penetration['HIGH'] = fuzz.trapmf(penetration.universe, [220, 300, 400, 400])

# funckje przynaleznosci do zmiennej wej kat
angle['FLAT'] = fuzz.trapmf(angle.universe, [0, 0, 10, 25])
angle['MEDIUM'] = fuzz.trimf(angle.universe, [15, 35, 55])
angle['STEEP'] = fuzz.trapmf(angle.universe, [45, 65, 90, 90])

# funckje przynaleznosci do zmiennej wyj
penetration_chance['LOW'] = fuzz.trapmf(penetration_chance.universe, [0, 0, 15, 40])
penetration_chance['MEDIUM'] = fuzz.trimf(penetration_chance.universe, [30, 50, 70])
penetration_chance['HIGH'] = fuzz.trapmf(penetration_chance.universe, [60, 80, 100, 100])

# reguly rozmyte
rule1 = ctrl.Rule(penetration['HIGH'] & armor['THIN'] & angle['FLAT'], penetration_chance['HIGH'])
rule2 = ctrl.Rule(penetration['HIGH'] & armor['THIN'] & angle['MEDIUM'], penetration_chance['HIGH'])
rule3 = ctrl.Rule(penetration['HIGH'] & armor['THIN'] & angle['STEEP'], penetration_chance['HIGH'])

rule4 = ctrl.Rule(penetration['HIGH'] & armor['MEDIUM'] & angle['FLAT'], penetration_chance['HIGH'])
rule5 = ctrl.Rule(penetration['HIGH'] & armor['MEDIUM'] & angle['MEDIUM'], penetration_chance['HIGH'])
rule6 = ctrl.Rule(penetration['HIGH'] & armor['MEDIUM'] & angle['STEEP'], penetration_chance['MEDIUM'])

rule7 = ctrl.Rule(penetration['HIGH'] & armor['THICK'] & angle['FLAT'], penetration_chance['HIGH'])
rule8 = ctrl.Rule(penetration['HIGH'] & armor['THICK'] & angle['MEDIUM'], penetration_chance['LOW'])
rule9 = ctrl.Rule(penetration['HIGH'] & armor['THICK'] & angle['STEEP'], penetration_chance['LOW'])

rule10 = ctrl.Rule(penetration['MEDIUM'] & armor['THIN'] & angle['FLAT'], penetration_chance['HIGH'])
rule11 = ctrl.Rule(penetration['MEDIUM'] & armor['THIN'] & angle['MEDIUM'], penetration_chance['HIGH'])
rule12 = ctrl.Rule(penetration['MEDIUM'] & armor['THIN'] & angle['STEEP'], penetration_chance['MEDIUM'])

rule13 = ctrl.Rule(penetration['MEDIUM'] & armor['MEDIUM'] & angle['FLAT'], penetration_chance['HIGH'])
rule14 = ctrl.Rule(penetration['MEDIUM'] & armor['MEDIUM'] & angle['MEDIUM'], penetration_chance['MEDIUM'])
rule15 = ctrl.Rule(penetration['MEDIUM'] & armor['MEDIUM'] & angle['STEEP'], penetration_chance['LOW'])

rule16 = ctrl.Rule(penetration['MEDIUM'] & armor['THICK'] & angle['FLAT'], penetration_chance['MEDIUM'])
rule17 = ctrl.Rule(penetration['MEDIUM'] & armor['THICK'] & angle['MEDIUM'], penetration_chance['LOW'])
rule18 = ctrl.Rule(penetration['MEDIUM'] & armor['THICK'] & angle['STEEP'], penetration_chance['LOW'])

rule19 = ctrl.Rule(penetration['LOW'] & armor['THIN'] & angle['FLAT'], penetration_chance['HIGH'])
rule20 = ctrl.Rule(penetration['LOW'] & armor['THIN'] & angle['MEDIUM'], penetration_chance['HIGH'])
rule21 = ctrl.Rule(penetration['LOW'] & armor['THIN'] & angle['STEEP'], penetration_chance['MEDIUM'])

rule22 = ctrl.Rule(penetration['LOW'] & armor['MEDIUM'] & angle['FLAT'], penetration_chance['HIGH'])
rule23 = ctrl.Rule(penetration['LOW'] & armor['MEDIUM'] & angle['MEDIUM'], penetration_chance['MEDIUM'])
rule24 = ctrl.Rule(penetration['LOW'] & armor['MEDIUM'] & angle['STEEP'], penetration_chance['LOW'])

rule25 = ctrl.Rule(penetration['LOW'] & armor['THICK'] & angle['FLAT'], penetration_chance['MEDIUM'])
rule26 = ctrl.Rule(penetration['LOW'] & armor['THICK'] & angle['MEDIUM'], penetration_chance['LOW'])
rule27 = ctrl.Rule(penetration['LOW'] & armor['THICK'] & angle['STEEP'], penetration_chance['LOW'])

# sterownik rozmyty (sklada sie z regul)
penetration_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8,
                                      rule9, rule10, rule11, rule12, rule13, rule14, rule15, rule16,
                                       rule17, rule18, rule19, rule20, rule21, rule22, rule23, rule24, rule25,
                                       rule26, rule27])

# funkcja do obliczania szansy na przebicie
def compute_penetration_chance(armor_value, penetration_value, angle_value):
    # symulacja dzialania sterownika
    sim = ctrl.ControlSystemSimulation(penetration_ctrl)
    sim.input['armor_thickness'] = armor_value
    sim.input['penetration'] = penetration_value
    sim.input['impact_angle'] = angle_value
    sim.compute()
    return sim


print("symulator szansy przebicia pancerza")
try:
    armor_value = float(input("podaj grubosc pancerza: (10 mm) "))
    penetration_value = float(input("podaj wartosc przebicia: (30 mm) "))
    angle_value = float(input("podaj kat uderzenia (0 = prostopadle czyli najwieksze) "))

    simulation = compute_penetration_chance(armor_value, penetration_value, angle_value)
    chance = simulation.output['penetration_chance']
    print(f"wyliczona szansa przebicia: {chance:.2f}%")

    armor.view(sim=simulation)
    penetration.view(sim=simulation)
    angle.view(sim=simulation)
    penetration_chance.view(sim=simulation)
    plt.show()

except Exception as e:
    print("blad:", e)
