// SPDX-License-Identifier: GPL-3.0-or-later
// Renders cannux.ca/audit/ from /audit/status.json, which the Pages workflow builds from the
// signed audit ledger on every deploy (scripts/build_audit_status.py). No outside requests.
(function () {
  "use strict";

  var fr = document.documentElement.lang === "fr";
  var T = fr ? {
    loading: "Chargement de l'état de l'audit…",
    error: "L'état de l'audit n'a pas pu être chargé. Il est publié à chaque mise à jour du site; réessayez plus tard.",
    updated: "Mis à jour le",
    fromLedger: "d'après le registre à la validation",
    reviews: "Examens signés",
    files: "Fichiers examinés",
    packages: "Paquets",
    reviewers: "Examinateurs",
    invalid: "entrées non valides ignorées",
    tier: "Niveau",
    tierPackages: "Paquets",
    tierReviewed: "Fichiers examinés",
    tierConcern: "Préoccupations",
    tierFail: "Échecs",
    tierNames: {
      "tier-0": "0 · Base de confiance",
      "tier-1": "1 · Points de contrôle",
      "tier-2": "2 · Système de base",
      "tier-3": "3 · Bureau",
      "tier-4": "4 · Tout le reste"
    },
    date: "Date", pkg: "Paquet", file: "Fichier", verdict: "Verdict", scope: "Portée", reviewer: "Examinateur",
    verdicts: { pass: "conforme", concern: "préoccupation", fail: "échec" },
    scopes: { full: "complet", delta: "différentiel", automated: "automatisé" },
    none: "Aucun examen consigné pour l'instant. L'audit commence par le niveau 0, la base de confiance."
  } : {
    loading: "Loading the audit status…",
    error: "The audit status could not be loaded. It is published with every site update; please try again later.",
    updated: "Updated",
    fromLedger: "from the ledger at commit",
    reviews: "Signed reviews",
    files: "Files reviewed",
    packages: "Packages",
    reviewers: "Reviewers",
    invalid: "invalid entries ignored",
    tier: "Tier",
    tierPackages: "Packages",
    tierReviewed: "Files reviewed",
    tierConcern: "Concerns",
    tierFail: "Failures",
    tierNames: {
      "tier-0": "0 · Trust root",
      "tier-1": "1 · Control points",
      "tier-2": "2 · Base system",
      "tier-3": "3 · Desktop",
      "tier-4": "4 · Everything else"
    },
    date: "Date", pkg: "Package", file: "File", verdict: "Verdict", scope: "Scope", reviewer: "Reviewer",
    verdicts: { pass: "pass", concern: "concern", fail: "fail" },
    scopes: { full: "full", delta: "delta", automated: "automated" },
    none: "No reviews recorded yet. The audit starts with Tier 0, the trust root."
  };

  var root = document.getElementById("audit-data");
  var nf = new Intl.NumberFormat(fr ? "fr-CA" : "en-CA");

  function el(tag, attrs, children) {
    var e = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    (children || []).forEach(function (c) {
      e.appendChild(typeof c === "string" ? document.createTextNode(c) : c);
    });
    return e;
  }

  function table(caption, head, rows) {
    return el("div", { "class": "audit-table-wrap" }, [
      el("table", { "class": "audit-table" }, [
        el("caption", {}, [caption]),
        el("thead", {}, [el("tr", {}, head.map(function (h) { return el("th", { scope: "col" }, [h]); }))]),
        el("tbody", {}, rows.map(function (r) {
          return el("tr", {}, r.map(function (c, i) {
            return i === 0 ? el("th", { scope: "row" }, [String(c)]) : el("td", {}, [String(c)]);
          }));
        }))
      ])
    ]);
  }

  function render(d) {
    var filesReviewed = 0;
    Object.keys(d.tiers).forEach(function (t) { filesReviewed += d.tiers[t].files.reviewed; });

    var when = new Date(d.generated);
    var meta = el("p", { "class": "audit-meta" }, [
      T.updated + " " + when.toLocaleString(fr ? "fr-CA" : "en-CA", { dateStyle: "long", timeStyle: "short" }) +
      (d.ledger_commit ? " " + T.fromLedger + " " : "")
    ]);
    if (d.ledger_commit) {
      meta.appendChild(el("a", { href: "https://github.com/cannux/cannux-audit/tree/" + d.ledger_commit }, [d.ledger_commit.slice(0, 7)]));
    }
    if (d.entries.invalid) {
      meta.appendChild(document.createTextNode(" · " + nf.format(d.entries.invalid) + " " + T.invalid));
    }

    var stats = el("dl", { "class": "stats" }, [
      [T.reviews, d.entries.valid], [T.files, filesReviewed], [T.packages, d.packages.length], [T.reviewers, d.reviewers]
    ].map(function (s) {
      return el("div", { "class": "stat" }, [el("dt", {}, [s[0]]), el("dd", {}, [nf.format(s[1])])]);
    }));

    var tierRows = Object.keys(T.tierNames).map(function (t) {
      var x = d.tiers[t];
      return [T.tierNames[t], nf.format(x.packages), nf.format(x.files.reviewed), nf.format(x.files.concern), nf.format(x.files.fail)];
    });
    var tiers = table(fr ? "Avancement par niveau d'audit" : "Progress by audit tier",
      [T.tier, T.tierPackages, T.tierReviewed, T.tierConcern, T.tierFail], tierRows);

    var recent = d.recent.length
      ? table(fr ? "Examens récents" : "Recent reviews",
          [T.date, T.pkg, T.file, T.verdict, T.scope, T.reviewer],
          d.recent.map(function (r) {
            return [r.date, r.package + " " + r.version, r.path, T.verdicts[r.verdict] || r.verdict, T.scopes[r.scope] || r.scope, r.reviewer];
          }))
      : el("p", { "class": "audit-empty" }, [T.none]);

    root.replaceChildren(meta, stats, tiers, recent);
    root.setAttribute("aria-busy", "false");
  }

  root.setAttribute("aria-busy", "true");
  root.replaceChildren(el("p", { "class": "audit-meta" }, [T.loading]));
  fetch("/audit/status.json", { cache: "no-cache" })
    .then(function (r) { if (!r.ok) { throw new Error(r.status); } return r.json(); })
    .then(render)
    .catch(function () {
      root.replaceChildren(el("p", { "class": "audit-empty" }, [T.error]));
      root.setAttribute("aria-busy", "false");
    });
})();
