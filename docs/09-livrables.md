# 09 - Livrables

[← Recette & validation](08-recette-validation.md) | [Accueil](../README.md) | [Restitution 90 s →](10-restitution.md)

> [!NOTE]
> Page de contrôle rapide permettant de retrouver immédiatement chaque livrable demandé.

---

## Correspondance avec les livrables attendus

| Livrable attendu | Élément du dépôt |
|---|---|
| Topologie annotée + plan d'adressage | [Architecture & baseline](01-architecture-baseline.md) + [Packet Tracer](05-packet-tracer.md) |
| Baseline matériel / VM / systèmes / réseau | [Architecture & baseline](01-architecture-baseline.md) + `evidence/baseline/` |
| Recette finale PASS / DENY | [Recette & validation](08-recette-validation.md) |
| Preuves avant / après | [Incidents & diagnostic](07-incidents/README.md) |
| Dépôt Git avec `README.md`, `evidence/`, `evidence.json`, `check_evidence.py` | racine du dépôt + [Recette & validation](08-recette-validation.md) |
| Restitution 90 secondes | [Restitution](10-restitution.md) |

## Arborescence utile

```text
ESN-LAB-PERSO
|
|-- README.md
|-- evidence.json
|-- check_evidence.py
|
|-- docs
|   |-- 01-architecture-baseline.md
|   |-- 02-active-directory-dns.md
|   |-- 03-dhcp-client-gpo.md
|   |-- 04-file01-droits.md
|   |-- 05-packet-tracer.md
|   |-- 06-sauvegarde-restauration.md
|   |-- 07-incidents
|   |   |-- README.md
|   |   |-- 01-dns.md
|   |   |-- 02-gpo.md
|   |   |-- 03-intervlan.md
|   |   |-- 04-dhcp.md
|   |   `-- 05-boot.md
|   |-- 08-recette-validation.md
|   |-- 09-livrables.md
|   `-- 10-restitution.md
|
|-- evidence
|   |-- baseline
|   |-- VMware
|   |-- PacketTracer
|   |-- Sauvegarde
|   `-- Incidents
|
|-- maquette
`-- rapports
```

## Rapports

[![Rapport Packet Tracer](https://img.shields.io/badge/T%C3%89L%C3%89CHARGER-RAPPORT%20PACKET%20TRACER-blue?logo=cisco)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/rapports/01_-_Benoit_CARRIC_Rapport_Validation_Maquette_Reseau_Packet_Tracer.pdf)

[![Rapport VMware](https://img.shields.io/badge/T%C3%89L%C3%89CHARGER-RAPPORT%20VMWARE-blue?logo=vmware)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/rapports/02_-_Benoit_CARRIC_Rapport_VMware.pdf)

> [!IMPORTANT]
> Les captures techniques sont repliées par défaut pour garder les pages lisibles. Cliquer sur le badge **AFFICHER** pour ouvrir une preuve.

---

[← Recette & validation](08-recette-validation.md) | [Accueil](../README.md) | [Restitution 90 s →](10-restitution.md)


