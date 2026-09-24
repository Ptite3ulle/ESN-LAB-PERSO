<div align="center">

# Projet J3 — ESN-LAB-PERSO

### Validation d'une maquette Systèmes & Réseaux

**Benoît CARRIC**  
**B3 SRC 2026-2027 — Sup de Vinci**

[![Vérification des preuves](https://github.com/Ptite3ulle/ESN-LAB-PERSO/actions/workflows/check-evidence.yml/badge.svg)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/actions/workflows/check-evidence.yml)

</div>

---

## Objectif

Ce dépôt présente la validation d'une maquette systèmes et réseaux comprenant :

- Active Directory
- DNS
- DHCP
- GPO
- partage SMB protégé
- VLAN 10 et VLAN 20
- trunks 802.1Q
- routage inter-VLAN
- validation par preuves
- contrôle automatique des preuves avec Python

Les captures utilisées pour les validations sont conservées dans le dossier `evidence/`.

---

# 1. Architecture VMware

## Infrastructure

| Équipement | Rôle | Configuration |
|---|---|---|
| pfSense | Passerelle du lab | LAN 192.168.10.1/24 |
| DC01 | AD DS / DNS / DHCP | 192.168.10.10/24 |
| FILE01 | Serveur SMB | 192.168.10.20/24 |
| CLIENT01 | Poste client | DHCP / domaine esnlab.local |

Domaine Active Directory :

```text
esnlab.local
```

Les machines Windows utilisent le LAN Segment VMware `Projet J3`.

<div align="center">
  <img src="evidence/VMware/01_VMware_Lab.png" alt="Vue générale du lab VMware" width="850">
</div>

---

## État de référence et snapshots

Les ressources, cartes réseau virtuelles et snapshots permettent de conserver un état connu du lab et de disposer d'un retour arrière.

### DC01

<div align="center">
  <img src="evidence/VMware/02_DC01_Parametres_VM.png" alt="Paramètres DC01" width="850">
</div>

### FILE01

<div align="center">
  <img src="evidence/VMware/03_FILE01_Parametres_VM.png" alt="Paramètres FILE01" width="850">
</div>

### CLIENT01

<div align="center">
  <img src="evidence/VMware/04_CLIENT01_Parametres_VM.png" alt="Paramètres CLIENT01" width="850">
</div>

### Points de retour

<div align="center">
  <img src="evidence/VMware/06_DC01_Snapshot.png" alt="Snapshot DC01" width="850">
</div>

<div align="center">
  <img src="evidence/VMware/07_FILE01_Snapshot.png" alt="Snapshot FILE01" width="850">
</div>

<div align="center">
  <img src="evidence/VMware/08_CLIENT01_Snapshot.png" alt="Snapshot CLIENT01" width="850">
</div>

**Résultat : PASS**

---

# 2. Active Directory et DNS

DC01 assure les rôles :

- Active Directory Domain Services
- DNS
- DHCP

Les commandes suivantes permettent de contrôler le domaine et la découverte des services Active Directory :

```powershell
Resolve-DnsName esnlab.local
Resolve-DnsName _ldap._tcp.dc._msdcs.esnlab.local -Type SRV
Resolve-DnsName _kerberos._tcp.dc._msdcs.esnlab.local -Type SRV
nltest /dsgetdc:esnlab.local
```

<div align="center">
  <img src="evidence/VMware/09_DC01_DNS_SRV.png" alt="Validation DNS et SRV" width="850">
</div>

La résolution du domaine et les enregistrements SRV permettent de localiser correctement DC01.

<div align="center">
  <img src="evidence/VMware/24_CLIENT01_Reseau_DNS.png" alt="Validation DNS CLIENT01" width="850">
</div>

**Résultat : PASS**

---

# 3. Active Directory et AGDLP

La gestion des droits du partage Compta repose sur une chaîne AGDLP.

```text
Alice
  ↓
GG_Compta
  ↓
DL_Partage_Compta_RW
  ↓
\\FILE01\Compta
```

<div align="center">
  <img src="evidence/VMware/11_AD_AGDLP.png" alt="Chaîne AGDLP" width="850">
</div>

Alice appartient au groupe métier `GG_Compta`, lui-même membre du groupe local de domaine portant les permissions sur la ressource.

**Résultat : PASS**

---

# 4. DHCP

DC01 fournit les paramètres réseau de CLIENT01.

Configuration attendue :

```text
Réseau      : 192.168.10.0/24
Passerelle  : 192.168.10.1
DNS         : 192.168.10.10
Domaine     : esnlab.local
```

## Configuration sur DC01

<div align="center">
  <img src="evidence/VMware/12_DC01_DHCP.png" alt="Configuration DHCP DC01" width="850">
</div>

## Bail reçu par CLIENT01

<div align="center">
  <img src="evidence/VMware/13_CLIENT01_DHCP.png" alt="Bail DHCP CLIENT01" width="850">
</div>

**Résultat : PASS**

---

# 5. Serveur de fichiers FILE01

FILE01 héberge notamment :

```text
\\FILE01\Partages
\\FILE01\Compta
```

Le partage `Compta` est protégé par des permissions SMB et NTFS.

## Partages

<div align="center">
  <img src="evidence/VMware/15_FILE01_Partages.png" alt="Partages FILE01" width="850">
</div>

## Permissions SMB

<div align="center">
  <img src="evidence/VMware/16_FILE01_SMB.png" alt="Permissions SMB" width="850">
</div>

## Permissions NTFS

<div align="center">
  <img src="evidence/VMware/17_FILE01_Droits.png" alt="Permissions NTFS" width="850">
</div>

**Résultat : PASS**

---

# 6. GPO J2-Test

La GPO `J2-Test` configure le lecteur réseau `P:` vers :

```text
\\FILE01\Partages
```

## Configuration

<div align="center">
  <img src="evidence/VMware/18_GPO_J2_Test.png" alt="Configuration GPO J2-Test" width="850">
</div>

## Vérification côté CLIENT01

```powershell
gpupdate /force
gpresult /r
```

<div align="center">
  <img src="evidence/VMware/20_CLIENT01_GPO_Appliquee.png" alt="GPO appliquée sur CLIENT01" width="850">
</div>

## Lecteur P:

<div align="center">
  <img src="evidence/VMware/21_CLIENT01_Lecteur_P.png" alt="Lecteur réseau P" width="850">
</div>

**Résultat : PASS**

---

# 7. Contrôle des accès au partage Compta

## Alice — accès autorisé

Alice appartient à la chaîne de groupes autorisée.

Test réalisé :

```powershell
dir \\FILE01\Compta
echo Test Alice > \\FILE01\Compta\preuve_alice.txt
```

<div align="center">
  <img src="evidence/VMware/22_Alice_PASS.png" alt="Alice accès autorisé" width="850">
</div>

**Résultat : PASS**

---

## Bob — accès refusé

Bob possède un compte actif mais n'appartient pas au groupe métier `GG_Compta`.

<div align="center">
  <img src="evidence/VMware/29_AD_Bob_Hors_Compta.png" alt="Bob hors du groupe Compta" width="850">
</div>

Test :

```powershell
dir \\FILE01\Compta
```

<div align="center">
  <img src="evidence/VMware/23_Bob_DENY.png" alt="Bob accès refusé" width="850">
</div>

**Résultat : DENY**

---

# 8. Infrastructure Packet Tracer

## Plan d'adressage

| Réseau | Adresse | Passerelle |
|---|---|---|
| VLAN 10 — Utilisateurs | 192.168.2.0/25 | 192.168.2.1 |
| VLAN 20 — Serveurs | 192.168.2.128/25 | 192.168.2.129 |

Le routage inter-VLAN est assuré par R1.

---

## SW1 — VLAN et trunk

Commandes de contrôle :

```text
show vlan brief
show interfaces trunk
```

<div align="center">
  <img src="evidence/PacketTracer/01%20-%20CTRL%20-%20SW1.png" alt="Validation SW1" width="850">
</div>

Le VLAN 10 est présent et le trunk transporte les VLAN 10 et 20.

**Résultat : PASS**

---

## SW2 — VLAN et trunks

Commandes :

```text
show vlan brief
show interfaces trunk
```

<div align="center">
  <img src="evidence/PacketTracer/02%20-%20CTRL%20-%20SW2.png" alt="Validation SW2" width="850">
</div>

Les trunks assurent le transport des VLAN entre SW1, SW2 et R1.

**Résultat : PASS**

---

## Routage inter-VLAN

Commandes :

```text
show ip interface brief
show ip route
```

<div align="center">
  <img src="evidence/PacketTracer/03%20-%20CTRL%20-%20R1.png" alt="Routage R1" width="850">
</div>

Les réseaux :

```text
192.168.2.0/25
192.168.2.128/25
```

sont directement connectés à R1.

**Résultat : PASS**

---

## Tests de connectivité

Depuis CLIENT01 :

```text
ping 192.168.2.1
ping 192.168.2.129
ping 192.168.2.140
```

<div align="center">
  <img src="evidence/PacketTracer/04%20-%20CTRL%20-%20PC%20CLIENT%20-%20PING.png" alt="Tests inter-VLAN" width="850">
</div>

Les tests réussissent sans perte de paquets.

**Résultat : PASS**

---

# 9. Baseline

Le dossier :

```text
evidence/baseline/
```

contient les informations de référence :

```text
dns-before.txt
ipconfig-all.txt
net-adapters.txt
route-print.txt
```

Ces fichiers permettent de conserver une trace de l'état réseau observé.

---

# 10. Recette finale

| Test | Attendu | Observé | Verdict |
|---|---:|---|---:|
| Boot / état des VM | PASS | VM opérationnelles et snapshots présents | PASS |
| DNS domaine / SRV | PASS | Domaine et SRV résolus | PASS |
| Bail DHCP cohérent | PASS | Configuration réseau cohérente | PASS |
| Routage inter-VLAN | PASS | Routes présentes et ping réussi | PASS |
| Alice → Compta | PASS | Accès et écriture autorisés | PASS |
| Bob → Compta | DENY | Accès refusé | DENY |

---

# 11. Vérification automatique avec Python

Le fichier :

```text
evidence.json
```

décrit les tests et les preuves utilisées.

Le script :

```text
check_evidence.py
```

vérifie automatiquement que toutes les preuves déclarées existent réellement.

## Exécution locale

Cloner le dépôt :

```powershell
git clone https://github.com/Ptite3ulle/ESN-LAB-PERSO.git
cd ESN-LAB-PERSO
```

Puis lancer :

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
Toutes les preuves sont présentes et les verdicts sont cohérents.
```

---

## Exécution directement avec GitHub Actions

Le contrôle peut également être lancé depuis GitHub.

Dans le dépôt :

```text
Actions
→ Vérification des preuves
→ Run workflow
```

GitHub démarre alors automatiquement une machine Linux avec Python et exécute :

```text
python check_evidence.py
```

Le contrôle est également exécuté automatiquement lorsqu'une modification concernant les preuves est envoyée sur `main`.

---

# 12. Rapports complets

Les rapports détaillés du projet sont disponibles directement dans le dépôt.

### Rapport réseau — Cisco Packet Tracer

[ Télécharger le rapport Packet Tracer ](rapports/01_-_Benoit_CARRIC_Rapport_Validation_Maquette_Reseau_Packet_Tracer.pdf)

Contenu :

- topologie
- VLAN 10 / VLAN 20
- trunks
- routage inter-VLAN
- tests de connectivité

### Rapport systèmes — VMware

[ Télécharger le rapport VMware ](rapports/02_-_Benoit_CARRIC_Rapport_VMware.pdf)

Contenu :

- VMware
- Active Directory
- DNS
- DHCP
- GPO
- SMB / NTFS
- AGDLP
- tests Alice / Bob
- recette finale

---

# 13. Organisation du dépôt

```text
ESN-LAB-PERSO
│
├── README.md
├── evidence.json
├── check_evidence.py
│
├── .github
│   └── workflows
│       └── check-evidence.yml
│
├── rapports
│   ├── 01_-_Benoit_CARRIC_Rapport_Validation_Maquette_Reseau_Packet_Tracer.pdf
│   └── 02_-_Benoit_CARRIC_Rapport_VMware.pdf
│
└── evidence
    ├── baseline
    ├── PacketTracer
    └── VMware
```

---

# Conclusion

La maquette permet de valider le fonctionnement de bout en bout des principaux éléments systèmes et réseaux du projet :

- VM et snapshots
- Active Directory
- DNS
- DHCP
- GPO
- SMB / NTFS
- AGDLP
- VLAN
- trunks
- routage inter-VLAN
- accès autorisé pour Alice
- refus d'accès pour Bob

Toutes les preuves restent consultables directement dans le dépôt et peuvent être contrôlées automatiquement avec `check_evidence.py`.

---

<div align="center">

**Benoît CARRIC**  
**B3 SRC 2026-2027 — Sup de Vinci**

</div>