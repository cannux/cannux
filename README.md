<p align="center">
  <a href="https://cannux.ca/">
    <img src="docs/images/Tuque.svg" alt="Tuque, the Cannux mascot" width="180">
  </a>
</p>

<h1 align="center">Cannux</h1>

<p align="center">
  <strong>An operating system that only answers to Canada.</strong><br>
  <a href="https://cannux.ca/">cannux.ca</a> ·
  <a href="https://cannux.ca/fr/">Français</a> ·
  <a href="decisions/0001-foundation-debian.md">Based on Debian</a> ·
  <a href="mailto:hello@cannux.ca">Contact</a>
</p>

---

Cannux is an effort to build a sovereign Canadian Linux distribution: an operating system developed openly, governed transparently, and designed with Canadian interests in mind.

The goal is not to reinvent everything from scratch, but to create a trusted, community-driven platform that Canadians can understand, audit, contribute to, and ultimately rely on.

> **Status: early days.** There is no release to download yet. Cannux is built on **Debian** ([decision 0001](decisions/0001-foundation-debian.md)), and test images of **Cannux 0.1 (juniper)** are built and boot-tested on every change, and checked for reproducibility every week, in [cannux-live](https://github.com/cannux/cannux-live). Test images come in two editions ([decision 0008](decisions/0008-cannux-editions.md)): **minimal**, and **desktop** with GNOME ([decision 0002](decisions/0002-default-desktop.md)). The desktop edition includes non-free firmware and CPU microcode from Debian, so Wi-Fi, graphics and sound work on most computers ([decision 0009](decisions/0009-firmware-and-microcode.md)). If you want only free software, remove it with `sudo apt purge cannux-firmware`, then `sudo apt autoremove --purge`. The desktop edition includes the installer ([cannux-installer](https://github.com/cannux/cannux-installer)), with disk encryption on by default ([decision 0011](decisions/0011-disk-encryption.md)); it's being tested on virtual machines. The infrastructure to mirror, review and rebuild Debian in Canada comes next. See the [roadmap](https://cannux.ca/roadmap/).

## Why

An operating system is one of the most fundamental layers of modern computing. It powers government services, research institutions, businesses, schools, and personal devices. Linux is already open source, but most major distributions are governed, funded, or hosted outside Canada.

Countries such as France and the Netherlands are already adopting, funding, and developing open source technology to support their digital sovereignty. Canada should be part of that conversation.

This is not about isolation. It is about resilience, transparency, and ensuring that Canadians have a meaningful role in the technologies they depend on every day.

## The plan

1. **Select a foundation.** ✅ Done. Cannux is based on **Debian**, starting with Debian 13 "trixie". Debian was the community's choice in the poll, and it is governed by its volunteers rather than a single company, has a strong record on security and reproducible builds, and has one of the largest software ecosystems in Linux. Cannux is a Debian derivative: all of Debian's source is mirrored and rebuilt in Canada, and changed only where a review finds a problem. [Read the full decision.](decisions/0001-foundation-debian.md)
2. **Conduct a comprehensive review.** This is where we are heading next. Systematically audit the code, dependencies, infrastructure, and build processes, to understand exactly what is included, where it comes from, and what risks exist.
3. **Build and verify.** Started: unsigned test images of Cannux 0.1 (juniper), with Cannux's identity and Canadian defaults, are built and boot-tested on every change, and checked every week for reproducibility ([how we build Cannux](https://cannux.ca/how-we-build/)). Add the features, tools, and services needed for a complete operating system. Every change is reviewed, tested, and verified to the same auditing standard, so that trust is built in from day one.

## How to help

Cannux starts with a community.

- **Express your interest.** The most important step right now. Star the repo and join the [discussions](https://github.com/cannux/cannux/discussions). Developers, designers, security researchers, policy experts, writers, and system administrators are all welcome, as is anyone who believes Canada should have greater digital sovereignty.
- **Contribute.** As the project grows it will need help with development, security auditing, documentation, testing, infrastructure, design, translation, and community building.
- **Sponsor.** Once the project has momentum, sponsorship will help cover hosting, code audits, development infrastructure, and legal costs.

Questions? Email [hello@cannux.ca](mailto:hello@cannux.ca).

## The name and the mascot

**Can**ada + Li**nux** = **Cannux**. It is also a playful nod to "Canuck".

The mascot is **Tuque**, the Canadian cousin of Tux, the Linux penguin created by Larry Ewing. Tuque has a beaver's buck teeth and tail, and is dressed for a Canadian winter in a plaid shirt, suspenders, and the knit cap that gives the mascot its name.

## A note on GitHub

Yes, a sovereignty project hosted on GitHub. It is a practical compromise: GitHub is the largest platform for open source collaboration and makes it easy to start a project and attract contributors. As Cannux grows and secures funding, we intend to evaluate Canadian-hosted alternatives for source control, issue tracking, package distribution, and project infrastructure.

## Repositories

| Repository | What it holds |
| --- | --- |
| [cannux](https://github.com/cannux/cannux) | This one: the plan, [decision records](decisions/README.md) and the website |
| [cannux-live](https://github.com/cannux/cannux-live) | Builds the Cannux live image, boot-tests it and checks it is reproducible |
| [cannux-installer](https://github.com/cannux/cannux-installer) | The installer: Calamares settings, branding and helper scripts |
| [cannux-base-files](https://github.com/cannux/cannux-base-files) | Debian's `base-files` with Cannux's identity (name, version, codename) |
| [cannux-defaults](https://github.com/cannux/cannux-defaults) | Cannux's default settings and the packages every system includes |
| [cannux-artwork](https://github.com/cannux/cannux-artwork) | Tuque, wallpapers, and boot and login themes |
| [cannux-archive-keyring](https://github.com/cannux/cannux-archive-keyring) | The keys that will sign the Cannux package archive |
| [cannux-audit](https://github.com/cannux/cannux-audit) | The signed record of every code review |
| [cannux-ledger](https://github.com/cannux/cannux-ledger) | The tool reviewers use to record and check reviews |
| [cannux-infra](https://github.com/cannux/cannux-infra) | Plans and setup for Cannux's servers and Canadian mirror |
| [.github](https://github.com/cannux/.github) | Governance, the contributing guide, the code of conduct and the security policy |

## Repository layout

| Path | Contents |
| --- | --- |
| `decisions/` | [Decision records](decisions/README.md): what the project decided, when and why |
| `docs/` | Source for [cannux.ca](https://cannux.ca/) (English) |
| `docs/fr/` | French version of the site |
| `docs/images/` | Copies of Tuque and the site icons, used by the website. The originals live in [`cannux-artwork`](https://github.com/cannux/cannux-artwork). |
| `docs/audit/`, `docs/fr/audit/` | The [audit status page](https://cannux.ca/audit/), in English and French. Its figures come from `status.json`, which is built at deploy time and never committed |
| `scripts/` | `check_public_urls.py`: verifies that public URLs use cannux.ca names (see below). `build_audit_status.py`: builds the audit page's data from the signed ledger |
| `.github/workflows/pages.yml` | Builds and deploys cannux.ca: on every push to `main`, daily, and on demand |

Public URLs use cannux.ca names. The website is served from `docs/` under the name in `docs/CNAME` (`cannux.ca`); its canonical, social sharing, and image URLs are cannux.ca names or relative paths served under it. Future apt archive, mirror, and download addresses must likewise be cannux.ca names (a subdomain is fine), never the default GitHub Pages domain or GitHub's raw-content domains. Links to the repository and discussions on github.com remain while the project is hosted there. Run `python3 scripts/check_public_urls.py` to check (the same check runs in CI).

## License

Cannux is licensed under the [GNU General Public License v3.0](LICENSE).

The artwork in `docs/images/` (Tuque and the site icons) is licensed under [CC BY-SA 4.0](https://github.com/cannux/cannux-artwork/blob/main/LICENCE) instead, as set out in [`cannux-artwork`](https://github.com/cannux/cannux-artwork). Tuque is based on Tux by Larry Ewing.

---

<p align="center"><sub>Community-run, not affiliated with the Government of Canada. Built in the open.</sub></p>
