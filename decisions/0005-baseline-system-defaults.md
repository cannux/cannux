# 0005. Default languages, automatic updates and firewall

*[Français plus bas](#0005-langues-mises-à-jour-automatiques-et-pare-feu-par-défaut)*

| | |
| --- | --- |
| **Status** | Proposed |
| **Date** | 2026-12-22 |
| **Deciders** | Cannux maintainers |
| **Discussion** | [Discussion #34: default languages, automatic updates and firewall](https://github.com/orgs/cannux/discussions/34) |

## Context

A fresh Debian system speaks the language chosen in the installer, installs no updates until someone runs them, and has no firewall rules. Debian leaves these choices to the person installing it.

Cannux is meant to suit people in Canada without extra setup, and to be safe by default for people who never open a terminal. These choices affect every user, so they are recorded here. Like the settings in [0004](0004-default-network-settings.md), they ship in the `cannux-settings` package ([cannux-defaults](https://github.com/cannux/cannux-defaults)).

## Decision

1. **Canadian English and French are ready on every system.** `en_CA.UTF-8` and `fr_CA.UTF-8` are generated when Cannux's settings are first installed, and English is the default until the installer lets people choose. Choices people make later are kept on upgrade.
2. **Security updates install themselves.** `unattended-upgrades` installs Debian's security updates and stable point releases every day, the same updates it installs on Debian. The computer is never restarted automatically. For now these updates come directly from Debian; see [Updates before and after the Cannux archive](#updates-before-and-after-the-cannux-archive).
3. **Unsolicited incoming connections are blocked.** A small nftables firewall, `cannux-firewall.service`, allows outgoing connections and their replies, ping and the messages networks need, and blocks everything else coming in. Services are opened with one-line rules in `/etc/cannux/firewall.d/`, with examples for SSH and for virtual machines. Starting another firewall (nftables, firewalld or ufw) stops Cannux's, so only one decides.

No file that another package ships is changed. Each setting can be overridden or turned off, and the `cannux-defaults` README explains how.

The keyboard layout is left out on purpose. Every layout, including the Canadian ones, is already available in Debian, and the right one depends on the person, so the choice belongs in the installer.

## Why

- **Bilingual from the start.** English and French are Canada's official languages. Having both ready means switching is one command, or one choice in the installer, with nothing to download.
- **Most people never update by hand.** Unpatched systems are the most common way computers are compromised. Automatic security updates protect the people least likely to think about them.
- **Same updates as Debian.** Cannux installs exactly what Debian's own automatic updates would. Debian's settings find the release by codename, and on Cannux that is a Cannux codename, so Cannux names the Debian release (`trixie`) instead. Without this, automatic updates would silently install nothing.
- **Closed by default.** A computer that accepts no unsolicited connections is safe on public Wi-Fi, even after someone installs a service without thinking about who can reach it.

## Updates before and after the Cannux archive

**For now, updates are not reviewed by Cannux.** Until Cannux runs its own package archive, Cannux systems get updates straight from Debian's servers, and automatic updates install whatever Debian publishes, as on any Debian system. This is a temporary arrangement, not the long-term plan.

**Once the Cannux archive exists**, Cannux systems will get their updates from it instead, and Debian's updates will pass through Cannux's checks before they are published there: Debian's signature, a reproducible rebuild from source, an entry in the public ledger, and review of anything flagged. Automatic updates will stay automatic, but will only install what Cannux has released. Security fixes will need a fast lane, published once the automated checks pass, so that Cannux systems are never left waiting longer than Debian systems. That policy, and the archive itself, will be decided in their own records.

When that happens, the Cannux archive's own name and codename will identify its packages, and the update settings will name the Cannux archive instead of the Debian release.

## Alternatives considered

- **Keep Debian's defaults:** the most neutral, but leaves French to be set up by hand, updates to be run by hand, and services open to the network once installed.
- **Security updates only, no point releases:** a little more conservative, but point releases also carry fixes, and Debian's own default includes them.
- **Automatic restarts after updates:** keeps the running kernel current, but restarting someone's computer without asking is not acceptable for a desktop system.
- **ufw or firewalld instead of plain nftables:** friendlier tools, but larger, and each brings its own way of doing things. A short nftables ruleset is easy to read and review, and people who prefer ufw or firewalld can install them; Cannux's firewall steps aside.
- **Open SSH automatically when it is installed:** convenient for servers, but SSH is a door into the computer, and opening it should be a deliberate choice.
- **French as the default, or no default language:** English is the more common choice across Canada until the installer asks, and every system needs a default.

## Consequences

- Systems reached over SSH need the SSH rule copied into `/etc/cannux/firewall.d/`. Connections already open when the firewall starts keep working, but new ones are blocked.
- Virtual machines and containers on a Cannux computer can't reach it (for DHCP or DNS from libvirt, for example) until the virtual-machines example rule is added. Docker's published ports are not affected.
- Rules added by other software stay in place, but a connection is blocked if any firewall blocks it, so a port opened only in another tool's rules stays closed until it is also allowed here.
- Until the Cannux archive exists, automatic updates come directly from Debian without Cannux review (see above).
- Each new Debian release needs the release name in the update settings changed, until the update settings name the Cannux archive. The `cannux-defaults` build checks these settings.
- Updates download in the background, including in the live session.
- `cannux-live`'s boot test will check these settings once the test images use this version.

---

# 0005. Langues, mises à jour automatiques et pare-feu par défaut

| | |
| --- | --- |
| **Statut** | Proposée |
| **Date** | 2026-12-22 |
| **Décideurs** | Responsables de Cannux |
| **Discussion** | [Discussion n° 34 : langues, mises à jour automatiques et pare-feu par défaut](https://github.com/orgs/cannux/discussions/34) |

## Contexte

Un nouveau système Debian utilise la langue choisie dans l'installateur, n'installe aucune mise à jour tant que quelqu'un ne le fait pas, et n'a aucune règle de pare-feu. Debian laisse ces choix à la personne qui l'installe.

Cannux veut convenir aux gens au Canada sans configuration supplémentaire, et être sûr par défaut pour ceux qui n'ouvrent jamais un terminal. Ces choix touchent tous les utilisateurs; ils sont donc consignés ici. Comme les réglages de la décision [0004](0004-default-network-settings.md#0004-réglages-par-défaut-heure-dns-et-session-live), ils sont fournis par le paquet `cannux-settings` ([cannux-defaults](https://github.com/cannux/cannux-defaults)).

## Décision

1. **L'anglais et le français canadiens sont prêts sur chaque système.** `en_CA.UTF-8` et `fr_CA.UTF-8` sont générés à la première installation des réglages de Cannux, et l'anglais reste la langue par défaut jusqu'à ce que l'installateur permette de choisir. Les choix faits par la suite sont conservés lors des mises à jour.
2. **Les mises à jour de sécurité s'installent d'elles-mêmes.** `unattended-upgrades` installe chaque jour les mises à jour de sécurité de Debian et ses versions intermédiaires stables, comme sur Debian. L'ordinateur n'est jamais redémarré automatiquement. Pour l'instant, ces mises à jour viennent directement de Debian; voir [Les mises à jour avant et après l'archive de Cannux](#les-mises-à-jour-avant-et-après-larchive-de-cannux).
3. **Les connexions entrantes non sollicitées sont bloquées.** Un petit pare-feu nftables, `cannux-firewall.service`, permet les connexions sortantes et leurs réponses, le ping et les messages nécessaires au réseau, et bloque tout le reste qui entre. On ouvre un service avec une règle d'une ligne dans `/etc/cannux/firewall.d/`; des exemples sont fournis pour SSH et pour les machines virtuelles. Démarrer un autre pare-feu (nftables, firewalld ou ufw) arrête celui de Cannux, pour qu'un seul décide.

Aucun fichier fourni par un autre paquet n'est modifié. Chaque réglage peut être remplacé ou désactivé, et le README de `cannux-defaults` explique comment.

La disposition du clavier est volontairement exclue. Toutes les dispositions, y compris les dispositions canadiennes, sont déjà offertes dans Debian, et la bonne dépend de la personne; ce choix revient donc à l'installateur.

## Raisons

- **Bilingue dès le départ.** L'anglais et le français sont les langues officielles du Canada. Avec les deux prêtes, changer de langue se fait en une commande, ou un choix dans l'installateur, sans rien télécharger.
- **La plupart des gens ne font jamais les mises à jour eux-mêmes.** Les systèmes non corrigés sont la façon la plus courante de compromettre un ordinateur. Les mises à jour de sécurité automatiques protègent ceux qui y pensent le moins.
- **Les mêmes mises à jour que Debian.** Cannux installe exactement ce qu'installeraient les mises à jour automatiques de Debian. Les réglages de Debian trouvent la version par son nom de code, qui est un nom de code de Cannux sur Cannux; Cannux nomme donc plutôt la version de Debian (`trixie`). Sans cela, les mises à jour automatiques n'installeraient rien, sans le signaler.
- **Fermé par défaut.** Un ordinateur qui n'accepte aucune connexion non sollicitée est sûr sur un Wi-Fi public, même après l'installation d'un service sans réfléchir à qui peut y accéder.

## Les mises à jour avant et après l'archive de Cannux

**Pour l'instant, les mises à jour ne sont pas examinées par Cannux.** Tant que Cannux n'exploite pas sa propre archive de paquets, les systèmes Cannux reçoivent leurs mises à jour directement des serveurs de Debian, et les mises à jour automatiques installent ce que Debian publie, comme sur tout système Debian. C'est une solution temporaire, pas le plan à long terme.

**Lorsque l'archive de Cannux existera**, les systèmes Cannux recevront plutôt leurs mises à jour de celle-ci, et les mises à jour de Debian passeront par les vérifications de Cannux avant d'y être publiées : la signature de Debian, une recompilation reproductible à partir du code source, une inscription au registre public et l'examen de tout ce qui est signalé. Les mises à jour automatiques resteront automatiques, mais n'installeront que ce que Cannux a publié. Les correctifs de sécurité auront besoin d'une voie rapide, publiés dès que les vérifications automatiques sont réussies, pour que les systèmes Cannux n'attendent jamais plus longtemps que les systèmes Debian. Cette politique, et l'archive elle-même, feront l'objet de leurs propres décisions.

À ce moment-là, le nom et le nom de code de l'archive de Cannux identifieront ses paquets, et les réglages de mise à jour nommeront l'archive de Cannux plutôt que la version de Debian.

## Options envisagées

- **Garder les réglages de Debian :** le plus neutre, mais il faut configurer le français, lancer les mises à jour à la main, et les services sont ouverts au réseau dès leur installation.
- **Mises à jour de sécurité seulement, sans versions intermédiaires :** un peu plus prudent, mais les versions intermédiaires apportent aussi des correctifs, et Debian les inclut par défaut.
- **Redémarrage automatique après les mises à jour :** garde le noyau à jour, mais redémarrer l'ordinateur de quelqu'un sans lui demander n'est pas acceptable pour un système de bureau.
- **ufw ou firewalld plutôt que nftables seul :** des outils plus conviviaux, mais plus gros, chacun avec sa propre façon de faire. Un court jeu de règles nftables est facile à lire et à examiner, et ceux qui préfèrent ufw ou firewalld peuvent les installer; le pare-feu de Cannux leur cède la place.
- **Ouvrir SSH automatiquement lorsqu'il est installé :** pratique pour les serveurs, mais SSH est une porte d'entrée dans l'ordinateur, et l'ouvrir doit être un choix délibéré.
- **Le français par défaut, ou aucune langue par défaut :** l'anglais est le choix le plus courant au Canada en attendant que l'installateur pose la question, et tout système a besoin d'une langue par défaut.

## Conséquences

- Les systèmes administrés par SSH ont besoin de la règle SSH copiée dans `/etc/cannux/firewall.d/`. Les connexions déjà ouvertes au démarrage du pare-feu continuent de fonctionner, mais les nouvelles sont bloquées.
- Les machines virtuelles et conteneurs sur un ordinateur Cannux ne peuvent pas le joindre (pour le DHCP ou le DNS de libvirt, par exemple) tant que la règle d'exemple pour les machines virtuelles n'est pas ajoutée. Les ports publiés par Docker ne sont pas touchés.
- Les règles ajoutées par d'autres logiciels restent en place, mais une connexion est bloquée si un pare-feu la bloque; un port ouvert seulement dans les règles d'un autre outil reste donc fermé tant qu'il n'est pas aussi permis ici.
- Tant que l'archive de Cannux n'existe pas, les mises à jour automatiques viennent directement de Debian, sans examen par Cannux (voir plus haut).
- À chaque nouvelle version de Debian, il faut changer le nom de la version dans les réglages de mise à jour, jusqu'à ce qu'ils nomment l'archive de Cannux. La compilation de `cannux-defaults` vérifie ces réglages.
- Les mises à jour se téléchargent en arrière-plan, y compris dans la session live.
- Le test de démarrage de `cannux-live` vérifiera ces réglages lorsque les images de test utiliseront cette version.
