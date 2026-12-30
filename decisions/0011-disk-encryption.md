# 0011. Disk encryption

*[Français plus bas](#0011-chiffrement-du-disque)*

| | |
| --- | --- |
| **Status** | Proposed |
| **Date** | 2026-12-30 |
| **Deciders** | Cannux maintainers |
| **Discussion** | [Discussion #44: disk encryption](https://github.com/orgs/cannux/discussions/44) |

## Context

A lost or stolen laptop exposes everything on its disk unless the disk is encrypted. The Cannux installer (cannux-installer) has had encryption ticked by default since its groundwork, using LUKS1 with everything encrypted, `/boot` included. GRUB, the boot loader, can unlock LUKS1 itself, so it asked for the passphrase in a plain text prompt before anything else ran. A key file added to the system was then meant to unlock the disk a second time without asking.

The first installations on test machines showed the cost of that design. GRUB's prompt is plain text on a black screen, and can't be styled. The second unlock didn't use the key file, and asked again on the boot screen, where the prompt wasn't drawn, so the boot looked stuck. LUKS1 also protects the passphrase with PBKDF2, which is cheaper to attack than LUKS2's Argon2.

## Decision

1. **Encryption stays ticked by default.** People untick it to opt out, on the disk page.
2. **The system is encrypted with LUKS2**, which protects the passphrase with Argon2.
3. **`/boot` is a separate partition of 1 GB that isn't encrypted.** It holds only the kernel and initramfs. GRUB can't unlock LUKS2 with Argon2, so it reads `/boot` directly, and the initramfs unlocks the rest.
4. **The passphrase is asked once, on Tuque's boot screen.**
5. **Erasing the disk, replacing a partition and installing alongside all use this layout.** With manual partitioning, the installer stops before copying anything if an encrypted system has no separate `/boot`, since the computer couldn't start.

## Why

- **One clear prompt, in the same look as the rest of the boot.** People meet the passphrase screen every time they start the computer.
- **Stronger protection of the passphrase.** Argon2 makes guessing a weak passphrase much more expensive than PBKDF2 does.
- **It's what other major distributions do.** Ubuntu and Fedora both encrypt the system with LUKS2 and keep `/boot` apart, so the layout is well tested.
- **Simpler and sturdier.** No key file in the initramfs, which removes the step that failed, and a key that would otherwise sit, readable by root, in every initramfs.

## What isn't protected

The kernel and the initramfs in `/boot` are readable by anyone with the disk, and could be altered by someone with physical access to the computer, to capture the passphrase at the next start (an "evil maid" attack). Secure Boot checks the boot loader and the kernel, but not the initramfs. Encrypting `/boot` too, as before, doesn't fully close that gap either: GRUB itself sits unencrypted on the disk. Measured boot with a TPM, or signed unified kernel images, would. They are left for later, with the hardware-backed keys Cannux has postponed.

## Alternatives considered

- **LUKS1 with everything encrypted (the previous design):** `/boot` encrypted too, but a plain text prompt, a key file in the initramfs, weaker passphrase protection, and the passphrase handled twice.
- **LUKS2 with PBKDF2 and `/boot` encrypted:** GRUB can unlock it, but its prompt stays plain text, the key file stays, and the protection is the weaker one.
- **Encryption off by default:** simpler for people who don't need it, but most laptops are carried around, and opting in is easy to forget.
- **Unlocking with a TPM chip instead of a passphrase:** convenient, but it needs measured boot to be safe. Later.

## Consequences

- `cannux-installer` 0.3.2 uses this layout. It also boots the installed system with Tuque's boot screen (`quiet loglevel=3 splash`), as the live image does.
- `cannux-artwork` 0.2.6 fixes the boot screen's passphrase prompt, which wasn't shown.
- Systems installed with an earlier test image keep their LUKS1 layout. Test images aren't for everyday use, so there's no upgrade path.

---

# 0011. Chiffrement du disque

| | |
| --- | --- |
| **Statut** | Proposée |
| **Date** | 2026-12-30 |
| **Décideurs** | Responsables de Cannux |
| **Discussion** | [Discussion n° 44 : chiffrement du disque](https://github.com/orgs/cannux/discussions/44) |

## Contexte

Un portable perdu ou volé expose tout le contenu de son disque, à moins que le disque soit chiffré. L'installateur de Cannux (cannux-installer) coche le chiffrement par défaut depuis ses travaux préparatoires, avec LUKS1 et tout chiffré, `/boot` compris. GRUB, le chargeur d'amorçage, sait déverrouiller LUKS1 lui-même : il demandait donc la phrase de passe dans une simple invite texte, avant tout le reste. Un fichier de clé ajouté au système devait ensuite déverrouiller le disque une deuxième fois sans rien demander.

Les premières installations sur des machines de test ont montré le prix de cette conception. L'invite de GRUB est du texte simple sur un écran noir, impossible à mettre en forme. Le deuxième déverrouillage n'a pas utilisé le fichier de clé et a redemandé la phrase de passe sur l'écran de démarrage, où l'invite n'était pas affichée : le démarrage semblait bloqué. LUKS1 protège aussi la phrase de passe avec PBKDF2, plus facile à attaquer que l'Argon2 de LUKS2.

## Décision

1. **Le chiffrement reste coché par défaut.** On le décoche pour s'en passer, à la page du disque.
2. **Le système est chiffré avec LUKS2**, qui protège la phrase de passe avec Argon2.
3. **`/boot` est une partition distincte de 1 Go, non chiffrée.** Elle ne contient que le noyau et l'initramfs. GRUB ne peut pas déverrouiller LUKS2 avec Argon2 : il lit donc `/boot` directement, et l'initramfs déverrouille le reste.
4. **La phrase de passe est demandée une seule fois, sur l'écran de démarrage de Tuque.**
5. **Effacer le disque, remplacer une partition et installer à côté utilisent tous cette disposition.** En partitionnement manuel, l'installateur s'arrête avant de copier quoi que ce soit si un système chiffré n'a pas de `/boot` distinct, puisque l'ordinateur ne pourrait pas démarrer.

## Raisons

- **Une seule invite claire, dans le même style que le reste du démarrage.** On voit l'écran de la phrase de passe chaque fois qu'on allume l'ordinateur.
- **Une meilleure protection de la phrase de passe.** Argon2 rend la recherche d'une phrase de passe faible bien plus coûteuse que PBKDF2.
- **C'est ce que font les autres grandes distributions.** Ubuntu et Fedora chiffrent toutes deux le système avec LUKS2 et gardent `/boot` à part : cette disposition est donc bien éprouvée.
- **Plus simple et plus robuste.** Pas de fichier de clé dans l'initramfs, ce qui supprime l'étape qui a échoué, ainsi qu'une clé qui se trouverait autrement, lisible par root, dans chaque initramfs.

## Ce qui n'est pas protégé

Le noyau et l'initramfs dans `/boot` sont lisibles par quiconque a le disque, et pourraient être modifiés par quelqu'un qui a accès à l'ordinateur, pour capturer la phrase de passe au démarrage suivant (une attaque dite de la « femme de chambre »). Le démarrage sécurisé (Secure Boot) vérifie le chargeur d'amorçage et le noyau, mais pas l'initramfs. Chiffrer aussi `/boot`, comme avant, ne comble pas entièrement cette faille non plus : GRUB lui-même reste non chiffré sur le disque. Le démarrage mesuré avec une puce TPM, ou des images de noyau unifiées signées, la combleraient. Ils sont remis à plus tard, avec les clés matérielles que Cannux a reportées.

## Options envisagées

- **LUKS1 avec tout chiffré (la conception précédente) :** `/boot` chiffré aussi, mais une invite texte simple, un fichier de clé dans l'initramfs, une protection plus faible de la phrase de passe, et la phrase de passe traitée deux fois.
- **LUKS2 avec PBKDF2 et `/boot` chiffré :** GRUB peut le déverrouiller, mais son invite reste du texte simple, le fichier de clé reste, et la protection est la plus faible.
- **Chiffrement désactivé par défaut :** plus simple pour qui n'en a pas besoin, mais la plupart des portables se transportent, et il est facile d'oublier de l'activer.
- **Déverrouiller avec une puce TPM au lieu d'une phrase de passe :** pratique, mais il faut le démarrage mesuré pour que ce soit sûr. Plus tard.

## Conséquences

- `cannux-installer` 0.3.2 utilise cette disposition. Il démarre aussi le système installé avec l'écran de démarrage de Tuque (`quiet loglevel=3 splash`), comme l'image live.
- `cannux-artwork` 0.2.6 corrige l'invite de phrase de passe de l'écran de démarrage, qui n'était pas affichée.
- Les systèmes installés avec une image de test antérieure gardent leur disposition LUKS1. Les images de test ne sont pas destinées à un usage courant : il n'y a pas de chemin de mise à niveau.
