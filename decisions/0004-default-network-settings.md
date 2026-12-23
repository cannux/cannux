# 0004. Default time, DNS and live session settings

*[Français plus bas](#0004-réglages-par-défaut-heure-dns-et-session-live)*

| | |
| --- | --- |
| **Status** | Proposed |
| **Date** | 2026-12-20 |
| **Deciders** | Cannux maintainers |
| **Discussion** | [Discussion #33: default time, DNS and live session settings](https://github.com/orgs/cannux/discussions/33) |

## Context

Every Cannux system contacts outside services from the moment it starts: a time server to set the clock, and a DNS resolver to turn names into addresses. Debian leaves time to a worldwide volunteer pool and DNS to whatever the network provides, usually the internet provider.

Cannux aims to keep that traffic in Canada where it can, and to be open about which outside services it uses. These choices affect every user, so they are recorded here. They ship in the `cannux-settings` package ([cannux-defaults](https://github.com/cannux/cannux-defaults)).

## Decision

1. **Time comes from Canada's official time.** `systemd-timesyncd` uses the National Research Council's public servers, `time.nrc.ca` and `time.chu.nrc.ca`. Debian's pool remains the fallback.
2. **Public DNS goes to CIRA Canadian Shield, Protected level.** CIRA is the not-for-profit that runs the `.ca` registry. Protected blocks known malware, phishing and botnet domains. Lookups are encrypted with DNS over TLS when the network allows port 853, and otherwise sent unencrypted to the same servers. The network's own DNS still answers its local names.
3. **The network's DNS takes over when Shield can't be reached.** A small watchdog checks every minute and switches back once Shield is reachable again, so networks that block outside DNS (hotel Wi-Fi, some workplaces) keep working.
4. **The live session's `sudo` asks for a password** (`live`). Nothing that grants passwordless administrator access is added to the image, so nothing like it can be copied to a system installed from it.

Every setting is a drop-in file in `/usr/lib`. Administrators can override any of them in `/etc`, and the `cannux-defaults` README explains how to stop using Shield.

## Why

- **Canadian and accountable.** NRC keeps Canada's official time, and CIRA is the `.ca` registry, governed in Canada. Both are public services that anyone can use, and using them implies no affiliation.
- **Privacy by default.** Most people's DNS lookups go to their internet provider unencrypted. Shield with DNS over TLS keeps them encrypted and in Canada.
- **Protection without a learning curve.** Protected blocks known threats for everyone, with no setup.
- **It keeps working.** The watchdog means a strict network never leaves a Cannux system unable to resolve names.

## Alternatives considered

- **Keep Debian's defaults** (worldwide NTP pool, network DNS): the most neutral, but traffic leaves Canada and DNS is unencrypted.
- **Shield Private** (no filtering): more neutral than Protected, but gives up the protection most Shield users choose.
- **Shield only, no fallback:** simpler, but some networks would leave the system unable to resolve names.
- **Shield and network DNS in parallel:** never fails, but sends every lookup to the internet provider as well, defeating the privacy goal.
- **Strict DNS over TLS:** stronger against tampering, but where port 853 is blocked the system would fall back to the provider's DNS instead of plain DNS to Shield.
- **Passwordless `sudo` in the live session:** common on live media, but it risks being copied to installed systems.

## Consequences

- CIRA receives the DNS lookups of Cannux systems, as an internet provider otherwise would. Users who prefer another resolver can switch it off.
- Protected may occasionally block a legitimate site. Users can report it to CIRA, or switch to the network's DNS.
- On networks that need their own DNS for internal names without a search domain, those names may not resolve until the user sets the network's DNS.
- NRC's servers carry Cannux's time requests. If Cannux grows large, it should ask NRC about load, or run Canadian time servers of its own.
- `cannux-live`'s boot test checks that these settings are in place in every test image.

---

# 0004. Réglages par défaut : heure, DNS et session live

| | |
| --- | --- |
| **Statut** | Proposée |
| **Date** | 2026-12-20 |
| **Décideurs** | Responsables de Cannux |
| **Discussion** | [Discussion n° 33 : réglages par défaut (heure, DNS et session live)](https://github.com/orgs/cannux/discussions/33) |

## Contexte

Tout système Cannux communique avec des services externes dès son démarrage : un serveur de temps pour régler l'horloge et un résolveur DNS pour traduire les noms en adresses. Debian confie l'heure à un réseau mondial de bénévoles et le DNS au réseau, généralement le fournisseur Internet.

Cannux vise à garder ce trafic au Canada lorsque c'est possible, et à indiquer clairement quels services externes il utilise. Ces choix touchent tous les utilisateurs; ils sont donc consignés ici. Ils sont fournis par le paquet `cannux-settings` ([cannux-defaults](https://github.com/cannux/cannux-defaults)).

## Décision

1. **L'heure vient de l'heure officielle du Canada.** `systemd-timesyncd` utilise les serveurs publics du Conseil national de recherches, `time.nrc.ca` et `time.chu.nrc.ca`. Le réseau de serveurs de Debian reste en secours.
2. **Le DNS public passe par le Bouclier canadien de l'ACEI, niveau Protégé.** L'ACEI est l'organisme sans but lucratif qui gère le registre `.ca`. Le niveau Protégé bloque les domaines connus de logiciels malveillants, d'hameçonnage et de réseaux de zombies. Les requêtes sont chiffrées avec DNS sur TLS lorsque le réseau permet le port 853; sinon, elles sont envoyées en clair aux mêmes serveurs. Le DNS du réseau répond toujours à ses noms locaux.
3. **Le DNS du réseau prend le relais si le Bouclier est injoignable.** Un petit service de surveillance vérifie chaque minute et revient au Bouclier dès qu'il est de nouveau joignable, pour que les réseaux qui bloquent les DNS externes (Wi-Fi d'hôtel, certains milieux de travail) continuent de fonctionner.
4. **`sudo` demande un mot de passe dans la session live** (`live`). Rien n'accorde un accès administrateur sans mot de passe dans l'image, pour que rien de tel ne puisse être copié sur un système installé à partir de celle-ci.

Chaque réglage est un fichier complémentaire dans `/usr/lib`. Les administrateurs peuvent les remplacer dans `/etc`, et le README de `cannux-defaults` explique comment cesser d'utiliser le Bouclier.

## Raisons

- **Canadien et responsable.** Le CNRC tient l'heure officielle du Canada, et l'ACEI gère le registre `.ca`, régi au Canada. Ce sont deux services publics ouverts à tous; les utiliser n'implique aucune affiliation.
- **Confidentialité par défaut.** La plupart des requêtes DNS vont au fournisseur Internet, en clair. Le Bouclier avec DNS sur TLS les garde chiffrées et au Canada.
- **Une protection sans effort.** Le niveau Protégé bloque les menaces connues pour tous, sans configuration.
- **Ça continue de fonctionner.** Grâce au service de surveillance, un réseau restrictif ne prive jamais un système Cannux de la résolution des noms.

## Options envisagées

- **Garder les réglages de Debian** (réseau NTP mondial, DNS du réseau) : le plus neutre, mais le trafic sort du Canada et le DNS n'est pas chiffré.
- **Bouclier niveau Privé** (aucun filtrage) : plus neutre, mais sans la protection que choisissent la plupart des utilisateurs du Bouclier.
- **Bouclier seulement, sans relais :** plus simple, mais certains réseaux empêcheraient toute résolution de noms.
- **Bouclier et DNS du réseau en parallèle :** ne tombe jamais en panne, mais envoie aussi chaque requête au fournisseur Internet, ce qui va à l'encontre de l'objectif de confidentialité.
- **DNS sur TLS strict :** plus résistant à la falsification, mais là où le port 853 est bloqué, le système passerait au DNS du fournisseur plutôt qu'au DNS en clair du Bouclier.
- **`sudo` sans mot de passe dans la session live :** courant sur les supports live, mais risque d'être copié sur les systèmes installés.

## Conséquences

- L'ACEI reçoit les requêtes DNS des systèmes Cannux, comme le ferait autrement un fournisseur Internet. Les utilisateurs qui préfèrent un autre résolveur peuvent le désactiver.
- Le niveau Protégé peut parfois bloquer un site légitime. On peut le signaler à l'ACEI ou passer au DNS du réseau.
- Sur les réseaux qui ont besoin de leur propre DNS pour des noms internes sans domaine de recherche, ces noms pourraient ne pas être résolus tant que l'utilisateur n'a pas choisi le DNS du réseau.
- Les serveurs du CNRC reçoivent les requêtes de temps de Cannux. Si Cannux prend de l'ampleur, il faudra consulter le CNRC sur la charge, ou exploiter ses propres serveurs de temps au Canada.
- Le test de démarrage de `cannux-live` vérifie que ces réglages sont en place dans chaque image de test.
