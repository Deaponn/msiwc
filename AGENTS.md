### Karta 1/3 — dane i preprocessing

**Twoje zadanie:** przygotuj dane do rozpoznawania dwóch klas: ruch normalny (`0`) i DoS Hulk (`1`). Oddajesz `prepare_data.py` oraz `data/ready.csv`.

1. Wybierz oznaczony CSV z gotowego zbioru przepływów, np. CIC-IDS2017. **Najpierw wypisz liczebności etykiet** i sprawdź, czy plik rzeczywiście zawiera obie klasy. Zapisz źródło i nazwę pobranego pliku.
2. Zostaw ruch normalny i DoS Hulk. Utwórz kolumnę `label` z wartościami `0` i `1`. Pozostałe kolumny mają zawierać tylko liczbowe pomiary przepływu — bez oryginalnej etykiety, identyfikatorów i czasu rejestracji.
3. Zastosuj jedną metodę czyszczenia: potraktuj `Inf` i `-Inf` jako braki, po czym usuń wiersze z brakami. Zapisz wynik do `data/ready.csv`.

**Gotowe, gdy:** `python prepare_data.py` odtwarza plik, obie klasy nadal występują i nie ma `NaN` ani `Inf`. **Osobie 2** przekaż CSV. **Osobie 3** wyślij źródło, liczbę cech i małą tabelę: `klasa | liczba przed czyszczeniem | liczba po czyszczeniu`.

---

### Karta 2/3 — jedno drzewo decyzyjne

**Twoje zadanie:** napisz `train.py`, który czyta `data/ready.csv` i zapisuje `results/predictions.csv`. **Nie musisz czekać na osobę 1:** zacznij na roboczym CSV z dwiema dowolnymi kolumnami liczbowymi i kolumną `label`, np. po 10 wierszy każdej klasy.

1. Przy wczytywaniu wydziel `label` jako odpowiedź (`0` = ruch normalny, `1` = DoS Hulk). Pozostałe kolumny to cechy. Nie wpisuj ich nazw na stałe — wtedy podmiana roboczego CSV na właściwy nie wymaga zmian w kodzie.
2. Podziel dane przez `train_test_split`: `test_size=0.2`, `stratify=y`, `random_state=42`. Wytrenuj **jedno** `DecisionTreeClassifier(max_depth=5, random_state=42)` wyłącznie na części treningowej.
3. Dla części testowej zapisz dwie kolumny: `y_true` — rzeczywista klasa, `y_pred` — przewidywana klasa. Po otrzymaniu właściwych danych uruchom skrypt ponownie.

**Gotowe, gdy:** `python train.py` zapisuje dokładnie jeden wiersz na każdy przykład testowy. **Osobie 3** wyślij końcowy `results/predictions.csv`, liczebności zbiorów treningowego i testowego oraz parametry drzewa. Nie wysyłaj wyników z danych roboczych jako końcowych.

---

### Karta 3/3 — ocena wyników, raport i prezentacja

**Twoje zadanie:** przygotuj `evaluate.py`, sprawozdanie i pięć slajdów. **Możesz zacząć od razu:** wejściem skryptu jest `results/predictions.csv` z dwiema kolumnami: `y_true,y_pred`. Klasa `1` oznacza DoS Hulk, `0` — ruch normalny.

1. Policz accuracy oraz precision, recall i F1 dla klasy `1`. Przygotuj jedną macierz pomyłek z podpisanymi osiami. **Test bez czekania na model:** dla par `(0,0), (0,1), (1,0), (1,1)` każde pole macierzy ma wynosić `1`, a accuracy `0,5`.
2. Użyj `Szablony dokumentów/szablon sprawozdania.docx`. Przygotuj sekcje: problem, źródło danych, czyszczenie, drzewo, wyniki, wnioski. Równolegle przygotuj slajdy: **cel → dane → metoda → macierz i metryki → wnioski**. Liczby zostaw puste do ostatniego przebiegu.
3. Od osoby 1 weź opis i liczebności danych, od osoby 2 — końcowe przewidywania i parametry. Uruchom `python evaluate.py`. W raporcie napisz konkretnie: **„Model przeoczył X ataków i zgłosił Y fałszywych alarmów”**. Zaznacz, że sprawdzono jeden rodzaj ataku na jednym zbiorze.

**Gotowe, gdy:** suma pól macierzy zgadza się z liczbą przykładów testowych, a raport i slajdy pokazują te same wyniki. Na oddanie zbierz **kod, sprawozdanie i prezentację w folderze nazwanym nazwą zespołu**.
