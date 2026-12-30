# Credit Default Calibration
Projekt poświęcony analizie ryzyka niewypłacalności posiadaczy kart kredytowych z wykorzystaniem metod uczenia maszynowego. Jego celem jest porównanie modeli klasyfikacyjnych oraz ocena jakości przewidywanych przez nie prawdopodobieństw niewypłacalności, ze szczególnym uwzględnieniem ich kalibracji.

# Cel badawczy

Celem projektu jest zbadanie, w jakim stopniu wybrane modele uczenia maszynowego pozwalają przewidywać niewypłacalność posiadaczy kart kredytowych oraz jak zastosowanie metod kalibracji wpływa na wiarygodność uzyskiwanych prawdopodobieństw.

W projekcie istotne jest nie tylko rozróżnianie klientów, którzy nie spłacą zobowiązań, od klientów regulujących płatności, ale również poprawne szacowanie indywidualnego poziomu ryzyka.

# Pytania badawcze

- Który z analizowanych modeli (Logistic Regression, Random Forest, Gradient Boosting) osiąga najlepszą jakość kalibracji przewidywanych prawdopodobieństw przed zastosowaniem dodatkowych metod kalibracji?
- W jakim stopniu zastosowanie metod kalibracji (sigmoid i isotonic), z wykorzystaniem wydzielonego zbioru kalibracyjnego lub walidacji krzyżowej, poprawia jakość przewidywanych prawdopodobieństw?
- Czy zastosowanie metod kalibracji wpływa na zdolność modeli do rozróżniania klientów o różnym poziomie ryzyka niewypłacalności?
- Czy skuteczność kalibracji zależy od rodzaju modelu bazowego, zastosowanej metody kalibracji oraz strategii jej przeprowadzenia?
- Czy metody równoważenia klas poprawiają wykrywanie niewypłacalności i jaki mają wpływ na kalibrację?
- Czy łączenie rzadkich kategorii wpływa na jakość predykcji i kalibrację modeli?
- Czy modele wykorzystujące cechy demograficzne różnią się pod względem jakości predykcji i kalibracji w poszczególnych podgrupach od modeli, które tych cech nie wykorzystują?

# Hipotezy badawcze

H1: Modele Logistic Regression, Random Forest i Gradient Boosting różnią się jakością kalibracji prawdopodobieństw przed zastosowaniem dodatkowej kalibracji. Hipoteza będzie weryfikowana przez porównanie Brier Score, Log Loss i Expected Calibration Error (ECE) na zbiorze testowym.

H2: Zastosowanie metod kalibracji sigmoid lub isotonic prowadzi do poprawy jakości przewidywanych prawdopodobieństw względem modeli bazowych. Poprawa będzie oceniana na podstawie obniżenia wartości Brier Score, Log Loss i ECE.

H3: Zastosowanie metod kalibracji nie powoduje praktycznie istotnej zmiany zdolności modeli do rozróżniania klientów o różnym poziomie ryzyka. Hipoteza będzie weryfikowana przez porównanie ROC-AUC i PR-AUC przed kalibracją i po kalibracji. Za granicę praktycznej istotności przyjęto bezwzględną różnicę 0,01 dla każdej z miar.

H4: Skuteczność kalibracji zależy od rodzaju modelu bazowego, metody kalibracji i strategii jej przeprowadzenia. Hipoteza będzie weryfikowana przez porównanie zmian Brier Score, Log Loss i ECE pomiędzy modelami bazowymi oraz ich skalibrowanymi wariantami.

# Zbiór danych

Projekt wykorzystuje zbiór Default of Credit Card Clients, udostępniony przez UCI Machine Learning Repository.
Źródło: UCI Machine Learning Repository – Default of Credit Card Clients
Liczba obserwacji: 30 000.
Dane dotyczą klientów kart kredytowych na Tajwanie.
Okres, którego dotyczą dane: 2005 rok.
Zmienna docelowa: default payment next month.

# Pobieranie danych

Dane nie są przechowywane w repozytorium GitHub. Przed uruchomieniem notebooka należy pobrać je samodzielnie.

1. Przejdź na stronę UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/350/default+credit+card+clients
2. Pobierz plik Excel ze zbiorem danych (.xls)
3. W katalogu głównym projektu utwórz folder data, a w nim podfolder raw, jeśli jeszcze nie istnieją.
4. Umieść pobrany plik Excel w folderze data/raw.

