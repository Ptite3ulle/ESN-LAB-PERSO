# 05 - Cisco Packet Tracer

[← FILE01 & droits](04-file01-droits.md) | [Accueil](../README.md) | [Sauvegarde & restauration →](06-sauvegarde-restauration.md)

> [!NOTE]
> VLAN 10/20, ports access, trunks 802.1Q, router-on-a-stick et tests inter-VLAN.

---

## 10. Validation réseau Packet Tracer

La partie réseau vérifie :

- VLAN 10
- VLAN 20
- ports access
- trunks 802.1Q
- routage inter-VLAN
- tests de connectivité

---

### 10.1 SW1 - VLAN et trunk

Commandes utilisées :

```text
show vlan brief
show interfaces trunk
```

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Contrôle SW1</strong></summary>

<br>

<p align="center">
  <img src="../evidence/PacketTracer/01%20-%20CTRL%20-%20SW1.png" alt="Contrôle SW1" width="850">
</p>

</details>

**Lecture de la capture :**

- le VLAN 10 est présent
- le port utilisateur appartient au VLAN 10
- le lien entre SW1 et SW2 fonctionne en trunk
- les VLAN 10 et 20 sont transportés

**Conclusion :**

SW1 est correctement configuré.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

### 10.2 SW2 - VLAN et trunks

Commandes utilisées :

```text
show vlan brief
show interfaces trunk
```

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Contrôle SW2</strong></summary>

<br>

<p align="center">
  <img src="../evidence/PacketTracer/02%20-%20CTRL%20-%20SW2.png" alt="Contrôle SW2" width="850">
</p>

</details>

**Lecture de la capture :**

- le port serveur appartient au VLAN 20
- les trunks sont actifs
- les VLAN 10 et 20 sont transportés

**Conclusion :**

SW2 assure correctement le transport des VLAN.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

### 10.3 R1 - routage inter-VLAN

Commandes utilisées :

```text
show ip interface brief
show ip route
```

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Contrôle R1</strong></summary>

<br>

<p align="center">
  <img src="../evidence/PacketTracer/03%20-%20CTRL%20-%20R1.png" alt="Contrôle R1" width="850">
</p>

</details>

**Lecture de la capture :**

- les sous-interfaces utilisées pour les VLAN sont actives
- `192.168.2.0/25` est directement connecté
- `192.168.2.128/25` est directement connecté

**Conclusion :**

R1 possède les routes nécessaires au routage entre les VLAN 10 et 20.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

### 10.4 Tests de connectivité

Tests réalisés depuis CLIENT01 :

```text
ping 192.168.2.1
ping 192.168.2.129
ping 192.168.2.140
```

<details>
<summary><img src="https://img.shields.io/badge/CAPTURE-AFFICHER-blue" alt="Afficher"> <strong>Tests de ping</strong></summary>

<br>

<p align="center">
  <img src="../evidence/PacketTracer/04%20-%20CTRL%20-%20PC%20CLIENT%20-%20PING.png" alt="Tests de ping" width="850">
</p>

</details>

**Lecture de la capture :**

- la passerelle VLAN 10 répond
- la passerelle VLAN 20 répond
- FILE01 répond
- aucune perte de paquets n'est constatée

**Conclusion :**

la communication entre les deux VLAN fonctionne.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

## 11. Maquette Cisco Packet Tracer

Le fichier Packet Tracer utilisé pour la partie réseau est disponible directement dans le dépôt.

### Télécharger la maquette Packet Tracer

[![Télécharger la maquette Packet Tracer](https://img.shields.io/badge/T%C3%A9l%C3%A9charger-Maquette%20Packet%20Tracer-blue?logo=cisco)](https://github.com/Ptite3ulle/ESN-LAB-PERSO/raw/refs/heads/main/maquette/Sup2Vinci%20-%20Projet_Reseau_VLAN_InterVLAN.pkt)

**Fichier :** `Sup2Vinci - Projet_Reseau_VLAN_InterVLAN.pkt`

Le fichier permet de consulter directement :

- la topologie réseau
- les VLAN 10 et 20
- les ports access
- les trunks 802.1Q
- les sous-interfaces de R1
- le routage inter-VLAN
- le plan d'adressage
- les configurations utilisées pour les tests

---

---

[← FILE01 & droits](04-file01-droits.md) | [Accueil](../README.md) | [Sauvegarde & restauration →](06-sauvegarde-restauration.md)
