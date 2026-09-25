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

<details>
<summary><strong>Voir la capture - Vue générale du lab VMware</strong></summary>

<p align="center">
  <img src="evidence/VMware/01_VMware_Lab.png" alt="Vue générale du lab VMware" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Paramètres DC01</strong></summary>

<p align="center">
  <img src="evidence/VMware/02_DC01_Parametres_VM.png" alt="Paramètres DC01" width="850">
</p>

</details>

**Lecture de la capture :**

- les ressources attribuées à DC01 sont visibles
- la carte réseau virtuelle est reliée au réseau prévu pour le lab

### FILE01

<details>
<summary><strong>Voir la capture - Paramètres FILE01</strong></summary>

<p align="center">
  <img src="evidence/VMware/03_FILE01_Parametres_VM.png" alt="Paramètres FILE01" width="850">
</p>

</details>

**Lecture de la capture :**

- FILE01 dispose des ressources nécessaires à son rôle
- sa carte réseau est reliée au LAN du projet

### CLIENT01

<details>
<summary><strong>Voir la capture - Paramètres CLIENT01</strong></summary>

<p align="center">
  <img src="evidence/VMware/04_CLIENT01_Parametres_VM.png" alt="Paramètres CLIENT01" width="850">
</p>

</details>

**Lecture de la capture :**

- CLIENT01 dispose des ressources nécessaires
- le poste client utilise le même réseau de laboratoire que les serveurs

---

## 2.2 Snapshots et retour arrière

Des snapshots VMware sont présents afin de permettre un retour rapide à un état précédent.

### DC01

<details>
<summary><strong>Voir la capture - Snapshots DC01</strong></summary>

<p align="center">
  <img src="evidence/VMware/06_DC01_Snapshot.png" alt="Snapshots DC01" width="850">
</p>

</details>

### FILE01

<details>
<summary><strong>Voir la capture - Snapshots FILE01</strong></summary>

<p align="center">
  <img src="evidence/VMware/07_FILE01_Snapshot.png" alt="Snapshots FILE01" width="850">
</p>

</details>

### CLIENT01

<details>
<summary><strong>Voir la capture - Snapshots CLIENT01</strong></summary>

<p align="center">
  <img src="evidence/VMware/08_CLIENT01_Snapshot.png" alt="Snapshots CLIENT01" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Contrôle DNS et SRV</strong></summary>

<p align="center">
  <img src="evidence/VMware/09_DC01_DNS_SRV.png" alt="Contrôle DNS et SRV" width="850">
</p>

</details>

**Lecture de la capture :**

- le domaine `esnlab.local` est résolu
- les enregistrements SRV LDAP sont présents
- les enregistrements SRV Kerberos sont présents
- DC01 est localisé comme contrôleur de domaine

Un contrôle est également effectué depuis CLIENT01.

<details>
<summary><strong>Voir la capture - Contrôle réseau et DNS CLIENT01</strong></summary>

<p align="center">
  <img src="evidence/VMware/24_CLIENT01_Reseau_DNS.png" alt="Contrôle réseau et DNS CLIENT01" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - OU utilisateurs et groupes</strong></summary>

<p align="center">
  <img src="evidence/VMware/10_AD_OU_Utilisateurs_Groupes.PNG" alt="OU utilisateurs et groupes" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Chaîne AGDLP</strong></summary>

<p align="center">
  <img src="evidence/VMware/11_AD_AGDLP.png" alt="Chaîne AGDLP" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Configuration DHCP DC01</strong></summary>

<p align="center">
  <img src="evidence/VMware/12_DC01_DHCP.png" alt="Configuration DHCP DC01" width="850">
</p>

</details>

**Lecture de la capture :**

- le serveur DHCP est présent
- l'étendue est active
- les paramètres distribués correspondent au réseau du lab

---

## 5.2 Configuration reçue par CLIENT01

<details>
<summary><strong>Voir la capture - Bail DHCP CLIENT01</strong></summary>

