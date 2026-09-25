# 01 - Architecture & baseline

[Accueil](../README.md) | [Active Directory & DNS →](02-active-directory-dns.md)

> [!NOTE]
> Topologie, plan d'adressage, ressources VM, snapshots et état de référence avant modification.

---

## Schéma logique VMware

```mermaid
flowchart LR
    WAN[Internet / NAT] --> PFS[pfSense<br/>LAN 192.168.10.1]
    PFS --> LAN[LAN Segment<br/>Projet J3]
    LAN --> DC[DC01<br/>192.168.10.10<br/>AD DS / DNS / DHCP]
    LAN --> FILE[FILE01<br/>192.168.10.20<br/>SMB]
    LAN --> CLIENT[CLIENT01<br/>DHCP<br/>Membre esnlab.local]
```

## Schéma logique Packet Tracer

```mermaid
flowchart LR
    PC[CLIENT01<br/>192.168.2.11/25<br/>VLAN 10] --> SW1[SW1]
    SW1 -- Trunk 802.1Q --> SW2[SW2]
    SW2 --> FILE[FILE01<br/>192.168.2.140/25<br/>VLAN 20]
    SW2 -- Trunk 802.1Q --> R1[R1<br/>G0/0/0.10 = 192.168.2.1<br/>G0/0/0.20 = 192.168.2.129]
```


---

## 1. Architecture du projet

Le projet est composé de deux parties :

- une infrastructure systèmes sous VMware
- une infrastructure réseau sous Cisco Packet Tracer

---

### 1.1 Infrastructure VMware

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

#### Vue générale du lab

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Vue générale du lab VMware</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/01_VMware_Lab.png" alt="Vue générale du lab VMware" width="850">
</p>

</details>

**Lecture de la capture :**

- les différentes VM du projet sont présentes
- DC01 assure les services Active Directory, DNS et DHCP
- FILE01 assure le rôle de serveur de fichiers
- CLIENT01 représente le poste client du domaine
- pfSense assure la passerelle du réseau VMware

---

### 1.2 Infrastructure Packet Tracer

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

---

## 2. Baseline et état de référence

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

### 2.1 Paramètres des machines virtuelles

#### DC01

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Paramètres DC01</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/02_DC01_Parametres_VM.png" alt="Paramètres DC01" width="850">
</p>

</details>

**Lecture de la capture :**

- les ressources attribuées à DC01 sont visibles
- la carte réseau virtuelle est reliée au réseau prévu pour le lab

#### FILE01

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Paramètres FILE01</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/03_FILE01_Parametres_VM.png" alt="Paramètres FILE01" width="850">
</p>

</details>

**Lecture de la capture :**

- FILE01 dispose des ressources nécessaires à son rôle
- sa carte réseau est reliée au LAN du projet

#### CLIENT01

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Paramètres CLIENT01</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/04_CLIENT01_Parametres_VM.png" alt="Paramètres CLIENT01" width="850">
</p>

</details>

**Lecture de la capture :**

- CLIENT01 dispose des ressources nécessaires
- le poste client utilise le même réseau de laboratoire que les serveurs

---

### 2.2 Snapshots et retour arrière

Des snapshots VMware sont présents afin de permettre un retour rapide à un état précédent.

#### DC01

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Snapshots DC01</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/06_DC01_Snapshot.png" alt="Snapshots DC01" width="850">
</p>

</details>

#### FILE01

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Snapshots FILE01</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/07_FILE01_Snapshot.png" alt="Snapshots FILE01" width="850">
</p>

</details>

#### CLIENT01

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Snapshots CLIENT01</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/08_CLIENT01_Snapshot.png" alt="Snapshots CLIENT01" width="850">
</p>

</details>

**Lecture des captures :**

- chaque machine possède un point de retour
- ces points permettent de sécuriser les modifications réalisées dans le lab

> Un snapshot VMware est un mécanisme de retour arrière rapide. Il ne constitue pas une sauvegarde indépendante car il reste dépendant des fichiers de la VM et du stockage de l'hôte.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

[Accueil](../README.md) | [Active Directory & DNS →](02-active-directory-dns.md)
