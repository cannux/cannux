# 0003. Release codenames

*[Français plus bas](#0003-noms-de-code-des-versions)*

| | |
| --- | --- |
| **Status** | Proposed |
| **Date** | 2026-12-19 |
| **Deciders** | Cannux maintainers |
| **Discussion** | [Discussion #32: release codenames](https://github.com/orgs/cannux/discussions/32) |

## Context

Every release of a Linux distribution has a codename. It appears in `/etc/os-release` as `VERSION_CODENAME`, and package archives and tools use it to tell releases apart. Debian 13, the foundation of Cannux ([0001](0001-foundation-debian.md)), is called "trixie".

Cannux numbers its own releases (0.1, 0.2 and so on), so it needs its own codenames rather than reusing Debian's.

## Decision

**Pre-1.0 releases are named after trees native to Canada, from smallest to largest, so the names grow with the project. Stable releases, from 1.0 on, will be named after Canadian animals,** chosen in a later decision.

| Release | Codename | Tree | Nom français |
| --- | --- | --- | --- |
| 0.1 | `juniper` | Juniper | Genévrier |
| 0.2 | `bog-birch` | Bog birch | Bouleau nain |
| 0.3 | `mountain-ash` | Mountain-ash | Sorbier |
| 0.4 | `chokecherry` | Chokecherry | Cerisier de Virginie |
| 0.5 | `canada-plum` | Canada plum | Prunier noir |
| 0.6 | `serviceberry` | Serviceberry | Amélanchier |
| 0.7 | `striped-maple` | Striped maple | Érable de Pennsylvanie |
| 0.8 | `black-willow` | Black willow | Saule noir |
| 0.9 | `paper-birch` | Paper birch | Bouleau à papier |
| 0.10 | `black-spruce` | Black spruce | Épinette noire |
| 0.11 | `black-cherry` | Black cherry | Cerisier tardif |
| 0.12 | `butternut` | Butternut | Noyer cendré |
| 0.13 | `northern-red-oak` | Northern red oak | Chêne rouge |
| 0.14 | `eastern-hemlock` | Eastern hemlock | Pruche du Canada |
| 0.15 | `red-pine` | Red pine | Pin rouge |
| 0.16 | `silver-maple` | Silver maple | Érable argenté |
| 0.17 | `black-maple` | Black maple | Érable noir |
| 0.18 | `eastern-white-pine` | Eastern white pine | Pin blanc |
| 0.19 | `sitka-spruce` | Sitka spruce | Épinette de Sitka |
| 0.20 | `western-redcedar` | Western redcedar | Thuya géant |
| 0.21 | `douglas-fir` | Douglas-fir | Douglas taxifolié |

Rules for codenames:

- **Lowercase letters and hyphens only**, as `os-release` requires: `bog-birch`, not "Bog Birch".
- **The English common name** is the codename. French pages use the French name alongside it.
- **The order is fixed.** If 1.0 comes before 0.21, the remaining names are not used.
- `os-release` also carries `DEBIAN_CODENAME` (for example `trixie`), so scripts can still find the Debian release underneath.

For 0.1, `/etc/os-release` reads:

```
PRETTY_NAME="Cannux GNU/Linux 0.1 (juniper) Tech Preview"
VERSION="0.1 (juniper)"
VERSION_CODENAME=juniper
DEBIAN_CODENAME=trixie
```

## Why

- **Canadian and neutral.** Trees grow across the whole country, belong to no company or group, and read naturally in English and French.
- **A built-in story.** Growing from a small juniper to a Douglas-fir matches a project growing toward its first stable release.
- **A clear break at 1.0.** Switching from trees to animals makes it obvious which releases are previews and which are stable.

## Alternatives considered

- **Keep Debian's codename** ("trixie"): the most compatible with scripts that check the codename, but it doesn't identify Cannux releases, and every Cannux release on Debian 13 would share it.
- **Numbers only:** simple, but less memorable, and codenames are expected in `os-release`.

## Consequences

- Some third-party install scripts check `VERSION_CODENAME` against a list of Debian or Ubuntu names and will not recognize Cannux's. `ID_LIKE=debian` and `DEBIAN_CODENAME` give them what they need, and Cannux documentation will show how to point them at the Debian release.
- Version 0.10 comes after 0.9. Tools that compare versions properly (dpkg, apt) handle this, but plain text sorting puts 0.10 before 0.2.

---

# 0003. Noms de code des versions

| | |
| --- | --- |
| **Statut** | Proposée |
| **Date** | 2026-12-19 |
| **Décideurs** | Responsables de Cannux |
| **Discussion** | [Discussion n° 32 : noms de code des versions](https://github.com/orgs/cannux/discussions/32) |

## Contexte

Chaque version d'une distribution Linux porte un nom de code. Il figure dans `/etc/os-release` sous `VERSION_CODENAME`, et les archives de paquets et divers outils s'en servent pour distinguer les versions. Debian 13, la fondation de Cannux ([0001](0001-foundation-debian.md#0001-debian-comme-fondation-de-cannux)), s'appelle « trixie ».

Cannux numérote ses propres versions (0.1, 0.2, etc.) et a donc besoin de ses propres noms de code plutôt que de réutiliser ceux de Debian.

## Décision

**Les versions antérieures à 1.0 portent le nom d'arbres indigènes du Canada, du plus petit au plus grand, pour que les noms grandissent avec le projet. Les versions stables, à partir de 1.0, porteront le nom d'animaux du Canada,** choisis dans une décision ultérieure.

La liste complète figure dans le tableau de la section anglaise, avec le nom français de chaque arbre. Le nom de code est le nom commun anglais : `juniper` (genévrier) pour 0.1, jusqu'à `douglas-fir` (douglas taxifolié) pour 0.21.

Règles :

- **Lettres minuscules et traits d'union seulement**, comme l'exige `os-release` : `bog-birch`, et non « Bog Birch ».
- **Le nom commun anglais** sert de nom de code. Les pages en français donnent le nom français à côté.
- **L'ordre est fixe.** Si la version 1.0 arrive avant 0.21, les noms restants ne sont pas utilisés.
- `os-release` contient aussi `DEBIAN_CODENAME` (par exemple `trixie`), pour que les scripts puissent encore trouver la version de Debian sous-jacente.

## Raisons

- **Canadien et neutre.** Les arbres poussent partout au pays, n'appartiennent à aucune entreprise ni à aucun groupe et se lisent naturellement en anglais comme en français.
- **Une histoire toute faite.** Passer d'un petit genévrier à un douglas illustre un projet qui grandit vers sa première version stable.
- **Une rupture claire à 1.0.** Le passage des arbres aux animaux indique clairement quelles versions sont des aperçus et lesquelles sont stables.

## Options envisagées

- **Garder le nom de code de Debian** (« trixie ») : le plus compatible avec les scripts qui vérifient le nom de code, mais il n'identifie pas les versions de Cannux.
- **Numéros seulement :** simple, mais moins mémorable, et `os-release` prévoit un nom de code.

## Conséquences

- Certains scripts d'installation de tiers comparent `VERSION_CODENAME` à une liste de noms Debian ou Ubuntu et ne reconnaîtront pas ceux de Cannux. `ID_LIKE=debian` et `DEBIAN_CODENAME` leur fournissent ce dont ils ont besoin, et la documentation de Cannux expliquera comment les diriger vers la version de Debian.
- La version 0.10 suit la 0.9. Les outils qui comparent correctement les versions (dpkg, apt) le gèrent, mais un simple tri alphabétique place 0.10 avant 0.2.