<p align="center">
  <img src="evidence/VMware/13_CLIENT01_DHCP.png" alt="Bail DHCP CLIENT01" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - CLIENT01 membre du domaine</strong></summary>

<p align="center">
  <img src="evidence/VMware/14_CLIENT01_Domaine.png" alt="CLIENT01 membre du domaine" width="850">
</p>

</details>

**Lecture de la capture :**

- CLIENT01 appartient au domaine `esnlab.local`

Contrôle réseau et DNS :

<details>
<summary><strong>Voir la capture - CLIENT01 réseau et DNS</strong></summary>

<p align="center">
  <img src="evidence/VMware/24_CLIENT01_Reseau_DNS.png" alt="CLIENT01 réseau et DNS" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Partages FILE01</strong></summary>

<p align="center">
  <img src="evidence/VMware/15_FILE01_Partages.png" alt="Partages FILE01" width="850">
</p>

</details>

**Lecture de la capture :**

- le partage `Partages` est présent
- le partage protégé `Compta` est présent

---

## 7.2 Permissions SMB

<details>
<summary><strong>Voir la capture - Permissions SMB</strong></summary>

<p align="center">
  <img src="evidence/VMware/16_FILE01_SMB.png" alt="Permissions SMB" width="850">
</p>

</details>

**Lecture de la capture :**

- les permissions de partage sont attribuées aux groupes prévus

---

## 7.3 Permissions NTFS

<details>
<summary><strong>Voir la capture - Permissions NTFS</strong></summary>

<p align="center">
  <img src="evidence/VMware/17_FILE01_Droits.png" alt="Permissions NTFS" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Configuration GPO J2-Test</strong></summary>

<p align="center">
  <img src="evidence/VMware/18_GPO_J2_Test.png" alt="Configuration GPO J2-Test" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - GPO appliquée</strong></summary>

<p align="center">
  <img src="evidence/VMware/20_CLIENT01_GPO_Appliquee.png" alt="GPO appliquée" width="850">
</p>

</details>

**Lecture de la capture :**

- la GPO `J2-Test` apparaît dans les stratégies appliquées

---

## 8.3 Lecteur réseau P:

<details>
<summary><strong>Voir la capture - Lecteur réseau P</strong></summary>

<p align="center">
  <img src="evidence/VMware/21_CLIENT01_Lecteur_P.png" alt="Lecteur réseau P" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Alice PASS</strong></summary>

<p align="center">
  <img src="evidence/VMware/22_Alice_PASS.png" alt="Alice PASS" width="850">
</p>

</details>

**Lecture de la capture :**

- Alice accède au partage
- elle peut créer un fichier

**Conclusion :**

les permissions prévues pour Alice fonctionnent.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 9.2 Bob - accès refusé

Bob possède un compte du domaine mais ne fait pas partie du groupe `GG_Compta`.

<details>
<summary><strong>Voir la capture - Bob hors groupe Compta</strong></summary>

<p align="center">
  <img src="evidence/VMware/29_AD_Bob_Hors_Compta.png" alt="Bob hors groupe Compta" width="850">
</p>

</details>

Commande utilisée :

```powershell
dir \\FILE01\Compta
```

<details>
<summary><strong>Voir la capture - Bob DENY</strong></summary>

<p align="center">
  <img src="evidence/VMware/23_Bob_DENY.png" alt="Bob DENY" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Contrôle SW1</strong></summary>

<p align="center">
  <img src="evidence/PacketTracer/01%20-%20CTRL%20-%20SW1.png" alt="Contrôle SW1" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Contrôle SW2</strong></summary>

<p align="center">
  <img src="evidence/PacketTracer/02%20-%20CTRL%20-%20SW2.png" alt="Contrôle SW2" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Contrôle R1</strong></summary>

<p align="center">
  <img src="evidence/PacketTracer/03%20-%20CTRL%20-%20R1.png" alt="Contrôle R1" width="850">
</p>

</details>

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

