# MSIWC – moja część projektu (Karta 2: drzewo decyzyjne)

Temat zespołu: wykrywanie ataku DoS Hulk w ruchu sieciowym (CIC-IDS2017), **Scenariusz 1** (max 3.5, +0.5 za pokazywanie postępów na każdych zajęciach).
Podział pracy i wymagania są w `AGENTS.md` w katalogu głównym projektu:

- osoba 1 przygotowuje dane (`data/ready.csv`),
- **ja (karta 2)** trenuję model i robię predykcje,
- osoba 3 liczy metryki i pisze sprawozdanie oraz prezentację.

---

## 1. Co jest czym

| Plik / katalog | Co to jest | Status |
|---|---|---|
| `train.py` | Główny skrypt karty 2: czyta dane, dzieli je 80/20, uczy jedno drzewo decyzyjne i zapisuje predykcje | **WYMAGANE** |
| `data/ready.csv` | Właściwe dane wejściowe z preprocessingu | **WYMAGANE** (wejście) |
| `results/predictions.csv` | Końcowy wynik dla osoby 3: kolumny `y_true,y_pred` | **WYMAGANE** (wyjście) |
| `experiment.py` | Porównanie drzew o głębokości 3, 5, 10 i bez limitu | **DODATEK** |
| `results/experiment.csv` | Tabela wyników z `experiment.py` | **DODATEK** (wyjście) |
| `docs/opis_metody.md` | Gotowy tekst o drzewie decyzyjnym do sprawozdania | **DODATEK** |

---

## 2. Co jest wymagane, a co dodatkowe

### Wymagane (karta 2)

- `train.py` czyta `data/ready.csv`, a kolumna `label` jest odpowiedzią (0 = ruch normalny, 1 = DoS Hulk).
- Pozostałe kolumny to cechy, bez nazw wpisanych na sztywno, więc podmiana danych nie wymaga zmian w kodzie.
- Podział `train_test_split(test_size=0.2, stratify=y, random_state=42)`.
- **Jedno** `DecisionTreeClassifier(max_depth=5, random_state=42)` uczone tylko na części treningowej.
- `results/predictions.csv` z kolumnami `y_true,y_pred`, jeden wiersz na każdy przykład testowy.
- Osobie 3 wysyłam: końcowy `predictions.csv`, liczebności zbioru treningowego i testowego oraz parametry drzewa.

### Dodatkowe (poza kartą, ale tanie i przydatne)

| Dodatek | Gdzie | Po co |
|---|---|---|
| Pomiar czasu trenowania i predykcji | `train.py` | Regulamin wymienia „testy wydajnościowe”, a karty o nich milczą |
| 5 najważniejszych cech | `train.py` | Treść na slajd i do raportu: które cechy decydują o wykryciu ataku |
| Porównanie głębokości drzewa | `experiment.py` | Uzasadnienie wyboru `max_depth=5` i materiał na zajęcia 4 („testowanie i optymalizacja”) |
| Opis metody | `docs/opis_metody.md` | Sprawozdanie wymaga uzasadnienia wyboru i opisu metody |

---

## 3. Jak to odpalić

**Wymagania:** Python i biblioteki pandas oraz scikit-learn (na tym laptopie już zainstalowane). Na innym komputerze:

```powershell
pip install pandas scikit-learn
```

Karta graficzna **nie jest potrzebna**, bo scikit-learn liczy na procesorze.

**Wszystko uruchamiam z katalogu projektu**, bo ścieżki `data/` i `results/` są względne:

```powershell
cd C:\projects\pk\msiwc
```

**Krok 1: trening i predykcje na prawdziwych danych (wymagane).**

```powershell
python train.py
```

Wypisze liczebności zbiorów, liczbę cech, czasy, parametry drzewa i 5 najważniejszych cech, a następnie zapisze `results/predictions.csv`.
Na prawdziwych danych (~670 tys. wierszy) trwa to do około minuty.

**Krok 2: eksperyment na prawdziwych danych (dodatek).**

```powershell
python experiment.py
```

Wypisze tabelkę accuracy / F1 / czas dla 4 głębokości i zapisze `results/experiment.csv`. Na prawdziwych danych trwa kilka minut (4 drzewa).

**Kontrola wyniku:** liczba wierszy w predykcjach musi się równać liczbie „Zbiór testowy” z wydruku `train.py`.

```powershell
(Import-Csv results\predictions.csv).Count
```

---

## 4. Co dalej

1. **Teraz:** skrypty operują na właściwym `data/ready.csv`.
2. **Uruchamiam `python train.py`:**
   - sprawdzam liczbę wierszy w predykcjach (komenda wyżej),
   - kopiuję wydruk z terminala (liczebności, parametry, czasy, cechy).
3. **Uruchamiam `python experiment.py`** i kopiuję tabelkę.
   - Zajęcia 4 („testowanie i optymalizacja”): pokazuję tę tabelkę.
   - Jeśli 5 wypada tak samo dobrze jak głębsze drzewa, zostaje 5 (prostsze i szybsze).
   - Jeśli inna głębokość jest wyraźnie lepsza, zmieniam ją w `train.py`, uruchamiam go ponownie i mówię o tym osobie 3.
4. **Uzupełniam pola `[___]` w `docs/opis_metody.md`** liczbami z obu wydruków i dopisuję wniosek z eksperymentu.
5. **Wysyłam osobie 3:**
   - `results/predictions.csv` (końcowy),
   - liczebności zbiorów treningowego i testowego,
   - parametry drzewa,
   - czasy trenowania i predykcji,
   - `docs/opis_metody.md`,
   - `results/experiment.csv`.
6. **Oddanie (zajęcia 6):**
   - mój kod (`train.py`, `experiment.py`) trafia do folderu zespołu razem ze sprawozdaniem i prezentacją,
   - obecność całego zespołu jest obowiązkowa,
   - muszę umieć opowiedzieć, jak działa drzewo (`docs/opis_metody.md` to gotowa ściąga),
   - muszę umieć odpalić `train.py` na żywo, bo może być demonstracja kodu.
