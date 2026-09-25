# Active Directory et AGDLP

[← Architecture](01-architecture-baseline.md) | [Accueil](../README.md) | [DNS, DHCP et GPO →](03-dns-dhcp-gpo.md)

---

## 4. Active Directory - OU, utilisateurs et groupes

L'annuaire est organisé avec plusieurs unités d'organisation :

- Compta
- Support
- Postes
- Serveurs

<p align="center">
  <img src="../evidence/VMware/10_AD_OU_Utilisateurs_Groupes.PNG" alt="OU utilisateurs et groupes" width="850">
</p>

**Lecture de la capture :**

- les OU nécessaires au projet sont présentes
- les utilisateurs utilisés pour les tests sont présents
- les groupes nécessaires à la gestion des permissions sont créés

---

### 4.1 Méthode AGDLP

La gestion des droits suit la logique AGDLP :

```text
Account
   |
   v
Global Group
   |
   v
Domain Local Group
   |
   v
Permission
```

Dans le projet :

```text
Alice
   |
   v
GG_Compta
   |
   v
DL_Partage_Compta_RW
   |
   v
\\FILE01\Compta
```

<p align="center">
  <img src="../evidence/VMware/11_AD_AGDLP.png" alt="Chaîne AGDLP" width="850">
</p>

**Lecture de la capture :**

- Alice appartient à `GG_Compta`
- `GG_Compta` appartient à `DL_Partage_Compta_RW`
- les permissions sont attribuées au groupe local de domaine

**Conclusion :**

les droits ne sont pas attribués directement à l'utilisateur. Ils sont gérés par groupes.

![Résultat PASS](https://img.shields.io/badge/R%C3%A9sultat-PASS-brightgreen)

---

---

[← Architecture](01-architecture-baseline.md) | [Accueil](../README.md) | [DNS, DHCP et GPO →](03-dns-dhcp-gpo.md)