<details>
<summary><strong>Voir la capture - Tests de ping</strong></summary>

<p align="center">
  <img src="evidence/PacketTracer/04%20-%20CTRL%20-%20PC%20CLIENT%20-%20PING.png" alt="Tests de ping" width="850">
</p>

</details>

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

# 12. Sauvegarde et restauration

Les snapshots VMware permettent un retour arrière rapide, mais ils ne remplacent pas une sauvegarde indépendante.

Pour compléter le mécanisme de rollback, une sauvegarde Windows a été mise en place depuis `DC01` vers un partage réseau hébergé sur `FILE01`.

Partage utilisé :

```text
\\FILE01\Backups$
```

---

## 12.1 Préparation de la sauvegarde

Windows Server Backup a été installé sur `DC01`.

<details>
<summary><strong>Voir la capture - Windows Server Backup installé</strong></summary>

<p align="center">
  <img src="evidence/Sauvegarde/35_DC01_Windows_Server_Backup_Installe.png" alt="Windows Server Backup installé" width="850">
</p>

</details>

Un dossier de test a ensuite été créé sur `DC01` :

```text
C:\TEST_BACKUP
```

avec le fichier :

```text
preuve.txt
```

<details>
<summary><strong>Voir la capture - Répertoire de test avant sauvegarde</strong></summary>

<p align="center">
  <img src="evidence/Sauvegarde/36_DC01_Repertoire_TEST_BACKUP.png" alt="Répertoire de test avant sauvegarde" width="850">
</p>

</details>

Contenu du fichier :

```text
PREUVE SAUVEGARDE PROJET J3
```

Le hash SHA256 du fichier est relevé avant sauvegarde afin de pouvoir vérifier son intégrité après restauration.

<details>
<summary><strong>Voir la capture - Hash avant sauvegarde</strong></summary>

<p align="center">
  <img src="evidence/Sauvegarde/38_DC01_Fichier_Hash_Avant_Sauvegarde.png" alt="Hash avant sauvegarde" width="850">
</p>

</details>

---

## 12.2 Sauvegarde vers FILE01

Commande utilisée :

```powershell
wbadmin start backup -backupTarget:\\FILE01\Backups$ -include:C:\TEST_BACKUP -vssCopy -quiet
```

<details>
<summary><strong>Voir la capture - Sauvegarde WBAdmin réussie</strong></summary>

<p align="center">
  <img src="evidence/Sauvegarde/39_DC01_Sauvegarde_WBAdmin_PASS.png" alt="Sauvegarde WBAdmin réussie" width="850">
</p>

</details>

**Lecture de la capture :**

- la sauvegarde est lancée vers `\\FILE01\Backups$`
- le dossier `C:\TEST_BACKUP` est inclus
- l'opération se termine correctement

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 12.3 Suppression du fichier test

Après sauvegarde, le fichier est supprimé volontairement.

Commandes utilisées :

```powershell
Remove-Item "C:\TEST_BACKUP\preuve.txt"
Test-Path "C:\TEST_BACKUP\preuve.txt"
```

<details>
<summary><strong>Voir la capture - Fichier supprimé avant restauration</strong></summary>

<p align="center">
  <img src="evidence/Sauvegarde/40_DC01_Fichier_Supprime.png" alt="Fichier supprimé avant restauration" width="850">
</p>

</details>

Le résultat :

```text
False
```

confirme que le fichier n'existe plus sur `DC01`.

---

## 12.4 Identification de la sauvegarde

La version disponible est contrôlée avec :

```powershell
wbadmin get versions -backupTarget:\\FILE01\Backups$
```

<details>
<summary><strong>Voir la capture - Version de sauvegarde WBAdmin</strong></summary>

<p align="center">
  <img src="evidence/Sauvegarde/41_DC01_WBAdmin_Version_Sauvegarde.png" alt="Version de sauvegarde WBAdmin" width="850">
</p>

</details>

Le contenu de la sauvegarde est ensuite vérifié avec :

