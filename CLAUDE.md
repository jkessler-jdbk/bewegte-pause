# JDBK Pausenzeit – App (GitHub Pages)

Bewegte, entspannte und fokussierte Pausen für Klassen und Kollegium am Joseph-DuMont-Berufskolleg Köln (Gesundheitsteam, Jens Keßler). Läuft auf den Touchpanels als installierte Web-App.

## Wo was liegt
- **Hauptversion = Claude-Artefakt** „JDBK Pausenzeit“, slug `161cd0dc-dd4b-44ad-bf80-f507fc782da5`, https://claude.ai/artifact/3jNajvPVc62oFPPQvjPbbz (öffentlich geteilt: beim Speichern `shared_live: "public"`, `artifact_title: "JDBK Pausenzeit"`).
- **App = dieses Repo**, Branch `main`, GitHub Pages: https://jkessler-jdbk.github.io/bewegte-pause/
- Bewertungen: Google-Formular → Tabelle „Pausenzeit JDBK – Bewertungen (Antworten)“; die Sonntagsaufgabe schreibt die Werte in die Marker-Zeile `/*BASE-START*/…/*BASE-END*/`.

## Regel: Jede Änderung am Artefakt sofort auch in die App
1. Artefakt ändern und speichern (wie gewohnt).
2. Aktuelles Artefakt-HTML lesen (read_file, path `index.html`) und als Datei speichern – nur das reine HTML, ohne Hülle des Tools.
3. `python3 tools/artefakt_zu_app.py <datei.html>` – fügt Manifest, Icons, Service Worker und Update-Hinweis ein, schreibt `index.html` und erhöht `VERSION` in `sw.js` und `version.txt`.
4. Commit („Pausenzeit vN – <kurz was>“) und `git push origin main`.
5. Touchpanels zeigen danach „Neue Version da – Jetzt aktualisieren“.

Nie `index.html` im Repo direkt bearbeiten – immer über das Artefakt und das Skript, sonst laufen beide Versionen auseinander.

## Dateien
`index.html` (aus dem Skript), `sw.js` (Cache `pausenzeit-jdbk-vN`), `manifest.webmanifest`, `version.txt`, `icons/`, `.nojekyll`, `tools/artefakt_zu_app.py`.

## Wichtig: App-Kennung
`manifest.webmanifest` hat `"id": "/bewegte-pause/"`. Nicht auf `"./"` ändern: Die id wird gegen die Domain aufgelöst, und `"./"` wäre dieselbe Kennung wie beim DQ-Mathe-Cockpit (gleiche Domain jkessler-jdbk.github.io) – Chrome würde beide Apps vermischen.
