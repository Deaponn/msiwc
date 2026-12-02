# MSIwC — detekcja DoS Hulk

Projekt rozpoznaje ruch normalny (`0`) i atak DoS Hulk (`1`) w zbiorze
CIC-IDS2017.

## Struktura

- `prepare_data.py`, `data/` — przygotowanie danych i statystyki,
- `train.py`, `experiment.py` — trening drzewa oraz eksperyment z głębokością,
- `evaluate.py` — metryki, macierz pomyłek i wykresy wyników,
- `results/` — końcowe predykcje i wyniki (tworzone po uruchomieniu skryptów),
- `docs/` — opis metody i dokumentacja karty 2,
- `sprawozdanie.tex`, `prezentacja.tex` — dokumenty LaTeX.

Plik `data.csv` oraz wygenerowany `data/ready.csv` są lokalne i nie są
przechowywane w repozytorium ze względu na rozmiar.

## Uruchomienie

```bash
python prepare_data.py
python train.py
python evaluate.py
```

Eksperyment dodatkowy:

```bash
python experiment.py
```
