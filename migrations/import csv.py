import csv
from datetime import datetime

# =================================
# 1. PARAMETRES DU PROJET
# =================================

ALTITUDE_MAX = 30000
PAS_MESURE = 500

# Liste contenant toutes les mesures
mesures = []


# =================================
# 2. SIMULATION DES CAPTEURS
# =================================

# Temperature exterieure
def lire_temperature_e(altitude):

    if altitude <= 11000:
        return 15 - (0.0065 * altitude)

    elif altitude <= 20000:
        return -56.5

    else:
        return -56.5 + (altitude - 20000) * 0.001


# Temperature interieure
def lire_temperature_i(altitude):
    return 20.0


# Pression atmospherique
def lire_pression(altitude):
    return 1013.25 * (2.71828 ** (-altitude / 7000))


# Luminosite
def lire_luminosite(altitude):
    return max(0, 50000 - altitude)


# Indice UV
def lire_UV(altitude):
    return min(12, 5 + altitude / 4000)


# Position GPS
def lire_gps(altitude):
    latitude = 46.5
    longitude = 0.3

    return latitude, longitude


# =================================
# 3. RECUPERATION DES DONNEES
# =================================

def recuperer_mesure(altitude, phase):

    temperature_e = lire_temperature_e(altitude)
    temperature_i = lire_temperature_i(altitude)
    pression = lire_pression(altitude)
    luminosite = lire_luminosite(altitude)
    uv = lire_UV(altitude)

    latitude, longitude = lire_gps(altitude)

    mesure = {
        "heure": datetime.now().isoformat(timespec="seconds"),
        "phase": phase,
        "altitude": altitude,
        "temperature_e": round(temperature_e, 2),
        "temperature_i": round(temperature_i, 2),
        "pression": round(pression, 2),
        "luminosite": round(luminosite, 2),
        "UV": round(uv, 2),
        "latitude": latitude,
        "longitude": longitude
    }

    return mesure


# =================================
# 4. ENREGISTREMENT DES DONNEES
# =================================

def enregistrer_donnees(mesures):

    champs = [
        "heure",
        "phase",
        "altitude",
        "temperature_e",
        "temperature_i",
        "pression",
        "luminosite",
        "UV",
        "latitude",
        "longitude"
    ]

    with open("donnees_vol.csv", "w",
              newline="", encoding="utf-8") as fichier:

        writer = csv.DictWriter(
            fichier,
            fieldnames=champs
        )

        writer.writeheader()
        writer.writerows(mesures)


# =================================
# 5. ANALYSE DES DONNEES
# =================================

def analyser_donnees(mesures):

    if len(mesures) == 0:
        print("Aucune mesure disponible.")
        return

    temperatures_e = [
        m["temperature_e"] for m in mesures
    ]

    temperatures_i = [
        m["temperature_i"] for m in mesures
    ]

    pressions = [
        m["pression"] for m in mesures
    ]

    altitudes = [
        m["altitude"] for m in mesures
    ]

    print("\n========== BILAN DU VOL ==========")

    print("Nombre de mesures :", len(mesures))

    print("Altitude maximale :",
          max(altitudes), "m")

    print("\n--- TEMPERATURE EXTERIEURE ---")

    print("Temperature minimale :",
          min(temperatures_e), "°C")

    print("Temperature maximale :",
          max(temperatures_e), "°C")

    print("Temperature moyenne :",
          round(sum(temperatures_e) / len(temperatures_e), 2),
          "°C")

    print("\n--- TEMPERATURE INTERIEURE ---")

    print("Temperature moyenne :",
          round(sum(temperatures_i) / len(temperatures_i), 2),
          "°C")

    print("\n--- PRESSION ATMOSPHERIQUE ---")

    print("Pression minimale :",
          min(pressions), "hPa")

    print("Pression maximale :",
          max(pressions), "hPa")

    print("==================================")


# =================================
# 6. PROGRAMME PRINCIPAL
# =================================

def programme_principal():

    print("DEMARRAGE DU BALLON-SONDE")

    # PHASE 1 : MONTEE

    print("\n--- PHASE DE MONTEE ---")

    altitude = 0

    while altitude <= ALTITUDE_MAX:

        mesure = recuperer_mesure(altitude, "Montee")

        mesures.append(mesure)

        print("\nAltitude :", mesure["altitude"], "m")
        print("Temperature exterieure :",
              mesure["temperature_e"], "°C")
        print("Temperature interieure :",
              mesure["temperature_i"], "°C")
        print("Pression :", mesure["pression"], "hPa")
        print("Luminosite :", mesure["luminosite"], "lux")
        print("UV :", mesure["UV"])
        print("GPS :", mesure["latitude"],
              mesure["longitude"])

        altitude = altitude + PAS_MESURE

    # PHASE 2 : DESCENTE

    print("\n--- PHASE DE DESCENTE ---")

    altitude = ALTITUDE_MAX - PAS_MESURE

    while altitude >= 0:

        mesure = recuperer_mesure(altitude, "Descente")

        mesures.append(mesure)

        print("\nAltitude :", mesure["altitude"], "m")
        print("Temperature exterieure :",
              mesure["temperature_e"], "°C")
        print("Temperature interieure :",
              mesure["temperature_i"], "°C")
        print("Pression :", mesure["pression"], "hPa")
        print("Luminosite :", mesure["luminosite"], "lux")
        print("UV :", mesure["UV"])
        print("GPS :", mesure["latitude"],
              mesure["longitude"])

        altitude = altitude - PAS_MESURE

    # ENREGISTREMENT DES DONNEES

    enregistrer_donnees(mesures)

    # ANALYSE DES DONNEES

    analyser_donnees(mesures)

    print("\nVOL TERMINE")
    print("Enregistrement termine.")
    print("Fichier cree : donnees_vol.csv")


# =================================
# 7. EXECUTION
# =================================

programme_principal()