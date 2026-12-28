# Migrationsplan, 1.0.0 → 1.1.0

- [x] Inventering: GitHub main, tree 41279b2980789cdf2181a5b43a41dae4e7a2bc56; samtliga 41 blobbar hämtade med kontroll mot Git SHA.
- [x] Projektmodell: bevara canonical beteende och 15 Knowledge, en sammanhållen Skill, sex kandidatpaket.
- [x] Motor: installerad GPT Byggaren 1.7.1, originalets självtest passerade; ingen projektspecifik Engine.
- [x] Distributioner: sex byggda och strukturellt kontrollerade.
- [x] Dokumentation och filhygien: legacy-byggkedjan arkiverad, inte raderad; CI uppdaterad.
- [x] GitHub Actions: lint, bygg och distributionsvalidering passerade för v1.2.0 (run 52299814599); tidigare acceptanskontroll stoppade releaseuppladdning.
- [ ] Slutverifiering: faktisk host-acceptans enligt runtime-acceptance.md innan funktionellt godkännande; strukturellt verifierade kandidatpaket får publiceras med varning.
