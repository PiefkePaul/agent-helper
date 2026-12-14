# Hinweise für KI-Agenten

Git-Server ist Gitea (seit 16.11.2026). Verbindliche Regeln zu Remote, GitHub-Sync, PRs, CI und Registry stehen in [`GITEA.md`](GITEA.md). Beitragsregeln: [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Zusammenarbeit Claude + Codex (seit 13.12.2026)

Claude und Codex arbeiten in diesem Repo parallel. Aufgaben, Absprachen und Fortschritt laufen über **Gitea-Issues, das Board und PR-Kommentare**, nicht über Chats.

**Vorrang:** Für Zusammenarbeit, Board, Issues, Review und Merge ist dieser Abschnitt maßgeblich, für Remote, GitHub-Sync, CI, Registry und Tokens `GITEA.md`.

### Pflicht in jeder Sitzung: Board und Milestones einrichten und pflegen
Ab sofort wird jedes Repo über ein Gitea-Projekt **„Board“** und Milestones gesteuert. Das Board ist der verbindliche Stand des Repos. Es wird von jeder Sitzung gepflegt, egal ob Claude oder Codex, egal aus welchem Projekt oder Gerät.

0. **Einrichten, falls noch nicht da:** Gibt es im Repo noch kein Projekt „Board“, legt die erste Sitzung, die hier arbeitet, es an: Repo-Projekt „Board“ mit den Spalten Backlog, Bereit, In Arbeit, Review, Erledigt. Dann alle offenen Issues (und PRs ohne Issue) in die passende Spalte legen, fehlende Labels (siehe unten) anlegen und für die erkennbaren Ziele des Repos Milestones anlegen. Ergebnis kurz als Issue-Kommentar oder neues Issue `typ/doku` festhalten.
1. **Zu Beginn:** das Board und die offenen Milestones lesen, dazu die dir zugewiesenen Issues. Erst dann loslegen.
2. **Keine Arbeit ohne Issue:** Für jede Änderung gibt es ein Issue. Fehlt es, legst du es an (Labels `typ/…` und `prio/…`) und legst es aufs Board. Ein Issue, das du für deine laufende Aufgabe selbst anlegst, weist du dir zu und legst es direkt nach „In Arbeit“. Fremde Issues übernimmst du nur nach der Claim-Regel unten.
3. **Jedes offene Issue liegt auf dem Board**, in der Spalte, die seinen echten Zustand zeigt:
   - **Backlog**: Idee oder Wunsch, noch nicht klar genug
   - **Bereit**: klar beschrieben, darf übernommen werden
   - **In Arbeit**: jemand ist zugewiesen und arbeitet daran
   - **Review**: PR offen (die **Issue-Karte** wandert hierher; ein PR kommt nur dann selbst aufs Board, wenn er kein eigenes Issue hat, sondern keines oder nur ein Sammel-Issue, das in „In Arbeit“ bleibt)
   - **Erledigt**: gemergt oder geschlossen
   Wer den Zustand ändert, verschiebt die Karte im selben Zug. Verschiebt die Board-Automatik sie schon, prüfst du nur nach.
4. **Milestones** stehen für echte Ziele (Release, Etappe, Termin). Ein Issue bekommt den Milestone, wenn es für dieses Ziel nötig ist. Erreichte Milestones schließt du, überholte passt du an oder schließt sie mit Kommentar. Leere Milestones auf Vorrat legst du nicht an.
5. **Am Ende:** Board aufräumen. Karten stimmen mit dem Stand überein, Statuskommentar im bearbeiteten Issue (was erledigt, was offen), veraltete Issues kommentieren oder schließen.

Für ein großes Vorhaben darf es zusätzlich ein eigenes Projekt geben. Seine Issues liegen trotzdem auch auf dem „Board“.

### Identitäten
| Agent | Gitea-Konto | Zugang |
|---|---|---|
| Claude (claude.ai, Claude Code im Web) | `claude` | Gitea-Connector `https://mcp.scholz-cloud.de/gitea/mcp`, erkennt die App automatisch |
| ChatGPT / Codex (App) | `codex` | derselbe Connector |
| Codex-Cloud-Aufgaben (Container) | `codex` | Umgebungs-Secret `GITEA_TOKEN`, API `https://git.server-work.de/api/v1` |
| Claude Code lokal | `claude` | `~/.config/gitea/claude.env` (Token-Broker) |
| Codex CLI/App lokal | `codex` | `~/.config/gitea/codex.env` (Token-Broker) |
| Paul | `PiefkePaul` | – |

Über den Connector laufen Repo-Anlage und Admin-Aktionen unter `PiefkePaul`, Issues, PRs, Kommentare und Reviews unter dem Konto des Agents. Jeder Kommentar und jedes Review beginnt trotzdem mit **`[Claude]`** oder **`[Codex]`**, der PR-Text ebenso in der ersten Textzeile.

### Labels
- `typ/feature|bug|doku|infra`, `prio/hoch|mittel|niedrig` (je Gruppe genau eins)
- `status/blockiert` (Grund im Kommentar), `status/braucht-paul` (Paul muss entscheiden oder freigeben)
- `agent/frei` (jeder darf), `agent/nur-claude`, `agent/nur-codex`
- Wer arbeitet, zeigt der **Assignee**, kein Label.

### Übernehmen (Claim)
1. Nur Issues in „Bereit“ ohne Assignee, mit `agent/frei` oder dem eigenen `agent/nur-…`.
2. Sich selbst zuweisen, Karte nach „In Arbeit“, Kommentar: `[Codex] Übernommen. Branch: codex/42-kurzname. Plan: …`
3. Danach das Issue neu lesen. Hat der andere Agent es zeitgleich übernommen, gilt der frühere Übernahme-Kommentar; der andere gibt es mit Kommentar wieder frei.
4. Ein Issue, das einem **Agent** zugewiesen ist, seit 3 Tagen keine Aktivität hat und weder `status/blockiert` noch `status/braucht-paul` trägt, darf mit Kommentar übernommen werden. Issues, die Paul zugewiesen sind, nie.

### Branches, PRs, Review, Merge
- Branch `claude/<issue>-<kurz>` bzw. `codex/<issue>-<kurz>`. Claude-Cloud-Threads haben vorgegebene Namen (`claude/project-thread-…`), das ist in Ordnung.
- PR-Text enthält eine eigene Zeile `Closes #<issue>` (bei einem Sammel-Issue, das offen bleibt, `Refs #<issue>`), der PR bekommt denselben Milestone wie das Issue. Issue-Karte nach „Review“. Cloud-Sitzungen, die über GitHub pushen: git-sync legt den PR in Gitea an; danach setzt die Sitzung in Gitea Milestone und Karte.
- Review durch den **anderen** Agent als echter Gitea-Review (Approve / Request changes) mit Begründung. Ebenso gültig: ein Review durch eine unabhängige Sitzung desselben Agenten, die den PR nicht geschrieben hat (bei Claude ein separater Review-Thread nach Pauls Regel). Findet der Review Fehler: zurück an den Autor, Karte bleibt in „Review“.
- Kommen Autor und Reviewer vom selben Konto (z. B. zwei Claude-Threads), ist das Review ein Kommentar-Review mit klarem Ergebnis: „keine Befunde“ oder Befundliste. Gitea erlaubt weder Approve noch Request changes auf den eigenen PR.
- Merge: **Paul**, oder `claude` nach CI grün und unabhängigem Review ohne Befund (Pauls Regel, bestätigt 14.12.2026). `codex` merged nicht. Fertig heißt: CI grün, unabhängiges Review ohne Befund, Karte in „Review“. Merges deployen nie automatisch (siehe `GITEA.md`).

### Übergabe und Fragen
- Übergabe als Kommentar, dann Assignee wechseln:
  ```
  [Claude] Übergabe an @codex
  Stand: …
  Offen: …
  Nächster Schritt: …
  Branch/PR: …
  ```
- Frage an Paul: Label `status/braucht-paul`, Kommentar mit `@PiefkePaul`. Nicht raten, wenn die Antwort das Ziel ändert.
- Doku gehört zusätzlich ins NAS-Wiki.

### Grenzen
- Niemand wird automatisch geweckt: Ein `@codex` wirkt erst, wenn eine Codex-Sitzung läuft und das Issue liest.
- Gitea hat keine Sperre gegen gleichzeitiges Arbeiten; die Claim-Regel ist die einzige Absicherung.
- Codex Cloud sieht im Git nur den GitHub-Spiegel; Issues, Board und Milestones gibt es nur in Gitea (Connector oder API).
