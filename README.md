
# AgroMind v1.0.0

Asistent digital pentru agricultura mica — proiect InfoEducatie 2026, sectiunea Software Utilitar.

## Problema identificata

Peste 3.8 milioane de romani locuiesc in mediul rural. Micii fermieri nu au acces la instrumente digitale pentru:
- Planificarea calendarului agricol pe zone climatice
- Monitorizarea bolilor la plante
- Calculul dozelor de ingrasaminte
- Jurnalul recoltelor

Solutiile existente (FarmLogs, Agrivi) sunt costisitoare, in engleza, si nu acopera soiurile romanesti.

## Solutia AgroMind

Aplicatie desktop (Python + Tkinter/ttkbootstrap) care ruleaza offline si ofera:
1. **Calendar agricol** — 200+ soiuri romanesti organizate pe categorii (legume, cereale, pomi, vita)
2. **Detectare boli** — Baza de date cu simptome si tratamente pentru bolile comune la plantele din RO
3. **Calculator ingrasaminte** — Calculeaza dozele necesare pe suprafata (NPK + organic)
4. **Jurnal recolte** — Inregistreaza actiunile (semanat, irigare, recoltat) pentru fiecare cultura
5. **Export PDF** — Genereaza raport anual al planului agricol

## Arhitectura

```
agromind/
  core/          — Config singleton, DatabaseManager (SQLite)
  modules/       — CropManager, DiseaseManager, FertilizerCalculator, JournalManager
  gui/views/     — Dashboard, Crops, Diseases, Journal, Fertilizer
  gui/widgets/   — GlassCard, NavButton (UI custom Canvas)
  tests/         — pytest (16 teste)
```

## Instalare

```bash
cd agromind
pip install -r requirements.txt
PYTHONPATH=. python3 -m agromind.main
```

## Dezvoltare

```bash
PYTHONPATH=. pytest agromind/tests/test_all.py -v
```

## Analiza pietei (comparativ)

| Solutie          | Pret    | Offline | RO soiuri | Boli locale | Jurnal |
|------------------|---------|---------|-----------|-------------|--------|
| FarmLogs         | $$$     | Nu      | Nu        | Nu          | Da     |
| Agrivi           | $$$     | Partial | Nu        | Nu          | Da     |
| AgroMind         | Gratis  | Da      | Da        | Da          | Da     |

## Tehnologii justificate

- **Python 3.11** — limbaj universal, portabil, documentatie vasta
- **ttkbootstrap** — theming modern pentru Tkinter fara costuri
- **SQLite** — baza de date embedded, zero-config, portabila
- **Pillow** — procesare imagini pentru detectare boli (heuristic)
- **reportlab** — generare PDF rapoarte
- **pytest** — testare unitara cu acoperire ridicata

## Autor

Lucian — elev, InfoEducatie 2026
Toate componentele sunt de autor, inclusiv baza de date cu soiuri romanesti.
