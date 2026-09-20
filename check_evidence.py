from pathlib import Path
import json
import sys

# Dossier racine du dépôt
ROOT = Path(__file__).resolve().parent
JSON_FILE = ROOT / "evidence.json"

# Vérification de la présence du fichier JSON
if not JSON_FILE.is_file():
    print("[ERREUR] evidence.json est introuvable.")
    sys.exit(1)

# Lecture du fichier evidence.json
try:
    with JSON_FILE.open("r", encoding="utf-8") as fichier:
        data = json.load(fichier)
except json.JSONDecodeError as erreur:
    print(f"[ERREUR] evidence.json n'est pas valide : {erreur}")
    sys.exit(1)

tests = data.get("tests", [])

if not tests:
    print("[ERREUR] Aucun test n'est défini dans evidence.json.")
    sys.exit(1)

preuves_manquantes = []

print("=== Vérification des preuves du Projet J3 ===\n")

for test in tests:
    nom = test.get("nom", "Test sans nom")
    attendu = test.get("attendu", "?")
    preuves = test.get("preuves", [])

    print(f"{nom} - attendu : {attendu}")

    if not preuves:
        print("  [MANQUANT] Aucune preuve déclarée.")
        preuves_manquantes.append(nom)
        continue

    for preuve in preuves:
        chemin = ROOT / preuve

        if chemin.is_file():
            print(f"  [OK] {preuve}")
        else:
            print(f"  [MANQUANT] {preuve}")
            preuves_manquantes.append(preuve)

    print()

if preuves_manquantes:
    print("=== RESULTAT : ECHEC ===")
    print(f"{len(preuves_manquantes)} preuve(s) manquante(s).")
    sys.exit(1)

print("=== RESULTAT : PASS ===")
print("Toutes les preuves déclarées dans evidence.json sont présentes.")
sys.exit(0)