```powershell
wbadmin get items -version:09/25/2026-20:17 -backupTarget:\\FILE01\Backups$ -machine:DC01
```

<details>
<summary><strong>Voir la capture - Contenu de la sauvegarde WBAdmin</strong></summary>

<p align="center">
  <img src="evidence/Sauvegarde/42_DC01_WBAdmin_Contenu_Sauvegarde.png" alt="Contenu de la sauvegarde WBAdmin" width="850">
</p>

</details>

---

## 12.5 Restauration

Commande utilisée :

```powershell
wbadmin start recovery -version:09/25/2026-20:17 -itemType:File -items:C:\TEST_BACKUP -backupTarget:\\FILE01\Backups$ -machine:DC01 -recursive -quiet
```

Après restauration :

```powershell
Get-Content "C:\TEST_BACKUP\preuve.txt"
Get-FileHash "C:\TEST_BACKUP\preuve.txt"
```

<details>
<summary><strong>Voir la capture - Restauration réussie</strong></summary>

<p align="center">
  <img src="evidence/Sauvegarde/43_DC01_Restauration_PASS.png" alt="Restauration réussie" width="850">
</p>

</details>

**Lecture de la capture :**

- `preuve.txt` est restauré
- son contenu est retrouvé
- son hash SHA256 est identique à celui relevé avant sauvegarde

**Conclusion :**

le test complet :

```text
Sauvegarde
   |
   v
Suppression
   |
   v
Restauration
   |
   v
Comparaison
```

est validé.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

> Limite du test : la sauvegarde est stockée sur FILE01 dans le même laboratoire VMware. Elle protège contre une suppression ou modification logique du fichier, mais pas contre la perte complète de l'hôte VMware ou du stockage hébergeant les deux VM.

---

# 13. Incidents et diagnostic

Plusieurs incidents contrôlés ont été provoqués afin de tester la méthode de diagnostic.

La démarche suivie est :

```text
Etat sain
   |
   v
Preuve avant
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
Même contrôle
   |
   v
Preuve après
```

---

## 13.1 Incident DNS

### État initial

CLIENT01 utilise normalement :

```text
192.168.10.10
```

comme serveur DNS.

<details>
<summary><strong>Voir la capture - DNS avant incident</strong></summary>

<p align="center">
  <img src="evidence/Incidents/DNS/44_CLIENT01_DNS_AVANT_Incident.png" alt="DNS avant incident" width="850">
</p>

</details>

### Incident

Le DNS de CLIENT01 est volontairement remplacé par :

```text
127.0.0.1
```

Commandes :

```powershell
Set-DnsClientServerAddress -InterfaceAlias "Ethernet0" -ServerAddresses 127.0.0.1
Clear-DnsClientCache

ping 192.168.10.10
Resolve-DnsName esnlab.local
```

<details>
<summary><strong>Voir la capture - Incident DNS</strong></summary>

<p align="center">
  <img src="evidence/Incidents/DNS/45_CLIENT01_Incident_DNS.png" alt="Incident DNS" width="850">
</p>

</details>

**Observation :**

- DC01 reste joignable par adresse IP
- la résolution de `esnlab.local` échoue

La couche réseau fonctionne donc encore, mais la couche DNS est en défaut.

### Correction

```powershell
Set-DnsClientServerAddress -InterfaceAlias "Ethernet0" -ResetServerAddresses
ipconfig /renew
Clear-DnsClientCache
```

Contrôles :

```powershell
Get-DnsClientServerAddress -AddressFamily IPv4
Resolve-DnsName esnlab.local
nltest /dsgetdc:esnlab.local
```

<details>
<summary><strong>Voir la capture - DNS après correction</strong></summary>

<p align="center">
  <img src="evidence/Incidents/DNS/46_CLIENT01_DNS_APRES_Correction.png" alt="DNS après correction" width="850">
</p>

</details>

**Conclusion :**

le DNS `192.168.10.10` est de nouveau utilisé et la résolution fonctionne.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 13.2 Incident GPO J2-Test

