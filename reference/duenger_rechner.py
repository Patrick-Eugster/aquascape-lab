class Duenger:
    def __init__(self, name, angabe_ml, angabe_liter, naehrstoffe):
        """
        Legt eine neue Düngerflasche an.
        :param name: Name des Düngers (z.B. 'Masterline Macro')
        :param angabe_ml: Die ml-Menge laut Herstellerangabe (z.B. 1)
        :param angabe_liter: Die Liter-Menge laut Herstellerangabe (z.B. 30)
        :param naehrstoffe: Dictionary mit den Werten (z.B. {'NO3': 1.20, 'PO4': 0.20, 'K': 1.60})
        """
        self.name = name
        self.angabe_ml = angabe_ml
        self.angabe_liter = angabe_liter
        self.naehrstoffe = naehrstoffe

    def berechne_mg_l(self, mein_becken_liter, meine_dosis_ml):
        """Berechnet, wie viel mg/l (ppm) durch die Zugabe ins eigene Becken kommen."""
        ergebnis = {}
        for stoff, angabe_ppm in self.naehrstoffe.items():
            # 1. Berechne wie viel mg purer Nährstoff in 1 ml Dünger stecken
            mg_pro_ml = (angabe_ppm * self.angabe_liter) / self.angabe_ml
            # 2. Berechne wie viel mg durch die Dosis insgesamt ins Becken kommen
            gesamt_mg_hinzugefuegt = mg_pro_ml * meine_dosis_ml
            # 3. Teile es durch das eigene Beckenvolumen
            mein_ppm = gesamt_mg_hinzugefuegt / mein_becken_liter
            ergebnis[stoff] = round(mein_ppm, 3)
        return ergebnis

    def berechne_benoetigte_ml(self, mein_becken_liter, ziel_stoff, ziel_ppm):
        """Berechnet, wie viel ml man zugeben muss, um einen bestimmten Zielwert zu erreichen."""
        if ziel_stoff not in self.naehrstoffe:
            return f"Fehler: Stoff {ziel_stoff} ist in {self.name} nicht enthalten!"
        
        angabe_ppm = self.naehrstoffe[ziel_stoff]
        mg_pro_ml = (angabe_ppm * self.angabe_liter) / self.angabe_ml
        gesamt_mg_benoetigt = ziel_ppm * mein_becken_liter
        
        ml_benoetigt = gesamt_mg_benoetigt / mg_pro_ml
        return round(ml_benoetigt, 2)

    def berechne_k_pro_nitrat(self):
        """Berechnet das Verhältnis von Kalium zu Nitrat (Wie viel K kommt pro 1 mg/l NO3 mit)."""
        if 'NO3' in self.naehrstoffe and 'K' in self.naehrstoffe:
            if self.naehrstoffe['NO3'] > 0:
                return round(self.naehrstoffe['K'] / self.naehrstoffe['NO3'], 3)
        return None

# ==========================================
# ANWENDUNG DES SKRIPTS
# ==========================================

# 1. Dein Beckenvolumen
MEIN_BECKEN = 125 # in Litern

# 2. Dünger-Flaschen einmalig definieren
masterline_macro = Duenger(
    name="Masterline Macro",
    angabe_ml=1, 
    angabe_liter=30, 
    naehrstoffe={'NO3': 1.20, 'PO4': 0.20, 'K': 1.60, 'Mg': 0.12}
)

easy_life_nitro = Duenger(
    name="Easy Life Nitro",
    angabe_ml=10, 
    angabe_liter=500, 
    naehrstoffe={'NO3': 2.00, 'K': 1.3} 
)

easy_life_phoso = Duenger(
    name="Easy Life Phosphate",
    angabe_ml=10, 
    angabe_liter=500, 
    naehrstoffe={'PO4': 0.1} 
)

duenger_liste = [masterline_macro, easy_life_nitro, easy_life_phoso]

print(f"--- BERECHNUNGEN FÜR {MEIN_BECKEN} LITER AQUARIUM ---\n")

print("=== TEIL 1: EFFEKT VON 1 ML AUF DEIN BECKEN ===")
for d in duenger_liste:
    werte_1ml = d.berechne_mg_l(MEIN_BECKEN, 1.0)
    print(f"{d.name} (1 ml gibt ins Becken):")
    for stoff, wert in werte_1ml.items():
        print(f"  - {stoff}: {wert} mg/l")
    print()

print("=== TEIL 2: VERHÄLTNIS - KALIUM PRO 1 MG/L NITRAT ===")
for d in duenger_liste:
    k_faktor = d.berechne_k_pro_nitrat()
    if k_faktor is not None:
        print(f"- {d.name}: Erzeugt pro 1 mg/l NO3 gleichzeitig {k_faktor} mg/l Kalium (K).")
    else:
        print(f"- {d.name}: Kann kein K/NO3 Verhältnis berechnen (Stoff fehlt).")
print("\n-------------------------------------------------\n")

print("=== TEIL 3: DOSIERUNGSEMPFEHLUNG ===")
# Deine Ziele für dein Low-Nitrate / Rotala Setup:
ziel_no3 = 2.0  # Zielwert Nitrat pro Dosierung in mg/l
ziel_po4 = 0.1  # Zielwert Phosphat pro Dosierung in mg/l

ml_nitrat_duenger = easy_life_nitro.berechne_benoetigte_ml(MEIN_BECKEN, 'NO3', ziel_no3)
ml_phosphat_duenger = easy_life_phoso.berechne_benoetigte_ml(MEIN_BECKEN, 'PO4', ziel_po4)

print(f"Um deine Ziele ({ziel_no3} mg/l NO3 und {ziel_po4} mg/l PO4) zu erreichen, musst du dosieren:")
print(f"- {ml_nitrat_duenger} ml '{easy_life_nitro.name}'")
print(f"- {ml_phosphat_duenger} ml '{easy_life_phoso.name}'")

# Kontrolle: Wie viel Kalium bringst du durch diese Dosierung genau ein?
k_durch_n = easy_life_nitro.berechne_mg_l(MEIN_BECKEN, ml_nitrat_duenger).get('K', 0)
k_durch_p = easy_life_phoso.berechne_mg_l(MEIN_BECKEN, ml_phosphat_duenger).get('K', 0)
print(f"\nKalium-Check: Diese Dosis bringt zusammen genau {round(k_durch_n + k_durch_p, 3)} mg/l Kalium ins Becken ein.")