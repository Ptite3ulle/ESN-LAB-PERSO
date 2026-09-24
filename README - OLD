# Projet J3 (ESN-LAB-PERSO) - Systèmes et Réseaux

**Auteur : Benoît CARRIC**  
**Formation : B3 SRC 2026-2027 - Sup de Vinci**

## Objectif

Validation d'une maquette systèmes et réseaux comprenant :

- Active Directory
- DNS
- DHCP
- GPO
- partage SMB protégé
- VLAN 10 et VLAN 20
- trunks 802.1Q
- routage inter-VLAN
- validation par preuves

## Infrastructure systèmes

Domaine : `esnlab.local`

| Équipement | Rôle | Adresse |
|---|---|---|
| DC01 | AD DS / DNS / DHCP | 192.168.10.10/24 |
| FILE01 | Serveur SMB | 192.168.10.20/24 |
| CLIENT01 | Poste client domaine | DHCP |
| pfSense | Passerelle du lab VMware | 192.168.10.1/24 |

Les VM Windows sont placées dans le LAN Segment VMware `Projet J3`.

## Infrastructure réseau Packet Tracer

| Réseau | Adresse | Passerelle |
|---|---|---|
| VLAN 10 - Utilisateurs | 192.168.2.0/25 | 192.168.2.1 |
| VLAN 20 - Serveurs | 192.168.2.128/25 | 192.168.2.129 |

Le routage inter-VLAN est réalisé par R1.

## Recette finale

| Test | Résultat |
|---|---|
| Boot / état des VM | PASS |
| DNS domaine / SRV | PASS |
| Bail DHCP cohérent | PASS |
| Routage inter-VLAN | PASS |
| Alice vers partage Compta | PASS |
| Bob vers partage Compta | DENY |

## Preuves

Les captures de validation sont stockées dans :

- `evidence/PacketTracer/`
- `evidence/VMware/`

Le fichier `evidence.json` référence les preuves principales utilisées pour la recette finale.

## Vérification automatique

Le script `check_evidence.py` vérifie que les preuves déclarées dans `evidence.json` sont bien présentes dans le dépôt.

Exécution sous Python 3 :

```powershell
py check_evidence.py
