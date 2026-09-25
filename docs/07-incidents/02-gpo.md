# Incident GPO J2-Test

[← DNS](01-dns.md) | [Incidents](README.md) | [Accueil](../../README.md) | [Inter-VLAN →](03-intervlan.md)

---

## État initial

Avant l'incident, `gpresult /r` montre que `J2-Test` est appliquée.

<details>
<summary><img src="https://img.shields.io/badge/AVANT-AFFICHER-blue" alt="Afficher"> <strong>GPO avant incident</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/GPO/47_CLIENT01_GPO_AVANT_Incident.png" alt="GPO avant incident" width="850">
</p>

</details>

## Incident

Le lien de la GPO `J2-Test` est volontairement désactivé dans la console de gestion des stratégies de groupe.

<details>
<summary><img src="https://img.shields.io/badge/INCIDENT-AFFICHER-orange" alt="Afficher"> <strong>Lien GPO désactivé</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/GPO/49_DC01_GPO_J2-Test_Lien_Desactive.png" alt="Lien GPO désactivé" width="850">
</p>

</details>

Sur CLIENT01 :

```powershell
gpupdate /force
gpresult /r
```

<details>
<summary><img src="https://img.shields.io/badge/INCIDENT-AFFICHER-orange" alt="Afficher"> <strong>GPO absente après incident</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/GPO/50_CLIENT01_GPO_APRES_Incident.png" alt="GPO absente après incident" width="850">
</p>

</details>

**Observation :**

`J2-Test` apparaît comme désactivée au niveau du lien et n'est plus appliquée.

## Correction

Le lien `J2-Test` est réactivé puis les stratégies sont actualisées.

```powershell
gpupdate /force
gpresult /r
```

<details>
<summary><img src="https://img.shields.io/badge/PREUVE_PASS-AFFICHER-brightgreen" alt="Afficher"> <strong>GPO après correction</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/GPO/51_CLIENT01_GPO_APRES_Correction.png" alt="GPO après correction" width="850">
</p>

</details>

**Conclusion :**

`J2-Test` est de nouveau appliquée sur CLIENT01.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

[← DNS](01-dns.md) | [Incidents](README.md) | [Accueil](../../README.md) | [Inter-VLAN →](03-intervlan.md)
