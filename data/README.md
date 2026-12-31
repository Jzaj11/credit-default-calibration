# Dane projektu

## Źródło danych

Źródło: UCI Machine Learning Repository — Default of Credit Card Clients.

- [Zbiór danych UCI](https://archive.ics.uci.edu/dataset/350/default+credit+card+clients)
- Liczba obserwacji w oryginalnym zbiorze: 30 000.
- Liczba zmiennych: 25, w tym identyfikator klienta i zmienna docelowa.
- Dane dotyczą klientów kart kredytowych na Tajwanie.
- Dane historyczne z 2005 roku.
- Zmienna docelowa: `default payment next month`.

## Organizacja plików

Katalog `data/` zawiera dane wykorzystywane na kolejnych etapach projektu:

- `raw/` — oryginalne dane pobrane ze źródła UCI.
- `interim/` — zbiór danych zapisany w formacie CSV na etapie pozyskiwania danych.
- `processed/` — dane po czyszczeniu i podziale na zbiory treningowy, walidacyjny i testowy.

## Walidacja danych

Podczas pozyskiwania danych wykonywane są kontrole poprawności struktury zbioru oraz wybranych zmiennych.

Zakres walidacji obejmuje:
- sprawdzenie oczekiwanej liczby rekordów,
- sprawdzenie nazw i kolejności kolumn,
- wykrywanie brakujących i nieoczekiwanych kolumn,
- sprawdzenie brakujących i powtarzających się identyfikatorów klientów (`ID`),
- sprawdzenie brakujących wartości zmiennej docelowej,
- sprawdzenie, czy zmienna docelowa zawiera wyłącznie wartości 0 i 1,
- prezentację rozkładu zmiennej docelowej.

## Dane przetworzone

W katalogu `processed/` przechowywanych jest sześć plików CSV.

**Zbiory cech:**

- `X_train_raw.csv` — cechy zbioru treningowego,
- `X_val_raw.csv` — cechy zbioru walidacyjnego,
- `X_test_raw.csv` — cechy zbioru testowego.

**Zmienne docelowe:**

- `y_train.csv` — zmienna docelowa zbioru treningowego,
- `y_val.csv` — zmienna docelowa zbioru walidacyjnego,
- `y_test.csv` — zmienna docelowa zbioru testowego.

Zbiory cech zawierają 23 oryginalne zmienne objaśniające. Kolumna `ID` została usunięta, a 35 powtórzonych wierszy — zidentyfikowanych po pominięciu identyfikatora — usunięto zgodnie z przyjętą procedurą przygotowania danych.

Podział danych jest stratyfikowany i zachowuje proporcje klas zmiennej docelowej:

- zbiór treningowy: 60%,
- zbiór walidacyjny: 20%,
- zbiór testowy: 20%.

## Preprocessing

Pliki CSV w katalogu `processed/` zawierają oryginalne wartości cech po czyszczeniu i podziale danych. Nie zawierają danych po skalowaniu ani kodowaniu kategorii.

Preprocessing realizowany jest w trakcie modelowania z wykorzystaniem `Pipeline` i `ColumnTransformer` biblioteki scikit-learn.

W zależności od analizowanego modelu stosowane są odpowiednie transformacje, m.in. standaryzacja cech numerycznych oraz kodowanie zmiennych kategorycznych metodą One-Hot Encoding.

Parametry transformacji są dopasowywane w ramach pipeline'u na danych treningowych, a następnie stosowane do danych walidacyjnych i testowych. Takie podejście ogranicza ryzyko wycieku informacji pomiędzy zbiorami.

## Przechowywanie danych

Pliki danych nie są przechowywane w repozytorium GitHub. Zostały wykluczone z kontroli wersji za pomocą pliku `.gitignore`.

Po sklonowaniu repozytorium należy pobrać oryginalny zbiór danych ze wskazanego źródła i umieścić go w odpowiednim katalogu `data/raw/`. Kolejne etapy przygotowania danych są wykonywane zgodnie z notebookami projektu.

Dane pozostają lokalnie w środowisku roboczym projektu.