# 06 - Sauvegarde & restauration

[← Packet Tracer](05-packet-tracer.md) | [Accueil](../README.md) | [Incidents & diagnostic →](07-incidents/README.md)

> [!NOTE]
> Preuve complète : sauvegarder → supprimer → restaurer → comparer le hash.

---

## 12. Sauvegarde et restauration

Les snapshots VMware permettent un retour arrière rapide, mais ils ne remplacent pas une sauvegarde indépendante.

Pour compléter le mécanisme de rollback, une sauvegarde Windows a été mise en place depuis `DC01` vers un partage réseau hébergé sur `FILE01`.

Partage utilisé :

```text
\\FILE01\Backups$
```

---

### 12.1 Préparation de la sauvegarde

Windows Server Backup a été installé sur `DC01`.

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Windows Server Backup installé</strong></summary>

<br>

<p align="center">
  <img src="../evidence/Sauvegarde/35_DC01_Windows_Server_Backup_Installe.png" alt="Windows Server Backup installé" width="850">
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
<summary><img src="https://img.shields.io/badge/AVANT-AFFICHER-blue" alt="Afficher"> <strong>Répertoire de test avant sauvegarde</strong></summary>

<br>

<p align="center">
  <img src="../evidence/Sauvegarde/36_DC01_Repertoire_TEST_BACKUP.png" alt="Répertoire de test avant sauvegarde" width="850">
</p>

</details>

Contenu du fichier :

```text
PREUVE SAUVEGARDE PROJET J3
```

Le hash SHA256 du fichier est relevé avant sauvegarde afin de pouvoir vérifier son intégrité après restauration.

<details>
<summary><img src="https://img.shields.io/badge/AVANT-AFFICHER-blue" alt="Afficher"> <strong>Hash avant sauvegarde</strong></summary>

<br>

<p align="center">
  <img src="../evidence/Sauvegarde/38_DC01_Fichier_Hash_Avant_Sauvegarde.png" alt="Hash avant sauvegarde" width="850">
</p>

</details>

---

### 12.2 Sauvegarde vers FILE01

Commande utilisée :

```powershell
wbadmin start backup -backupTarget:\\FILE01\Backups$ -include:C:\TEST_BACKUP -vssCopy -quiet
```

<details>
<summary><img src="https://img.shields.io/badge/PREUVE_PASS-AFFICHER-brightgreen" alt="Afficher"> <strong>Sauvegarde WBAdmin réussie</strong></summary>

<br>

<p align="center">
  <img src="../evidence/Sauvegarde/39_DC01_Sauvegarde_WBAdmin_PASS.png" alt="Sauvegarde WBAdmin réussie" width="850">
</p>

</details>

**Lecture de la capture :**

- la sauvegarde est lancée vers `\\FILE01\Backups$`
- le dossier `C:\TEST_BACKUP` est inclus
- l'opération se termine correctement

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

### 12.3 Suppression du fichier test

Après sauvegarde, le fichier est supprimé volontairement.

Commandes utilisées :

```powershell
Remove-Item "C:\TEST_BACKUP\preuve.txt"
Test-Path "C:\TEST_BACKUP\preuve.txt"
```

<details>
<summary><img src="https://img.shields.io/badge/AVANT-AFFICHER-blue" alt="Afficher"> <strong>Fichier supprimé avant restauration</strong></summary>

<br>

<p align="center">
  <img src="../evidence/Sauvegarde/40_DC01_Fichier_Supprime.png" alt="Fichier supprimé avant restauration" width="850">
</p>

</details>

Le résultat :

```text
False
```

confirme que le fichier n'existe plus sur `DC01`.

---

### 12.4 Identification de la sauvegarde

La version disponible est contrôlée avec :

```powershell
wbadmin get versions -backupTarget:\\FILE01\Backups$
```

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Version de sauvegarde WBAdmin</strong></summary>

<br>

<p align="center">
  <img src="../evidence/Sauvegarde/41_DC01_WBAdmin_Version_Sauvegarde.png" alt="Version de sauvegarde WBAdmin" width="850">
</p>

</details>

Le contenu de la sauvegarde est ensuite vérifié avec :

```powershell
wbadmin get items -version:09/25/2026-20:17 -backupTarget:\\FILE01\Backups$ -machine:DC01
```

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Contenu de la sauvegarde WBAdmin</strong></summary>

<br>

<p align="center">
  <img src="../evidence/Sauvegarde/42_DC01_WBAdmin_Contenu_Sauvegarde.png" alt="Contenu de la sauvegarde WBAdmin" width="850">
</p>

</details>

---

### 12.5 Restauration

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
<summary><img src="https://img.shields.io/badge/PREUVE_PASS-AFFICHER-brightgreen" alt="Afficher"> <strong>Restauration réussie</strong></summary>

<br>

<p align="center">
  <img src="../evidence/Sauvegarde/43_DC01_Restauration_PASS.png" alt="Restauration réussie" width="850">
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

---

[← Packet Tracer](05-packet-tracer.md) | [Accueil](../README.md) | [Incidents & diagnostic →](07-incidents/README.md)