Notebook automatycznie wyszukuje pliki z rozszerzeniem .xls lub .xlsx. W folderze data/raw powinien znajdować się dokładnie jeden taki plik.
# Zakres realizacji projektu

Projekt podzielono na kolejne etapy, realizowane w osobnych notebookach.

## 1. Pozyskanie i walidacja danych

Notebook 00_pozyskanie_danych.ipynb odpowiada za:

- wczytanie danych źródłowych,
- kontrolę struktury i poprawności danych,
- sprawdzenie zgodności nazw i kolejności kolumn,
- kontrolę brakujących wartości i identyfikatorów,
- sprawdzenie rozkładu zmiennej docelowej,
- zapis danych pośrednich.

## 2. Eksploracyjna analiza danych (EDA)

Notebook 01_eda.ipynb obejmuje:

- analizę struktury i typów zmiennych,
- analizę rozkładów zmiennych numerycznych i kategorycznych,
- analizę zmiennej docelowej i niezbalansowania klas,
- analizę zależności pomiędzy cechami a niewypłacalnością,
- wizualizację najważniejszych zależności,
- omówienie potencjalnych ograniczeń i aspektów etycznych wykorzystania wybranych zmiennych w modelach scoringowych.

## 3. Przygotowanie danych

Notebook 02_przygotowanie_danych.ipynb odpowiada za:

- usunięcie 35 zduplikowanych obserwacji, zidentyfikowanych z pominięciem kolumny ID,
- usunięcie kolumny identyfikatora ID,
- podział danych na zbiór treningowy, walidacyjny i testowy,
- przygotowanie cech numerycznych i kategorycznych,
- skalowanie cech numerycznych dla regresji logistycznej,
- kodowanie zmiennych kategorycznych z wykorzystaniem One-Hot Encoding,
- zapis przygotowanych danych i podziałów do lokalnego katalogu data/processed.

Zastosowano stratyfikowany podział danych w proporcji:

- zbiór treningowy: 60%,
- zbiór walidacyjny: 20%,
- zbiór testowy: 20%.

Po usunięciu duplikatów i kolumny identyfikatora zbiór obejmuje 29 965 obserwacji.

## 4. Modelowanie, strojenie i kalibracja modeli

Notebook `03_modelowanie.ipynb` obejmuje budowę, strojenie, ocenę i kalibrację trzech modeli klasyfikacyjnych:

- Logistic Regression,
- Random Forest,
- Gradient Boosting.

Wspólny preprocessing został zaimplementowany w module `src/preprocessing.py` i jest dołączany do modeli z wykorzystaniem obiektu `Pipeline` biblioteki scikit-learn. Takie podejście pozwala zachować spójność przetwarzania danych oraz ograniczyć ryzyko wycieku informacji podczas walidacji krzyżowej.

Eksperymenty obejmują:
- ocenę modeli bazowych,
- strojenie hiperparametrów z wykorzystaniem `GridSearchCV` i stratyfikowanej walidacji krzyżowej,
- porównanie dwóch strategii kalibracji prawdopodobieństw: z wykorzystaniem wydzielonego zbioru kalibracyjnego oraz walidacji krzyżowej,
- zastosowanie metod kalibracji sigmoid i isotonic.

### 4.1. Miary oceny modeli

Jakość modeli oceniana jest z wykorzystaniem dwóch grup miar.

**Miary zdolności dyskryminacyjnej:**
- ROC-AUC – zdolność modelu do rozróżniania klientów o różnym poziomie ryzyka,
- PR-AUC – pole pod krzywą Precision-Recall, istotne przy niezrównoważonych klasach. W implementacji wykorzystywana jest miara Average Precision.

**Miary jakości przewidywanych prawdopodobieństw:**
- Brier Score – średni kwadratowy błąd przewidywanych prawdopodobieństw,
- Log Loss – ocena jakości prawdopodobieństw, silnie uwzględniająca błędne predykcje o wysokiej pewności,
- Expected Calibration Error (ECE) – ważony liczebnością przedziałów błąd kalibracji,
- calibration intercept i calibration slope – dodatkowe miary diagnostyczne kalibracji.

ECE obliczany jest z wykorzystaniem 10 równych przedziałów prawdopodobieństwa o szerokości 0,1. Przedziały są lewostronnie domknięte i prawostronnie otwarte, z wyjątkiem ostatniego przedziału, który obejmuje również wartość 1,0. Dla każdego przedziału obliczana jest bezwzględna różnica między średnim przewidywanym prawdopodobieństwem a obserwowaną częstością niewypłacalności. Różnice są następnie ważone udziałem obserwacji w danym przedziale.

