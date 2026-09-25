# Incident DHCP

[← Inter-VLAN](03-intervlan.md) | [Incidents](README.md) | [Accueil](../../README.md) | [Boot →](05-boot.md)

---

## Incident

L'option passerelle du scope DHCP est volontairement modifiée sur DC01 :

```powershell
Set-DhcpServerv4OptionValue -ScopeId 192.168.10.0 -Router 192.168.10.254
```

CLIENT01 renouvelle ensuite son bail :

```powershell
ipconfig /release
ipconfig /renew
ipconfig
```

<details>
<summary><img src="https://img.shields.io/badge/INCIDENT-AFFICHER-orange" alt="Afficher"> <strong>Incident DHCP</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/DHCP/55_CLIENT01_DHCP_Incident.png" alt="Incident DHCP" width="850">
</p>

</details>

**Observation :**

CLIENT01 reçoit :

```text
Passerelle par défaut : 192.168.10.254
```

au lieu de :

```text
192.168.10.1
```

## Correction

Sur DC01 :

```powershell
Set-DhcpServerv4OptionValue -ScopeId 192.168.10.0 -Router 192.168.10.1
```

Sur CLIENT01 :

```powershell
ipconfig /release
ipconfig /renew
ipconfig
```

<details>
<summary><img src="https://img.shields.io/badge/PREUVE_PASS-AFFICHER-brightgreen" alt="Afficher"> <strong>DHCP après correction</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/DHCP/57_CLIENT01_DHCP_APRES_Correction.png" alt="DHCP après correction" width="850">
</p>

</details>

**Conclusion :**

CLIENT01 reçoit de nouveau la passerelle correcte :

```text
192.168.10.1
```

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

[← Inter-VLAN](03-intervlan.md) | [Incidents](README.md) | [Accueil](../../README.md) | [Boot →](05-boot.md)
