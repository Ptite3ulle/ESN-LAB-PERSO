# Restitution - 90 secondes

[← Recette et validation](08-recette-validation.md) | [Accueil](../README.md)

---

## Trame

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
```

## Proposition

L'infrastructure du Projet J3 repose sur deux environnements complémentaires : VMware pour les services Windows et Packet Tracer pour la partie réseau.

La maquette VMware comprend pfSense, DC01, FILE01 et CLIENT01 dans le domaine `esnlab.local`. DC01 fournit Active Directory, DNS et DHCP. FILE01 héberge les partages avec une gestion des droits basée sur la méthode AGDLP.

La partie réseau utilise deux VLAN et un routage inter-VLAN avec R1.

Après validation de l'état initial, cinq incidents contrôlés ont été reproduits : DNS, GPO, inter-VLAN, DHCP et mauvais média de démarrage.

Pour chaque incident, la première couche en défaut a été identifiée, une correction minimale a été appliquée puis le même contrôle a été relancé.

Une sauvegarde de données de DC01 vers FILE01 a également été réalisée avec Windows Server Backup. Le fichier test a été supprimé puis restauré avec le même hash SHA256.

Les preuves sont conservées dans le dépôt et contrôlées automatiquement avec `evidence.json` et `check_evidence.py`.

![Résultat PASS](https://img.shields.io/badge/Projet-VALID%C3%89-brightgreen)

---

[← Recette et validation](08-recette-validation.md) | [Accueil](../README.md)
