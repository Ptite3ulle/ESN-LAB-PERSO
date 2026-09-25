# Restitution - 90 secondes

[← Recette et validation](08-recette-validation.md) | [Accueil](../README.md)

---

## Trame attendue

```text
Problème
   |
   v
Action / correction
   |
   v
Preuve
   |
   v
Limite
```

## Proposition de restitution

Le Projet J3 consiste à remettre en état et valider une petite infrastructure systèmes et réseaux.

La partie VMware comprend pfSense, DC01, FILE01 et CLIENT01 dans le domaine `esnlab.local`. DC01 fournit Active Directory, DNS et DHCP. FILE01 héberge les partages SMB avec une gestion des droits basée sur AGDLP.

La partie Packet Tracer utilise deux VLAN, des trunks 802.1Q et un routage inter-VLAN assuré par R1.

Après validation de la baseline, cinq incidents contrôlés ont été reproduits : DNS, GPO, inter-VLAN, DHCP et mauvais média de démarrage. Pour chacun, le symptôme a été observé, la première couche en défaut identifiée, une correction minimale appliquée, puis le même test a été relancé.

Une sauvegarde Windows de `C:\TEST_BACKUP` a également été réalisée vers `\\FILE01\Backups$`. Le fichier a été supprimé puis restauré avec le même hash SHA256.

Les résultats finaux sont PASS pour les services, le réseau, la sauvegarde et les incidents. Le DENY de Bob vers le partage Compta est volontaire et confirme le fonctionnement des permissions.

Les preuves sont versionnées dans Git et contrôlées avec `evidence.json` et `check_evidence.py`.

## Limite principale

La sauvegarde est stockée sur FILE01 dans le même laboratoire VMware. Elle valide la restauration logique, mais ne protège pas contre la perte complète de l'hôte VMware ou du stockage hébergeant les deux VM.

---

[← Recette et validation](08-recette-validation.md) | [Accueil](../README.md)
