<div align="center">

# Projet J3 - ESN-LAB-PERSO

### Maquette Systèmes et Réseaux

**Benoît CARRIC**  
**B3 SRC 2026-2027 - Sup de Vinci**

[![Vérification des preuves](https://github.com/Ptite3ulle/ESN-LAB-PERSO/actions/workflows/check-evidence.yml/badge.svg)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/actions/workflows/check-evidence.yml)

</div>

---

## Présentation

Ce dépôt correspond à mon travail personnel réalisé dans le cadre du Projet J3.

Le but est de mettre en place et de vérifier une petite infrastructure systèmes et réseaux avec :

- Active Directory
- DNS
- DHCP
- GPO
- partage SMB
- droits NTFS
- méthode AGDLP
- VLAN 10 et VLAN 20
- trunks 802.1Q
- routage inter-VLAN
- tests d'accès utilisateurs

Les captures utilisées pour les vérifications sont stockées dans le dossier `evidence`.

### Légende des résultats

![PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen) Test conforme à l'attendu

![DENY](https://img.shields.io/badge/R%C3%A9sultat-DENY-brightgreen) Refus attendu et correctement appliqué

![ECHEC](https://img.shields.io/badge/R%C3%A9sultat-ECHEC-red) Problème détecté

---

# 1. Partie VMware

## Infrastructure

| Équipement | Rôle | Configuration |
|---|---|---|
| pfSense | Passerelle du lab | LAN 192.168.10.1/24 |
| DC01 | AD DS / DNS / DHCP | 192.168.10.10/24 |
| FILE01 | Serveur de fichiers | 192.168.10.20/24 |
| CLIENT01 | Poste client | DHCP / domaine esnlab.local |

Domaine utilisé :

```text
esnlab.local
```

Les machines Windows sont placées dans le LAN Segment VMware `Projet J3`.

<p align="center">
  <img src="evidence/VMware/01_VMware_Lab.png" alt="Lab VMware" width="850">
</p>

---

## 1.1 Paramètres des VM

### DC01

<p align="center">
  <img src="evidence/VMware/02_DC01_Parametres_VM.png" alt="Paramètres DC01" width="850">
</p>

### FILE01

<p align="center">
  <img src="evidence/VMware/03_FILE01_Parametres_VM.png" alt="Paramètres FILE01" width="850">
</p>

### CLIENT01

<p align="center">
  <img src="evidence/VMware/04_CLIENT01_Parametres_VM.png" alt="Paramètres CLIENT01" width="850">
</p>

---

## 1.2 Snapshots

Des snapshots ont été conservés pour pouvoir revenir à un état connu en cas de problème.

### DC01

<p align="center">
  <img src="evidence/VMware/06_DC01_Snapshot.png" alt="Snapshot DC01" width="850">
</p>

### FILE01

<p align="center">
  <img src="evidence/VMware/07_FILE01_Snapshot.png" alt="Snapshot FILE01" width="850">
</p>

### CLIENT01

<p align="center">
  <img src="evidence/VMware/08_CLIENT01_Snapshot.png" alt="Snapshot CLIENT01" width="850">
</p>

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 2. Active Directory et DNS

DC01 possède les rôles suivants :

- AD DS
- DNS
- DHCP

Les commandes suivantes permettent de vérifier le domaine et les enregistrements SRV :

```powershell
Resolve-DnsName esnlab.local
Resolve-DnsName _ldap._tcp.dc._msdcs.esnlab.local -Type SRV
Resolve-DnsName _kerberos._tcp.dc._msdcs.esnlab.local -Type SRV
nltest /dsgetdc:esnlab.local
```

<p align="center">
  <img src="evidence/VMware/09_DC01_DNS_SRV.png" alt="DNS et SRV" width="850">
</p>

Le domaine `esnlab.local` est correctement résolu et DC01 est bien trouvé comme contrôleur de domaine.

<p align="center">
  <img src="evidence/VMware/24_CLIENT01_Reseau_DNS.png" alt="DNS CLIENT01" width="850">
</p>

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 3. Active Directory et groupes

Les OU principales sont :

- Compta
- Support
- Postes
- Serveurs

<p align="center">
  <img src="evidence/VMware/10_AD_OU_Utilisateurs_Groupes.PNG" alt="OU et groupes" width="850">
</p>

## AGDLP

Les droits du partage Compta sont attribués avec des groupes.

```text
Alice
  |
  v
GG_Compta
  |
  v
DL_Partage_Compta_RW
  |
  v
\\FILE01\Compta
```

<p align="center">
  <img src="evidence/VMware/11_AD_AGDLP.png" alt="AGDLP" width="850">
</p>

Alice appartient à `GG_Compta` et `GG_Compta` appartient au groupe local utilisé pour les droits du partage.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 4. DHCP

Le DHCP est installé sur DC01.

Configuration utilisée :

```text
Réseau      : 192.168.10.0/24
Passerelle  : 192.168.10.1
DNS         : 192.168.10.10
Domaine     : esnlab.local
```

## Configuration sur DC01

<p align="center">
  <img src="evidence/VMware/12_DC01_DHCP.png" alt="DHCP DC01" width="850">
</p>

## Configuration reçue par CLIENT01

<p align="center">
  <img src="evidence/VMware/13_CLIENT01_DHCP.png" alt="DHCP CLIENT01" width="850">
</p>

CLIENT01 reçoit bien une adresse IP, la passerelle et le DNS prévus.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 5. CLIENT01

CLIENT01 est membre du domaine `esnlab.local`.

Commandes utilisées pour les vérifications :

```powershell
ipconfig /all
Resolve-DnsName esnlab.local
nltest /dsgetdc:esnlab.local
```

<p align="center">
  <img src="evidence/VMware/14_CLIENT01_Domaine.png" alt="CLIENT01 domaine" width="850">
</p>

<p align="center">
  <img src="evidence/VMware/24_CLIENT01_Reseau_DNS.png" alt="CLIENT01 réseau DNS" width="850">
</p>

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 6. FILE01 et partage Compta

FILE01 héberge les partages :

```text
\\FILE01\Partages
\\FILE01\Compta
```

## Partages

<p align="center">
  <img src="evidence/VMware/15_FILE01_Partages.png" alt="Partages FILE01" width="850">
</p>

## Droits SMB

<p align="center">
  <img src="evidence/VMware/16_FILE01_SMB.png" alt="Droits SMB" width="850">
</p>

## Droits NTFS

<p align="center">
  <img src="evidence/VMware/17_FILE01_Droits.png" alt="Droits NTFS" width="850">
</p>

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 7. GPO J2-Test

La GPO `J2-Test` permet de monter le lecteur réseau `P:` vers :

```text
\\FILE01\Partages
```

## Configuration de la GPO

<p align="center">
  <img src="evidence/VMware/18_GPO_J2_Test.png" alt="GPO J2-Test" width="850">
</p>

## Vérification sur CLIENT01

```powershell
gpupdate /force
gpresult /r
```

<p align="center">
  <img src="evidence/VMware/20_CLIENT01_GPO_Appliquee.png" alt="GPO appliquée" width="850">
</p>

## Lecteur P:

<p align="center">
  <img src="evidence/VMware/21_CLIENT01_Lecteur_P.png" alt="Lecteur P" width="850">
</p>

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 8. Test des droits utilisateurs

## Alice

Alice doit pouvoir accéder au partage Compta et écrire dedans.

```powershell
dir \\FILE01\Compta
echo Test Alice > \\FILE01\Compta\preuve_alice.txt
```

<p align="center">
  <img src="evidence/VMware/22_Alice_PASS.png" alt="Alice PASS" width="850">
</p>

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## Bob

Bob ne doit pas pouvoir accéder au partage Compta.

Il n'appartient pas au groupe `GG_Compta`.

<p align="center">
  <img src="evidence/VMware/29_AD_Bob_Hors_Compta.png" alt="Bob hors Compta" width="850">
</p>

Test effectué :

```powershell
dir \\FILE01\Compta
```

<p align="center">
  <img src="evidence/VMware/23_Bob_DENY.png" alt="Bob DENY" width="850">
</p>

![Résultat DENY](https://img.shields.io/badge/R%C3%A9sultat-DENY-brightgreen)

Le refus est le résultat attendu pour Bob.

---

# 9. Partie Packet Tracer

## Plan d'adressage

| Réseau | Adresse | Passerelle |
|---|---|---|
| VLAN 10 - Utilisateurs | 192.168.2.0/25 | 192.168.2.1 |
| VLAN 20 - Serveurs | 192.168.2.128/25 | 192.168.2.129 |

Le routage entre les deux VLAN est réalisé par R1.

---

## 9.1 SW1

Commandes utilisées :

```text
show vlan brief
show interfaces trunk
```

<p align="center">
  <img src="evidence/PacketTracer/01%20-%20CTRL%20-%20SW1.png" alt="SW1" width="850">
</p>

Le port utilisateur est dans le VLAN 10 et le trunk transporte les VLAN 10 et 20.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 9.2 SW2

Commandes utilisées :

```text
show vlan brief
show interfaces trunk
```

<p align="center">
  <img src="evidence/PacketTracer/02%20-%20CTRL%20-%20SW2.png" alt="SW2" width="850">
</p>

SW2 transporte les VLAN 10 et 20 entre SW1 et R1.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 9.3 R1

Commandes utilisées :

```text
show ip interface brief
show ip route
```

<p align="center">
  <img src="evidence/PacketTracer/03%20-%20CTRL%20-%20R1.png" alt="R1" width="850">
</p>

Les réseaux suivants apparaissent comme directement connectés sur R1 :

```text
192.168.2.0/25
192.168.2.128/25
```

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 9.4 Tests de ping

Tests réalisés depuis CLIENT01 :

```text
ping 192.168.2.1
ping 192.168.2.129
ping 192.168.2.140
```

<p align="center">
  <img src="evidence/PacketTracer/04%20-%20CTRL%20-%20PC%20CLIENT%20-%20PING.png" alt="Ping CLIENT01" width="850">
</p>

Les trois tests fonctionnent sans perte de paquets.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 10. Baseline

Les fichiers de référence sont conservés dans :

```text
evidence/baseline/
```

Fichiers présents :

```text
dns-before.txt
ipconfig-all.txt
net-adapters.txt
route-print.txt
```

Ils permettent de garder une trace de l'état réseau relevé pendant le projet.

---

# 11. Recette finale

| Test | Attendu | Résultat |
|---|---|---|
| Boot / état des VM | PASS | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| DNS domaine / SRV | PASS | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Bail DHCP cohérent | PASS | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Routage inter-VLAN | PASS | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Alice vers Compta | PASS | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Bob vers Compta | DENY | ![DENY](https://img.shields.io/badge/DENY-brightgreen) |

Le `DENY` de Bob est conforme au résultat attendu.

---

# 12. Vérification des preuves avec Python

Le fichier `evidence.json` contient la liste des principales preuves utilisées pour la recette.

Le script `check_evidence.py` vérifie que les fichiers déclarés sont bien présents dans le dépôt.

## Lancer le script en local

Cloner le dépôt :

```powershell
git clone https://github.com/Ptite3ulle/ESN-LAB-PERSO.git
cd ESN-LAB-PERSO
```

Lancer le contrôle :

```powershell
py check_evidence.py
```

ou :

```powershell
python check_evidence.py
```

Exemple de résultat :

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

## Vérification avec GitHub Actions

La vérification peut aussi être lancée directement depuis GitHub.

Dans le dépôt :

```text
Actions
> Verification des preuves
> Run workflow
```

Le workflow exécute :

```text
python check_evidence.py
```

Le contrôle est également lancé automatiquement lors d'une modification des preuves, de `evidence.json` ou de `check_evidence.py` sur la branche `main`.

---

# 13. Rapports

Les rapports complets sont disponibles dans le dossier `rapports`.

## Rapport Packet Tracer

[Ouvrir ou télécharger le rapport Packet Tracer](rapports/01_-_Benoit_CARRIC_Rapport_Validation_Maquette_Reseau_Packet_Tracer.pdf)

Contenu :

- VLAN 10 et VLAN 20
- trunks
- routage inter-VLAN
- tests de connectivité

## Rapport VMware

[Ouvrir ou télécharger le rapport VMware](rapports/02_-_Benoit_CARRIC_Rapport_VMware.pdf)

Contenu :

- VMware
- Active Directory
- DNS
- DHCP
- GPO
- FILE01
- droits SMB et NTFS
- AGDLP
- tests Alice et Bob
- recette finale

---

# 14. Organisation du dépôt

```text
ESN-LAB-PERSO
|
|-- README.md
|-- evidence.json
|-- check_evidence.py
|
|-- .github
|   `-- workflows
|       `-- check-evidence.yml
|
|-- rapports
|   |-- 01_-_Benoit_CARRIC_Rapport_Validation_Maquette_Reseau_Packet_Tracer.pdf
|   `-- 02_-_Benoit_CARRIC_Rapport_VMware.pdf
|
`-- evidence
    |-- baseline
    |-- PacketTracer
    `-- VMware
```

---

# 15. Résultat du projet

Les différents contrôles réalisés permettent de vérifier :

- le fonctionnement des VM
- les snapshots
- Active Directory
- DNS
- DHCP
- la GPO
- les partages SMB
- les droits NTFS
- la méthode AGDLP
- les VLAN
- les trunks
- le routage inter-VLAN
- l'accès autorisé pour Alice
- le refus d'accès pour Bob

Les preuves restent disponibles dans le dépôt et peuvent être contrôlées avec `check_evidence.py`.

![Résultat PASS](https://img.shields.io/badge/RESULTAT%20GLOBAL-PASS-brightgreen)

---

<div align="center">

**Benoît CARRIC - B3 SRC 2026-2027 - Sup de Vinci**

</div>