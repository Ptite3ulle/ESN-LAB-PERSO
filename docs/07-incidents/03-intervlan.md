# Incident inter-VLAN

[← GPO](02-gpo.md) | [Incidents](README.md) | [Accueil](../../README.md) | [DHCP →](04-dhcp.md)

---

## État initial

Sur R1, les sous-interfaces VLAN sont actives.

<details>
<summary><img src="https://img.shields.io/badge/AVANT-AFFICHER-blue" alt="Afficher"> <strong>R1 avant incident</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/InterVLAN/52_R1_Interfaces_AVANT_Incident.png" alt="R1 avant incident" width="850">
</p>

</details>

## Incident

La sous-interface du VLAN 20 est arrêtée volontairement :

```text
enable
configure terminal
interface GigabitEthernet0/0/0.20
shutdown
end
```

Le test de communication vers FILE01 échoue.

<details>
<summary><img src="https://img.shields.io/badge/INCIDENT-AFFICHER-orange" alt="Afficher"> <strong>Incident inter-VLAN</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/InterVLAN/53_PacketTracer_InterVLAN_Incident.png" alt="Incident inter-VLAN" width="850">
</p>

</details>

## Correction

La sous-interface est remise en service :

```text
enable
configure terminal
interface GigabitEthernet0/0/0.20
no shutdown
end
```

Puis le même test est relancé.

<details>
<summary><img src="https://img.shields.io/badge/PREUVE_PASS-AFFICHER-brightgreen" alt="Afficher"> <strong>Inter-VLAN après correction</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/InterVLAN/54_PacketTracer_InterVLAN_APRES_Correction.png" alt="Inter-VLAN après correction" width="850">
</p>

</details>

**Conclusion :**

la communication inter-VLAN fonctionne de nouveau.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

[← GPO](02-gpo.md) | [Incidents](README.md) | [Accueil](../../README.md) | [DHCP →](04-dhcp.md)
