---
title: "Fiche DE — L'essentiel"
description: "L'essentiel du DE de Réseaux 1 en six blocs : calcul d'adresses, rôle de chaque équipement et service, routage et commandes Cisco, lecture des relevés, dépannage, physique et énergie."
---

# Fiche DE — L'essentiel

!!! abstract "Format du DE"
    QCM papier · 1 h 50 · sans calculatrice ni document · **pas de points négatifs → réponds à tout** · plusieurs bonnes réponses possibles · tout se lit sur des schémas et des relevés imprimés · programme : CM1 à CM4, fiches techniques, TP1 à TP6 · **pas d'IPv6**.

---

## 1. Calcul d'adresses : LA méthode

1. Octet du masque **ni 0 ni 255** = l'octet coupé → **pas = 256 − cet octet**
2. **Réseau** = plus grand multiple du pas ≤ l'octet de l'adresse (octets suivants à **0**)
3. **Broadcast** = réseau + pas − 1 (octets suivants à **255**)
4. **Passerelle** (convention du module) = broadcast − 1
5. **Hôtes** = 2^(bits d'hôte) − 2

| /25 | /26 | /27 | /28 | /29 | /30 | /23 | /22 | /21 | /20 | /19 |
|---|---|---|---|---|---|---|---|---|---|---|
| .128 | .192 | .224 | .240 | .248 | .252 | 254.0 | 252.0 | 248.0 | 240.0 | 224.0 |
| 126 h | 62 | 30 | 14 | 6 | **2** | 510 | 1022 | 2046 | 4094 | 8190 |
| pas 128 | 64 | 32 | 16 | 8 | 4 | **2** (3ᵉ oct.) | 4 | 8 | 16 | 32 |

- **N sous-réseaux** → plus petit 2ⁿ ≥ N (bits empruntés) · **N hôtes** → plus petit 2ⁿ − 2 ≥ N + passerelle
- Pièges : **31 h → /26 · 63 → /25 · 127 → /24** · ne pas oublier **+1 pour la passerelle**
- **Alignement** : un bloc de 2ⁿ commence à un **multiple de 2ⁿ** (un /19 ne commence pas à 48 ; deux /23 fusionnent seulement si le 1ᵉʳ est multiple de 4)
- **VLSM** : du **plus grand au plus petit**, sans trou ; à taille égale, le plus de postes d'abord
- **3ᵉ octet différent ≠ réseau différent** (en /23 : .2.x et .3.x = même réseau) · **.0 ou .255 pas forcément interdits** (en /23, x.2.255 est un hôte)
- Valeurs possibles d'un octet de masque : 0 128 192 224 240 248 252 254 255 (sinon masque invalide)
- **Privé** : 10/8 · **172.16 → 172.31** · 192.168/16 (172.32 et 192.169 = publics) · **169.254 = APIPA**

---

## 2. Qui fait quoi

| Élément | Rôle | À retenir |
|---|---|---|
| **Hub** (couche 1) | répète tout partout | 1 domaine de collision |
| **Switch** (couche 2) | envoie selon la **MAC dest.** | **apprend la MAC source** ; dest. inconnue ou broadcast → tous les ports sauf l'arrivée ; ne coupe **pas** le broadcast |
| **Routeur** (couche 3) | envoie selon l'**IP dest.** | **arrête le broadcast** ; à chaque saut : **IP identiques, MAC réécrites, TTL −1** |
| **ARP** | IP → MAC sur le LAN | requête broadcast, réponse unicast · destination **hors réseau → ARP de la passerelle** · le 1ᵉʳ ping échoue souvent (ARP en cours) |
| **DHCP** (UDP 67/68) | IP + masque + passerelle + DNS | **DISCOVER (broadcast) → OFFER → REQUEST → ACK** · serveur dans un autre réseau → **`ip helper-address <IP serveur>`** sur l'interface du routeur **côté postes** |
| **DNS** (UDP 53) | nom → IP | A = IPv4, CNAME = alias, MX = mail · résolution : **racine → .org → example.org** · les requêtes DNS passent **en clair** (même avec HTTPS) |
| **HTTP / HTTPS** | web | 80 / 443 (= HTTP + TLS) · HTTP = tout en clair |
| **TCP / UDP** | transport | TCP : SYN → SYN-ACK → ACK, fiable · UDP : rapide (jeux, visio, DNS) car **un paquet retransmis arriverait trop tard** |
| **Point d'accès Wi-Fi** | relie le Wi-Fi au switch | pas besoin d'IP, le DHCP passe à travers |

- **Le DHCP est nécessaire, le DNS est confortable** : sans DNS, `http://<IP>` marche encore
- Une panne DHCP ne se voit **qu'au renouvellement du bail**
- DHCP sur le routeur : `ip dhcp excluded-address …` (protège les adresses fixes) puis `ip dhcp pool`, `network`, `default-router`, `dns-server`
- `ipconfig /all` : **DHCP Servers = 0.0.0.0 → adresse saisie à la main** (ou aucune si 169.254)

---

## 3. Routage

**Table de routage** (format de la fiche) : Destination | Masque | Prochain saut | Interface
1. Les réseaux **connectés** d'abord (y compris les **liaisons /30**)
2. Puis les routes configurées : prochain saut = **IP du voisin** (jamais sa propre IP) · interface = **la sienne**
3. La **route par défaut** `0.0.0.0 0.0.0.0` en dernier

**Le choix d'une route** : **préfixe le plus long**, puis la métrique. L'ordre dans la table ne compte pas. Une route /32 = vers une seule machine.

**Route par défaut** :
- possible seule si le routeur n'a **qu'un voisin** (bout de chaîne) ; un routeur au milieu a besoin de routes précises
- elle pointe vers **le voisin du côté de la sortie** (opérateur)
- le routeur de **bordure** (vers l'opérateur) : défaut → opérateur, plus **une ligne par réseau interne**
- l'opérateur revient vers l'entreprise avec **une seule ligne agrégée** (le bloc entier)
- sans route qui correspond → paquet **détruit** (ICMP « unreachable » renvoyé)

**Commandes Cisco**

| Mode | Commandes |
|---|---|
| `Router#` | `show ip route` · `show ip interface brief` · `ping` · `copy running-config startup-config` |
| `Router(config)#` | `ip route <réseau> <masque> <saut>` · `ip route 0.0.0.0 0.0.0.0 <saut>` · `no ip route …` |
| `Router(config-if)#` | `ip address <ip> <masque>` · **`no shutdown`** · `ip helper-address <ip>` |

- `show ip route` : **C** connecté · **L** l'adresse de l'interface (/32) · **S** statique · **S\*** défaut · `[1/0]` = distance/métrique · « Gateway of last resort » = la route par défaut
- `show ip interface brief` : **administratively down** = pas de `no shutdown` · **up/down** = problème de câble
- **Router-PT** : une carte dans le **slot n** donne `Gi n/0` (2 niveaux, pas 0/0/0) · on pose les cartes **routeur éteint**
- Une route dont le prochain saut est injoignable **n'apparaît pas** dans la table
- **Ce qu'une table ne dit pas** : les interfaces éteintes, si le voisin répond vraiment, si une machine existe, **le chemin retour**
- Distance administrative plus haute = **route flottante** (secours, invisible tant que la principale marche)

---

## 4. Lire les relevés (ping, tracert, Wireshark)

- **TTL de départ** : Windows **128**, Linux **64**, routeur Cisco **255**. **Routeurs traversés = départ − TTL lu** (même réseau = TTL intact)
- `Request timed out` = pas de réponse (souvent une **route de retour** manquante) · `Destination host unreachable` = pas de route ou pas de réponse ARP · `could not find host` = **DNS**
- **tracert** : une ligne par routeur (l'adresse par laquelle le paquet est entré), et `* * *` là où ça s'arrête
- Un ping réussi ne dit **pas par où** le paquet est passé (l'aller et le retour peuvent différer)
- **Trame** : MAC dest. = **prochain équipement** (la passerelle), IP dest. = destination finale · SYN avec Len 0 = début du handshake, **pas de données**
- Wireshark sur un switch : tu ne vois que **ton trafic + les broadcasts**. Filtre d'**affichage** `http`, `ip.addr == x` ≠ filtre de **capture** `tcp port 80`
- **Décapsulation** : la couche réseau remet le **segment TCP** (en-tête TCP + données) à la couche transport

---

## 5. Dépannage : symptôme → cause

| Symptôme | Cause |
|---|---|
| Adresse 169.254.x.x | **DHCP injoignable** (pas de relais, serveur en panne) |
| Ping IP OK, nom KO | **DNS** (mauvaise adresse DNS, ou nom absent) |
| Ping OK, navigateur « refusé » | rien n'écoute sur le **port 80** |
| Joint son LAN, pas l'extérieur | **passerelle fausse ou hors sous-réseau** |
| Tous les postes OK entre eux, pas vers la passerelle | **interface du routeur** |
| Le ping part, ne revient pas | **route de retour** manquante |
| Conflit d'adresse | IP fixe **dans la plage DHCP** → l'exclure |
| `% overlaps with` | **masque trop large** sur l'interface |
| `Bad mask … for address` | l'adresse = réseau ou broadcast |

---

## 6. Physique, temps, énergie

- **t_propagation = distance ÷ 2×10⁸ m/s** (3 000 km → 15 ms) · le débit **n'y change rien**
- Sans fenêtre : débit utile = taille du segment ÷ RTT
- **Énergie** : W × 8,76 = kWh/an (60 W d'écart → ≈ 526 kWh) · la conso dépend des **équipements allumés**, pas du trafic
- Câbles : même type d'équipement → **croisé** (PC–PC, PC–routeur, routeur–routeur, switch–switch), sinon droit · **console** pour un équipement neuf · Cat 6a = 10 G sur 100 m
- OSI : 1 bits · 2 trames · 3 paquets · 4 segments · Liaison + Physique = **Accès réseau** en TCP/IP
