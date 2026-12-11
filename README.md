# Aquila – interner Kunden- und Abrechnungsdienst (Demo)

> ⚠️ **Bewusst unsichere Beispiel-App** für den HybridAI Security Code-Check
> (hy-check.hybridclaw.io). Jede Schwachstelle ist absichtlich eingebaut, um zu
> zeigen, was der Code-Check findet. **Nicht deployen, keine echten Daten, keine
> echten Zugangsdaten.** Vergleichbar mit OWASP Juice Shop / DVWA.

Kleiner Flask-Dienst für Nutzerverwaltung, Abrechnung und einen Admin-Bereich.

## Struktur
```
app/            Anwendungscode (Blueprints, Templates, Krypto-Helfer)
tests/          Unit-Tests
scripts/        Hilfsskripte (Seed, Migration)
.github/        CI-Workflows
```

## Lokal starten
```bash
pip install -r requirements.txt
flask --app app run
```

## Konfiguration
Siehe `app/config.py` und `.env`.
