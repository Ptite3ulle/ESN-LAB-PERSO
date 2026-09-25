# Incident DNS

[← Synthèse](README.md) | [Incidents](README.md) | [Accueil](../../README.md) | [GPO →](02-gpo.md)

---

## État initial

CLIENT01 utilise normalement :

```text
192.168.10.10
```

comme serveur DNS.

<details>
<summary><img src="https://img.shields.io/badge/AVANT-AFFICHER-blue" alt="Afficher"> <strong>DNS avant incident</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/DNS/44_CLIENT01_DNS_AVANT_Incident.png" alt="DNS avant incident" width="850">
</p>

</details>

## Incident

Le DNS de CLIENT01 est volontairement remplacé par :

```text
127.0.0.1
```

Commandes :

```powershell
Set-DnsClientServerAddress -InterfaceAlias "Ethernet0" -ServerAddresses 127.0.0.1
Clear-DnsClientCache

ping 192.168.10.10
Resolve-DnsName esnlab.local
```

<details>
<summary><img src="https://img.shields.io/badge/INCIDENT-AFFICHER-orange" alt="Afficher"> <strong>Incident DNS</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/DNS/45_CLIENT01_Incident_DNS.png" alt="Incident DNS" width="850">
</p>

</details>

**Observation :**

- DC01 reste joignable par adresse IP
- la résolution de `esnlab.local` échoue

La couche réseau fonctionne donc encore, mais la couche DNS est en défaut.

## Correction

```powershell
Set-DnsClientServerAddress -InterfaceAlias "Ethernet0" -ResetServerAddresses
ipconfig /renew
Clear-DnsClientCache
```

Contrôles :

```powershell
Get-DnsClientServerAddress -AddressFamily IPv4
Resolve-DnsName esnlab.local
nltest /dsgetdc:esnlab.local
```

<details>
<summary><img src="https://img.shields.io/badge/PREUVE_PASS-AFFICHER-brightgreen" alt="Afficher"> <strong>DNS après correction</strong></summary>

<br>

<p align="center">
  <img src="../../evidence/Incidents/DNS/46_CLIENT01_DNS_APRES_Correction.png" alt="DNS après correction" width="850">
</p>

</details>

**Conclusion :**

le DNS `192.168.10.10` est de nouveau utilisé et la résolution fonctionne.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

[← Synthèse](README.md) | [Incidents](README.md) | [Accueil](../../README.md) | [GPO →](02-gpo.md)
