# Metoda detekcji – drzewo decyzyjne

Tekst do sprawozdania (sekcja o metodzie, pkt 6). Pola w nawiasach kwadratowych uzupełnić liczbami z wydruku `train.py` i `experiment.py` po uruchomieniu na właściwych danych.

## Dlaczego drzewo decyzyjne

Do wykrywania ataku DoS Hulk wybraliśmy drzewo decyzyjne, które regulamin wymienia jako przykładową metodę dla scenariusza podstawowego. Atak DoS Hulk zalewa serwer WWW dużą liczbą żądań HTTP, co zmienia statystyki przepływów, m.in. liczbę i rozmiar pakietów oraz odstępy czasowe między nimi. Takie różnice dobrze opisują proste progi na pojedynczych cechach, a właśnie na takich progach opiera się drzewo. Dodatkowo drzewo nie wymaga normalizacji danych, trenuje się szybko i można odczytać, które cechy zdecydowały o wyniku.

## Jak działa

Drzewo decyzyjne klasyfikuje przepływ, zadając kolejne pytania typu „czy cecha X jest mniejsza lub równa progowi?”. Podczas uczenia w każdym węźle wybierana jest cecha i próg, które najlepiej rozdzielają ruch normalny od ataku. Jakość podziału mierzy wskaźnik Giniego, domyślne kryterium w scikit-learn. Liść drzewa zwraca klasę, która przeważała wśród przykładów treningowych, które do niego trafiły. Nowy przepływ przechodzi od korzenia do liścia i dostaje jego klasę: 0 (ruch normalny) albo 1 (DoS Hulk).

## Ustawienia w projekcie

- Model: `DecisionTreeClassifier` z biblioteki scikit-learn.
- `max_depth=5`: najwyżej 5 pytań na drodze od korzenia do liścia. Ogranicza to przeuczenie i zostawia model czytelny.
- `random_state=42`: powtarzalność wyników. Pozostałe parametry domyślne (`criterion="gini"`).
- Podział danych funkcją `train_test_split`: 80% trening, 20% test, `stratify=y` (te same proporcje klas w obu częściach), `random_state=42`.
- Model uczony wyłącznie na części treningowej, wyniki liczone na części testowej.
- Zbiór treningowy: [___] przykładów, testowy: [___] przykładów, liczba cech: [___].
- Czas trenowania: [___] s, czas predykcji całego zbioru testowego: [___] s.
- Najważniejsze cechy według drzewa (`feature_importances_`): [___], [___], [___].

## Eksperyment z głębokością drzewa

Sprawdziliśmy drzewa o głębokości 3, 5, 10 i bez limitu (`experiment.py`, wyniki w `results/experiment.csv`). Accuracy / F1 dla klasy DoS Hulk: [tabela]. Wniosek: [np. „głębsze drzewo nie poprawia wyników w istotny sposób, więc zostajemy przy max_depth=5, które jest prostsze i szybsze”, albo inny, zależnie od wyników].

## Zalety i wady

Zalety: prosty i szybki model, nie wymaga skalowania danych, a jego decyzje da się prześledzić i wyjaśnić.

Wady: pojedyncze drzewo jest wrażliwe na zmiany w danych, a bez ograniczenia głębokości łatwo się przeucza. Jako metoda nadzorowana rozpoznaje tylko ataki podobne do tych, które widziało w treningu. Sprawdziliśmy jeden rodzaj ataku (DoS Hulk) na jednym zbiorze (CIC-IDS2017), więc wyników nie można przenosić wprost na inne ataki ani sieci.
