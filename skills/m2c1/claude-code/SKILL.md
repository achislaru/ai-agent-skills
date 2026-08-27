---
name: m2c1
description: Orchestrare în 12 faze pentru proiecte software mari în Claude Code. Folosește pentru aplicații noi, funcționalități majore sau implementări care cer cercetare, task-uri autonome și verificare în mai multe etape; nu folosi pentru remedieri mici sau modificări locale.
---

# M2C1 — Measure Twice, Cut Once

Transformă un brief liber într-un sistem de implementare persistent, cu PRD,
cercetare, decizii, planuri, task-uri și verificare. Protocolul original este în
[orchestration-workflow.md](orchestration-workflow.md), iar șabloanele sunt în
`artifact-templates/`.

## Mod de lucru

- **Execută** când utilizatorul cere construirea, implementarea sau finalizarea
  proiectului. Continuă după planificare până la rezultatul verificat.
- **Doar orchestrare** când utilizatorul cere exclusiv PRD, cercetare,
  arhitectură, plan sau task-uri. Oprește-te la livrabilul cerut.
- **Reia** când există deja o stare M2C1 compatibilă. Continuă de la primul
  prag incomplet și nu regenera artefactele valide.

## Reguli care au prioritate față de protocolul upstream

1. Cea mai recentă instrucțiune explicită a utilizatorului și instrucțiunile
   proiectului au prioritate față de `DISCOVERY.md` și toate celelalte artefacte.
2. Păstrează modificările existente. Nu crea branch-uri, commit-uri, push-uri,
   PR-uri, merge-uri, deploy-uri, conturi sau modificări externe decât dacă
   utilizatorul a autorizat acțiunea respectivă.
3. Nu cere și nu scrie parole, tokenuri sau chei în conversație, artefacte,
   task-uri, loguri ori commit-uri. Folosește sesiuni și magazine de credențiale
   existente; predă utilizatorului pașii care cer MFA, plată sau accept juridic.
4. Playwright este necesar numai când produsul, configurarea sau verificarea
   chiar presupune browser. Dacă lipsește, continuă lucrul neblocat și descrie
   exact verificarea care rămâne.
5. Nu instala instrumente globale și nu activa servicii plătite doar pentru
   comoditate. Preferă dependențe locale proiectului și cere acord înainte de
   costuri ori efecte greu reversibile.
6. Marchează o fază sau un task `done` numai pe baza unor rezultate observabile.
   Un fișier creat nu dovedește că produsul funcționează.

## Flux

Urmează fazele 0–12 din [orchestration-workflow.md](orchestration-workflow.md),
citind șablonul potrivit înainte de fiecare artefact. Scalează cantitatea de
cercetare, întrebări și documentație la dimensiunea proiectului. O fază poate fi
marcată `not-needed` cu motiv și dovadă, dar implementarea, verificarea pe task,
regresia de fază și acceptanța finală nu pot fi omise în modul Execută.

## Principii

- artefactele persistente permit reluarea fără dependență de istoricul chatului;
- cercetarea și reviziile independente se paralelizează când există subagenți;
- task-urile care scriu în aceleași fișiere rămân secvențiale;
- `DISCOVERY.md` păstrează deciziile, sursa lor și ipotezele reversibile;
- fiecare cerință se leagă de un task și de o metodă de verificare;
- utilizatorul primește întrebări doar pentru alegeri materiale care nu pot fi
  deduse în siguranță.

## Finalizare

În modul Execută, termină numai când toate task-urile din scop și regresiile au
dovezi, starea de progres reflectă realitatea, iar acțiunile umane rămase sunt
enumerate precis. Rezumatul final indică modificările, verificările, locațiile și
riscurile sau blocajele rămase.