Ocena kalibracji obejmuje również wykresy niezawodności (reliability diagrams), przedstawiające zależność między średnim przewidywanym prawdopodobieństwem a obserwowaną częstością niewypłacalności.

Precision, Recall i F1 mogą być wykorzystywane jako miary uzupełniające oceny klasyfikacji przy ustalonym progu decyzyjnym. Nie są jednak miarami jakości kalibracji.

### 4.2. Porównanie modeli i metod kalibracji

Zbiór walidacyjny służy do porównania modeli i metod kalibracji oraz wyboru wariantów przeznaczonych do oceny końcowej. Wybór uwzględnia zarówno zdolność dyskryminacyjną, jak i jakość przewidywanych prawdopodobieństw.

Zbiór testowy pozostaje niezależny i nie jest wykorzystywany do strojenia hiperparametrów, wyboru modelu ani dopasowywania kalibracji.

### 4.3. Końcowa ocena i przedziały ufności

Końcowa ocena wybranych modeli i metod kalibracji przeprowadzana jest na niezależnym zbiorze testowym. W celu oszacowania niepewności wyników zastosowana zostanie metoda bootstrap z 2000 replikacjami.

W każdej replikacji losowane są ze zwracaniem obserwacje ze zbioru testowego, z zachowaniem proporcji klas. Dla porównywanych modeli wykorzystywane są te same wylosowane obserwacje, co umożliwia sparowane porównanie wyników.

Na podstawie rozkładu bootstrapowego wyznaczane są 95-procentowe przedziały ufności dla ocenianych miar oraz różnic pomiędzy modelami. W przypadku ROC-AUC i PR-AUC przedziały ufności dla różnic służą również do oceny, czy zmiana zdolności dyskryminacyjnej po kalibracji jest praktycznie istotna. Przyjęta granica równoważności wynosi ±0,01.

## 5. Protokół eksperymentalny i kalibracja prawdopodobieństw

W kolejnym etapie projektu przeprowadzone zostanie porównanie dwóch strategii kalibracji prawdopodobieństw: wykorzystującej osobny zbiór kalibracyjny oraz walidację krzyżową z wykorzystaniem klasy `CalibratedClassifierCV` biblioteki scikit-learn.

W obu strategiach zachowany zostanie ten sam podział danych na zbiory treningowy, walidacyjny i testowy. Zbiór testowy nie będzie wykorzystywany podczas dopasowywania modeli, kalibratorów ani wyboru najlepszej metody.

### Podział zbioru treningowego

Zbiór treningowy zostanie podzielony stratyfikacyjnie na:
- 80% – część przeznaczoną do uczenia modeli,
- 20% – część przeznaczoną do dopasowania kalibratorów w pierwszej strategii.

### Porównywane strategie

**Strategia A – osobny zbiór kalibracyjny**

Model zostanie wytrenowany na 80% zbioru treningowego. Następnie jego predykcje na pozostałych 20% zostaną wykorzystane do dopasowania kalibratora.

**Strategia B – kalibracja z wykorzystaniem walidacji krzyżowej**

Kalibracja zostanie przeprowadzona z wykorzystaniem klasy `CalibratedClassifierCV` i pięciokrotnej stratyfikowanej walidacji krzyżowej. Kalibrator zostanie dopasowany na podstawie predykcji out-of-fold, a model bazowy zostanie ponownie wytrenowany na całej części modelowej.

W obu strategiach zostaną porównane dwie metody kalibracji:
- Sigmoid (Platt scaling),
- Isotonic regression.

Eksperyment obejmie trzy modele bazowe: Logistic Regression, Random Forest oraz Gradient Boosting, co daje łącznie 12 wariantów kalibracji.

### Ocena i wybór metody

Wszystkie warianty zostaną ocenione na tym samym zbiorze walidacyjnym. Porównanie obejmie:
- ROC AUC,
- Precision,
- Recall,
- Brier Score,
- Log Loss,
- wykresy kalibracji,
- intercept i slope kalibracji.

Wybór najlepszej strategii i metody kalibracji zostanie dokonany na podstawie wyników walidacyjnych. Zbiór testowy zostanie wykorzystany dopiero w końcowym etapie do niezależnej oceny wybranego rozwiązania.

# Struktura projektu

