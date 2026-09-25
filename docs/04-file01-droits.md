# 04 - FILE01 & droits

[← DHCP, CLIENT01 & GPO](03-dhcp-client-gpo.md) | [Accueil](../README.md) | [Packet Tracer →](05-packet-tracer.md)

> [!NOTE]
> Partages SMB, permissions NTFS, méthode AGDLP et preuve des accès Alice/Bob.

---

## 7. FILE01 et partage Compta

FILE01 assure le rôle de serveur de fichiers.

Partages utilisés :

```text
\\FILE01\Partages
\\FILE01\Compta
```

---

### 7.1 Partages présents

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Partages FILE01</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/15_FILE01_Partages.png" alt="Partages FILE01" width="850">
</p>

</details>

**Lecture de la capture :**

- le partage `Partages` est présent
- le partage protégé `Compta` est présent

---

### 7.2 Permissions SMB

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Permissions SMB</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/16_FILE01_SMB.png" alt="Permissions SMB" width="850">
</p>

</details>

**Lecture de la capture :**

- les permissions de partage sont attribuées aux groupes prévus

---

### 7.3 Permissions NTFS

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Permissions NTFS</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/17_FILE01_Droits.png" alt="Permissions NTFS" width="850">
</p>

</details>

**Lecture de la capture :**

- les groupes disposent des droits correspondant à leur rôle
- les permissions NTFS complètent les permissions de partage

**Conclusion :**

l'accès au partage Compta est contrôlé par les groupes Active Directory ainsi que par les permissions SMB et NTFS.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

## 9. Test des droits utilisateurs

Le partage testé est :

```text
\\FILE01\Compta
```

Deux utilisateurs sont utilisés afin de vérifier les droits.

---

### 9.1 Alice - accès autorisé

Alice appartient à la chaîne AGDLP autorisée.

Commandes utilisées :

```powershell
dir \\FILE01\Compta
echo Test Alice > \\FILE01\Compta\preuve_alice.txt
dir \\FILE01\Compta
```

<details>
<summary><img src="https://img.shields.io/badge/PREUVE_PASS-AFFICHER-brightgreen" alt="Afficher"> <strong>Alice PASS</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/22_Alice_PASS.png" alt="Alice PASS" width="850">
</p>

</details>

**Lecture de la capture :**

- Alice accède au partage
- elle peut créer un fichier

**Conclusion :**

les permissions prévues pour Alice fonctionnent.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

### 9.2 Bob - accès refusé

Bob possède un compte du domaine mais ne fait pas partie du groupe `GG_Compta`.

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Bob hors groupe Compta</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/29_AD_Bob_Hors_Compta.png" alt="Bob hors groupe Compta" width="850">
</p>

</details>

Commande utilisée :

```powershell
dir \\FILE01\Compta
```

<details>
<summary><img src="https://img.shields.io/badge/DENY_ATTENDU-AFFICHER-brightgreen" alt="Afficher"> <strong>Bob DENY</strong></summary>

<br>

<p align="center">
  <img src="../evidence/VMware/23_Bob_DENY.png" alt="Bob DENY" width="850">
</p>

</details>

**Lecture des captures :**

- Bob n'est pas membre du groupe autorisé
- l'accès au partage Compta lui est refusé

**Conclusion :**

le refus est le comportement attendu et confirme que les permissions sont correctement appliquées.

![Résultat DENY](https://img.shields.io/badge/R%C3%A9sultat-DENY-brightgreen)

---

---

[← DHCP, CLIENT01 & GPO](03-dhcp-client-gpo.md) | [Accueil](../README.md) | [Packet Tracer →](05-packet-tracer.md)
