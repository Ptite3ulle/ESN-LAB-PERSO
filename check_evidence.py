from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
JSON_FILE = ROOT / "evidence.json"

if not JSON_FILE.is_file():
    print("[ERREUR] evidence.json est introuvable.")
    sys.exit(1)

try:
    with JSON_FILE.open("r", encoding="utf-8") as fichier:
        data = json.load(fichier)
except json.JSONDecodeError as erreur:
    print(f"[ERREUR] evidence.json n'est pas valide : {erreur}")
    sys.exit(1)

tests = data.get("tests", [])

if not tests:
    print("[ERREUR] Aucun test n'est defini dans evidence.json.")
    sys.exit(1)

erreurs = 0

print("=== Verification des preuves du Projet J3 ===\n")

for test in tests:

    nom = test.get("test", test.get("nom", "Test sans nom"))
    attendu = test.get("attendu", "?")
    observe = test.get("observe", "Non renseigne")
    verdict = test.get("verdict", attendu)

    preuves = test.get("preuves", [])

    if not preuves and test.get("fichier"):
        preuves = [test["fichier"]]

    print(nom)
    print(f"  Attendu : {attendu}")
    print(f"  Observe : {observe}")
    print(f"  Verdict : {verdict}")

    if not preuves:
        print("  [MANQUANT] Aucune preuve declaree.")
        erreurs += 1

    for preuve in preuves:

        chemin = ROOT / preuve

        if chemin.is_file():
            print(f"  [OK] {preuve}")
        else:
            print(f"  [MANQUANT] {preuve}")
            erreurs += 1

    if verdict != attendu:
        print(
            f"  [ERREUR] Le verdict {verdict} "
            f"ne correspond pas a l'attendu {attendu}."
        )
        erreurs += 1

    print()

if erreurs:
    print("=== RESULTAT : ECHEC ===")
    print(f"{erreurs} erreur(s) detectee(s).")
    sys.exit(1)

print("=== RESULTAT : PASS ===")
print("Toutes les preuves sont presentes et les verdicts sont coherents.")

sys.exit(0)