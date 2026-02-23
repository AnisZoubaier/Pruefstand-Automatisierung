"""
PROJEKT 1: Hallo Messdaten!
Lerne: Variablen, Funktionen, Listen, einfache Ausgaben
"""

# -------------------------------------------------------------------
# TEIL 1: Erste Schritte mit Variablen
# -------------------------------------------------------------------

print("=" * 50)
print("📊 PROJEKT 1: Meine ersten Messdaten")
print("=" * 50)

# Eine Variable mit einem Messwert
messwert1 = 23.5
print(f"Messwert 1: {messwert1} °C")

# Noch ein Messwert
messwert2 = 24.1
print(f"Messwert 2: {messwert2} °C")

# Rechnen mit Variablen
durchschnitt = (messwert1 + messwert2) / 2
print(f"Durchschnitt: {durchschnitt:.2f} °C")

print("\n" + "-" * 30)

# -------------------------------------------------------------------
# TEIL 2: Mehrere Werte in einer Liste
# -------------------------------------------------------------------

print("📋 Mehrere Messwerte in einer Liste:")

# Eine Liste mit mehreren Werten
temperaturen = [23.5, 24.1, 23.8, 24.3, 23.9, 24.5, 24.0]

# Ganze Liste ausgeben
print(f"Alle Temperaturen: {temperaturen}")

# Einzelne Werte aus der Liste holen (Index beginnt bei 0!)
print(f"Erster Wert: {temperaturen[0]} °C")
print(f"Dritter Wert: {temperaturen[2]} °C")
print(f"Letzter Wert: {temperaturen[-1]} °C")

# Länge der Liste
anzahl = len(temperaturen)
print(f"Anzahl Messwerte: {anzahl}")

print("\n" + "-" * 30)

# -------------------------------------------------------------------
# TEIL 3: Schleife für alle Werte
# -------------------------------------------------------------------

print("🔄 Alle Werte einzeln ausgeben:")

# for-Schleife für alle Werte
for i in range(len(temperaturen)):
    print(f"  Wert {i+1}: {temperaturen[i]} °C")

# Einfacher: direkt durch die Liste
print("\n👉 Noch einfacher:")
for wert in temperaturen:
    print(f"  {wert} °C")

print("\n" + "-" * 30)

# -------------------------------------------------------------------
# TEIL 4: Eigene Funktion schreiben
# -------------------------------------------------------------------

print("⚙️ Jetzt mit eigener Funktion:")

def zeige_messwerte(werte, einheit="°C"):
    """
    Zeigt eine Liste von Messwerten formatiert an.
    
    Args:
        werte: Liste mit Zahlen
        einheit: Einheit als String (z.B. "°C")
    """
    print(f"\nMesswerte ({einheit}):")
    for i, wert in enumerate(werte):
        print(f"  [{i+1}] {wert:.2f} {einheit}")
    
    # Zusätzliche Infos
    print(f"  → Min: {min(werte):.2f} {einheit}")
    print(f"  → Max: {max(werte):.2f} {einheit}")
    print(f"  → Mittel: {sum(werte)/len(werte):.2f} {einheit}")

# Funktion aufrufen
zeige_messwerte(temperaturen, "°C")

# -------------------------------------------------------------------
# TEIL 5: Simulation von Messwerten
# -------------------------------------------------------------------

print("\n" + "-" * 30)
print("🎲 Messwerte simulieren:")

import random
import time

def simuliere_messung(anzahl=10, min_wert=20, max_wert=30):
    """
    Simuliert eine Reihe von Messwerten.
    
    Args:
        anzahl: Wie viele Werte
        min_wert: Minimaler Wert
        max_wert: Maximaler Wert
    
    Returns:
        Liste mit simulierten Werten
    """
    print(f"Simuliere {anzahl} Messungen...")
    werte = []
    
    for i in range(anzahl):
        # Zufälligen Wert erzeugen
        wert = random.uniform(min_wert, max_wert)
        werte.append(wert)
        
        # Kleine Verzögerung für realistischeren Effekt
        time.sleep(0.2)
        
        # Fortschritt anzeigen
        print(f"  Messung {i+1}: {wert:.2f}")
    
    return werte

# Simulation durchführen
print("\n🔬 Starte Simulation:")
simulierte_werte = simuliere_messung(5, 15, 25)

# Ergebnisse anzeigen
zeige_messwerte(simulierte_werte, "°C")

# -------------------------------------------------------------------
# TEIL 6: Vibrationswerten
# -------------------------------------------------------------------

print("\n" + "=" * 50)
print("Vibrationswerten")
print("=" * 50)
print("Ergänze den folgenden Code:")

# 1. Erstelle eine Liste mit 8 zufälligen Vibrationswerten (0-10 mm/s)
vibrationen=[]
min_wert = 0
max_wert = 10
for i in range(8):
    wert = random.uniform(min_wert, max_wert)
    vibrationen.append(wert)
# 2. Finde den höchsten Wert
max_vibrationen = max(vibrationen)
# 3. Finde den niedrigsten Wert
min_vibrationen = min(vibrationen)
# 4. Berechne den Durchschnitt
Durchschnitt = (max_vibrationen + min_vibrationen)/2

# 5. Gib alles formatiert aus
for i,wert in enumerate(vibrationen):
    print(f" \nvibrationen [{i}]= {wert:.2f}")
    time.sleep(0.2)
print(f" \nhöchsten Wert = {max_vibrationen:.2f}\nniedrigsten Wert = {min_vibrationen:.2f}\nDurchschnitt = {Durchschnitt:.2f}")

print("\n" + "=" * 50)