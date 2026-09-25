# Incident de démarrage

[← DHCP](04-dhcp.md) | [Incidents](README.md) | [Accueil](../../README.md) | [Synthèse →](README.md)

---

## Incident

CLIENT01 est volontairement démarré sur l'image ISO Windows au lieu de son disque système.

<details>
<summary><img src="https://img.shields.io/badge/INCIDENT-AFFICHER-orange" alt="Afficher"> <strong>Mauvais média de démarrage</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/Boot/58_CLIENT01_Incident_Mauvais_Boot.png" alt="Mauvais média de démarrage" width="850">
</p>

</details>

**Observation :**

la VM démarre sur le programme d'installation Windows au lieu du système déjà installé.

Aucune installation n'est lancée.

## Correction

Le média ISO est retiré de la chaîne de démarrage et CLIENT01 redémarre normalement sur son disque système.

<details>
<summary><img src="https://img.shields.io/badge/PREUVE_PASS-AFFICHER-brightgreen" alt="Afficher"> <strong>Boot après correction</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/Boot/59_CLIENT01_Boot_APRES_Correction.png" alt="Boot après correction" width="850">
</p>

</details>

**Conclusion :**

la VM redémarre sur son système Windows normal et retrouve le domaine `ESNLAB`.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

[← DHCP](04-dhcp.md) | [Incidents](README.md) | [Accueil](../../README.md) | [Synthèse →](README.md)
