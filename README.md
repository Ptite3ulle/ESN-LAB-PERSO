# Projet J3 (ESN-LAB-PERSO) - Systèmes et Réseaux

**Auteur : Benoît CARRIC**  
**Formation : B3 SRC 2026-2027 - Sup de Vinci**

---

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

Les configurations sont vérifiées par des commandes, des tests de connectivité et des captures stockées dans le dossier `evidence/`.

---

# 1. Infrastructure systèmes - VMware

## Architecture

| Équipement | Rôle | Adresse |
|---|---|---|
| pfSense | Passerelle du lab | 192.168.10.1/24 |
| DC01 | AD DS / DNS / DHCP | 192.168.10.10/24 |
| FILE01 | Serveur SMB | 192.168.10.20/24 |
| CLIENT01 | Poste client domaine | DHCP |

Domaine Active Directory :

```text
esnlab.local
```

Vue générale du lab VMware :

![Lab VMware](evidence/VMware/01_VMware_Lab.png)

---

## État des machines virtuelles

Les VM Windows utilisent le LAN Segment VMware `Projet J3`.

Les ressources, cartes réseau virtuelles et snapshots permettent de conserver un état de référence et de revenir rapidement à un état connu.

### DC01

![Paramètres DC01](evidence/VMware/02_DC01_Parametres_VM.png)

### FILE01

![Paramètres FILE01](evidence/VMware/03_FILE01_Parametres_VM.png)

### CLIENT01

![Paramètres CLIENT01](evidence/VMware/04_CLIENT01_Parametres_VM.png)

### Snapshots

![Snapshot DC01](evidence/VMware/06_DC01_Snapshot.png)

![Snapshot FILE01](evidence/VMware/07_FILE01_Snapshot.png)

![Snapshot CLIENT01](evidence/VMware/08_CLIENT01_Snapshot.png)

**Résultat : PASS**

---

# 2. Active Directory et DNS

DC01 assure les rôles :

- Active Directory Domain Services
- DNS
- DHCP

Le domaine utilisé est :

```text
esnlab.local
```

Commandes utilisées pour contrôler le domaine et les enregistrements SRV :

```powershell
Resolve-DnsName esnlab.local
Resolve-DnsName _ldap._tcp.dc._msdcs.esnlab.local -Type SRV
Resolve-DnsName _kerberos._tcp.dc._msdcs.esnlab.local -Type SRV
nltest /dsgetdc:esnlab.local
```

![Validation DNS et SRV](evidence/VMware/09_DC01_DNS_SRV.png)

## Organisation Active Directory

Les OU utilisées sont notamment :

- Compta
- Support
- Postes
- Serveurs

![OU utilisateurs et groupes](evidence/VMware/10_AD_OU_Utilisateurs_Groupes.PNG)

## Chaîne AGDLP

Alice appartient au groupe métier `GG_Compta`.

`GG_Compta` appartient au groupe local de domaine portant les permissions sur le partage.

![Validation AGDLP](evidence/VMware/11_AD_AGDLP.png)

**Résultat : PASS**

---

# 3. DHCP

DC01 distribue la configuration réseau à CLIENT01.

Configuration attendue :

- réseau : `192.168.10.0/24`
- passerelle : `192.168.10.1`
- DNS : `192.168.10.10`
- suffixe DNS : `esnlab.local`

## Configuration du serveur DHCP

![DHCP DC01](evidence/VMware/12_DC01_DHCP.png)

## Bail reçu par CLIENT01

![DHCP CLIENT01](evidence/VMware/13_CLIENT01_DHCP.png)

**Résultat : PASS**

---

# 4. CLIENT01 et domaine

CLIENT01 est joint au domaine `esnlab.local`.

Commandes de contrôle :

```powershell
ipconfig /all
Resolve-DnsName esnlab.local
nltest /dsgetdc:esnlab.local
```

![CLIENT01 domaine](evidence/VMware/14_CLIENT01_Domaine.png)

![CLIENT01 réseau et DNS](evidence/VMware/24_CLIENT01_Reseau_DNS.png)

**Résultat : PASS**

---

# 5. Serveur de fichiers FILE01

FILE01 héberge les partages réseau.

Le partage protégé utilisé pour les tests est :

```text
\\FILE01\Compta
```

## Partages

![Partages FILE01](evidence/VMware/15_FILE01_Partages.png)

## Permissions SMB

![SMB FILE01](evidence/VMware/16_FILE01_SMB.png)

## Permissions NTFS

![Droits FILE01](evidence/VMware/17_FILE01_Droits.png)

**Résultat : PASS**

---

# 6. GPO J2-Test

La GPO `J2-Test` configure le lecteur réseau `P:` vers :

```text
\\FILE01\Partages
```

## Configuration de la GPO

![GPO J2-Test](evidence/VMware/18_GPO_J2_Test.png)

## Application sur CLIENT01

Commandes utilisées :

```powershell
gpupdate /force
gpresult /r
```

![GPO appliquée](evidence/VMware/20_CLIENT01_GPO_Appliquee.png)

## Lecteur réseau P:

![Lecteur réseau P](evidence/VMware/21_CLIENT01_Lecteur_P.png)

**Résultat : PASS**

---

# 7. Contrôle des droits Compta

## Alice - accès autorisé

Alice appartient à la chaîne de groupes autorisée.

Elle peut accéder au partage et créer un fichier dans :

```text
\\FILE01\Compta
```

![Alice PASS](evidence/VMware/22_Alice_PASS.png)

**Résultat : PASS**

---

## Bob - accès refusé

Bob possède un compte actif mais n'appartient pas au groupe `GG_Compta`.

