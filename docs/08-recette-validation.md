# 08 - Recette & validation

[← Incidents & diagnostic](07-incidents/README.md) | [Accueil](../README.md) | [Livrables →](09-livrables.md)

> [!NOTE]
> Recette PASS/DENY, preuve JSON, script Python et contrôle GitHub Actions.

---

## 14. Recette finale

| Test | Attendu | Observé | Résultat |
|---|---|---|---|
| Boot / état des VM | PASS | VM opérationnelles et snapshots présents | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| DNS domaine / SRV | PASS | Domaine et services AD localisés | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Bail DHCP cohérent | PASS | IP, passerelle et DNS cohérents | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Routage inter-VLAN | PASS | Routes présentes et pings réussis | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Alice vers Compta | PASS | Accès et écriture autorisés | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Bob vers Compta | DENY | Accès refusé comme attendu | ![DENY](https://img.shields.io/badge/DENY-brightgreen) |
| Sauvegarde / restauration | PASS | Fichier supprimé puis restauré avec le même hash | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Incident DNS | PASS | Incident reproduit puis corrigé | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Incident GPO | PASS | Incident reproduit puis corrigé | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Incident inter-VLAN | PASS | Incident reproduit puis corrigé | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Incident DHCP | PASS | Incident reproduit puis corrigé | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Incident boot | PASS | Mauvais média identifié puis boot normal restauré | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |

Le `DENY` de Bob correspond au comportement attendu.

---

## 15. Vérification automatique avec Python

Le fichier :

```text
evidence.json
```

référence les principales preuves utilisées pour les tests.

Le script :

```text
check_evidence.py
```

vérifie :

- la présence du fichier JSON
- les tests déclarés
- les résultats attendus
- les résultats observés
- les verdicts
- la présence des fichiers de preuve

---

### 15.1 Exécution locale

Cloner le dépôt :

```powershell
git clone https://github.com/Ptite3ulle/ESN-LAB-PERSO.git
cd ESN-LAB-PERSO
```

Exécuter :

```powershell
py check_evidence.py
```

ou :

```powershell
python check_evidence.py
```

Résultat attendu :

```text
=== RESULTAT : PASS ===
Toutes les preuves sont presentes et les verdicts sont coherents.
```

Si une preuve est absente :

```text
[MANQUANT] chemin/vers/la/preuve
=== RESULTAT : ECHEC ===
```

---

### 15.2 GitHub Actions

Le workflow est disponible dans :

```text
.github/workflows/check-evidence.yml
```

Il peut être lancé depuis :

```text
Actions
> Verification des preuves
> Run workflow
```

GitHub exécute alors :

```text
python check_evidence.py
```

Le badge affiché en haut du README indique le résultat du dernier contrôle automatique.

---

---

[← Incidents & diagnostic](07-incidents/README.md) | [Accueil](../README.md) | [Livrables →](09-livrables.md)


