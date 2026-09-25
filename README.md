<div align="center">

# Projet J3 - ESN-LAB-PERSO

### Projet Systèmes et Réseaux

**Benoît CARRIC**  
**B3 SRC 2026-2027 - Sup de Vinci**

[![Vérification des preuves](https://github.com/Ptite3ulle/ESN-LAB-PERSO/actions/workflows/check-evidence.yml/badge.svg)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/actions/workflows/check-evidence.yml)

</div>

---

# Présentation

Projet intégrateur Systèmes & Réseaux réalisé dans le cadre du Bootcamp SR.

L'objectif est de construire, intégrer, diagnostiquer et documenter une infrastructure complète en appliquant la démarche utilisée pendant le projet :

**Observer → Construire → Intégrer → Diagnostiquer → Prouver → Livrer**

Ce dépôt correspond à mon travail personnel réalisé dans le cadre du Projet J3.

Il regroupe la configuration de l'infrastructure, les contrôles réalisés, les preuves, les rapports ainsi que les fichiers permettant de reproduire et vérifier le projet.

Les principaux éléments étudiés sont :

- VMware et machines virtuelles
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
- validation automatique des preuves avec Python

Les captures sont conservées dans :

```text
evidence/
```

---

## Légende des résultats

![PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen) Test conforme à l'attendu

![DENY](https://img.shields.io/badge/R%C3%A9sultat-DENY-brightgreen) Refus attendu et correctement appliqué

![ECHEC](https://img.shields.io/badge/R%C3%A9sultat-ECHEC-red) Problème détecté

![EN COURS](https://img.shields.io/badge/%C3%89tat-EN%20COURS-lightgrey) Élément restant à réaliser ou documenter

---

# 1. Architecture du projet

Le projet est composé de deux parties :

- une infrastructure systèmes sous VMware
- une infrastructure réseau sous Cisco Packet Tracer

---

## 1.1 Infrastructure VMware

Domaine Active Directory :

```text
esnlab.local
```

| Équipement | Rôle | Adresse |
|---|---|---|
| pfSense | Passerelle du lab | 192.168.10.1/24 |
| DC01 | AD DS / DNS / DHCP | 192.168.10.10/24 |
| FILE01 | Serveur de fichiers | 192.168.10.20/24 |
| CLIENT01 | Poste client domaine | DHCP |

Les machines Windows utilisent le LAN Segment VMware :

```text
Projet J3
```

### Vue générale du lab

<p align="center">
  <img src="evidence/VMware/01_VMware_Lab.png" alt="Vue générale du lab VMware" width="850">
</p>

**Lecture de la capture :**

- les différentes VM du projet sont présentes
- DC01 assure les services Active Directory, DNS et DHCP
- FILE01 assure le rôle de serveur de fichiers
- CLIENT01 représente le poste client du domaine
- pfSense assure la passerelle du réseau VMware

---

## 1.2 Infrastructure Packet Tracer

La maquette réseau est séparée en deux VLAN.

| VLAN | Usage | Réseau | Passerelle |
|---|---|---|---|
| VLAN 10 | Utilisateurs | 192.168.2.0/25 | 192.168.2.1 |
| VLAN 20 | Serveurs | 192.168.2.128/25 | 192.168.2.129 |

Le routage entre les deux VLAN est assuré par R1 avec des sous-interfaces 802.1Q.

Adresse utilisée pour CLIENT01 :

```text
192.168.2.11/25
```

Adresse utilisée pour FILE01 :

```text
192.168.2.140/25
```

---

# 2. Baseline et état de référence

Avant les modifications, plusieurs informations sont conservées afin de disposer d'un état de référence.

Le dossier :

```text
evidence/baseline/
```

contient :

```text
dns-before.txt
ipconfig-all.txt
net-adapters.txt
route-print.txt
```

Ces fichiers permettent de conserver l'état réseau observé et de disposer d'éléments de comparaison lors des diagnostics.

---

## 2.1 Paramètres des machines virtuelles

### DC01

<p align="center">
  <img src="evidence/VMware/02_DC01_Parametres_VM.png" alt="Paramètres DC01" width="850">
</p>

**Lecture de la capture :**

- les ressources attribuées à DC01 sont visibles
- la carte réseau virtuelle est reliée au réseau prévu pour le lab

### FILE01

<p align="center">
  <img src="evidence/VMware/03_FILE01_Parametres_VM.png" alt="Paramètres FILE01" width="850">
</p>

**Lecture de la capture :**

- FILE01 dispose des ressources nécessaires à son rôle
- sa carte réseau est reliée au LAN du projet

### CLIENT01

<p align="center">
  <img src="evidence/VMware/04_CLIENT01_Parametres_VM.png" alt="Paramètres CLIENT01" width="850">
</p>

**Lecture de la capture :**

- CLIENT01 dispose des ressources nécessaires
- le poste client utilise le même réseau de laboratoire que les serveurs

---

## 2.2 Snapshots et retour arrière

Des snapshots VMware sont présents afin de permettre un retour rapide à un état précédent.

### DC01

<p align="center">
  <img src="evidence/VMware/06_DC01_Snapshot.png" alt="Snapshots DC01" width="850">
</p>

### FILE01

<p align="center">
  <img src="evidence/VMware/07_FILE01_Snapshot.png" alt="Snapshots FILE01" width="850">
</p>

### CLIENT01

<p align="center">
  <img src="evidence/VMware/08_CLIENT01_Snapshot.png" alt="Snapshots CLIENT01" width="850">
</p>

**Lecture des captures :**

- chaque machine possède un point de retour
- ces points permettent de sécuriser les modifications réalisées dans le lab

> Un snapshot VMware est un mécanisme de retour arrière rapide. Il ne constitue pas une sauvegarde indépendante car il reste dépendant des fichiers de la VM et du stockage de l'hôte.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 3. Active Directory et DNS

DC01 possède les rôles :

- AD DS
- DNS
- DHCP

L'objectif du contrôle est de vérifier que le domaine `esnlab.local` est résolu et que les services Active Directory sont localisables.

Commandes utilisées :

```powershell
Resolve-DnsName esnlab.local
Resolve-DnsName _ldap._tcp.dc._msdcs.esnlab.local -Type SRV
Resolve-DnsName _kerberos._tcp.dc._msdcs.esnlab.local -Type SRV
nltest /dsgetdc:esnlab.local
```

<p align="center">
  <img src="evidence/VMware/09_DC01_DNS_SRV.png" alt="Contrôle DNS et SRV" width="850">
</p>

**Lecture de la capture :**

- le domaine `esnlab.local` est résolu
- les enregistrements SRV LDAP sont présents
- les enregistrements SRV Kerberos sont présents
- DC01 est localisé comme contrôleur de domaine

Un contrôle est également effectué depuis CLIENT01.

<p align="center">
  <img src="evidence/VMware/24_CLIENT01_Reseau_DNS.png" alt="Contrôle réseau et DNS CLIENT01" width="850">
</p>

**Conclusion :**

CLIENT01 utilise correctement le DNS du domaine et peut localiser les services Active Directory.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 4. Active Directory - OU, utilisateurs et groupes

L'annuaire est organisé avec plusieurs unités d'organisation :

- Compta
- Support
- Postes
- Serveurs

<p align="center">
  <img src="evidence/VMware/10_AD_OU_Utilisateurs_Groupes.PNG" alt="OU utilisateurs et groupes" width="850">
</p>

**Lecture de la capture :**

- les OU nécessaires au projet sont présentes
- les utilisateurs utilisés pour les tests sont présents
- les groupes nécessaires à la gestion des permissions sont créés

---

## 4.1 Méthode AGDLP

La gestion des droits suit la logique AGDLP :

```text
Account
   |
   v
Global Group
   |
   v
Domain Local Group
   |
   v
Permission
```

Dans le projet :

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
  <img src="evidence/VMware/11_AD_AGDLP.png" alt="Chaîne AGDLP" width="850">
</p>

**Lecture de la capture :**

- Alice appartient à `GG_Compta`
- `GG_Compta` appartient à `DL_Partage_Compta_RW`
- les permissions sont attribuées au groupe local de domaine

**Conclusion :**

les droits ne sont pas attribués directement à l'utilisateur. Ils sont gérés par groupes.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 5. DHCP

Le service DHCP est installé sur DC01.

Configuration attendue pour CLIENT01 :

```text
Réseau      : 192.168.10.0/24
Passerelle  : 192.168.10.1
DNS         : 192.168.10.10
Domaine     : esnlab.local
```

---

## 5.1 Configuration DHCP sur DC01

<p align="center">
  <img src="evidence/VMware/12_DC01_DHCP.png" alt="Configuration DHCP DC01" width="850">
</p>

**Lecture de la capture :**

- le serveur DHCP est présent
- l'étendue est active
- les paramètres distribués correspondent au réseau du lab

---

## 5.2 Configuration reçue par CLIENT01

<p align="center">
  <img src="evidence/VMware/13_CLIENT01_DHCP.png" alt="Bail DHCP CLIENT01" width="850">
</p>

**Lecture de la capture :**

CLIENT01 reçoit :

- une adresse IPv4 du bon réseau
- le masque attendu
- la passerelle `192.168.10.1`
- le serveur DNS `192.168.10.10`
- le suffixe DNS `esnlab.local`

**Conclusion :**

le bail DHCP reçu par CLIENT01 est cohérent avec la configuration prévue.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 6. CLIENT01 et appartenance au domaine

CLIENT01 doit être membre du domaine :

```text
esnlab.local
```

Commandes utilisées :

```powershell
ipconfig /all
Resolve-DnsName esnlab.local
nltest /dsgetdc:esnlab.local
```

<p align="center">
  <img src="evidence/VMware/14_CLIENT01_Domaine.png" alt="CLIENT01 membre du domaine" width="850">
</p>

**Lecture de la capture :**

- CLIENT01 appartient au domaine `esnlab.local`

Contrôle réseau et DNS :

<p align="center">
  <img src="evidence/VMware/24_CLIENT01_Reseau_DNS.png" alt="CLIENT01 réseau et DNS" width="850">
</p>

**Conclusion :**

CLIENT01 communique correctement avec l'infrastructure du domaine.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 7. FILE01 et partage Compta

FILE01 assure le rôle de serveur de fichiers.

Partages utilisés :

```text
\\FILE01\Partages
\\FILE01\Compta
```

---

## 7.1 Partages présents

<p align="center">
  <img src="evidence/VMware/15_FILE01_Partages.png" alt="Partages FILE01" width="850">
</p>

**Lecture de la capture :**

- le partage `Partages` est présent
- le partage protégé `Compta` est présent

---

## 7.2 Permissions SMB

<p align="center">
  <img src="evidence/VMware/16_FILE01_SMB.png" alt="Permissions SMB" width="850">
</p>

**Lecture de la capture :**

- les permissions de partage sont attribuées aux groupes prévus

---

## 7.3 Permissions NTFS

<p align="center">
  <img src="evidence/VMware/17_FILE01_Droits.png" alt="Permissions NTFS" width="850">
</p>

**Lecture de la capture :**

- les groupes disposent des droits correspondant à leur rôle
- les permissions NTFS complètent les permissions de partage

**Conclusion :**

l'accès au partage Compta est contrôlé par les groupes Active Directory ainsi que par les permissions SMB et NTFS.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 8. GPO J2-Test

La GPO `J2-Test` permet de monter le lecteur réseau :

```text
P:
```

vers :

```text
\\FILE01\Partages
```

---

## 8.1 Configuration de la GPO

<p align="center">
  <img src="evidence/VMware/18_GPO_J2_Test.png" alt="Configuration GPO J2-Test" width="850">
</p>

**Lecture de la capture :**

- la GPO existe
- le lecteur réseau est configuré vers le partage prévu

---

## 8.2 Vérification sur CLIENT01

Commandes :

```powershell
gpupdate /force
gpresult /r
```

<p align="center">
  <img src="evidence/VMware/20_CLIENT01_GPO_Appliquee.png" alt="GPO appliquée" width="850">
</p>

**Lecture de la capture :**

- la GPO `J2-Test` apparaît dans les stratégies appliquées

---

## 8.3 Lecteur réseau P:

<p align="center">
  <img src="evidence/VMware/21_CLIENT01_Lecteur_P.png" alt="Lecteur réseau P" width="850">
</p>

**Lecture de la capture :**

le lecteur `P:` est bien présent sur CLIENT01.

**Conclusion :**

la GPO est présente sur le domaine et son application est confirmée côté client.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 9. Test des droits utilisateurs

Le partage testé est :

```text
\\FILE01\Compta
```

Deux utilisateurs sont utilisés afin de vérifier les droits.

---

## 9.1 Alice - accès autorisé

Alice appartient à la chaîne AGDLP autorisée.

Commandes utilisées :

```powershell
dir \\FILE01\Compta
echo Test Alice > \\FILE01\Compta\preuve_alice.txt
dir \\FILE01\Compta
```

<p align="center">
  <img src="evidence/VMware/22_Alice_PASS.png" alt="Alice PASS" width="850">
</p>

**Lecture de la capture :**

- Alice accède au partage
- elle peut créer un fichier

**Conclusion :**

les permissions prévues pour Alice fonctionnent.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 9.2 Bob - accès refusé

Bob possède un compte du domaine mais ne fait pas partie du groupe `GG_Compta`.

<p align="center">
  <img src="evidence/VMware/29_AD_Bob_Hors_Compta.png" alt="Bob hors groupe Compta" width="850">
</p>

Commande utilisée :

```powershell
dir \\FILE01\Compta
```

<p align="center">
  <img src="evidence/VMware/23_Bob_DENY.png" alt="Bob DENY" width="850">
</p>

**Lecture des captures :**

- Bob n'est pas membre du groupe autorisé
- l'accès au partage Compta lui est refusé

**Conclusion :**

le refus est le comportement attendu et confirme que les permissions sont correctement appliquées.

![Résultat DENY](https://img.shields.io/badge/R%C3%A9sultat-DENY-brightgreen)

---

# 10. Validation réseau Packet Tracer

La partie réseau vérifie :

- VLAN 10
- VLAN 20
- ports access
- trunks 802.1Q
- routage inter-VLAN
- tests de connectivité

---

## 10.1 SW1 - VLAN et trunk

Commandes utilisées :

```text
show vlan brief
show interfaces trunk
```

<p align="center">
  <img src="evidence/PacketTracer/01%20-%20CTRL%20-%20SW1.png" alt="Contrôle SW1" width="850">
</p>

**Lecture de la capture :**

- le VLAN 10 est présent
- le port utilisateur appartient au VLAN 10
- le lien entre SW1 et SW2 fonctionne en trunk
- les VLAN 10 et 20 sont transportés

**Conclusion :**

SW1 est correctement configuré.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 10.2 SW2 - VLAN et trunks

Commandes utilisées :

```text
show vlan brief
show interfaces trunk
```

<p align="center">
  <img src="evidence/PacketTracer/02%20-%20CTRL%20-%20SW2.png" alt="Contrôle SW2" width="850">
</p>

**Lecture de la capture :**

- le port serveur appartient au VLAN 20
- les trunks sont actifs
- les VLAN 10 et 20 sont transportés

**Conclusion :**

SW2 assure correctement le transport des VLAN.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 10.3 R1 - routage inter-VLAN

Commandes utilisées :

```text
show ip interface brief
show ip route
```

<p align="center">
  <img src="evidence/PacketTracer/03%20-%20CTRL%20-%20R1.png" alt="Contrôle R1" width="850">
</p>

**Lecture de la capture :**

- les sous-interfaces utilisées pour les VLAN sont actives
- `192.168.2.0/25` est directement connecté
- `192.168.2.128/25` est directement connecté

**Conclusion :**

R1 possède les routes nécessaires au routage entre les VLAN 10 et 20.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 10.4 Tests de connectivité

Tests réalisés depuis CLIENT01 :

```text
ping 192.168.2.1
ping 192.168.2.129
ping 192.168.2.140
```

<p align="center">
  <img src="evidence/PacketTracer/04%20-%20CTRL%20-%20PC%20CLIENT%20-%20PING.png" alt="Tests de ping" width="850">
</p>

**Lecture de la capture :**

- la passerelle VLAN 10 répond
- la passerelle VLAN 20 répond
- FILE01 répond
- aucune perte de paquets n'est constatée

**Conclusion :**

la communication entre les deux VLAN fonctionne.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

# 11. Maquette Cisco Packet Tracer

Le fichier Packet Tracer utilisé pour la partie réseau est disponible directement dans le dépôt.

## Télécharger la maquette Packet Tracer

[![Télécharger la maquette Packet Tracer](https://img.shields.io/badge/T%C3%A9l%C3%A9charger-Maquette%20Packet%20Tracer-blue?logo=cisco)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/maquette/Sup2Vinci%20-%20Projet_Reseau_VLAN_InterVLAN.pkt)

**Fichier :** `Sup2Vinci - Projet_Reseau_VLAN_InterVLAN.pkt`

Le fichier permet de consulter directement :

- la topologie réseau
- les VLAN 10 et 20
- les ports access
- les trunks 802.1Q
- les sous-interfaces de R1
- le routage inter-VLAN
- le plan d'adressage
- les configurations utilisées pour les tests

---

# 12. Sauvegarde et retour arrière

Les snapshots VMware servent actuellement de points de retour rapides.

Ils ne remplacent pas une sauvegarde indépendante.

Une solution de sauvegarde Windows sera mise en place séparément.

L'objectif sera de vérifier :

```text
Etat initial
     |
     v
Sauvegarde
     |
     v
Modification / suppression
     |
     v
Restauration
     |
     v
Contrôle du résultat
```

Aucun résultat PASS ne sera déclaré avant un véritable test de restauration.

![EN COURS](https://img.shields.io/badge/%C3%89tat-EN%20COURS-lightgrey)

---

# 13. Incidents et diagnostic

Le sujet prévoit une phase de diagnostic avec des pannes limitées et contrôlées.

La méthode utilisée sera :

```text
Etat sain
   |
   v
Preuve AVANT
   |
   v
Incident
   |
   v
Diagnostic
   |
   v
Correction minimale
   |
   v
Même test
   |
   v
Preuve APRES
```

| Incident | Contrôle | État |
|---|---|---|
| CLIENT01 joint DC01 par IP mais pas `esnlab.local` | DNS / Resolve-DnsName | À réaliser |
| GPO J2-Test absente | gpresult / portée GPO | À réaliser |
| Ping inter-VLAN KO | VLAN / trunk / route | À réaliser |
| Bail DHCP incohérent | scope / options / renouvellement | À réaliser |
| Mauvais média de démarrage VM | boot / rollback | À réaliser |

Les preuves avant/après seront ajoutées après réalisation des incidents.

![EN COURS](https://img.shields.io/badge/%C3%89tat-EN%20COURS-lightgrey)

---

# 14. Recette actuelle

| Test | Attendu | Observé | Résultat |
|---|---|---|---|
| Boot / état des VM | PASS | VM opérationnelles et snapshots présents | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| DNS domaine / SRV | PASS | Domaine et services AD localisés | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Bail DHCP cohérent | PASS | IP, passerelle et DNS cohérents | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Routage inter-VLAN | PASS | Routes présentes et pings réussis | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Alice vers Compta | PASS | Accès et écriture autorisés | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| Bob vers Compta | DENY | Accès refusé | ![DENY](https://img.shields.io/badge/DENY-brightgreen) |

Le `DENY` de Bob correspond au comportement attendu.

---

# 15. Vérification automatique avec Python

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

## 15.1 Exécution locale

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

## 15.2 GitHub Actions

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

# 16. Rapports

Les rapports détaillés du projet sont disponibles ci-dessous.

## Rapport Packet Tracer

Ce rapport présente la mise en place et la validation de la partie réseau du projet.

[![Télécharger le rapport Packet Tracer](https://img.shields.io/badge/T%C3%A9l%C3%A9charger-Rapport%20Packet%20Tracer-blue?logo=cisco)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/rapports/01_-_Benoit_CARRIC_Rapport_Validation_Maquette_Reseau_Packet_Tracer.pdf)

**Fichier :** `01_-_Benoit_CARRIC_Rapport_Validation_Maquette_Reseau_Packet_Tracer.pdf`

Le rapport reprend :

- la topologie réseau
- le plan d'adressage
- les VLAN 10 et 20
- les ports access
- les trunks 802.1Q
- la configuration de R1
- le routage inter-VLAN
- les commandes de contrôle
- les tests de connectivité
- les preuves de validation

---

## Rapport VMware

Ce rapport présente la mise en place et la validation de l'infrastructure systèmes sous VMware.

[![Télécharger le rapport VMware](https://img.shields.io/badge/T%C3%A9l%C3%A9charger-Rapport%20VMware-blue?logo=vmware)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/rapports/02_-_Benoit_CARRIC_Rapport_VMware.pdf)

**Fichier :** `02_-_Benoit_CARRIC_Rapport_VMware.pdf`

Le rapport reprend :

- l'infrastructure VMware
- pfSense
- DC01
- Active Directory
- DNS
- DHCP
- FILE01
- les partages SMB
- les droits NTFS
- la méthode AGDLP
- la GPO
- CLIENT01
- les tests Alice et Bob
- la recette finale

---

# 17. Organisation du dépôt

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
|-- maquette
|   `-- Sup2Vinci - Projet_Reseau_VLAN_InterVLAN.pkt
|
|-- rapports
|   |-- 01_-_Benoit_CARRIC_Rapport_Validation_Maquette_Reseau_Packet_Tracer.pdf
|   |-- 02_-_Benoit_CARRIC_Rapport_VMware.pdf
|   `-- README.md
|
`-- evidence
    |
    |-- baseline
    |   |-- dns-before.txt
    |   |-- ipconfig-all.txt
    |   |-- net-adapters.txt
    |   `-- route-print.txt
    |
    |-- PacketTracer
    |   |-- 01 - CTRL - SW1.png
    |   |-- 02 - CTRL - SW2.png
    |   |-- 03 - CTRL - R1.png
    |   |-- 04 - CTRL - PC CLIENT - PING.png
    |   `-- README.md
    |
    `-- VMware
        |-- captures de validation
        `-- README.md
```

---

# 18. Restitution

La restitution finale doit présenter le projet en environ 90 secondes.

La structure prévue est :

```text
Symptôme
   |
   v
Première couche en défaut
   |
   v
Correction minimale
   |
   v
Preuve avant / après
   |
   v
Limite du test
```

Cette partie sera finalisée après la réalisation des incidents.

![EN COURS](https://img.shields.io/badge/%C3%89tat-EN%20COURS-lightgrey)

---

# État actuel du projet

La partie construction et intégration est actuellement opérationnelle.

Les contrôles réalisés valident :

- les VM
- les snapshots
- Active Directory
- DNS
- DHCP
- CLIENT01 dans le domaine
- GPO
- FILE01
- SMB
- NTFS
- AGDLP
- Alice PASS
- Bob DENY
- VLAN 10 et VLAN 20
- trunks
- routage inter-VLAN
- tests de connectivité
- validation Python des preuves

Restent principalement à réaliser :

- la sauvegarde et le test de restauration
- les incidents contrôlés
- les preuves avant/après
- la restitution finale

---

<div align="center">

**Benoît CARRIC - B3 SRC 2026-2027 - Sup de Vinci**

</div>