credit-default-calibration/
│
├── config.yaml                  # Konfiguracja projektu i eksperymentów
│
├── data/
│   ├── raw/                     # Oryginalne dane źródłowe
│   ├── interim/                 # Dane pośrednie
│   └── processed/               # Dane po podziale i przygotowaniu
│
├── notebooks/
│   ├── 00_pozyskanie_danych.ipynb
│   ├── 01_eda.ipynb
│   ├── 02_przygotowanie_danych.ipynb
│   └── 03_modelowanie.ipynb
│
├── src/
│   ├── project_config.py        # Konfiguracja i funkcje pomocnicze
│   |── preprocessing.py         # Funkcje przygotowania danych
|   |__ validation.py           # Walidacja poprawności wgrania danych 
│
├── requirements.txt             # Wymagane biblioteki Pythona
├── .gitignore
└── README.md

Katalogi `data/raw`, `data/interim` i `data/processed` są lokalnymi katalogami roboczymi. Ich zawartość nie jest przechowywana w repozytorium GitHub, z wyjątkiem plików dokumentacyjnych, takich jak `data/README.md`.

Notebooki realizują kolejne etapy projektu: pozyskanie danych, eksploracyjną analizę danych (EDA), przygotowanie danych oraz modelowanie i kalibrację prawdopodobieństw.


# Wymagania

Python 3.12
Git
Biblioteki wymienione w pliku requirements.txt
Instalacja i konfiguracja środowiska

## Windows (PowerShell)

Sklonuj repozytorium i przejdź do katalogu projektu:

git clone https://github.com/Jzaj11/credit-default-calibration.git
cd credit-default-calibration

Utwórz środowisko wirtualne:

py -3.12 -m venv .venv

Aktywuj środowisko:

.\.venv\Scripts\Activate.ps1

Zaktualizuj pip i zainstaluj wymagane biblioteki:

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

## Linux / macOS

Sklonuj repozytorium i przejdź do katalogu projektu:

git clone https://github.com/Jzaj11/credit-default-calibration.git
cd credit-default-calibration

Utwórz środowisko wirtualne:

python3.12 -m venv .venv

Aktywuj środowisko:

source .venv/bin/activate

Zaktualizuj pip i zainstaluj wymagane biblioteki:

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Uruchamianie notebooka

Notebooki należy uruchamiać w następującej kolejności:

1. 00_pozyskanie_danych.ipynb : Wczytanie danych źródłowych, sprawdzenie ich struktury i poprawności oraz zapis danych pośrednich.
2. 01_eda.ipynb – eksploracyjna analiza danych.
3. 02_przygotowanie_danych.ipynb – czyszczenie, podział danych i preprocessing.
4. 03_modelowanie.ipynb – trenowanie i ocena modeli bazowych.

Aby uruchomić notebooki:

1. Upewnij się, że środowisko wirtualne jest aktywne.
2. Sprawdź, czy plik Excel znajduje się w data/raw.
3. Uruchom Jupyter Notebook: jupyter notebook
4. Otwórz wybrany notebook z katalogu notebooks
5. Wybierz kernel odpowiadający środowisku .venv.
6. Uruchom wszystkie komórki notebooka w kolejności.

# Konfiguracja projektu

Parametry projektu, w tym ziarno losowości, ścieżki do katalogów danych oraz ustawienia modelowania, są przechowywane w pliku config.yaml.

Wspólne funkcje konfiguracyjne i pomocnicze znajdują się w module src/project_config.py.

Walidacja danych została wydzielona do modułu src/validation.py, natomiast definicje cech i funkcje preprocessingu znajdują się w src/preprocessing.py.

Po poprawnym wykonaniu notebook zapisze przygotowany plik CSV w lokalizacji:

data/interim/credit_default_data.csv

Jeżeli plik o tej nazwie już istnieje, zostanie nadpisany.

# Walidacja danych

W procesie pozyskiwania danych wykonywane są kontrole obejmujące:

- zgodność liczby rekordów z oczekiwaną wartością,
- zgodność nazw, liczby i kolejności kolumn ze strukturą referencyjną,
- wykrywanie brakujących i nieoczekiwanych kolumn,
- sprawdzenie brakujących wartości w identyfikatorach klientów,
- sprawdzenie unikalności identyfikatorów klientów,
- sprawdzenie brakujących wartości w zmiennej docelowej,
- sprawdzenie, czy zmienna docelowa zawiera wyłącznie wartości binarne 0 i 1,
- prezentację rozkładu zmiennej docelowej.

Szczegóły dotyczące zbioru danych i organizacji plików znajdują się w data/README.md.
