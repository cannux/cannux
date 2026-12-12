# 0001. Debian as the foundation for Cannux

*[Français plus bas](#0001-debian-comme-fondation-de-cannux)*

| | |
| --- | --- |
| **Status** | Accepted |
| **Date** | 2026-12-11 |
| **Deciders** | Cannux maintainers, informed by a community poll |
| **Discussion** | [Discussion #1: choosing a foundation](https://github.com/cannux/cannux/discussions/1) |

## Context

Cannux will not build an operating system from scratch. The first step of the plan was to choose a mature Linux distribution as the upstream foundation: the code that Cannux mirrors, reviews and rebuilds.

The foundation decides a lot about the project: how releases and security updates arrive, how much of the code can be rebuilt and checked independently, who governs the code Cannux depends on, and how many existing tools and packages Cannux inherits.

The question was put to the community in a poll in Discussion #1. **Debian received the most votes.**

## Decision

**Cannux is based on Debian, starting with Debian 13 "trixie", the current stable release.**

Cannux is a Debian **derivative**, not a hard fork:

- All of Debian's source is mirrored to Canadian-hosted infrastructure and every Cannux package is rebuilt from that source on Cannux build servers and signed with Cannux keys.
- Debian updates reach Cannux only after review, through the process recorded in the public [audit ledger](https://github.com/cannux/cannux-audit).
- Cannux changes Debian's code only where a review finds a problem, or where Cannux needs its own identity (branding, defaults, keys). Everything else stays identical to Debian, so changes are small, easy to see and easy to review.
- Cannux follows Debian's stable releases. Each Cannux major version tracks one Debian stable release.

## Why Debian

- **Community governance.** Debian is run by volunteers under a written constitution, with an elected project leader, and is not owned or steered by a single company. That matters for a project whose purpose is to avoid outside control.
- **Public commitments.** The Debian Social Contract and the Debian Free Software Guidelines set out in writing what Debian will and will not ship.
- **Independent verification.** Debian has been a leader in reproducible builds, which let anyone rebuild a package and confirm the result matches bit for bit. This is the foundation of Cannux's audit.
- **Stability and security support.** Debian stable releases arrive roughly every two years and receive years of security updates, giving the audit a fixed target rather than a moving one.
- **Ecosystem.** Debian's archive is one of the largest in Linux, and Debian is the base of many well-known distributions. Its packaging tools and processes are mature and widely understood.
- **Community support.** It was the community's choice in the poll.

## Alternatives considered

- **Rolling-release distributions:** a constantly moving base is much harder to review as a fixed snapshot.
- **Distributions led by a single company:** these tie the project's direction to one company's priorities, which works against the sovereignty goal.
- **Building from scratch:** far beyond what the project can do well, and it would give up the security record and ecosystem of a mature base.

## Consequences

**What this makes easier**

- Cannux inherits Debian's packages, security updates and tooling, and can concentrate on review rather than writing an operating system.
- Reproducible builds give the audit a practical way to verify packages independently.
- Debian users and developers will find Cannux familiar.

**What this costs, and how Cannux deals with it**

- **Debian's infrastructure is mostly outside Canada.** Cannux mirrors the source and builds everything in Canada, so no Cannux install depends on Debian's servers.
- **Debian's legal and financial home is outside Canada** (through Software in the Public Interest, a US non-profit). Cannux depends on Debian's code, not its organization, and the code is freely licensed.
- **Debian is very large.** The audit is prioritized by risk, starting with the compiler toolchain, core libraries, package manager, kernel and bootloader.
- **Cannux must follow Debian's trademark policy.** Cannux describes itself as "based on Debian" and does not use the Debian logo.
- **Security fixes must be rebuilt and reviewed by Cannux** before they reach users, which adds some delay compared to using Debian directly.

## Next steps

- Phase 3: create the Cannux archive signing keys.
- Phase 4: set up the Canadian mirror of Debian 13 and import the first source packages.
- Decision 0002: choose the default desktop environment.

---

# 0001. Debian comme fondation de Cannux

| | |
| --- | --- |
| **Statut** | Acceptée |
| **Date** | 2026-12-11 |
| **Décideurs** | Responsables de Cannux, à la lumière d'un sondage communautaire |
| **Discussion** | [Discussion n° 1 : choix d'une fondation](https://github.com/cannux/cannux/discussions/1) |

## Contexte

Cannux ne construira pas un système d'exploitation à partir de zéro. La première étape du plan consistait à choisir une distribution Linux mature comme fondation en amont : le code que Cannux reproduit, examine et recompile.

La fondation détermine beaucoup de choses : la façon dont arrivent les versions et les mises à jour de sécurité, la part du code qui peut être recompilée et vérifiée de façon indépendante, qui gouverne le code dont dépend Cannux, et le nombre d'outils et de paquets dont Cannux hérite.

La question a été soumise à la communauté dans un sondage, dans la discussion n° 1. **Debian a obtenu le plus de votes.**

## Décision

**Cannux est basé sur Debian, à commencer par Debian 13 « trixie », la version stable actuelle.**

Cannux est une **distribution dérivée** de Debian, et non une bifurcation complète :

- Toute la source de Debian est reproduite sur une infrastructure hébergée au Canada, et chaque paquet de Cannux est recompilé à partir de cette source sur les serveurs de compilation de Cannux et signé avec les clés de Cannux.
- Les mises à jour de Debian n'arrivent dans Cannux qu'après examen, selon le processus consigné dans le [registre d'audit](https://github.com/cannux/cannux-audit) public.
- Cannux ne modifie le code de Debian que lorsqu'un examen révèle un problème, ou lorsque Cannux a besoin de sa propre identité (image de marque, réglages par défaut, clés). Tout le reste demeure identique à Debian, de sorte que les modifications sont peu nombreuses, faciles à repérer et faciles à examiner.
- Cannux suit les versions stables de Debian. Chaque version majeure de Cannux correspond à une version stable de Debian.

## Pourquoi Debian

- **Gouvernance communautaire.** Debian est dirigé par des bénévoles selon une constitution écrite, avec un chef de projet élu, et n'appartient à aucune entreprise ni n'est dirigé par une seule. C'est essentiel pour un projet dont le but est d'éviter tout contrôle extérieur.
- **Engagements publics.** Le contrat social de Debian et les principes du logiciel libre selon Debian énoncent par écrit ce que Debian distribue et ne distribue pas.
- **Vérification indépendante.** Debian est un chef de file des compilations reproductibles, qui permettent à quiconque de recompiler un paquet et de confirmer que le résultat est identique bit pour bit. C'est la base de l'audit de Cannux.
- **Stabilité et soutien en matière de sécurité.** Les versions stables de Debian paraissent environ tous les deux ans et reçoivent des mises à jour de sécurité pendant des années, ce qui donne à l'audit une cible fixe plutôt que mouvante.
- **Écosystème.** L'archive de Debian est l'une des plus vastes du monde Linux, et Debian sert de base à de nombreuses distributions connues. Ses outils et processus d'empaquetage sont matures et bien connus.
- **Appui de la communauté.** C'est le choix que la communauté a fait dans le sondage.

## Autres options envisagées

- **Distributions en publication continue :** une base qui change constamment est beaucoup plus difficile à examiner comme un instantané fixe.
- **Distributions dirigées par une seule entreprise :** elles lient l'orientation du projet aux priorités d'une entreprise, ce qui va à l'encontre de l'objectif de souveraineté.
- **Construire à partir de zéro :** cela dépasse de loin ce que le projet peut bien faire, et cela ferait perdre le bilan de sécurité et l'écosystème d'une base mature.

## Conséquences

**Ce que cette décision facilite**

- Cannux hérite des paquets, des mises à jour de sécurité et des outils de Debian, et peut se concentrer sur l'examen plutôt que sur l'écriture d'un système d'exploitation.
- Les compilations reproductibles donnent à l'audit un moyen concret de vérifier les paquets de façon indépendante.
- Les utilisateurs et les développeurs de Debian trouveront Cannux familier.

**Ce que cette décision implique, et comment Cannux y répond**

- **L'infrastructure de Debian se trouve surtout à l'extérieur du Canada.** Cannux reproduit la source et compile tout au Canada, de sorte qu'aucune installation de Cannux ne dépend des serveurs de Debian.
- **Le port d'attache juridique et financier de Debian est à l'extérieur du Canada** (par l'entremise de Software in the Public Interest, un organisme sans but lucratif américain). Cannux dépend du code de Debian, et non de son organisation, et ce code est sous licence libre.
- **Debian est très vaste.** L'audit est priorisé selon le risque, en commençant par la chaîne de compilation, les bibliothèques de base, le gestionnaire de paquets, le noyau et le chargeur d'amorçage.
- **Cannux doit respecter la politique de Debian sur les marques.** Cannux se décrit comme « basé sur Debian » et n'utilise pas le logo de Debian.
- **Les correctifs de sécurité doivent être recompilés et examinés par Cannux** avant d'atteindre les utilisateurs, ce qui ajoute un certain délai par rapport à l'utilisation directe de Debian.

## Prochaines étapes

- Phase 3 : créer les clés de signature de l'archive de Cannux.
- Phase 4 : mettre en place le miroir canadien de Debian 13 et importer les premiers paquets sources.
- Décision 0002 : choisir l'environnement de bureau par défaut.
