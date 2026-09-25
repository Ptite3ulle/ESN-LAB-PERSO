# Incident GPO

[← DNS](01-dns.md) | [Incidents](README.md) | [Accueil](../../README.md) | [Inter-VLAN →](03-intervlan.md)

---

## État initial

Avant l'incident, `gpresult /r` montre que `J2-Test` est appliquée.

<p align="center">
  <img src="../../evidence/Incidents/GPO/47_CLIENT01_GPO_AVANT_Incident.png" alt="GPO avant incident" width="850">
</p>

## Incident

Le lien de la GPO `J2-Test` est volontairement désactivé dans la console de gestion des stratégies de groupe.

<p align="center">
  <img src="../../evidence/Incidents/GPO/49_DC01_GPO_J2-Test_Lien_Desactive.png" alt="Lien GPO désactivé" width="850">
</p>

Sur CLIENT01 :

```powershell
gpupdate /force
gpresult /r
```

<p align="center">
  <img src="../../evidence/Incidents/GPO/50_CLIENT01_GPO_APRES_Incident.png" alt="GPO absente après incident" width="850">
</p>

**Observation :**

`J2-Test` apparaît comme désactivée au niveau du lien et n'est plus appliquée.

## Correction

Le lien `J2-Test` est réactivé puis les stratégies sont actualisées.

```powershell
gpupdate /force
gpresult /r
```

<p align="center">
  <img src="../../evidence/Incidents/GPO/51_CLIENT01_GPO_APRES_Correction.png" alt="GPO après correction" width="850">
</p>

**Conclusion :**

`J2-Test` est de nouveau appliquée sur CLIENT01.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

[← DNS](01-dns.md) | [Incidents](README.md) | [Accueil](../../README.md) | [Inter-VLAN →](03-intervlan.md)
