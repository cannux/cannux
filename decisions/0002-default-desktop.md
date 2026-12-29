# 0002. The default desktop

*[Français plus bas](#0002-le-bureau-par-défaut)*

| | |
| --- | --- |
| **Status** | Proposed |
| **Date** | 2026-12-29 |
| **Deciders** | Cannux maintainers |
| **Discussion** | [Discussion #39: the default desktop](https://github.com/orgs/cannux/discussions/39); the [community poll](https://github.com/orgs/cannux/discussions/31) was #31 |

## Context

Cannux's desktop edition (decision 0008) needs a desktop environment. Debian 13, which Cannux is based on, includes GNOME 48, KDE Plasma 6.3 and Xfce 4.20, among others. COSMIC, which some people asked about, isn't in Debian 13, so it can't be Cannux's default on this release.

A community poll was open until December 30, 2026. It received two votes: one for Xfce, and one for "Other", COSMIC. With so little participation, the poll couldn't settle the question, so the maintainers decided to proceed with GNOME as the default, based on the comparison below. Both votes are answered in this decision: COSMIC isn't available on Debian 13, and Xfce is discussed under item 4 of the decision.

GNOME and KDE Plasma were both built as test images and used for a day each, with the same Cannux settings, before deciding.

| | GNOME 48 | KDE Plasma 6.3 | Xfce 4.20 |
| --- | --- | --- | --- |
| Wayland (isolates programs from each other) | Yes, the only future session | Yes, by default | Experimental; X11 in practice |
| Accessibility (screen reader, keyboard) | Strongest | Good | Good on X11 |
| Debian's own default, most tested in Debian | Yes | No | No |
| Branding | Limited | Extensive | Easy |
| Layout | Its own; can be made familiar | Familiar by default | Familiar |
| Resource use | Highest | Moderate | Lowest |

## Decision

1. **GNOME is Cannux's default desktop,** in `cannux-desktop`, with its login screen, GDM.
2. **Cannux sets defaults that make GNOME familiar to people coming from other systems:**
   - A taskbar at the bottom of the screen, using the Dash to Panel extension, with Firefox, Files, Terminal and Settings pinned.
   - Icons on the desktop (Desktop Icons NG) and tray icons for apps running in the background (AppIndicator).
   - Minimize and maximize buttons on windows, as well as close.
   - The battery percentage, and Cannux's wallpaper.
3. **They are defaults, not locks.** Each person can change them in GNOME's Settings or Extensions app, and administrators can override them for everyone.
4. **Xfce isn't the default** because, in Debian 13, it runs on X11, where every program can read the keyboard and screen of every other program. That cuts against Cannux's security defaults (decision 0007).

## Why

- **It's the most tested combination.** GNOME is Debian's default desktop, so Debian 13 with GNOME is what most Debian desktops run. For a small project, that means fewer surprises.
- **Accessibility.** GNOME has the most complete support for people using a screen reader, the keyboard only, or high contrast, which matters for a Canadian project, under accessibility rules such as the Accessible Canada Act.
- **Security.** GNOME runs only on Wayland, which keeps programs from spying on each other's input and windows.
- **It's familiar in institutions.** GNOME is the default of Ubuntu, Fedora Workstation and Red Hat Enterprise Linux, so it's what most business and government Linux desktops already run.
- **The extensions are stable for this release.** GNOME extensions can break when GNOME changes, but Debian 13 keeps GNOME 48 for its whole life, and the extensions come from Debian, which tests them with it.

## Alternatives considered

- **KDE Plasma:** familiar to people coming from Windows, more configurable, and much easier to brand. It was a close second; it was tried and works well with Cannux. It remains a good candidate for a second desktop flavour later.
- **Xfce:** light, and familiar, but X11 in practice on Debian 13 (see above).
- **Waiting for more votes:** the desktop image, the installer and the default settings all depend on this choice, and there was no sign more participation was coming. The decision stays open for comment before it's accepted, like Cannux's other decisions.
- **Offering a choice of desktops in the installer:** more choice, but every desktop would need its own testing and defaults, which a small project can't yet keep up.
- **Plain GNOME, without extensions:** fewer moving parts, but the layout is unfamiliar to many people, and the dash isn't visible without opening the Activities overview.

## Consequences

- The desktop image contains GNOME, and boots into GDM. The boot test checks that GNOME, its login screen, the extensions and the pinned apps are installed, and that Cannux's defaults are in effect.
- Cannux's branding on GNOME is mostly the wallpaper, the login and lock screens, and the boot screen.
- Each new Debian release will need the extensions checked against its GNOME version before Cannux moves to it.
- The installer (Calamares) is added to the GNOME desktop image next.

---

# 0002. Le bureau par défaut

| | |
| --- | --- |
| **Statut** | Proposée |
| **Date** | 2026-12-29 |
| **Décideurs** | Responsables de Cannux |
| **Discussion** | [Discussion n° 39 : le bureau par défaut](https://github.com/orgs/cannux/discussions/39); le [sondage communautaire](https://github.com/orgs/cannux/discussions/31) était la n° 31 |

## Contexte

L'édition de bureau de Cannux (décision 0008) a besoin d'un environnement de bureau. Debian 13, sur lequel Cannux est basé, comprend notamment GNOME 48, KDE Plasma 6.3 et Xfce 4.20. COSMIC, dont certaines personnes ont parlé, ne fait pas partie de Debian 13 : il ne peut donc pas être le bureau par défaut de Cannux dans cette version.

Un sondage communautaire était ouvert jusqu'au 30 décembre 2026. Il a reçu deux votes : un pour Xfce et un pour « Autre », COSMIC. Avec si peu de participation, le sondage ne pouvait pas trancher la question : les responsables ont donc décidé d'aller de l'avant avec GNOME comme bureau par défaut, en se fondant sur la comparaison ci-dessous. Cette décision répond aux deux votes : COSMIC n'est pas offert dans Debian 13, et Xfce est traité au point 4 de la décision.

GNOME et KDE Plasma ont tous deux été construits en images de test et utilisés pendant une journée chacun, avec les mêmes réglages de Cannux, avant la décision.

| | GNOME 48 | KDE Plasma 6.3 | Xfce 4.20 |
| --- | --- | --- | --- |
| Wayland (isole les programmes les uns des autres) | Oui, la seule session à l'avenir | Oui, par défaut | Expérimental; X11 en pratique |
| Accessibilité (lecteur d'écran, clavier) | La meilleure | Bonne | Bonne sous X11 |
| Bureau par défaut de Debian, le plus testé dans Debian | Oui | Non | Non |
| Image de marque | Limitée | Très poussée | Facile |
| Disposition | La sienne; peut être rendue familière | Familière par défaut | Familière |
| Ressources | Les plus élevées | Moyennes | Les plus faibles |

## Décision

1. **GNOME est le bureau par défaut de Cannux,** dans `cannux-desktop`, avec son écran de connexion, GDM.
2. **Cannux règle des valeurs par défaut qui rendent GNOME familier aux gens qui viennent d'autres systèmes :**
   - Une barre des tâches en bas de l'écran, grâce à l'extension Dash to Panel, avec Firefox, Fichiers, Terminal et Paramètres épinglés.
   - Des icônes sur le bureau (Desktop Icons NG) et des icônes de la zone de notification pour les applications qui fonctionnent en arrière-plan (AppIndicator).
   - Les boutons Réduire et Agrandir sur les fenêtres, en plus de Fermer.
   - Le pourcentage de la batterie, et le fond d'écran de Cannux.
3. **Ce sont des valeurs par défaut, pas des verrous.** Chacun peut les changer dans les applications Paramètres ou Extensions de GNOME, et les administrateurs peuvent les remplacer pour tout le monde.
4. **Xfce n'est pas le bureau par défaut** parce que, dans Debian 13, il fonctionne sous X11, où chaque programme peut lire le clavier et l'écran de tous les autres. Cela va à l'encontre des réglages de sécurité de Cannux (décision 0007).

## Raisons

- **C'est la combinaison la plus testée.** GNOME est le bureau par défaut de Debian : Debian 13 avec GNOME est ce que la plupart des bureaux Debian utilisent. Pour un petit projet, cela veut dire moins de surprises.
- **L'accessibilité.** GNOME offre le soutien le plus complet aux personnes qui utilisent un lecteur d'écran, seulement le clavier ou un contraste élevé, ce qui compte pour un projet canadien, au regard de règles d'accessibilité comme la Loi canadienne sur l'accessibilité.
- **La sécurité.** GNOME ne fonctionne que sous Wayland, ce qui empêche les programmes d'espionner les saisies et les fenêtres des autres.
- **Il est familier dans les organisations.** GNOME est le bureau par défaut d'Ubuntu, de Fedora Workstation et de Red Hat Enterprise Linux : c'est ce que la plupart des bureaux Linux d'entreprises et de gouvernements utilisent déjà.
- **Les extensions sont stables pour cette version.** Les extensions de GNOME peuvent cesser de fonctionner quand GNOME change, mais Debian 13 garde GNOME 48 pendant toute sa durée de vie, et les extensions proviennent de Debian, qui les teste avec lui.

## Options envisagées

- **KDE Plasma :** familier pour les gens qui viennent de Windows, plus configurable et bien plus facile à personnaliser à l'image de Cannux. Il est arrivé deuxième de peu; il a été essayé et fonctionne bien avec Cannux. Il reste un bon candidat pour une deuxième variante de bureau plus tard.
- **Xfce :** léger et familier, mais X11 en pratique dans Debian 13 (voir plus haut).
- **Attendre d'autres votes :** l'image de bureau, l'installateur et les réglages par défaut dépendent tous de ce choix, et rien n'indiquait qu'une plus grande participation allait venir. La décision reste ouverte aux commentaires avant d'être acceptée, comme les autres décisions de Cannux.
- **Offrir le choix du bureau dans l'installateur :** plus de choix, mais chaque bureau aurait besoin de ses propres tests et réglages, ce qu'un petit projet ne peut pas encore assurer.
- **GNOME tel quel, sans extensions :** moins de pièces mobiles, mais une disposition peu familière pour bien des gens, et le dock n'est visible qu'en ouvrant la vue d'ensemble des Activités.

## Conséquences

- L'image de bureau contient GNOME et démarre sur GDM. Le test de démarrage vérifie que GNOME, son écran de connexion, les extensions et les applications épinglées sont installés, et que les réglages par défaut de Cannux sont en vigueur.
- L'image de marque de Cannux sur GNOME passe surtout par le fond d'écran, les écrans de connexion et de verrouillage, et l'écran de démarrage.
- Chaque nouvelle version de Debian demandera de vérifier les extensions avec sa version de GNOME avant que Cannux ne l'adopte.
- L'installateur (Calamares) sera ajouté ensuite à l'image de bureau GNOME.
