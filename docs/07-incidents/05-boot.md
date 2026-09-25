# Incident de démarrage

[← DHCP](04-dhcp.md) | [Incidents](README.md) | [Accueil](../../README.md) | [Synthèse →](README.md)

---

## Incident

CLIENT01 est volontairement démarré sur l'image ISO Windows au lieu de son disque système.

<details>
<summary><strong>⚠️ Incident contrôlé - Mauvais média de démarrage</strong> &nbsp; <kbd>Afficher / masquer</kbd></summary>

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
<summary><strong>✅ Preuve PASS - Boot après correction</strong> &nbsp; <kbd>Afficher / masquer</kbd></summary>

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