![Bob hors Compta](evidence/VMware/29_AD_Bob_Hors_Compta.png)

Le test d'accès au partage retourne un refus :

![Bob DENY](evidence/VMware/23_Bob_DENY.png)

**Résultat : DENY**

---

# 8. Infrastructure réseau - Packet Tracer

## Plan d'adressage

| Réseau | Adresse | Passerelle |
|---|---|---|
| VLAN 10 - Utilisateurs | 192.168.2.0/25 | 192.168.2.1 |
| VLAN 20 - Serveurs | 192.168.2.128/25 | 192.168.2.129 |

Le routage inter-VLAN est réalisé par R1.

---

## SW1 - VLAN et trunk

Le port utilisateur appartient au VLAN 10.

Le trunk entre SW1 et SW2 transporte les VLAN 10 et 20.

Commandes utilisées :

```text
show vlan brief
show interfaces trunk
```

![SW1 VLAN et trunk](evidence/PacketTracer/01%20-%20CTRL%20-%20SW1.png)

**Résultat : PASS**

---

## SW2 - VLAN et trunks

Le port serveur appartient au VLAN 20.

Les trunks assurent le transport des VLAN 10 et 20 entre SW1, SW2 et R1.

Commandes utilisées :

```text
show vlan brief
show interfaces trunk
```

![SW2 VLAN et trunks](evidence/PacketTracer/02%20-%20CTRL%20-%20SW2.png)

**Résultat : PASS**

---

## Routage inter-VLAN

R1 utilise des sous-interfaces 802.1Q pour assurer le routage entre les VLAN.

Commandes utilisées :

```text
show ip interface brief
show ip route
```

![Routage R1](evidence/PacketTracer/03%20-%20CTRL%20-%20R1.png)

**Résultat : PASS**

---

## Test de connectivité

Tests effectués depuis CLIENT01 :

```text
ping 192.168.2.1
ping 192.168.2.129
ping 192.168.2.140
```

![Ping inter-VLAN](evidence/PacketTracer/04%20-%20CTRL%20-%20PC%20CLIENT%20-%20PING.png)

Les tests réussissent sans perte de paquets.

**Résultat : PASS**

---

# 9. Baseline

Le dossier :

```text
evidence/baseline/
```

contient les informations de référence collectées pour le projet :

```text
dns-before.txt
ipconfig-all.txt
net-adapters.txt
route-print.txt
```

Ces fichiers permettent de conserver une trace de l'état réseau de référence.

---

# 10. Recette finale

| Test | Attendu | Résultat |
|---|---:|---:|
| Boot / état des VM | PASS | PASS |
| DNS domaine / SRV | PASS | PASS |
| Bail DHCP cohérent | PASS | PASS |
| Routage inter-VLAN | PASS | PASS |
| Alice vers partage Compta | PASS | PASS |
| Bob vers partage Compta | DENY | DENY |

---

# 11. Vérification automatique des preuves

Le fichier :

```text
evidence.json
```

référence les principales preuves utilisées pour valider le projet.

Le script :

```text
check_evidence.py
```

contrôle automatiquement que toutes les preuves déclarées dans `evidence.json` sont bien présentes dans le dépôt.

## Récupérer le projet

Depuis PowerShell :

```powershell
git clone https://github.com/Ptite3ulle/ESN-LAB-PERSO.git
cd ESN-LAB-PERSO
```

## Lancer le script

Python 3 doit être installé.

Sous Windows :

```powershell
py check_evidence.py
```

ou :

```powershell
python check_evidence.py
```

Le script contrôle chaque fichier déclaré dans `evidence.json`.

Exemple de résultat :

```text
Boot et etat des VM - attendu : PASS
  [OK] evidence/VMware/01_VMware_Lab.png
  [OK] evidence/VMware/06_DC01_Snapshot.png
  [OK] evidence/VMware/07_FILE01_Snapshot.png
  [OK] evidence/VMware/08_CLIENT01_Snapshot.png

DNS domaine et enregistrements SRV - attendu : PASS
  [OK] evidence/VMware/09_DC01_DNS_SRV.png

...

=== RESULTAT : PASS ===
Toutes les preuves déclarées dans evidence.json sont présentes.
```

Si un fichier déclaré est absent, le script retourne :

```text
[MANQUANT]
```

et termine avec :

```text
=== RESULTAT : ECHEC ===
```

---

# 12. Organisation du dépôt

```text
ESN-LAB-PERSO
│
├── README.md
├── evidence.json
├── check_evidence.py
│
└── evidence
    │
    ├── baseline
    │   ├── dns-before.txt
    │   ├── ipconfig-all.txt
    │   ├── net-adapters.txt
    │   └── route-print.txt
    │
    ├── PacketTracer
    │   ├── 01 - CTRL - SW1.png
    │   ├── 02 - CTRL - SW2.png
    │   ├── 03 - CTRL - R1.png
    │   └── 04 - CTRL - PC CLIENT - PING.png
    │
    └── VMware
        └── captures de validation VMware
```

---

# Conclusion

La maquette permet de valider :

- le fonctionnement des VM ;
- Active Directory ;
- DNS ;
- DHCP ;
- la GPO ;
- les droits SMB et NTFS ;
- la méthode AGDLP ;
- les VLAN 10 et 20 ;
- les trunks 802.1Q ;
- le routage inter-VLAN ;
- l'accès autorisé pour Alice ;
- le refus d'accès pour Bob.

Les preuves sont conservées dans le dépôt et contrôlables automatiquement avec `check_evidence.py`.

---

**Benoît CARRIC - B3 SRC 2026-2027 - Sup de Vinci**