### État initial

Avant l'incident, `gpresult /r` montre que `J2-Test` est appliquée.

<details>
<summary><strong>Voir la capture - GPO avant incident</strong></summary>

<p align="center">
  <img src="evidence/Incidents/GPO/47_CLIENT01_GPO_AVANT_Incident.png" alt="GPO avant incident" width="850">
</p>

</details>

### Incident

Le lien de la GPO `J2-Test` est volontairement désactivé dans la console de gestion des stratégies de groupe.

<details>
<summary><strong>Voir la capture - Lien GPO désactivé</strong></summary>

<p align="center">
  <img src="evidence/Incidents/GPO/49_DC01_GPO_J2-Test_Lien_Desactive.png" alt="Lien GPO désactivé" width="850">
</p>

</details>

Sur CLIENT01 :

```powershell
gpupdate /force
gpresult /r
```

<details>
<summary><strong>Voir la capture - GPO absente après incident</strong></summary>

<p align="center">
  <img src="evidence/Incidents/GPO/50_CLIENT01_GPO_APRES_Incident.png" alt="GPO absente après incident" width="850">
</p>

</details>

**Observation :**

`J2-Test` apparaît comme désactivée au niveau du lien et n'est plus appliquée.

### Correction

Le lien `J2-Test` est réactivé puis les stratégies sont actualisées.

```powershell
gpupdate /force
gpresult /r
```

<details>
<summary><strong>Voir la capture - GPO après correction</strong></summary>

<p align="center">
  <img src="evidence/Incidents/GPO/51_CLIENT01_GPO_APRES_Correction.png" alt="GPO après correction" width="850">
</p>

</details>

**Conclusion :**

`J2-Test` est de nouveau appliquée sur CLIENT01.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 13.3 Incident inter-VLAN

### État initial

Sur R1, les sous-interfaces VLAN sont actives.

<details>
<summary><strong>Voir la capture - R1 avant incident</strong></summary>

<p align="center">
  <img src="evidence/Incidents/InterVLAN/52_R1_Interfaces_AVANT_Incident.png" alt="R1 avant incident" width="850">
</p>

</details>

### Incident

La sous-interface du VLAN 20 est arrêtée volontairement :

```text
enable
configure terminal
interface GigabitEthernet0/0/0.20
shutdown
end
```

Le test de communication vers FILE01 échoue.

<details>
<summary><strong>Voir la capture - Incident inter-VLAN</strong></summary>

<p align="center">
  <img src="evidence/Incidents/InterVLAN/53_PacketTracer_InterVLAN_Incident.png" alt="Incident inter-VLAN" width="850">
</p>

</details>

### Correction

La sous-interface est remise en service :

```text
enable
configure terminal
interface GigabitEthernet0/0/0.20
no shutdown
end
```

Puis le même test est relancé.

<details>
<summary><strong>Voir la capture - Inter-VLAN après correction</strong></summary>

<p align="center">
  <img src="evidence/Incidents/InterVLAN/54_PacketTracer_InterVLAN_APRES_Correction.png" alt="Inter-VLAN après correction" width="850">
</p>

</details>

**Conclusion :**

la communication inter-VLAN fonctionne de nouveau.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 13.4 Incident DHCP

### Incident

L'option passerelle du scope DHCP est volontairement modifiée sur DC01 :

```powershell
Set-DhcpServerv4OptionValue -ScopeId 192.168.10.0 -Router 192.168.10.254
```

CLIENT01 renouvelle ensuite son bail :

```powershell
ipconfig /release
ipconfig /renew
ipconfig
```

<details>
<summary><strong>Voir la capture - Incident DHCP</strong></summary>

<p align="center">
  <img src="evidence/Incidents/DHCP/55_CLIENT01_DHCP_Incident.png" alt="Incident DHCP" width="850">
</p>

</details>

**Observation :**

CLIENT01 reçoit :

```text
Passerelle par défaut : 192.168.10.254
```

au lieu de :

