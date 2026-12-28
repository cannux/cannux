# 0007. Kernel hardening defaults

*[Français plus bas](#0007-durcissement-du-noyau-par-défaut)*

| | |
| --- | --- |
| **Status** | Proposed |
| **Date** | 2026-12-27 |
| **Deciders** | Cannux maintainers |
| **Discussion** | [Discussion #36: kernel hardening defaults](https://github.com/orgs/cannux/discussions/36) |

## Context

Cannux aims to be secure by default. The Linux kernel has settings, called sysctls, that reduce what an attacker who already runs code on a computer can learn or do. Debian, which Cannux is based on, already sets several of them. A live Cannux session showed which ones it doesn't:

| Setting | Debian's value | What it means |
| --- | --- | --- |
| `kernel.kptr_restrict` | 0 | Programs can see kernel memory addresses. |
| `kernel.yama.ptrace_scope` | 0 | A program can inspect and control any other program running as the same user. |
| `net.core.bpf_jit_harden` | 0 | The kernel's BPF compiler isn't hardened. |
| `dev.tty.ldisc_autoload` | 1 | Programs can make the kernel load rarely used terminal drivers. |
| `fs.protected_fifos` | 1 | Pipes in shared folders are protected only in folders anyone can write to. |
| ICMP redirects | accepted and sent | Another machine on the network can change the computer's routes. |
| AppArmor | on in the kernel, no profiles | AppArmor confines nothing: Debian installs the `apparmor` package on normal systems, but Cannux's images are built from a smaller base without it. |

## Decision

`cannux-settings` adds settings 1 to 6 in `/usr/lib/sysctl.d/60-cannux-hardening.conf`:

1. **`kernel.kptr_restrict = 1`:** kernel addresses are hidden from programs, because they help attackers get around address randomisation. Administrators still see them through `sudo`.
2. **`kernel.yama.ptrace_scope = 1`:** a program can only inspect or control its own child processes. One compromised program can't read the memory of the others, such as a browser or a password manager. Debuggers still work on programs they start. Attaching one to a running program needs `sudo`.
3. **`net.core.bpf_jit_harden = 2`:** the BPF compiler is hardened against JIT spraying.
4. **`dev.tty.ldisc_autoload = 0`:** rarely used terminal line disciplines are no longer loaded on request. Several kernel vulnerabilities were in their drivers.
5. **`fs.protected_fifos = 2`:** programs can't be tricked into writing to a pipe another user created in a shared folder, including folders writable by a group.
6. **ICMP redirects ignored and never sent,** for IPv4 and IPv6, on every network interface.
7. **AppArmor with its profiles loaded:** `cannux-minimal` depends on `apparmor`, which loads AppArmor's profiles at every start, so the programs they cover are confined to what each profile allows. Other packages add their own profiles as they're installed. AppArmor deliberately doesn't start in live sessions, because its rules match file paths, which don't match reliably in a live system's overlay; installed systems load it at every start.

Cannux relies on Debian, systemd and the kernel for these others, and the image's boot test checks them so a change upstream is noticed: `kernel.dmesg_restrict = 1`, `kernel.unprivileged_bpf_disabled = 2`, `kernel.perf_event_paranoid = 3`, `fs.suid_dumpable = 0`, `fs.protected_regular = 2`, `fs.protected_symlinks = 1`, `fs.protected_hardlinks = 1`, source routing off, and TCP SYN cookies on. Cannux also relies on Debian's signed boot chain for Secure Boot (shim, GRUB and the kernel, used as they are): the image build fails if they're missing, and CI boots every image with Secure Boot enforced, checking that the kernel locks itself down as it should.

Each setting can be changed in `/etc/sysctl.d/`, and an empty `/etc/sysctl.d/60-cannux-hardening.conf` turns them all off.

## Why

- **They are widely recommended.** Each is recommended by the Kernel Self-Protection Project, and other distributions use them. Ubuntu, for example, uses the same `ptrace_scope` setting.
- **They don't get in the way.** Ordinary desktop use is unaffected. The one visible change is for developers: attaching a debugger to an already running program needs `sudo`, or one line in `/etc/sysctl.d/`, which the `cannux-defaults` README shows.
- **They're checked.** CI checks that every setting exists in the kernel, and the boot test checks that every value is in effect in the image, and that AppArmor's profiles compile (and, on installed systems, are enforcing).

## Alternatives considered

- **Keep Debian's values:** nothing to maintain, but leaves the gaps above.
- **Stricter settings,** such as `kernel.kptr_restrict = 2`, `ptrace_scope = 2` or 3, turning off unprivileged user namespaces, or `kernel.kexec_load_disabled = 1`. These break things people use: `ptrace_scope` 2 or 3 stops most debugging, user namespaces are needed by browser sandboxes and Flatpak, and turning off kexec can't be undone without restarting and breaks crash dumps. They suit specialised systems more than a default desktop.
- **Strict reverse-path filtering** (`rp_filter = 1`): can break VPNs and computers with more than one network connection. systemd's loose filtering stays.
- **A hardened kernel,** such as linux-hardened: much stronger protection, but a kernel Cannux would have to build and maintain itself, against its approach of using Debian's binaries as they are.

## Consequences

- Developers who attach debuggers or profilers to running programs need `sudo`, or the override in `/etc/sysctl.d/`.
- The settings are applied when `cannux-settings` is installed or upgraded, and at every start.
- New settings can be proposed the same way, with the boot test extended to check them.

---

# 0007. Durcissement du noyau par défaut

| | |
| --- | --- |
| **Statut** | Proposée |
| **Date** | 2026-12-27 |
| **Décideurs** | Responsables de Cannux |
| **Discussion** | [Discussion n° 36 : durcissement du noyau par défaut](https://github.com/orgs/cannux/discussions/36) |

## Contexte

Cannux vise à être sécurisé par défaut. Le noyau Linux a des réglages, appelés sysctl, qui réduisent ce qu'un attaquant qui exécute déjà du code sur un ordinateur peut apprendre ou faire. Debian, sur lequel Cannux est basé, en règle déjà plusieurs. Une session live de Cannux a montré lesquels il ne règle pas :

| Réglage | Valeur de Debian | Ce que cela signifie |
| --- | --- | --- |
| `kernel.kptr_restrict` | 0 | Les programmes voient les adresses mémoire du noyau. |
| `kernel.yama.ptrace_scope` | 0 | Un programme peut inspecter et contrôler tout autre programme du même utilisateur. |
| `net.core.bpf_jit_harden` | 0 | Le compilateur BPF du noyau n'est pas durci. |
| `dev.tty.ldisc_autoload` | 1 | Les programmes peuvent faire charger au noyau des pilotes de terminal rarement utilisés. |
| `fs.protected_fifos` | 1 | Les tubes dans les dossiers partagés ne sont protégés que dans les dossiers où tout le monde peut écrire. |
| Redirections ICMP | acceptées et envoyées | Une autre machine du réseau peut modifier les routes de l'ordinateur. |
| AppArmor | activé dans le noyau, sans profils | AppArmor ne confine rien : Debian installe le paquet `apparmor` sur les systèmes ordinaires, mais les images de Cannux sont construites à partir d'une base plus petite qui ne l'a pas. |

## Décision

`cannux-settings` ajoute les réglages 1 à 6 dans `/usr/lib/sysctl.d/60-cannux-hardening.conf` :

1. **`kernel.kptr_restrict = 1` :** les adresses du noyau sont cachées aux programmes, parce qu'elles aident les attaquants à contourner la répartition aléatoire des adresses. Les administrateurs les voient toujours avec `sudo`.
2. **`kernel.yama.ptrace_scope = 1` :** un programme ne peut inspecter ou contrôler que ses propres processus enfants. Un programme compromis ne peut pas lire la mémoire des autres, comme un navigateur ou un gestionnaire de mots de passe. Les débogueurs fonctionnent toujours sur les programmes qu'ils lancent. S'attacher à un programme déjà lancé demande `sudo`.
3. **`net.core.bpf_jit_harden = 2` :** le compilateur BPF est durci contre la pulvérisation JIT (*JIT spraying*).
4. **`dev.tty.ldisc_autoload = 0` :** les disciplines de ligne de terminal rarement utilisées ne sont plus chargées sur demande. Plusieurs vulnérabilités du noyau se trouvaient dans leurs pilotes.
5. **`fs.protected_fifos = 2` :** on ne peut pas amener un programme à écrire dans un tube créé par un autre utilisateur dans un dossier partagé, y compris les dossiers accessibles en écriture à un groupe.
6. **Les redirections ICMP sont ignorées et jamais envoyées,** en IPv4 et en IPv6, sur toutes les interfaces réseau.
7. **AppArmor avec ses profils chargés :** `cannux-minimal` dépend d'`apparmor`, qui charge les profils d'AppArmor à chaque démarrage, si bien que les programmes qu'ils couvrent sont confinés à ce que chaque profil permet. D'autres paquets ajoutent leurs propres profils à leur installation. AppArmor ne démarre délibérément pas dans les sessions live, parce que ses règles reposent sur les chemins des fichiers, qui ne correspondent pas de façon fiable dans la superposition (*overlay*) d'un système live; les systèmes installés le chargent à chaque démarrage.

Cannux compte sur Debian, systemd et le noyau pour les réglages suivants, et le test de démarrage de l'image les vérifie pour qu'un changement en amont soit remarqué : `kernel.dmesg_restrict = 1`, `kernel.unprivileged_bpf_disabled = 2`, `kernel.perf_event_paranoid = 3`, `fs.suid_dumpable = 0`, `fs.protected_regular = 2`, `fs.protected_symlinks = 1`, `fs.protected_hardlinks = 1`, le routage par la source désactivé et les témoins SYN TCP activés. Cannux compte aussi sur la chaîne de démarrage signée de Debian pour le démarrage sécurisé (Secure Boot : shim, GRUB et le noyau, utilisés tels quels) : la construction de l'image échoue s'ils manquent, et l'intégration continue démarre chaque image avec le démarrage sécurisé imposé, en vérifiant que le noyau se verrouille comme il le doit.

Chaque réglage peut être modifié dans `/etc/sysctl.d/`, et un fichier `/etc/sysctl.d/60-cannux-hardening.conf` vide les désactive tous.

## Raisons

- **Ils sont largement recommandés.** Chacun est recommandé par le Kernel Self-Protection Project, et d'autres distributions les utilisent. Ubuntu, par exemple, utilise le même réglage `ptrace_scope`.
- **Ils ne nuisent pas à l'utilisation.** L'utilisation ordinaire d'un bureau n'est pas touchée. Le seul changement visible concerne les développeurs : s'attacher avec un débogueur à un programme déjà lancé demande `sudo`, ou une ligne dans `/etc/sysctl.d/`, comme le montre le README de `cannux-defaults`.
- **Ils sont vérifiés.** L'intégration continue vérifie que chaque réglage existe dans le noyau, et le test de démarrage vérifie que chaque valeur est en vigueur dans l'image, et que les profils AppArmor se compilent (et, sur les systèmes installés, sont appliqués).

## Options envisagées

- **Garder les valeurs de Debian :** rien à maintenir, mais les lacunes ci-dessus restent.
- **Des réglages plus stricts,** comme `kernel.kptr_restrict = 2`, `ptrace_scope = 2` ou 3, la désactivation des espaces de noms utilisateur non privilégiés ou `kernel.kexec_load_disabled = 1`. Ils brisent des choses que les gens utilisent : `ptrace_scope` 2 ou 3 empêche la plupart du débogage, les espaces de noms utilisateur sont nécessaires aux bacs à sable des navigateurs et à Flatpak, et la désactivation de kexec ne peut être annulée sans redémarrer et brise les vidages après plantage. Ils conviennent mieux à des systèmes spécialisés qu'à un bureau par défaut.
- **Le filtrage strict par chemin inverse** (`rp_filter = 1`) : peut briser les RPV et les ordinateurs avec plus d'une connexion réseau. Le filtrage souple de systemd est conservé.
- **Un noyau durci,** comme linux-hardened : une protection bien plus forte, mais un noyau que Cannux devrait compiler et maintenir lui-même, contrairement à son approche, qui utilise les binaires de Debian tels quels.

## Conséquences

- Les développeurs qui s'attachent avec un débogueur ou un profileur à des programmes déjà lancés ont besoin de `sudo`, ou du réglage dans `/etc/sysctl.d/`.
- Les réglages sont appliqués à l'installation ou à la mise à niveau de `cannux-settings`, et à chaque démarrage.
- De nouveaux réglages pourront être proposés de la même façon, avec le test de démarrage élargi pour les vérifier.
