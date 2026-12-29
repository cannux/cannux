# 0010. Outside services and browser defaults

*[Français plus bas](#0010-services-externes-et-réglages-des-navigateurs)*

| | |
| --- | --- |
| **Status** | Proposed |
| **Date** | 2026-12-29 |
| **Deciders** | Cannux maintainers |
| **Discussion** | [Discussion #40: outside services and browser defaults](https://github.com/orgs/cannux/discussions/40) |

## Context

A desktop system contacts outside servers on its own: to look up names, set the clock, download updates and power its apps. Each of those servers sees the computer's IP address, and often more. For a sovereign distribution, people should be able to see every one of them: who runs it, where, and why Cannux uses it.

Cannux already chose Canadian services for DNS and time (decision 0004). To find the rest, we audited what the desktop image contacts by default. The packages come from Debian's `deb.debian.org`, which is served by US content delivery networks (Fastly and Amazon CloudFront). Debian signs its packages, so those networks can't change them, but they see which packages each computer downloads. Both browsers sent usage data to their makers and used US search engines by default. Some GNOME apps use foreign services, but only when they're opened. There was no captive-portal detection, so hotel and airport Wi-Fi sign-in pages didn't open by themselves.

## Decision

1. **Cannux moves to services run in Canada wherever it can, and to its own where that makes sense.** Each outside service below is either Canadian already, or has a plan to become Canadian or Cannux's own, or a recorded reason why not. Once Cannux has its own signing keys and servers in Canada, it will serve its own package archive (Debian's packages and Cannux's, signed by Cannux), its own security updates and its own connectivity check. The other choices in this record are the best steps until then.
2. **Cannux lists every outside service its systems contact on their own,** in the table below, with who runs it and where. A change that adds one updates this list.
3. **The browsers are set for privacy** through their enterprise policies, in `cannux-desktop`:
   - **Firefox ESR:** telemetry and studies off. Qwant is the search engine and the home page. No sponsored tiles, stories or suggestions, and no recommendations from Mozilla. Encrypted DNS (DNS over HTTPS) always goes to CIRA Canadian Shield, the same service as the system's DNS, falling back to the system's DNS if Shield can't be reached.
   - **Chromium:** usage statistics, and Google's spelling, error-page and URL-collection services, are off. Qwant is the search engine, home page and new tab page.
   - Apart from telemetry and those Google services, these are defaults: people can change them in the browsers' settings.
   - **Safe Browsing stays on** in both browsers. Its warnings about phishing and malware sites are worth more than the contact with Google, which receives only partial fingerprints of addresses.
4. **Packages will come from Canada.** Until Cannux has its own archive, Cannux systems will download Debian's packages from `ftp.ca.debian.org`, the name Debian maintains for its mirrors in Canada, and fall back to `deb.debian.org` automatically if it can't be reached, so updates don't stop. **Security updates stay on Debian's own server** (`security.debian.org`) until then, because Debian asks that its security archive not be copied to ordinary mirrors, which can fall behind. Cannux's own archive will carry security updates as soon as Debian releases them, so they reach people without delay.
5. **Wi-Fi sign-in pages open by themselves,** using Debian's connectivity check (`http://network-test.debian.org/nm`), until Cannux runs its own check server in Canada, with the hosting for Cannux's archive.
6. **Location services stay off by default,** as in Debian. When people turn them on, they use beaconDB, a community-run service.

### Services contacted by default

| Service | What for | Run by | Where |
| --- | --- | --- | --- |
| DNS | Looking up every name | CIRA Canadian Shield | Canada |
| Time | Setting the clock | National Research Council | Canada |
| Debian packages | Updates and installing software | Debian's mirrors in Canada (`ftp.ca.debian.org`), with `deb.debian.org` (Fastly, Amazon CloudFront) as a fallback | Canada; fallback worldwide |
| Security updates | Security fixes | Debian (`security.debian.org`), through Fastly | Worldwide |
| Connectivity check (desktop) | Detecting Wi-Fi sign-in pages | Debian | Debian's servers |
| Firefox services | Security blocklists, certificate checks, add-on updates, Firefox's own portal check | Mozilla | United States |
| Safe Browsing | Phishing and malware warnings | Google (through Mozilla for Firefox) | United States |
| Search suggestions | Suggestions while typing in the address bar | Qwant | France |

### Services contacted only when people use them

| Service | What for | Run by | Where |
| --- | --- | --- | --- |
| Weather and Clocks | Forecasts | MET Norway, Norway's national weather agency | Norway |
| Location (when turned on) | Automatic time zone, location in apps | beaconDB | Community-run |
| Maps | Map tiles and place search | Online map services | Various |
| Online Accounts, Calendar, Contacts | Accounts people add | The provider each person chooses | Various |
| Chromium translation | Translating a page when asked | Google | United States |

## Why

- **Sovereignty means the services are run under Canadian law, by Canadians or by Cannux.** Choosing Canadian mirrors and services today is a step; running Cannux's own, once it has the keys and servers to do it safely, is the goal.
- **People can't judge what they can't see.** A complete, public list is more useful than a general claim of sovereignty, and it makes changes easy to review.
- **Usage data and sponsored content serve the browsers' makers, not Cannux's users.** Turning them off removes contact with the makers that the browsers don't need to work.
- **Qwant is a European company with its own European search index,** under privacy law comparable to Canada's. No Canadian general-purpose search engine exists.
- **Firefox's encrypted DNS should go where the system's goes.** Mozilla already uses CIRA for Canadian users, but only when it detects that the computer is in Canada. Setting it explicitly keeps it the same when travelling, or if detection gets it wrong.
- **A Canadian mirror keeps package downloads in Canada** without giving up Debian's signatures, and the fallback means a mirror outage never blocks security fixes.
- **Wi-Fi sign-in pages are part of a desktop working normally.** Debian's check reveals only that the computer runs a Debian-based system with NetworkManager. Cannux will run its own once it has hosting, which needs only a single static file.

## Alternatives considered

- **Leaving the browsers as they are:** less to maintain, but both would keep sending usage data and use US search engines.
- **Other search engines:** DuckDuckGo (United States, mostly Bing results), Startpage (Netherlands, Google results, partly owned by a US advertising company), and Mojeek (United Kingdom, an independent index but weaker results for Canadian content).
- **Turning off Safe Browsing:** no contact with Google, but no warnings about phishing sites either.
- **Locking the browser settings:** guarantees the defaults, but takes choices away from people for no security gain.
- **Mirroring the security archive in Canada:** against Debian's advice, and fixes would arrive later.
- **No connectivity check until Cannux has its own server:** most private, but sign-in pages wouldn't open by themselves. Firefox's own check would have covered only part of it.

## Consequences

- `cannux-defaults` 0.9.0 sets the browser policies and adds Debian's connectivity check. The boot test checks them, and that location services are off by default.
- The decision on Cannux's archive and hosting will cover its own package archive, security updates and connectivity check in Canada, and update this record's tables.
- Switching to the Canadian mirror needs changes to how the image and the installer write apt's sources, tracked in an issue.
- Running Cannux's own connectivity check server is tracked in an issue, and waits for the decision on Cannux's archive and hosting.
- The website gets a "What Cannux connects to" page based on these tables, tracked in an issue.
- GNOME Weather can't use Environment and Climate Change Canada's open forecast data today. Adding it to GNOME's weather library is a possible contribution, tracked in an issue.

---

# 0010. Services externes et réglages des navigateurs

| | |
| --- | --- |
| **Statut** | Proposée |
| **Date** | 2026-12-29 |
| **Décideurs** | Responsables de Cannux |
| **Discussion** | [Discussion n° 40 : services externes et réglages des navigateurs](https://github.com/orgs/cannux/discussions/40) |

## Contexte

Un système de bureau communique de lui-même avec des serveurs externes : pour résoudre les noms, régler l'horloge, télécharger les mises à jour et faire fonctionner ses applications. Chacun de ces serveurs voit l'adresse IP de l'ordinateur, et souvent davantage. Pour une distribution souveraine, chacun devrait pouvoir tous les connaître : qui les exploite, où, et pourquoi Cannux s'en sert.

Cannux a déjà choisi des services canadiens pour le DNS et l'heure (décision 0004). Pour trouver les autres, nous avons examiné ce que l'image de bureau contacte par défaut. Les paquets proviennent de `deb.debian.org`, le serveur de Debian, servi par des réseaux de diffusion de contenu américains (Fastly et Amazon CloudFront). Debian signe ses paquets, donc ces réseaux ne peuvent pas les modifier, mais ils voient quels paquets chaque ordinateur télécharge. Les deux navigateurs envoyaient des données d'utilisation à leurs fabricants et utilisaient par défaut des moteurs de recherche américains. Certaines applications de GNOME utilisent des services étrangers, mais seulement quand on les ouvre. Il n'y avait pas de détection des portails captifs : les pages de connexion Wi-Fi des hôtels et des aéroports ne s'ouvraient pas d'elles-mêmes.

## Décision

1. **Cannux passe à des services exploités au Canada partout où il le peut, et à ses propres services là où c'est sensé.** Chaque service externe ci-dessous est soit déjà canadien, soit doté d'un plan pour devenir canadien ou propre à Cannux, soit accompagné d'une raison consignée de ne pas le faire. Dès que Cannux aura ses propres clés de signature et ses propres serveurs au Canada, il servira sa propre archive de paquets (les paquets de Debian et ceux de Cannux, signés par Cannux), ses propres mises à jour de sécurité et sa propre vérification de connectivité. Les autres choix de ce registre sont les meilleures étapes d'ici là.
2. **Cannux répertorie tous les services externes que ses systèmes contactent d'eux-mêmes,** dans le tableau ci-dessous, avec qui les exploite et où. Tout changement qui en ajoute un met cette liste à jour.
3. **Les navigateurs sont réglés pour la confidentialité** grâce à leurs politiques d'entreprise, dans `cannux-desktop` :
   - **Firefox ESR :** télémétrie et études désactivées. Qwant est le moteur de recherche et la page d'accueil. Pas de tuiles, d'articles ni de suggestions commandités, ni de recommandations de Mozilla. Le DNS chiffré (DNS par HTTPS) va toujours vers Bouclier canadien de l'ACEI, le même service que le DNS du système, avec repli sur le DNS du système si le Bouclier est injoignable.
   - **Chromium :** les statistiques d'utilisation et les services de Google pour l'orthographe, les pages d'erreur et la collecte d'adresses sont désactivés. Qwant est le moteur de recherche, la page d'accueil et la page du nouvel onglet.
   - Hormis la télémétrie et ces services de Google, ce sont des valeurs par défaut : chacun peut les changer dans les paramètres des navigateurs.
   - **La Navigation sécurisée reste activée** dans les deux navigateurs. Ses avertissements sur les sites d'hameçonnage et malveillants valent plus que le contact avec Google, qui ne reçoit que des empreintes partielles des adresses.
4. **Les paquets proviendront du Canada.** En attendant que Cannux ait sa propre archive, les systèmes Cannux téléchargeront les paquets de Debian depuis `ftp.ca.debian.org`, le nom que Debian tient à jour pour ses miroirs au Canada, avec un repli automatique sur `deb.debian.org` s'il est injoignable, pour que les mises à jour ne s'arrêtent pas. **Les mises à jour de sécurité restent sur le serveur de Debian** (`security.debian.org`) d'ici là, parce que Debian demande que son archive de sécurité ne soit pas reproduite sur des miroirs ordinaires, qui peuvent prendre du retard. L'archive de Cannux transmettra les mises à jour de sécurité dès que Debian les publie, pour qu'elles arrivent sans délai.
5. **Les pages de connexion Wi-Fi s'ouvrent d'elles-mêmes,** grâce à la vérification de connectivité de Debian (`http://network-test.debian.org/nm`), jusqu'à ce que Cannux exploite son propre serveur de vérification au Canada, avec l'hébergement de son archive.
6. **Les services de localisation restent désactivés par défaut,** comme dans Debian. Quand on les active, ils utilisent beaconDB, un service communautaire.

### Services contactés par défaut

| Service | Usage | Exploité par | Où |
| --- | --- | --- | --- |
| DNS | Résolution de tous les noms | Bouclier canadien de l'ACEI | Canada |
| Heure | Réglage de l'horloge | Conseil national de recherches | Canada |
| Paquets Debian | Mises à jour et installation de logiciels | Les miroirs de Debian au Canada (`ftp.ca.debian.org`), avec repli sur `deb.debian.org` (Fastly, Amazon CloudFront) | Canada; repli dans le monde entier |
| Mises à jour de sécurité | Correctifs de sécurité | Debian (`security.debian.org`), par Fastly | Monde entier |
| Vérification de connectivité (bureau) | Détection des pages de connexion Wi-Fi | Debian | Serveurs de Debian |
| Services de Firefox | Listes de blocage de sécurité, vérification des certificats, mises à jour des modules, détection des portails propre à Firefox | Mozilla | États-Unis |
| Navigation sécurisée | Avertissements d'hameçonnage et de logiciels malveillants | Google (par Mozilla pour Firefox) | États-Unis |
| Suggestions de recherche | Suggestions pendant la saisie dans la barre d'adresse | Qwant | France |

### Services contactés seulement quand on s'en sert

| Service | Usage | Exploité par | Où |
| --- | --- | --- | --- |
| Météo et Horloges | Prévisions | MET Norway, l'agence météorologique nationale de la Norvège | Norvège |
| Localisation (si activée) | Fuseau horaire automatique, position dans les applications | beaconDB | Communautaire |
| Cartes | Tuiles de carte et recherche de lieux | Services de cartographie en ligne | Divers |
| Comptes en ligne, Agenda, Contacts | Comptes que l'on ajoute | Le fournisseur choisi par chacun | Divers |
| Traduction de Chromium | Traduction d'une page sur demande | Google | États-Unis |

## Raisons

- **La souveraineté, c'est des services exploités sous les lois canadiennes, par des Canadiens ou par Cannux.** Choisir aujourd'hui des miroirs et des services canadiens est une étape; exploiter ceux de Cannux, dès qu'il aura les clés et les serveurs pour le faire en toute sécurité, est le but.
- **On ne peut pas juger ce qu'on ne voit pas.** Une liste complète et publique est plus utile qu'une affirmation générale de souveraineté, et elle rend les changements faciles à examiner.
- **Les données d'utilisation et le contenu commandité servent les fabricants des navigateurs, pas les utilisateurs de Cannux.** Les désactiver supprime des contacts avec les fabricants dont les navigateurs n'ont pas besoin pour fonctionner.
- **Qwant est une entreprise européenne qui a son propre index de recherche européen,** soumise à des lois sur la vie privée comparables à celles du Canada. Il n'existe pas de moteur de recherche généraliste canadien.
- **Le DNS chiffré de Firefox doit aller au même endroit que celui du système.** Mozilla utilise déjà l'ACEI pour ses utilisateurs canadiens, mais seulement quand il détecte que l'ordinateur est au Canada. Le régler explicitement le garde identique en voyage, ou si la détection se trompe.
- **Un miroir canadien garde le téléchargement des paquets au Canada** sans renoncer aux signatures de Debian, et le repli fait qu'une panne de miroir ne bloque jamais les correctifs de sécurité.
- **Les pages de connexion Wi-Fi font partie du fonctionnement normal d'un bureau.** La vérification de Debian révèle seulement que l'ordinateur utilise un système basé sur Debian avec NetworkManager. Cannux aura la sienne dès qu'il aura un hébergement, qui ne demande qu'un seul fichier statique.

## Options envisagées

- **Laisser les navigateurs tels quels :** moins d'entretien, mais les deux continueraient d'envoyer des données d'utilisation et d'utiliser des moteurs de recherche américains.
- **D'autres moteurs de recherche :** DuckDuckGo (États-Unis, surtout des résultats de Bing), Startpage (Pays-Bas, des résultats de Google, en partie détenu par une entreprise publicitaire américaine) et Mojeek (Royaume-Uni, un index indépendant, mais des résultats plus faibles pour le contenu canadien).
- **Désactiver la Navigation sécurisée :** aucun contact avec Google, mais aucun avertissement sur les sites d'hameçonnage non plus.
- **Verrouiller les réglages des navigateurs :** garantit les valeurs par défaut, mais retire des choix aux gens sans gain de sécurité.
- **Reproduire l'archive de sécurité au Canada :** contraire à l'avis de Debian, et les correctifs arriveraient plus tard.
- **Aucune vérification de connectivité avant que Cannux ait son propre serveur :** le plus confidentiel, mais les pages de connexion ne s'ouvriraient pas d'elles-mêmes, et la vérification propre à Firefox n'en couvrirait qu'une partie.

## Conséquences

- `cannux-defaults` 0.9.0 règle les politiques des navigateurs et ajoute la vérification de connectivité de Debian. Le test de démarrage les vérifie, ainsi que la désactivation par défaut des services de localisation.
- La décision sur l'archive et l'hébergement de Cannux couvrira sa propre archive de paquets, ses mises à jour de sécurité et sa vérification de connectivité au Canada, et mettra à jour les tableaux de ce registre.
- Passer au miroir canadien demande de modifier la façon dont l'image et l'installateur écrivent les sources d'apt; c'est suivi dans un ticket.
- L'exploitation du propre serveur de vérification de connectivité de Cannux est suivie dans un ticket, et attend la décision sur l'archive et l'hébergement de Cannux.
- Le site Web aura une page « Ce à quoi Cannux se connecte » fondée sur ces tableaux; c'est suivi dans un ticket.
- Météo de GNOME ne peut pas utiliser aujourd'hui les données de prévision ouvertes d'Environnement et Changement climatique Canada. Les ajouter à la bibliothèque météo de GNOME est une contribution possible, suivie dans un ticket.
