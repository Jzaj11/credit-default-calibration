# Dane projektu

## Źródło danych

Źródło: UCI Machine Learning Repository — Default of Credit Card Clients.

- Dane: https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients 
- Liczba obserwacji: około 30 000.
- Dane dotyczą klientów kart kredytowych na Tajwanie.
- Dane historyczne z 2005 roku.
- Zmienna docelowa: `default payment next month` — potwierdzone przy pobraniu i sprawdzeniu danych- 'notebook 00_pozyskanie_danych'.

## Organizacja plików

- `raw/` — oryginalne, niezmodyfikowane dane pobrane z UCI.
- `interim/` - oryginalny zbiór danych zapisany w formacie csv
- `processed/` — dane przygotowane do analizy i modelowania.

Pliki danych nie są przechowywane w repozytorium Git. Dokumentacja opisuje ich źródło i sposób organizacji.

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

## Przechowywanie danych

Pliki danych nie są przechowywane w repozytorium GitHub. Zostały wykluczone z kontroli wersji za pomocą pliku .gitignore.

Po sklonowaniu repozytorium należy samodzielnie utworzyć wymagane katalogi i pobrać oryginalny zbiór danych ze wskazanego źródła.

Dokumentacja opisuje organizację danych, natomiast same pliki są przechowywane lokalnie w środowisku roboczym projektu.

## Uwaga

Opis i parametry zbioru zostaną zweryfikowane na podstawie pobranych danych oraz dokumentacji źródłowej.
