"""
PROJEKT 2: Mein erstes Messgerät
Lerne: Klassen, Objekte, Methoden, __init__
"""

import random
import time

# -------------------------------------------------------------------
# TEIL 1: Einfache Klasse ohne Attribute
# -------------------------------------------------------------------

print("=" * 50)
print("📦 PROJEKT 2: Mein erstes Messgerät")
print("=" * 50)

print("\n👉 TEIL 1: Die einfachste Klasse")

class EinfachesMessgeraet:
    """Eine ganz einfache Klasse"""
    pass  # pass bedeutet: noch nichts drin

# Objekt (Instanz) der Klasse erstellen
geraet1 = EinfachesMessgeraet()
geraet2 = EinfachesMessgeraet()

print(f"geraet1 ist vom Typ: {type(geraet1)}")
print(f"geraet2 ist vom Typ: {type(geraet2)}")
print(f"Verschiedene Objekte: {geraet1 is not geraet2}")

print("\n" + "-" * 30)

# -------------------------------------------------------------------
# TEIL 2: Klasse mit Attributen
# -------------------------------------------------------------------

print("\n👉 TEIL 2: Klasse mit Attributen")

class MessgeraetMitNamen:
    """Klasse mit einem Attribut"""
    
    def __init__(self, name):
        """
        Der Konstruktor wird beim Erstellen aufgerufen.
        self ist das Objekt selbst.
        """
        print(f"  🔨 Erstelle Gerät: {name}")
        self.name = name
        self.messungen = 0
        self.letzter_wert = None

# Zwei verschiedene Geräte erstellen
vibro = MessgeraetMitNamen("Vibrometer-1")
temperatur = MessgeraetMitNamen("Temperatur-1")

# Auf Attribute zugreifen
print(f"\nGerät 1: {vibro.name}")
print(f"Gerät 2: {temperatur.name}")
print(f"Messungen von {vibro.name}: {vibro.messungen}")

print("\n" + "-" * 30)

# -------------------------------------------------------------------
# TEIL 3: Klasse mit Methoden
# -------------------------------------------------------------------

print("\n👉 TEIL 3: Klasse mit Methoden")

class Messgeraet:
    """
    Ein vollständiges Messgerät mit Methoden.
    """
    
    def __init__(self, name, typ, min_wert=0, max_wert=100):
        """
        Initialisiert ein neues Messgerät.
        
        Args:
            name: Name des Geräts
            typ: Art des Geräts (z.B. "Vibration", "Temperatur")
            min_wert: Minimal möglicher Wert
            max_wert: Maximal möglicher Wert
        """
        self.name = name
        self.typ = typ
        self.min_wert = min_wert
        self.max_wert = max_wert
        
        self.verbunden = False
        self.messungen = []
        self.einheit = self._bestimme_einheit()
        
        print(f"  ✅ {self.typ} '{self.name}' erstellt")
        print(f"     Bereich: {min_wert} - {max_wert} {self.einheit}")
    
    def _bestimme_einheit(self):
        """Interne Methode: Bestimmt Einheit basierend auf Typ"""
        if self.typ.lower() == "vibration":
            return "mm/s"
        elif self.typ.lower() == "temperatur":
            return "°C"
        elif self.typ.lower() == "druck":
            return "bar"
        else:
            return "units"
    
    def verbinden(self):
        """Stellt Verbindung her"""
        print(f"  🔌 Verbinde {self.name}...")
        time.sleep(0.5)  # Simuliere Verbindungsaufbau
        self.verbunden = True
        print(f"  ✅ {self.name} verbunden")
        return True
    
    def trennen(self):
        """Trennt Verbindung"""
        if self.verbunden:
            print(f"  🔌 Trenne {self.name}...")
            self.verbunden = False
            print(f"  ✅ {self.name} getrennt")
    
    def messen(self):
        """
        Führt eine einzelne Messung durch.
        
        Returns:
            Gemessener Wert oder None wenn nicht verbunden
        """
        if not self.verbunden:
            print(f"  ❌ {self.name} nicht verbunden!")
            return None
        
        # Simuliere einen Messwert
        wert = random.uniform(self.min_wert, self.max_wert)
        
        # Speichere Messung
        self.messungen.append(wert)
        
        print(f"  📊 {self.name}: {wert:.2f} {self.einheit}")
        return wert
    
    def messreihe(self, anzahl=5):
        """
        Führt mehrere Messungen durch.
        
        Args:
            anzahl: Anzahl der Messungen
        
        Returns:
            Liste mit Messwerten
        """
        print(f"  📈 Starte Messreihe mit {anzahl} Messungen...")
        
        werte = []
        for i in range(anzahl):
            wert = self.messen()
            if wert is not None:
                werte.append(wert)
            time.sleep(0.3)  # Kurze Pause zwischen Messungen
        
        print(f"  ✅ Messreihe abgeschlossen: {len(werte)} Werte")
        return werte
    
    def zeige_statistik(self):
        """Zeigt statistische Auswertung aller Messungen"""
        if not self.messungen:
            print(f"  ℹ️ Keine Messungen für {self.name}")
            return
        
        print(f"\n  📊 Statistik für {self.name}:")
        print(f"     Anzahl: {len(self.messungen)}")
        print(f"     Minimum: {min(self.messungen):.2f} {self.einheit}")
        print(f"     Maximum: {max(self.messungen):.2f} {self.einheit}")
        print(f"     Mittelwert: {sum(self.messungen)/len(self.messungen):.2f} {self.einheit}")
        print(f"     Letzter Wert: {self.messungen[-1]:.2f} {self.einheit}")
    
    def __str__(self):
        """Wird aufgerufen bei print(objekt)"""
        status = "verbunden" if self.verbunden else "getrennt"
        return f"{self.typ} '{self.name}' ({status})"

# -------------------------------------------------------------------
# TEIL 4: Klasse verwenden
# -------------------------------------------------------------------

print("\n👉 TEIL 4: Arbeiten mit der Klasse")

# Geräte erstellen
vibro = Messgeraet("Vibro-1", "Vibration", 0, 10)
temp = Messgeraet("Temp-1", "Temperatur", 15, 35)

print("\n" + "-" * 20)

# Verbinden
vibro.verbinden()
temp.verbinden()

print("\n" + "-" * 20)

# Einzelne Messungen
print("\nEinzelne Messungen:")
vibro.messen()
temp.messen()

print("\n" + "-" * 20)

# Messreihe
print("\nMessreihe:")
werte = vibro.messreihe(3)

print("\n" + "-" * 20)

# Statistik anzeigen
vibro.zeige_statistik()
temp.zeige_statistik()

print("\n" + "-" * 20)

# __str__ Methode testen
print(f"\nObjekt als String: {vibro}")

# -------------------------------------------------------------------
# TEIL 5: Mehrere Geräte verwalten
# -------------------------------------------------------------------

print("\n" + "-" * 30)
print("\n👉 TEIL 5: Mehrere Geräte in einer Liste")

# Liste mit verschiedenen Geräten
messgeraete = [
    Messgeraet("Vibro-Haupt", "Vibration", 0, 8),
    Messgeraet("Temp-Motor", "Temperatur", 20, 40),
    Messgeraet("Druck-1", "Druck", 0, 10)
]

# Alle verbinden
print("\nVerbinde alle Geräte:")
for geraet in messgeraete:
    geraet.verbinden()

# Alle messen lassen
print("\nAlle messen:")
for geraet in messgeraete:
    geraet.messen()

# Alle trennen
print("\nTrenne alle:")
for geraet in messgeraete:
    geraet.trennen()
