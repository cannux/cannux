# 0009. Firmware and CPU microcode

*[Français plus bas](#0009-micrologiciels-et-microcode-des-processeurs)*

| | |
| --- | --- |
| **Status** | Proposed |
| **Date** | 2026-12-28 |
| **Deciders** | Cannux maintainers |
| **Discussion** | [Discussion #38: firmware and CPU microcode](https://github.com/orgs/cannux/discussions/38) |

## Context

Much of the hardware in today's computers needs firmware loaded by the operating system before it works: most Wi-Fi and Bluetooth chips, AMD, Intel and Nvidia graphics, and the sound on many laptops. Most of that firmware isn't free software: its makers publish it only as binary files, which may be shared but not changed. Processors also receive microcode updates, which fix security flaws in the processor itself, such as Spectre-class attacks. They're published the same way.

Debian distributes these files in a separate archive area, `non-free-firmware`. In 2022, Debian's developers voted to include them on Debian's official installation and live images by default, because without them many computers can't be installed or used at all. Cannux's test images already had all of them, about 840 MB, but only because the image builder adds every firmware package by default: nothing recorded the choice, and the list included firmware for server and specialised hardware that desktops don't use.

## Decision

1. **The desktop edition includes firmware for common hardware and CPU microcode by default,** through the `cannux-firmware` metapackage (decision 0008): firmware for AMD, Intel and Nvidia graphics, Intel, Realtek, Qualcomm Atheros, Broadcom and MediaTek Wi-Fi and Bluetooth, common USB Wi-Fi adapters, Intel and Cirrus Logic sound, and microcode for AMD and Intel processors.
2. **It is easy to leave out.** `cannux-desktop` recommends `cannux-firmware` rather than depending on it, so removing it, and the packages it brought in, leaves a desktop with free software only.
3. **The minimal image doesn't include it.** It is used mainly in virtual machines and for testing, where firmware isn't needed. The image builder no longer adds every firmware package (`--firmware-chroot false`), so the firmware in each image is the list in `cannux-firmware`, in one reviewable place. Microcode for servers will be decided with the server edition.
4. **It comes only from Debian,** unchanged and with Debian's security updates, like the rest of Cannux.

## Why

- **Cannux should work on people's computers.** Without firmware, many laptops have no Wi-Fi, so they can't even download the firmware they're missing.
- **Microcode is a security update.** Leaving it out leaves known processor flaws unfixed on computers whose makers no longer update their firmware.
- **It follows Debian's own decision,** made by a vote of its developers, with the same reasons.
- **The choice stays with the user.** The firmware is in one package that can be removed.

## Alternatives considered

- **No non-free firmware:** fully free software, but many computers would have no Wi-Fi, graphics acceleration or sound until people found and installed firmware themselves.
- **Only what each computer needs, detected by the installer** (as Debian's installer does with `isenkram`): smaller installed systems, but the live image, which people try before installing, would still need everything, and new hardware added later wouldn't work until its firmware was found.
- **A separate image with firmware:** before 2022, Debian offered unofficial images with firmware beside its official ones. They were hard to find, and people often chose the wrong image; the 2022 vote replaced them.

## Consequences

- The minimal image is about 840 MB smaller. The desktop image keeps the firmware most computers need, but not that for server and specialised hardware, which can be installed from Debian when needed.
- The boot test checks the firmware and microcode are present in the desktop image.
- The main README and the website should say that the desktop edition includes non-free firmware from Debian, so people who want only free software know to remove it.

---

# 0009. Micrologiciels et microcode des processeurs

| | |
| --- | --- |
| **Statut** | Proposée |
| **Date** | 2026-12-28 |
| **Décideurs** | Responsables de Cannux |
| **Discussion** | [Discussion n° 38 : micrologiciels et microcode des processeurs](https://github.com/orgs/cannux/discussions/38) |

## Contexte

Une grande partie du matériel des ordinateurs d'aujourd'hui a besoin d'un micrologiciel (*firmware*) chargé par le système d'exploitation pour fonctionner : la plupart des puces Wi-Fi et Bluetooth, les cartes graphiques AMD, Intel et Nvidia, et le son de nombreux portables. La plupart de ces micrologiciels ne sont pas des logiciels libres : leurs fabricants ne les publient que sous forme de fichiers binaires, qu'on peut partager mais pas modifier. Les processeurs reçoivent aussi des mises à jour de microcode, qui corrigent des failles de sécurité du processeur lui-même, comme les attaques de type Spectre. Elles sont publiées de la même façon.

Debian distribue ces fichiers dans une section distincte de son archive, `non-free-firmware`. En 2022, les développeurs de Debian ont voté pour les inclure par défaut dans les images officielles d'installation et live de Debian, parce que sans eux, bien des ordinateurs ne peuvent tout simplement pas être installés ni utilisés. Les images de test de Cannux les avaient déjà tous, environ 840 Mo, mais seulement parce que l'outil de construction des images ajoute par défaut tous les paquets de micrologiciels : rien ne consignait ce choix, et la liste comprenait des micrologiciels pour du matériel de serveur ou spécialisé dont les ordinateurs de bureau ne se servent pas.

## Décision

1. **L'édition de bureau inclut par défaut les micrologiciels du matériel courant et le microcode des processeurs,** grâce au métapaquet `cannux-firmware` (décision 0008) : micrologiciels pour les cartes graphiques AMD, Intel et Nvidia, le Wi-Fi et le Bluetooth Intel, Realtek, Qualcomm Atheros, Broadcom et MediaTek, les adaptateurs Wi-Fi USB courants, le son Intel et Cirrus Logic, et microcode pour les processeurs AMD et Intel.
2. **Il est facile de s'en passer.** `cannux-desktop` recommande `cannux-firmware` plutôt que d'en dépendre : le retirer, avec les paquets qu'il a apportés, laisse un bureau composé uniquement de logiciels libres.
3. **L'image minimale ne l'inclut pas.** Elle sert surtout dans des machines virtuelles et pour les tests, où les micrologiciels ne sont pas nécessaires. L'outil de construction n'ajoute plus tous les paquets de micrologiciels (`--firmware-chroot false`) : les micrologiciels de chaque image sont la liste de `cannux-firmware`, à un seul endroit facile à examiner. Le microcode des serveurs sera décidé avec l'édition serveur.
4. **Tout provient uniquement de Debian,** sans modification et avec les mises à jour de sécurité de Debian, comme le reste de Cannux.

## Raisons

- **Cannux doit fonctionner sur les ordinateurs des gens.** Sans micrologiciels, bien des portables n'ont pas de Wi-Fi, et ne peuvent donc même pas télécharger ceux qui leur manquent.
- **Le microcode est une mise à jour de sécurité.** S'en passer laisse des failles connues des processeurs sans correctif sur les ordinateurs dont les fabricants ne mettent plus à jour le micrologiciel.
- **C'est la décision de Debian,** prise par un vote de ses développeurs, pour les mêmes raisons.
- **Le choix reste à l'utilisateur.** Les micrologiciels sont dans un seul paquet, qu'on peut retirer.

## Options envisagées

- **Aucun micrologiciel non libre :** entièrement libre, mais bien des ordinateurs n'auraient ni Wi-Fi, ni accélération graphique, ni son, jusqu'à ce que les gens trouvent et installent eux-mêmes les micrologiciels.
- **Seulement ce dont chaque ordinateur a besoin, détecté par l'installateur** (comme le fait l'installateur de Debian avec `isenkram`) : des systèmes installés plus petits, mais l'image live, que les gens essaient avant d'installer, aurait quand même besoin de tout, et du matériel ajouté plus tard ne fonctionnerait pas avant qu'on trouve son micrologiciel.
- **Une image distincte avec les micrologiciels :** avant 2022, Debian offrait des images non officielles avec micrologiciels à côté des images officielles. Elles étaient difficiles à trouver, et les gens choisissaient souvent la mauvaise image; le vote de 2022 les a remplacées.

## Conséquences

- L'image minimale est plus petite d'environ 840 Mo. L'image de bureau garde les micrologiciels dont la plupart des ordinateurs ont besoin, mais pas ceux du matériel de serveur ou spécialisé, qu'on peut installer depuis Debian au besoin.
- Le test de démarrage vérifie que les micrologiciels et le microcode sont présents dans l'image de bureau.
- Le README principal et le site Web devraient indiquer que l'édition de bureau inclut des micrologiciels non libres de Debian, pour que les gens qui ne veulent que des logiciels libres sachent qu'il faut les retirer.
