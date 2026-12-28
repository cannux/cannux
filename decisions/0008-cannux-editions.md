# 0008. Cannux editions

*[Français plus bas](#0008-les-éditions-de-cannux)*

| | |
| --- | --- |
| **Status** | Proposed |
| **Date** | 2026-12-28 |
| **Deciders** | Cannux maintainers |
| **Discussion** | [Discussion #37: Cannux editions](https://github.com/orgs/cannux/discussions/37) |

## Context

Cannux will be used on desktops, laptops, and eventually servers. These need different software and defaults: a server has no graphical desktop and is managed remotely, while a laptop needs Wi-Fi, Bluetooth and power management. `cannux-live` can already build more than one image (`minimal` and `desktop`), but nothing yet says which editions Cannux offers, or how an installed system records which one it is.

How packages are organised is hard to change once systems are installed: moving a setting from one package to another means moving it on people's computers. So the structure is decided now, before the desktop is.

## Decision

1. **Cannux has editions, each a metapackage** in `cannux-defaults`. An installed system's edition is the metapackage it has, so it can change edition by installing a different one.
   - **`cannux-minimal`**: what every Cannux system has: Cannux's identity and settings (time, DNS, languages, updates, firewall, hardening) and AppArmor. It is the minimal image and the base of every other edition.
   - **`cannux-desktop`**: the desktop edition, for desktops and laptops alike. On top of `cannux-minimal`: NetworkManager, PipeWire sound with Bluetooth audio, power profiles, Bluetooth, printing, Firefox ESR and Chromium in English and French, and Tuque's boot screen. The desktop environment and the installer are added once the desktop is chosen (decision 0002).
   - **`cannux-firmware`**: firmware and CPU microcode for common hardware (decision 0009). Not an edition: `cannux-desktop` recommends it, and other editions can add it.
   - **`cannux-server`**, later: a server edition, with its own image and a text installer. It will have its own decision.
2. **Laptops use the desktop edition.** What laptops need (Wi-Fi, Bluetooth, battery and power profiles, sleep) either does nothing on a desktop computer or starts only when the hardware is there. One image means less testing, and no question of which one to download.
3. **Each image installs its edition's metapackage,** and settings that differ between editions live in that edition's package. For example, the desktop edition lets the local network's printer announcements (mDNS) through the firewall; the minimal edition doesn't.

## Why

- **One reviewable list per edition.** What a Cannux desktop contains is in one package's dependencies, not spread across build scripts.
- **Installed systems can change.** Installing `cannux-desktop` on a minimal system makes it a desktop.
- **It follows Debian's practice.** Debian's tasks (such as `task-desktop`) and metapackages work the same way.

## Alternatives considered

- **A separate laptop edition:** what laptops need does no harm on desktops, so a second image would mostly double the testing.
- **Editions only as image configurations, without metapackages:** simpler now, but installed systems would have no record of their edition and no way to change it.
- **Decide editions after the desktop:** the desktop's packages would then need moving later.

## Consequences

- `cannux-live`'s variants match the editions: the `minimal` image installs `cannux-minimal`, and the `desktop` image installs `cannux-desktop` and `cannux-firmware`.
- The server edition needs its own image, installer and decision before it exists.

---

# 0008. Les éditions de Cannux

| | |
| --- | --- |
| **Statut** | Proposée |
| **Date** | 2026-12-28 |
| **Décideurs** | Responsables de Cannux |
| **Discussion** | [Discussion n° 37 : les éditions de Cannux](https://github.com/orgs/cannux/discussions/37) |

## Contexte

Cannux servira sur des ordinateurs de bureau, des portables et, à terme, des serveurs. Ceux-ci ont besoin de logiciels et de réglages différents : un serveur n'a pas de bureau graphique et se gère à distance, alors qu'un portable a besoin du Wi-Fi, du Bluetooth et de la gestion de l'énergie. `cannux-live` peut déjà construire plus d'une image (`minimal` et `desktop`), mais rien n'indique encore quelles éditions Cannux offre, ni comment un système installé sait laquelle il est.

L'organisation des paquets est difficile à changer une fois des systèmes installés : déplacer un réglage d'un paquet à un autre veut dire le déplacer sur les ordinateurs des gens. La structure est donc décidée maintenant, avant le choix du bureau.

## Décision

1. **Cannux a des éditions, chacune un métapaquet** dans `cannux-defaults`. L'édition d'un système installé est le métapaquet qu'il a : il peut changer d'édition en installant un autre métapaquet.
   - **`cannux-minimal`** : ce que tout système Cannux a, soit l'identité et les réglages de Cannux (heure, DNS, langues, mises à jour, pare-feu, durcissement) et AppArmor. C'est l'image minimale et la base de toutes les autres éditions.
   - **`cannux-desktop`** : l'édition de bureau, pour les ordinateurs de bureau comme les portables. En plus de `cannux-minimal` : NetworkManager, le son avec PipeWire et l'audio Bluetooth, les profils d'énergie, le Bluetooth, l'impression, Firefox ESR et Chromium en anglais et en français, et l'écran de démarrage de Tuque. L'environnement de bureau et l'installateur s'ajouteront une fois le bureau choisi (décision 0002).
   - **`cannux-firmware`** : les micrologiciels et le microcode des processeurs pour le matériel courant (décision 0009). Ce n'est pas une édition : `cannux-desktop` le recommande, et d'autres éditions peuvent l'ajouter.
   - **`cannux-server`**, plus tard : une édition serveur, avec sa propre image et un installateur en mode texte. Elle aura sa propre décision.
2. **Les portables utilisent l'édition de bureau.** Ce dont un portable a besoin (Wi-Fi, Bluetooth, batterie et profils d'énergie, mise en veille) ne fait rien sur un ordinateur de bureau, ou ne démarre que si le matériel est présent. Une seule image veut dire moins de tests, et aucune question sur l'image à télécharger.
3. **Chaque image installe le métapaquet de son édition,** et les réglages qui diffèrent d'une édition à l'autre vont dans le paquet de cette édition. Par exemple, l'édition de bureau laisse passer dans le pare-feu les annonces d'imprimantes du réseau local (mDNS); l'édition minimale, non.

## Raisons

- **Une liste à examiner par édition.** Le contenu d'un bureau Cannux se trouve dans les dépendances d'un seul paquet, pas éparpillé dans des scripts de construction.
- **Les systèmes installés peuvent changer.** Installer `cannux-desktop` sur un système minimal en fait un bureau.
- **C'est la pratique de Debian.** Les tâches de Debian (comme `task-desktop`) et ses métapaquets fonctionnent de la même façon.

## Options envisagées

- **Une édition distincte pour les portables :** ce dont les portables ont besoin ne nuit pas aux ordinateurs de bureau, donc une deuxième image doublerait surtout les tests.
- **Des éditions seulement sous forme de configurations d'images, sans métapaquets :** plus simple aujourd'hui, mais les systèmes installés n'auraient aucune trace de leur édition ni moyen d'en changer.
- **Décider des éditions après le bureau :** il faudrait alors déplacer plus tard les paquets du bureau.

## Conséquences

- Les variantes de `cannux-live` correspondent aux éditions : l'image `minimal` installe `cannux-minimal`, et l'image `desktop` installe `cannux-desktop` et `cannux-firmware`.
- L'édition serveur aura besoin de sa propre image, de son installateur et de sa décision avant d'exister.
