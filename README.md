<div align="center">

# Projet J3 - ESN-LAB-PERSO

### Projet Systèmes et Réseaux

**Benoît CARRIC**  
**B3 SRC 2026-2027 - Sup de Vinci**

[![Vérification des preuves](https://github.com/Ptite3ulle/ESN-LAB-PERSO/actions/workflows/check-evidence.yml/badge.svg)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/actions/workflows/check-evidence.yml)

</div>

---

## Présentation

Projet intégrateur Systèmes & Réseaux réalisé dans le cadre du Bootcamp SR.

**Observer → Construire → Intégrer → Diagnostiquer → Prouver → Livrer**

Le dépôt rassemble la maquette, les configurations, les contrôles, les preuves avant/après, la sauvegarde, les incidents et la recette finale.

---

# Accès rapide

| Thème | Contenu |
|---|---|
| [Architecture et baseline](docs/01-architecture-baseline.md) | VMware, adressage, ressources, snapshots et état de référence |
| [Active Directory](docs/02-active-directory.md) | OU, utilisateurs, groupes et AGDLP |
| [DNS, DHCP et GPO](docs/03-dns-dhcp-gpo.md) | services Windows, domaine CLIENT01 et GPO J2-Test |
| [FILE01 et droits](docs/04-file01-droits.md) | SMB, NTFS, Alice PASS et Bob DENY |
| [Packet Tracer](docs/05-packet-tracer.md) | VLAN 10/20, trunks, R1 et routage inter-VLAN |
| [Sauvegarde et restauration](docs/06-sauvegarde-restauration.md) | WBAdmin, suppression, restauration et contrôle du hash |
| [Incidents et diagnostic](docs/07-incidents/README.md) | DNS, GPO, inter-VLAN, DHCP et boot |
| [Recette et validation](docs/08-recette-validation.md) | PASS/DENY, JSON, Python et GitHub Actions |
| [Restitution 90 s](docs/09-restitution.md) | trame finale et limite du test |

---

# Livrables du projet

| Attendu | Où le trouver |
|---|---|
| Topologie et plan d'adressage | [Architecture](docs/01-architecture-baseline.md) et [Packet Tracer](docs/05-packet-tracer.md) |
| Baseline matériel / VM / systèmes / réseau | [Architecture et baseline](docs/01-architecture-baseline.md) |
| Recette finale PASS / DENY | [Recette et validation](docs/08-recette-validation.md) |
| Preuves avant / après | [Incidents](docs/07-incidents/README.md) |
| Sauvegarde / restauration / comparaison | [Sauvegarde](docs/06-sauvegarde-restauration.md) |
| `evidence/`, `evidence.json`, `check_evidence.py` | dépôt et [validation](docs/08-recette-validation.md) |
| Restitution 90 secondes | [Restitution](docs/09-restitution.md) |

---

# Résultats

| Contrôle | Résultat |
|---|---|
| Boot / VM | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| DNS / SRV | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| DHCP | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| GPO | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Alice vers Compta | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Bob vers Compta | ![DENY](https://img.shields.io/badge/DENY-attendu-brightgreen) |
| Routage inter-VLAN | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Sauvegarde / restauration | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Incidents contrôlés | ![PASS](https://img.shields.io/badge/5%2F5-PASS-brightgreen) |
| Validation Python | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |

---

# Téléchargements

[![Télécharger la maquette Packet Tracer](https://img.shields.io/badge/T%C3%A9l%C3%A9charger-Maquette%20Packet%20Tracer-blue?logo=cisco)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/maquette/Sup2Vinci%20-%20Projet_Reseau_VLAN_InterVLAN.pkt)

[![Télécharger le rapport Packet Tracer](https://img.shields.io/badge/T%C3%A9l%C3%A9charger-Rapport%20Packet%20Tracer-blue?logo=cisco)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/rapports/01_-_Benoit_CARRIC_Rapport_Validation_Maquette_Reseau_Packet_Tracer.pdf)

[![Télécharger le rapport VMware](https://img.shields.io/badge/T%C3%A9l%C3%A9charger-Rapport%20VMware-blue?logo=vmware)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/rapports/02_-_Benoit_CARRIC_Rapport_VMware.pdf)

---

# Validation automatique

```powershell
py check_evidence.py
```

Résultat attendu :

```text
=== RESULTAT : PASS ===
Toutes les preuves sont presentes et les verdicts sont coherents.
```

---

<div align="center">

**Benoît CARRIC - B3 SRC 2026-2027 - Sup de Vinci**

</div>
