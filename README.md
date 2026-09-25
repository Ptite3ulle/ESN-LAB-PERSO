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

---

# Documentation

| Thème | Contenu |
|---|---|
| [01 - Architecture](docs/01-architecture.md) | VMware, adressage, baseline et snapshots |
| [02 - Active Directory](docs/02-active-directory.md) | OU, utilisateurs, groupes et AGDLP |
| [03 - DNS, DHCP et GPO](docs/03-dns-dhcp-gpo.md) | DNS, DHCP, domaine CLIENT01 et GPO J2-Test |
| [04 - FILE01 et droits](docs/04-file01-droits.md) | SMB, NTFS, Alice PASS et Bob DENY |
| [05 - Packet Tracer](docs/05-packet-tracer.md) | VLAN, trunks, R1 et routage inter-VLAN |
| [06 - Sauvegarde](docs/06-sauvegarde.md) | WBAdmin, suppression, restauration et hash |
| [07 - Incidents](docs/07-incidents.md) | DNS, GPO, inter-VLAN, DHCP et boot |
| [08 - Recette et validation](docs/08-recette-validation.md) | recette finale, JSON, Python et GitHub Actions |
| [09 - Restitution](docs/09-restitution.md) | restitution 90 secondes |

---

# Résultats

| Contrôle | Résultat |
|---|---|
| Infrastructure VMware | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Active Directory / DNS / DHCP | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| GPO / SMB / NTFS / AGDLP | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Alice vers Compta | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Bob vers Compta | ![DENY](https://img.shields.io/badge/DENY-brightgreen) |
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