```text
192.168.10.1
```

### Correction

Sur DC01 :

```powershell
Set-DhcpServerv4OptionValue -ScopeId 192.168.10.0 -Router 192.168.10.1
```

Sur CLIENT01 :

```powershell
ipconfig /release
ipconfig /renew
ipconfig
```

<details>
<summary><strong>Voir la capture - DHCP après correction</strong></summary>

<p align="center">
  <img src="evidence/Incidents/DHCP/57_CLIENT01_DHCP_APRES_Correction.png" alt="DHCP après correction" width="850">
</p>

</details>

**Conclusion :**

CLIENT01 reçoit de nouveau la passerelle correcte :

```text
192.168.10.1
```

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 13.5 Incident de démarrage

### Incident

CLIENT01 est volontairement démarré sur l'image ISO Windows au lieu de son disque système.

<details>
<summary><strong>Voir la capture - Mauvais média de démarrage</strong></summary>

<p align="center">
  <img src="evidence/Incidents/Boot/58_CLIENT01_Incident_Mauvais_Boot.png" alt="Mauvais média de démarrage" width="850">
</p>

</details>

**Observation :**

la VM démarre sur le programme d'installation Windows au lieu du système déjà installé.

Aucune installation n'est lancée.

### Correction

Le média ISO est retiré de la chaîne de démarrage et CLIENT01 redémarre normalement sur son disque système.

<details>
<summary><strong>Voir la capture - Boot après correction</strong></summary>

<p align="center">
  <img src="evidence/Incidents/Boot/59_CLIENT01_Boot_APRES_Correction.png" alt="Boot après correction" width="850">
</p>

</details>

**Conclusion :**

la VM redémarre sur son système Windows normal et retrouve le domaine `ESNLAB`.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

## 13.6 Synthèse des incidents

| Incident | Symptôme | Première couche en défaut | Correction | Résultat |
|---|---|---|---|---|
| DNS | IP joignable mais nom non résolu | DNS | restauration du DNS DHCP | PASS |
| GPO | J2-Test absente | lien GPO | réactivation du lien | PASS |
| Inter-VLAN | ping FILE01 impossible | routage / sous-interface | `no shutdown` | PASS |
| DHCP | mauvaise passerelle reçue | option DHCP | passerelle remise à `.1` | PASS |
| Boot | démarrage sur ISO Windows | chaîne de boot | retrait du média ISO | PASS |

Les cinq incidents contrôlés ont été corrigés avec une modification minimale puis vérifiés avec un nouveau contrôle.

# 14. Recette finale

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
|   `-- 02_-_Benoit_CARRIC_Rapport_VMware.pdf
|
`-- evidence
    |
    |-- baseline
    |
    |-- PacketTracer
    |
    |-- VMware
    |
    |-- Sauvegarde
    |
    `-- Incidents
        |-- DNS
        |-- GPO
        |-- InterVLAN
        |-- DHCP
        `-- Boot
```

# 18. Restitution - 90 secondes

La restitution finale présente la démarche suivie pendant le projet :

```text
Problème
   |
   v
Diagnostic
   |
   v
Correction minimale
   |
   v
Preuve avant / après
   |
   v
Limite du test

---

# État actuel du projet

La construction, l'intégration, la sauvegarde et les tests d'incidents sont réalisés.

Les contrôles valident :

- VMware et snapshots
- Active Directory
- DNS
- DHCP
- CLIENT01 dans le domaine
- GPO
- FILE01
- SMB et NTFS
- AGDLP
- Alice PASS
- Bob DENY
- VLAN 10 et VLAN 20
- trunks
- routage inter-VLAN
- sauvegarde et restauration
- incident DNS
- incident GPO
- incident inter-VLAN
- incident DHCP
- incident de démarrage
- validation automatique Python

Il reste uniquement à finaliser la restitution de 90 secondes.

<div align="center">

**Benoît CARRIC - B3 SRC 2026-2027 - Sup de Vinci**

</div>
