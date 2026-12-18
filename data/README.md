# Dane projektu

## Źródło danych

Źródło: UCI Machine Learning Repository — Default of Credit Card Clients.

- Dane: https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients 
- Liczba obserwacji: około 30 000.
- Dane dotyczą klientów kart kredytowych na Tajwanie.
- Dane historyczne z 2005 roku.
- Zmienna docelowa: `default payment next month` — potwierdzone przy pobraniu i sprawdzeniu danych- 'notebook 00_pozyskanie_danych'.

## Organizacja plików

Katalog `data/` zawiera dane wykorzystywane na kolejnych etapach projektu:

- `raw/` — oryginalne, niezmodyfikowane dane pobrane z UCI.
- `interim/` — zbiór danych zapisany w formacie CSV na etapie pozyskiwania danych.
- `processed/` — przygotowane dane przeznaczone do modelowania.

## Walidacja danych

Podczas pozyskiwania danych wykonywane są kontrole poprawności struktury zbioru oraz wybranych zmiennych.

Zakres walidacji obejmuje:

- sprawdzenie oczekiwanej liczby rekordów,
- sprawdzenie nazw i kolejności kolumn,
- wykrywanie brakujących i nieoczekiwanych kolumn,
- sprawdzenie brakujących i powtarzających się identyfikatorów klientów (ID),
- sprawdzenie brakujących wartości zmiennej docelowej,
- sprawdzenie, czy zmienna docelowa zawiera wyłącznie wartości 0 i 1,
- prezentację rozkładu zmiennej docelowej.

W przypadku wykrycia niezgodności walidacja zgłasza błąd i przerywa dalsze wykonywanie odpowiedniej kontroli.

## Dane przetworzone

W katalogu `processed/` przechowywane są:

**Macierze cech:**
- `X_train_lr`, `X_val_lr`, `X_test_lr` — dane po preprocessingu przeznaczonym dla regresji logistycznej.
- `X_train_trees`, `X_val_trees`, `X_test_trees` — dane po preprocessingu przeznaczonym dla modeli drzewiastych.

Macierze rzadkie zapisywane są w formacie NPZ, natomiast macierze gęste w formacie NPY.

**Zmienne docelowe:**
- `y_train.csv`
- `y_val.csv`
- `y_test.csv`

Zbiory treningowy, walidacyjny i testowy są przechowywane oddzielnie. Podział zachowuje proporcje klas zmiennej docelowej.

## Przechowywanie danych

Pliki danych nie są przechowywane w repozytorium GitHub. Zostały wykluczone z kontroli wersji za pomocą pliku `.gitignore`.

Wymagane katalogi są tworzone automatycznie przez kod projektu. Dane należy pobrać ze wskazanego źródła i przeprowadzić kolejne etapy przetwarzania zgodnie z notebookami.

Dokumentacja opisuje źródło, organizację i sposób przechowywania danych, natomiast same pliki pozostają lokalnie w środowisku roboczym projektu.

## Uwaga

Opis i parametry zbioru zostaną zweryfikowane na podstawie pobranych danych oraz dokumentacji źródłowej.
