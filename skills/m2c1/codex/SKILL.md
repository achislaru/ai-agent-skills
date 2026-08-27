---
name: m2c1-codex
description: Orchestrare nativă Codex pentru proiecte software mari, folosind fazele M2C1 0–12, artefacte persistente, delegare controlată, implementare și verificare. Folosește pentru aplicații noi, funcționalități majore sau implementări autonome în mai multe faze; nu folosi pentru remedieri mici, refactorizări înguste sau schimbări într-un singur fișier.
---

# M2C1 pentru Codex

Transformă un brief software într-un rezultat implementat și verificat, păstrând
deciziile, cercetarea, task-urile și progresul în fișiere care pot fi reluate după
compactarea contextului sau într-o sesiune nouă.

Acesta este un flux Codex nativ. Nu lansa Claude Code, nu crea stare în
`.claude/`, nu înlocui subagenții nativi cu workeri externi și nu cere
utilizatorului comanda `/start`.

## Alege modul

- **Execută** (implicit): utilizatorul cere construire, implementare,
  finalizare sau rularea proiectului. După pregătire, continuă direct cu
  execuția task-urilor.
- **Doar orchestrare**: utilizatorul cere numai PRD, arhitectură, cercetare,
  plan sau împărțirea în task-uri. Oprește-te după artefactele cerute.
- **Reia**: există deja un `.codex/m2c1-*/PROGRESS.md` compatibil. Continuă de
  la primul prag sau task eligibil incomplet; nu regenera munca validă.

Nu activa M2C1 pentru o schimbare care poate fi implementată și verificată
direct, fără un plan în mai multe faze.

## Inițializează rularea

1. Citește toate fișierele `AGENTS.md` și `AGENTS.override.md` aplicabile.
2. Inspectează repository-ul, branch-ul, starea worktree-ului, documentația,
   comenzile de test și orice rulare M2C1 existentă.
3. Derivă un slug stabil și folosește `.codex/m2c1-<slug>/` pentru stare, cu
   `research/`, `tasks/` și `reports/`. Nu suprascrie o rulare completă sau
   nerelevantă.
4. Notează faza activă, modificările existente, limitele de autorizare și
   următoarea acțiune în `PROGRESS.md` imediat ce rularea există.

## Delegare Codex nativă

Invocarea explicită a skill-ului autorizează delegarea M2C1 către subagenți,
dacă mediul o permite. Agentul principal rămâne orchestrator, integrator,
decident și interlocutorul utilizatorului.

- Delegă numai subtasks concrete, independente și cu rezultat delimitat.
- Specifică intrările, locația ieșirii, proprietatea fișierelor, criteriile de
  acceptanță și rezumatul așteptat.
- Paralelizează cercetarea și reviziile read-only. Paralelizează scrierile doar
  când fișierele sunt disjuncte și ordinea de integrare este clară.
- Așteaptă rezultatele necesare înainte de a trece un prag de fază.
- Nu crea task-uri Codex vizibile utilizatorului ca substitut pentru subagenți.

## Ordinea autorității

1. cea mai recentă instrucțiune explicită a utilizatorului;
2. fișierele `AGENTS.md` aplicabile;
3. `DISCOVERY.md`;
4. `PRD.md`;
5. `PHASES.md` și fișierele task;
6. cercetarea și skill-urile proiectului.

Ia decizii rezonabile și reversibile când brief-ul și repository-ul sunt
suficiente. Întreabă doar dacă alegerea lipsă schimbă material scopul, costul,
securitatea, starea externă sau comportamentul produsului. Grupează întrebările
și persistă răspunsurile în `DISCOVERY.md`.

## Siguranță și credențiale

- Păstrează modificările utilizatorului și lucrează numai în sistemele puse în
  scop.
- Nu crea branch-uri, commit-uri, push-uri, PR-uri, merge-uri, deploy-uri,
  conturi, mesaje sau modificări externe fără autorizarea corespunzătoare.
- Interpretează „deployment” ca pregătire pentru deploy, dacă utilizatorul nu a
  cerut clar publicarea într-o destinație neambiguă.
- Nu scrie valori secrete în artefacte, prompturi, loguri, task-uri sau
  commit-uri. Păstrează doar numele variabilelor și folosește magazinele de
  credențiale existente.
- Dacă sunt necesare autentificare umană, MFA, plată, accept juridic sau un
  secret, finalizează tot ce nu este blocat și descrie predarea exactă.

## Rulează protocolul

Citește [references/workflow.md](references/workflow.md) și urmează pragurile
fazelor. Înainte de a crea un artefact, citește referința potrivită:

- pentru `PRD.md`, cercetare și `DISCOVERY.md`, citește
  [references/planning-artifacts.md](references/planning-artifacts.md);
- pentru `PHASES.md`, task-uri, `PROGRESS.md`, `RUNBOOK.md` sau secțiunea din
  `AGENTS.md`, citește
  [references/execution-artifacts.md](references/execution-artifacts.md).

Scalează ceremonia la proiect. Păstrează fazele 0–12 și pragurile lor, dar poți
marca o fază `not-needed` cu motiv și dovadă când nu aduce informație sau
valoare. În modul Execută nu omite implementarea, verificarea fiecărui task,
regresia de fază ori acceptanța finală.

## Contract de finalizare

În modul Execută, încheie numai când:

- fiecare task din scop este `done` sau amânat explicit de utilizator;
- testele, build-urile, linting-ul, type-checking-ul și fluxurile de utilizator
  cerute au rezultate observabile;
- regresiile introduse sunt reparate sau raportate precis ca blocaje;
- `PROGRESS.md` reflectă realitatea și nu ascunde muncă rămasă;
- răspunsul final spune ce s-a schimbat, unde se află, ce s-a verificat și ce
  acțiune umană mai este necesară.
