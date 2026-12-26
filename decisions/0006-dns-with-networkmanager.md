# 0006. Keeping Cannux's DNS settings with NetworkManager

*[Français plus bas](#0006-garder-les-réglages-dns-de-cannux-avec-networkmanager)*

| | |
| --- | --- |
| **Status** | Proposed |
| **Date** | 2026-12-26 |
| **Deciders** | Cannux maintainers |
| **Discussion** | [Discussion #35: keeping Cannux's DNS settings with NetworkManager](https://github.com/orgs/cannux/discussions/35) |

## Context

[Decision 0004](0004-default-network-settings.md) sends public DNS lookups to CIRA Canadian Shield, lets the network's DNS answer local names, and switches to the network's DNS while Shield can't be reached. A watchdog, run every minute by a timer, makes the switch. While Shield is in use, it also marks each network link as not a DNS *default route*, so `systemd-resolved` doesn't send public names to the network's DNS as well.

The test images manage the network with `systemd-networkd`, which can be set up to leave that flag alone. A desktop will use NetworkManager instead, which handles Wi-Fi, VPNs and network changes for people who aren't administrators. Every desktop Cannux is considering for decision 0002 uses it.

Tests in a Cannux live session with NetworkManager 1.52 (Debian trixie) found:

- **NetworkManager sets the flag back.** Each time it brings a connection up, it marks the link as a DNS default route. Until the watchdog's next run, up to a minute later, public names also go to the network's DNS, which can bypass Shield's protection.
- **The fallback works with it.** With Shield blocked, the watchdog switched to the network's DNS, and lookups kept working after NetworkManager reapplied and reconnected the connection. When Shield came back, the watchdog switched back.
- **NetworkManager ignored the network card in the live session.** Debian's NetworkManager settings leave alone any interface listed in `/etc/network/interfaces`, and the live system lists each network card there when it starts.

## Decision

1. **NetworkManager runs the watchdog whenever it changes a connection.** `cannux-settings` adds a NetworkManager dispatcher script that starts the watchdog when a connection or VPN comes up, when it is reapplied, when a DHCP lease or the DNS settings change, and when connectivity changes. It runs the watchdog again five seconds later, in case NetworkManager's settings reach `systemd-resolved` after the first run. The timer stays as a backup.
2. **NetworkManager hands DNS to `systemd-resolved`.** `cannux-settings` says so in `/usr/lib/NetworkManager/conf.d/50-cannux-dns.conf`, rather than relying on NetworkManager detecting it.
3. **Images built by `cannux-live` let NetworkManager manage the network cards the live system lists,** with a setting in `/etc/NetworkManager/conf.d/`. It applies once NetworkManager is in the image, with the desktop. Installed systems keep Debian's behaviour, so an administrator who sets up a card in `/etc/network/interfaces` still decides who manages it.

Both NetworkManager files can be turned off with a file of the same name in `/etc`.

## Why

- **It keeps local names working.** The network's DNS keeps answering its own local names (such as printers or a router's `localdomain`), as decision 0004 intends.
- **It reuses what's tested.** The watchdog already makes every DNS change, and the tests showed its fallback works with NetworkManager. The dispatcher script only runs it sooner.
- **It doesn't depend on NetworkManager's internals.** If a future NetworkManager behaves differently, the watchdog still corrects it within a minute.

## Alternatives considered

- **Rely on the timer alone:** no new code, but public names can go to the network's DNS for up to a minute after every connection or Wi-Fi change.
- **NetworkManager's global DNS setting** (Shield set in NetworkManager itself): NetworkManager would never mark links as default routes, but it would also stop passing on the network's DNS, so local names would stop working, and the fallback would have to change NetworkManager's settings instead of `systemd-resolved`'s.
- **Ignore the network's DNS servers** (`ignore-auto-dns` on every connection): the simplest, but it loses local names, and there would be no fallback on networks that block Shield.
- **Run the watchdog more often:** shortens the gap without closing it, and checks Shield more often for no benefit.

## Consequences

- For a fraction of a second after NetworkManager brings up a connection, before the dispatcher script runs, a public name could still go to the network's DNS.
- A VPN's DNS answers only the VPN's own domains while Shield is in use, the same as any other link. Users of full-tunnel VPNs who want all lookups to go through the VPN can stop using Shield, as the `cannux-defaults` README explains.
- `cannux-live`'s boot test checks that the dispatcher script and the NetworkManager settings are installed, and that no link is a DNS default route while Shield is in use. The test image keeps using `systemd-networkd` until the desktop arrives. Testing with NetworkManager will be added to the boot test then.

---

# 0006. Garder les réglages DNS de Cannux avec NetworkManager

| | |
| --- | --- |
| **Statut** | Proposée |
| **Date** | 2026-12-26 |
| **Décideurs** | Responsables de Cannux |
| **Discussion** | [Discussion n° 35 : garder les réglages DNS de Cannux avec NetworkManager](https://github.com/orgs/cannux/discussions/35) |

## Contexte

La [décision 0004](0004-default-network-settings.md#0004-réglages-par-défaut-heure-dns-et-session-live) envoie les requêtes DNS publiques au Bouclier canadien de l'ACEI, laisse le DNS du réseau répondre aux noms locaux et passe au DNS du réseau tant que le Bouclier est injoignable. Un service de surveillance, lancé chaque minute par une minuterie, fait ce changement. Tant que le Bouclier est utilisé, il indique aussi que chaque lien réseau n'est pas une *route par défaut* DNS, pour que `systemd-resolved` n'envoie pas aussi les noms publics au DNS du réseau.

Les images de test gèrent le réseau avec `systemd-networkd`, qu'on peut régler pour ne pas toucher à cet indicateur. Un bureau utilisera plutôt NetworkManager, qui gère le Wi-Fi, les RPV et les changements de réseau pour les personnes qui ne sont pas administratrices. Tous les bureaux envisagés pour la décision 0002 l'utilisent.

Des tests dans une session live de Cannux avec NetworkManager 1.52 (Debian trixie) ont montré ceci :

- **NetworkManager remet l'indicateur.** Chaque fois qu'il active une connexion, il indique que le lien est une route par défaut DNS. Jusqu'au prochain passage du service de surveillance, jusqu'à une minute plus tard, les noms publics vont aussi au DNS du réseau, ce qui peut contourner la protection du Bouclier.
- **Le relais fonctionne avec lui.** Avec le Bouclier bloqué, le service de surveillance est passé au DNS du réseau, et la résolution des noms a continué de fonctionner après que NetworkManager a réappliqué la connexion, puis l'a reconnectée. Quand le Bouclier est revenu, le service est revenu au Bouclier.
- **NetworkManager ignorait la carte réseau dans la session live.** Les réglages de NetworkManager dans Debian laissent de côté toute interface inscrite dans `/etc/network/interfaces`, et le système live y inscrit chaque carte réseau au démarrage.

## Décision

1. **NetworkManager lance le service de surveillance chaque fois qu'il modifie une connexion.** `cannux-settings` ajoute un script de répartition (*dispatcher*) de NetworkManager qui lance le service quand une connexion ou un RPV s'active, quand une connexion est réappliquée, quand un bail DHCP ou les réglages DNS changent et quand la connectivité change. Il le relance cinq secondes plus tard, au cas où les réglages de NetworkManager arriveraient à `systemd-resolved` après le premier passage. La minuterie reste en renfort.
2. **NetworkManager confie le DNS à `systemd-resolved`.** `cannux-settings` l'indique dans `/usr/lib/NetworkManager/conf.d/50-cannux-dns.conf`, plutôt que de compter sur la détection de NetworkManager.
3. **Les images construites par `cannux-live` laissent NetworkManager gérer les cartes réseau que le système live inscrit,** grâce à un réglage dans `/etc/NetworkManager/conf.d/`. Il s'appliquera dès que NetworkManager sera dans l'image, avec le bureau. Les systèmes installés gardent le comportement de Debian : un administrateur qui configure une carte dans `/etc/network/interfaces` décide toujours qui la gère.

Les deux fichiers de NetworkManager peuvent être désactivés avec un fichier du même nom dans `/etc`.

## Raisons

- **Les noms locaux continuent de fonctionner.** Le DNS du réseau répond toujours à ses propres noms locaux (des imprimantes ou le `localdomain` d'un routeur, par exemple), comme le prévoit la décision 0004.
- **On réutilise ce qui est testé.** Le service de surveillance fait déjà tous les changements de DNS, et les tests ont montré que son relais fonctionne avec NetworkManager. Le script de répartition ne fait que le lancer plus tôt.
- **On ne dépend pas des rouages internes de NetworkManager.** Si une future version se comporte autrement, le service de surveillance corrige quand même la situation en moins d'une minute.

## Options envisagées

- **Compter seulement sur la minuterie :** aucun nouveau code, mais les noms publics peuvent aller au DNS du réseau jusqu'à une minute après chaque connexion ou changement de Wi-Fi.
- **Le réglage DNS global de NetworkManager** (le Bouclier réglé dans NetworkManager même) : NetworkManager n'indiquerait jamais les liens comme routes par défaut, mais il cesserait aussi de transmettre le DNS du réseau; les noms locaux ne fonctionneraient plus, et le relais devrait modifier les réglages de NetworkManager plutôt que ceux de `systemd-resolved`.
- **Ignorer les serveurs DNS du réseau** (`ignore-auto-dns` sur chaque connexion) : le plus simple, mais on perd les noms locaux, et il n'y aurait aucun relais sur les réseaux qui bloquent le Bouclier.
- **Lancer le service de surveillance plus souvent :** réduit l'écart sans l'éliminer, et vérifie le Bouclier plus souvent sans avantage.

## Conséquences

- Pendant une fraction de seconde après que NetworkManager active une connexion, avant que le script de répartition ne s'exécute, un nom public pourrait encore aller au DNS du réseau.
- Le DNS d'un RPV ne répond qu'aux domaines du RPV tant que le Bouclier est utilisé, comme pour tout autre lien. Les utilisateurs de RPV à tunnel complet qui veulent que toutes les requêtes passent par le RPV peuvent cesser d'utiliser le Bouclier, comme l'explique le README de `cannux-defaults`.
- Le test de démarrage de `cannux-live` vérifie que le script de répartition et les réglages de NetworkManager sont installés, et qu'aucun lien n'est une route par défaut DNS tant que le Bouclier est utilisé. L'image de test continue d'utiliser `systemd-networkd` jusqu'à l'arrivée du bureau. Les tests avec NetworkManager seront alors ajoutés au test de démarrage.
