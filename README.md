<div align="center">

# Projet J3 - ESN-LAB-PERSO

### Infrastructure systèmes & réseaux - dossier de preuves

**Benoît CARRIC**  
**B3 SRC 2026-2027 - Sup de Vinci**

[![GitHub Actions](https://github.com/Ptite3ulle/ESN-LAB-PERSO/actions/workflows/check-evidence.yml/badge.svg)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/actions/workflows/check-evidence.yml)
[![Recette](https://img.shields.io/badge/RECETTE-PASS-brightgreen)](docs/08-recette-validation.md)
[![Incidents](https://img.shields.io/badge/INCIDENTS-5%2F5-brightgreen)](docs/07-incidents/README.md)
[![Sauvegarde](https://img.shields.io/badge/RESTAURATION-PASS-brightgreen)](docs/06-sauvegarde-restauration.md)
[![Domaine](https://img.shields.io/badge/DOMAINE-esnlab.local-blue)](docs/02-active-directory-dns.md)

</div>
<p align="center">
  <sub>Tableau de bord - cliquer sur un statut pour ouvrir la section correspondante</sub>
</p>

---

## Vue d'ensemble

Ce dépôt documente la remise en état, l'intégration, le diagnostic et la preuve d'une petite infrastructure systèmes et réseaux.

**Observer → Construire → Intégrer → Diagnostiquer → Prouver → Livrer**

| Environnement | Rôle |
|---|---|
| **VMware** | pfSense, DC01, FILE01, CLIENT01, AD DS, DNS, DHCP, GPO, SMB, NTFS, sauvegarde |
| **Cisco Packet Tracer** | VLAN 10/20, trunks 802.1Q, router-on-a-stick, routage inter-VLAN |

---

## Navigation

| Catégorie | Contenu |
|---|---|
| [01 - Architecture & baseline](docs/01-architecture-baseline.md) | adressage, VMware, snapshots, état de référence |
| [02 - Active Directory & DNS](docs/02-active-directory-dns.md) | domaine, OU, groupes, AGDLP, DNS/SRV |
| [03 - DHCP, CLIENT01 & GPO](docs/03-dhcp-client-gpo.md) | bail DHCP, intégration domaine, GPO J2-Test |
| [04 - FILE01 & droits](docs/04-file01-droits.md) | SMB, NTFS, Alice PASS, Bob DENY |
| [05 - Packet Tracer](docs/05-packet-tracer.md) | VLAN, trunks, R1, inter-VLAN, maquette |
| [06 - Sauvegarde & restauration](docs/06-sauvegarde-restauration.md) | WBAdmin, suppression, restauration, hash |
| [07 - Incidents & diagnostic](docs/07-incidents/README.md) | DNS, GPO, inter-VLAN, DHCP, boot |
| [08 - Recette & validation](docs/08-recette-validation.md) | PASS/DENY, evidence.json, Python, Actions |
| [09 - Livrables](docs/09-livrables.md) | correspondance directe avec les attendus |
| [10 - Restitution 90 s](docs/10-restitution.md) | problème → action → preuve → limite |

---

## Recette finale demandée

| Test | Attendu | Résultat |
|---|---:|---:|
| Boot / état des VM | PASS | [![PASS](https://img.shields.io/badge/PASS-brightgreen)](evidence/VMware/01_VMware_Lab.png) |
| DNS domaine / SRV | PASS | [![PASS](https://img.shields.io/badge/PASS-brightgreen)](evidence/VMware/09_DC01_DNS_SRV.png) |
| Bail DHCP cohérent | PASS | [![PASS](https://img.shields.io/badge/PASS-brightgreen)](evidence/VMware/13_CLIENT01_DHCP.png) |
| Routage inter-VLAN | PASS | [![PASS](https://img.shields.io/badge/PASS-brightgreen)](evidence/PacketTracer/04%20-%20CTRL%20-%20PC%20CLIENT%20-%20PING.png) |
| Alice → `\\FILE01\Compta` | PASS | [![PASS](https://img.shields.io/badge/PASS-brightgreen)](evidence/VMware/22_Alice_PASS.png) |
| Bob → `\\FILE01\Compta` | DENY | [![DENY](https://img.shields.io/badge/DENY-attendu-brightgreen)](evidence/VMware/23_Bob_DENY.png) |

> [!NOTE]
> Le DENY de Bob est un résultat attendu : il prouve que les permissions sont correctement appliquées.

---

## Téléchargements

[![Maquette Packet Tracer](https://img.shields.io/badge/T%C3%89L%C3%89CHARGER-MAQUETTE%20PACKET%20TRACER-blue?logo=cisco)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/maquette/Sup2Vinci%20-%20Projet_Reseau_VLAN_InterVLAN.pkt)

[![Rapport Packet Tracer](https://img.shields.io/badge/T%C3%89L%C3%89CHARGER-RAPPORT%20PACKET%20TRACER-blue?logo=cisco)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/rapports/01_-_Benoit_CARRIC_Rapport_Validation_Maquette_Reseau_Packet_Tracer.pdf)

[![Rapport VMware](https://img.shields.io/badge/T%C3%89L%C3%89CHARGER-RAPPORT%20VMWARE-blue?logo=vmware)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/rapports/02_-_Benoit_CARRIC_Rapport_VMware.pdf)

---

## Vérification automatique

```powershell
py check_evidence.py
```

Résultat attendu :

```text
=== RESULTAT : PASS ===
Toutes les preuves sont presentes et les verdicts sont coherents.
```

> [!IMPORTANT]
> Aucun secret, mot de passe ou identifiant sensible ne doit être versionné dans le dépôt.

---

<div align="center">

**Benoît CARRIC - B3 SRC 2026-2027 - Sup de Vinci**

</div>




