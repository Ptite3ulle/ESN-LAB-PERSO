# Incidents et diagnostic

[← Sauvegarde](../06-sauvegarde-restauration.md) | [Accueil](../../README.md) | [Recette et validation →](../08-recette-validation.md)

---

## Méthode utilisée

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

## Incidents réalisés

| Incident | Symptôme observé | Première couche en défaut | Correction | Résultat |
|---|---|---|---|---|
| [DNS](01-dns.md) | IP joignable, nom non résolu | DNS | restauration du DNS correct | PASS |
| [GPO J2-Test](02-gpo.md) | GPO absente | lien GPO | réactivation du lien | PASS |
| [Inter-VLAN](03-intervlan.md) | ping FILE01 impossible | sous-interface R1 | `no shutdown` | PASS |
| [DHCP](04-dhcp.md) | mauvaise passerelle reçue | option DHCP | passerelle remise à `.1` | PASS |
| [Boot](05-boot.md) | démarrage sur ISO Windows | chaîne de boot | retrait du média ISO | PASS |

Les cinq incidents ont été reproduits de manière contrôlée puis corrigés avec une modification minimale et un nouveau contrôle.

---

[← Sauvegarde](../06-sauvegarde-restauration.md) | [Accueil](../../README.md) | [Recette et validation →](../08-recette-validation.md)
