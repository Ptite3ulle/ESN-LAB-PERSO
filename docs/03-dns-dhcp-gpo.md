# DNS, DHCP, domaine et GPO

[← Active Directory](02-active-directory.md) | [Accueil](../README.md) | [FILE01 et droits →](04-file01-droits.md)

---

## 3. Active Directory et DNS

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
  <img src="../evidence/VMware/09_DC01_DNS_SRV.png" alt="Contrôle DNS et SRV" width="850">
</p>

**Lecture de la capture :**

- le domaine `esnlab.local` est résolu
- les enregistrements SRV LDAP sont présents
- les enregistrements SRV Kerberos sont présents
- DC01 est localisé comme contrôleur de domaine

Un contrôle est également effectué depuis CLIENT01.

<p align="center">
  <img src="../evidence/VMware/24_CLIENT01_Reseau_DNS.png" alt="Contrôle réseau et DNS CLIENT01" width="850">
</p>

**Conclusion :**

CLIENT01 utilise correctement le DNS du domaine et peut localiser les services Active Directory.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

## 5. DHCP

Le service DHCP est installé sur DC01.

Configuration attendue pour CLIENT01 :

```text
Réseau      : 192.168.10.0/24
Passerelle  : 192.168.10.1
DNS         : 192.168.10.10
Domaine     : esnlab.local
```

---

### 5.1 Configuration DHCP sur DC01

<p align="center">
  <img src="../evidence/VMware/12_DC01_DHCP.png" alt="Configuration DHCP DC01" width="850">
</p>

**Lecture de la capture :**

- le serveur DHCP est présent
- l'étendue est active
- les paramètres distribués correspondent au réseau du lab

---

### 5.2 Configuration reçue par CLIENT01

<p align="center">
  <img src="../evidence/VMware/13_CLIENT01_DHCP.png" alt="Bail DHCP CLIENT01" width="850">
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

---

## 6. CLIENT01 et appartenance au domaine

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
  <img src="../evidence/VMware/14_CLIENT01_Domaine.png" alt="CLIENT01 membre du domaine" width="850">
</p>

**Lecture de la capture :**

- CLIENT01 appartient au domaine `esnlab.local`

Contrôle réseau et DNS :

<p align="center">
  <img src="../evidence/VMware/24_CLIENT01_Reseau_DNS.png" alt="CLIENT01 réseau et DNS" width="850">
</p>

**Conclusion :**

CLIENT01 communique correctement avec l'infrastructure du domaine.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

## 8. GPO J2-Test

La GPO `J2-Test` permet de monter le lecteur réseau :

```text
P:
```

vers :

```text
\\FILE01\Partages
```

---

### 8.1 Configuration de la GPO

<p align="center">
  <img src="../evidence/VMware/18_GPO_J2_Test.png" alt="Configuration GPO J2-Test" width="850">
</p>

**Lecture de la capture :**

- la GPO existe
- le lecteur réseau est configuré vers le partage prévu

---

### 8.2 Vérification sur CLIENT01

Commandes :

```powershell
gpupdate /force
gpresult /r
```

<p align="center">
  <img src="../evidence/VMware/20_CLIENT01_GPO_Appliquee.png" alt="GPO appliquée" width="850">
</p>

**Lecture de la capture :**

- la GPO `J2-Test` apparaît dans les stratégies appliquées

---

### 8.3 Lecteur réseau P:

<p align="center">
  <img src="../evidence/VMware/21_CLIENT01_Lecteur_P.png" alt="Lecteur réseau P" width="850">
</p>

**Lecture de la capture :**

le lecteur `P:` est bien présent sur CLIENT01.

**Conclusion :**

la GPO est présente sur le domaine et son application est confirmée côté client.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

[← Active Directory](02-active-directory.md) | [Accueil](../README.md) | [FILE01 et droits →](04-file01-droits.md)
