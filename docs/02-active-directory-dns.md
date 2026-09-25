# 02 - Active Directory & DNS

[← Architecture & baseline](01-architecture-baseline.md) | [Accueil](../README.md) | [DHCP, CLIENT01 & GPO →](03-dhcp-client-gpo.md)

> [!NOTE]
> Contrôle du domaine esnlab.local, des enregistrements SRV, des OU, des groupes et de la chaîne AGDLP.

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

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Contrôle DNS et SRV</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/09_DC01_DNS_SRV.png" alt="Contrôle DNS et SRV" width="850">
</p>

</details>

**Lecture de la capture :**

- le domaine `esnlab.local` est résolu
- les enregistrements SRV LDAP sont présents
- les enregistrements SRV Kerberos sont présents
- DC01 est localisé comme contrôleur de domaine

Un contrôle est également effectué depuis CLIENT01.

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Contrôle réseau et DNS CLIENT01</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/24_CLIENT01_Reseau_DNS.png" alt="Contrôle réseau et DNS CLIENT01" width="850">
</p>

</details>

**Conclusion :**

CLIENT01 utilise correctement le DNS du domaine et peut localiser les services Active Directory.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

## 4. Active Directory - OU, utilisateurs et groupes

L'annuaire est organisé avec plusieurs unités d'organisation :

- Compta
- Support
- Postes
- Serveurs

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>OU utilisateurs et groupes</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/10_AD_OU_Utilisateurs_Groupes.PNG" alt="OU utilisateurs et groupes" width="850">
</p>

</details>

**Lecture de la capture :**

- les OU nécessaires au projet sont présentes
- les utilisateurs utilisés pour les tests sont présents
- les groupes nécessaires à la gestion des permissions sont créés

---

### 4.1 Méthode AGDLP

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
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Chaîne AGDLP</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/11_AD_AGDLP.png" alt="Chaîne AGDLP" width="850">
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

---

[← Architecture & baseline](01-architecture-baseline.md) | [Accueil](../README.md) | [DHCP, CLIENT01 & GPO →](03-dhcp-client-gpo.md)
