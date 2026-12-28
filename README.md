# Arduino-projektassistenten

Praktisk och pedagogisk GPT för säkra lågspänningsprojekt med Arduino, ESP32, NodeMCU/ESP8266 och kompatibla kort.

## Version och byggsystem

Projektversion **1.1.0**. Byggmotor: GPT Byggaren **1.7.1**, kanoniska originalskript installerade i `scripts/`. Ingen separat projektspecifik Engine behövs: Arduino-kod och circuit.yaml genereras som text, och bygg- och testskript är inte verktyg för assistenten.

Den kanoniska instruktionen finns i `assistant/instructions.md`. Alla 15 Knowledge-filer i `knowledge/` och den ursprungliga instruktionen i `gpt-instructions/` bevaras. En sammanhållen Skill används i båda Plugin-formaten, Claude Skills och OpenCode.

## Bygg och verifiera

Python 3.11+ med PyYAML och jsonschema:

```bash
python -m pip install -r requirements-build.txt
python scripts/lint_gpt_project.py --project-root .
python scripts/build_distributions.py --project-root . --version "$(cat VERSION)"
python scripts/validate_distributions.py --project-root .
python scripts/validate_generated_delivery.py --project-root . --require-current-targets --dist-dir dist --project-zip "dist/arduino-projektassistent-project-$(cat VERSION).zip" --version "$(cat VERSION)"
python scripts/validate_arduino_regression.py --project-root . --version "$(cat VERSION)"
```

Bygget skapar en komplett projekt-ZIP, sex runtime-ZIP (Chat, OpenAI Plugin, Claude Projects, Claude Skills, Claude Plugin, OpenCode), checksums och leveransmanifest i `dist/`. Custom GPT är historiskt stöd och byggs inte längre. För Chat, bifoga ZIP och följ START-HERE.md. Övriga paket har egna instruktioner eller Skill-manifest.

## Status och release

Paketeringen verifieras deterministiskt; verklig funktionell värdmiljöacceptans är ännu inte utförd för de fem nya distributionsmålen (se `STATUS.md` och `docs/runtime-acceptance.md`). De är granskningskandidater, inte godkända installationer. GitHub Actions bygger på push/PR/manuell körning och använder release-taggen vid publicerad release; publicerar strukturellt verifierade kandidatpaket även när värdmiljöacceptans är pending, med en tydlig varning i körningen. Misslyckad eller inkonsekvent acceptansstatus blockerar uppladdning. Funktionellt godkännande kräver fortfarande dokumenterad acceptans.

Historiska byggskript, profiler, valideringar och status från 1.5 finns i `docs/history/1.5/`; de används inte i nuvarande CI. Ursprungliga Builder-guider och kompatibilitetsbedömningar bevaras för historik. Se `docs/development-plan.md` för återstående steg.
