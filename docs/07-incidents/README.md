# 07 - Incidents & diagnostic

[← Sauvegarde & restauration](../06-sauvegarde-restauration.md) | [Accueil](../../README.md) | [Recette & validation →](../08-recette-validation.md)

---

> [!IMPORTANT]
> Chaque incident suit la même logique : **preuve avant → incident → diagnostic → correction minimale → même contrôle → preuve après**.

## Synthèse

| Incident | Symptôme | Première couche en défaut | Correction | Résultat |
|---|---|---|---|---|
| [DNS](01-dns.md) | IP joignable, nom non résolu | DNS | restauration du DNS correct | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| [GPO J2-Test](02-gpo.md) | GPO absente | lien GPO | réactivation du lien | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| [Inter-VLAN](03-intervlan.md) | ping FILE01 impossible | sous-interface R1 | `no shutdown` | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| [DHCP](04-dhcp.md) | mauvaise passerelle reçue | option DHCP | passerelle remise à `.1` | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |
| [Boot](05-boot.md) | démarrage sur ISO Windows | chaîne de boot | retrait du média ISO | ![PASS](https://img.shields.io/badge/PASS-brightgreen) |

## Méthode

```text
Etat sain
   ↓
Preuve AVANT
   ↓
Incident contrôlé
   ↓
Première couche en défaut
   ↓
Correction minimale
   ↓
Même test
   ↓
Preuve APRES
```

---

[← Sauvegarde & restauration](../06-sauvegarde-restauration.md) | [Accueil](../../README.md) | [Recette & validation →](../08-recette-validation.md)


