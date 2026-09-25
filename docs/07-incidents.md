# Incidents et diagnostic

[← Sauvegarde](06-sauvegarde.md) | [Accueil](../README.md) | [Recette et validation →](08-recette-validation.md)

---

## 13. Incidents et diagnostic

Plusieurs incidents contrôlés ont été provoqués afin de tester la méthode de diagnostic.

La démarche suivie est :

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

---

### 13.1 Incident DNS

#### État initial

CLIENT01 utilise normalement :

```text
192.168.10.10
```

comme serveur DNS.

<p align="center">
  <img src="../evidence/Incidents/DNS/44_CLIENT01_DNS_AVANT_Incident.png" alt="DNS avant incident" width="850">
</p>

#### Incident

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

<p align="center">
  <img src="../evidence/Incidents/DNS/45_CLIENT01_Incident_DNS.png" alt="Incident DNS" width="850">
</p>

**Observation :**

- DC01 reste joignable par adresse IP
- la résolution de `esnlab.local` échoue

La couche réseau fonctionne donc encore, mais la couche DNS est en défaut.

#### Correction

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

<p align="center">
  <img src="../evidence/Incidents/DNS/46_CLIENT01_DNS_APRES_Correction.png" alt="DNS après correction" width="850">
</p>

**Conclusion :**

le DNS `192.168.10.10` est de nouveau utilisé et la résolution fonctionne.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

### 13.2 Incident GPO J2-Test

#### État initial

Avant l'incident, `gpresult /r` montre que `J2-Test` est appliquée.

<p align="center">
  <img src="../evidence/Incidents/GPO/47_CLIENT01_GPO_AVANT_Incident.png" alt="GPO avant incident" width="850">
</p>

#### Incident

Le lien de la GPO `J2-Test` est volontairement désactivé dans la console de gestion des stratégies de groupe.

<p align="center">
  <img src="../evidence/Incidents/GPO/49_DC01_GPO_J2-Test_Lien_Desactive.png" alt="Lien GPO désactivé" width="850">
</p>

Sur CLIENT01 :

```powershell
gpupdate /force
gpresult /r
```

<p align="center">
  <img src="../evidence/Incidents/GPO/50_CLIENT01_GPO_APRES_Incident.png" alt="GPO absente après incident" width="850">
</p>

**Observation :**

`J2-Test` apparaît comme désactivée au niveau du lien et n'est plus appliquée.

#### Correction

Le lien `J2-Test` est réactivé puis les stratégies sont actualisées.

```powershell
gpupdate /force
gpresult /r
```

<p align="center">
  <img src="../evidence/Incidents/GPO/51_CLIENT01_GPO_APRES_Correction.png" alt="GPO après correction" width="850">
</p>

**Conclusion :**

`J2-Test` est de nouveau appliquée sur CLIENT01.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

### 13.3 Incident inter-VLAN

#### État initial

Sur R1, les sous-interfaces VLAN sont actives.

<p align="center">
  <img src="../evidence/Incidents/InterVLAN/52_R1_Interfaces_AVANT_Incident.png" alt="R1 avant incident" width="850">
</p>

#### Incident

La sous-interface du VLAN 20 est arrêtée volontairement :

```text
enable
configure terminal
interface GigabitEthernet0/0/0.20
shutdown
end
```

Le test de communication vers FILE01 échoue.

<p align="center">
  <img src="../evidence/Incidents/InterVLAN/53_PacketTracer_InterVLAN_Incident.png" alt="Incident inter-VLAN" width="850">
</p>

#### Correction

La sous-interface est remise en service :

```text
enable
configure terminal
interface GigabitEthernet0/0/0.20
no shutdown
end
```

Puis le même test est relancé.

<p align="center">
  <img src="../evidence/Incidents/InterVLAN/54_PacketTracer_InterVLAN_APRES_Correction.png" alt="Inter-VLAN après correction" width="850">
</p>

**Conclusion :**

la communication inter-VLAN fonctionne de nouveau.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

### 13.4 Incident DHCP

#### Incident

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

<p align="center">
  <img src="../evidence/Incidents/DHCP/55_CLIENT01_DHCP_Incident.png" alt="Incident DHCP" width="850">
</p>

**Observation :**

CLIENT01 reçoit :

```text
Passerelle par défaut : 192.168.10.254
```

au lieu de :

```text
192.168.10.1
```

#### Correction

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

<p align="center">
  <img src="../evidence/Incidents/DHCP/57_CLIENT01_DHCP_APRES_Correction.png" alt="DHCP après correction" width="850">
</p>

**Conclusion :**

CLIENT01 reçoit de nouveau la passerelle correcte :

```text
192.168.10.1
```

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

### 13.5 Incident de démarrage

#### Incident

CLIENT01 est volontairement démarré sur l'image ISO Windows au lieu de son disque système.

<p align="center">
  <img src="../evidence/Incidents/Boot/58_CLIENT01_Incident_Mauvais_Boot.png" alt="Mauvais média de démarrage" width="850">
</p>

**Observation :**

la VM démarre sur le programme d'installation Windows au lieu du système déjà installé.

Aucune installation n'est lancée.

#### Correction

Le média ISO est retiré de la chaîne de démarrage et CLIENT01 redémarre normalement sur son disque système.

<p align="center">
  <img src="../evidence/Incidents/Boot/59_CLIENT01_Boot_APRES_Correction.png" alt="Boot après correction" width="850">
</p>

**Conclusion :**

la VM redémarre sur son système Windows normal et retrouve le domaine `ESNLAB`.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

### 13.6 Synthèse des incidents

| Incident | Symptôme | Première couche en défaut | Correction | Résultat |
|---|---|---|---|---|
| DNS | IP joignable mais nom non résolu | DNS | restauration du DNS DHCP | PASS |
| GPO | J2-Test absente | lien GPO | réactivation du lien | PASS |
| Inter-VLAN | ping FILE01 impossible | routage / sous-interface | `no shutdown` | PASS |
| DHCP | mauvaise passerelle reçue | option DHCP | passerelle remise à `.1` | PASS |
| Boot | démarrage sur ISO Windows | chaîne de boot | retrait du média ISO | PASS |

Les cinq incidents contrôlés ont été corrigés avec une modification minimale puis vérifiés avec un nouveau contrôle.

---

[← Sauvegarde](06-sauvegarde.md) | [Accueil](../README.md) | [Recette et validation →](08-recette-validation.md)
