# Adepci IT 2026 - AI Agents Demo

Projekt prezentowany podczas konferencji **Adepci IT 2026**, pokazujący możliwości budowy agentów AI przy użyciu frameworka ADK.
Ten projekt stanowi bardzo prosty przykład implementacji agentów AI stworzony w celach edukacyjnych.

## Wymagania wstępne

*   Python 3.11 lub nowszy możesz go pobrać i zainstalować z [python.org](https://www.python.org/downloads/)
*   [Ollama](https://ollama.com/) (do lokalnego uruchamiania modeli)

## Rozpoczęcie pracy

### 1. Pobranie projektu
Skopiuj repozytorium na swój komputer:
```bash
git clone https://github.com/AdepciIT/ai-agents-demo.git
cd ai-agents-demo
```
*Jeśli pobrałeś projekt jako plik ZIP, wypakuj go i przejdź do powstałego folderu w terminalu.*

### 2. Otwarcie terminala
- **Windows:** Otwórz menu Start, wpisz `PowerShell` lub `Wiersz polecenia` i uruchom go. Następnie przejdź do folderu projektu (np. `cd Desktop\ai-agent`).
- **macOS:** Naciśnij `Cmd + Spacja`, wpisz `Terminal` i naciśnij Enter. Użyj komendy `cd`, aby przejść do folderu projektu.

## Instalacja i konfiguracja

### 1. Tworzenie środowiska wirtualnego
Upewnij się, że jesteś w głównym folderze projektu w terminalu, a następnie wykonaj:

**Windows:**
```powershell
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Instalacja zależności

Po aktywacji środowiska wirtualnego zainstaluj wymagane pakiety:

```bash
pip install -r requirements.txt
```

### 3. Konfiguracja zmiennych środowiskowych

Projekt wymaga pliku `.env`. Skopiuj przykładowy plik i zmień jego nazwę:

1. Znajdź plik `.env-sample` w głównym katalogu.
2. Zmień jego nazwę na `.env`.
3. Upewnij się, że zawiera on poprawny model (domyślnie llama3.2):
   ```env
   OLLAMA_MODEL="ollama_chat/llama3.2"
   ```

## Konfiguracja Ollama (Model llama3.2)

Aby projekt działał poprawnie, musisz posiadać zainstalowaną i uruchomioną aplikację Ollama oraz pobrany odpowiedni model.

1.  **Pobierz Ollama:** Wejdź na [ollama.com](https://ollama.com/) i zainstaluj program.
2.  **Pobierz i uruchom model:** W terminalu wykonaj komendę:
    ```bash
    ollama run llama3.2
    ```
3.  **Wymagania modelu:** Wybrany model (w tym przypadku llama3.2) **musi** obsługiwać funkcję "tools" (wywoływanie narzędzi), która jest niezbędna do działania agentów w tym projekcie.

## Uruchamianie projektu

Aby uruchomić interfejs webowy projektu, użyj poniższej komendy:

```bash
adk web
```

Po uruchomieniu, aplikacja będzie dostępna w przeglądarce pod adresem wskazanym w terminalu (domyślnie `http://localhost:8000`).

## Zmiana modelu

Jeśli chcesz przetestować inny model (np. `llama3.1`):
1. Pobierz go komendą `ollama run <nazwa_modelu>`.
2. Zmień wartość `OLLAMA_MODEL` w pliku `.env` na odpowiednią nazwę (np. `ollama_chat/llama3.1`).
3. Pamiętaj, że model musi posiadać możliwość uruchamiania narzędzi ("tools").

## Jak działają agenci?

W tym projekcie wykorzystujemy framework **ADK**, który pozwala na tworzenie inteligentnych agentów. Agent to nie tylko model językowy (LLM), ale zestaw instrukcji, narzędzi i pamięci.

### Kluczowe pojęcia:

1.  **Agent**: Samodzielna jednostka, która ma przypisane konkretne zadanie (np. `attractions_agent` szuka tylko atrakcji). Posiada on tzw. **System Prompt** (instrukcję), która definiuje jego osobowość i zasady działania.
2.  **Narzędzia (Tools)**: Funkcje w Pythonie, które agent może "wywołać". Dzięki nim model może pobierać dane z zewnątrz (np. pogodę, ceny lotów) lub wykonywać akcje (np. wysłanie e-maila).
3.  **Sequential Agent**: Specjalny typ agenta, który zarządza innymi agentami. Uruchamia on sub-agentów w określonej kolejności, przekazując wyniki pracy jednego agenta do drugiego.

### Przykład przepływu w Travel Planner:
1.  **Użytkownik** prosi o plan wycieczki do Paryża.
2.  **Root Agent** (Główny) uruchamia najpierw **Attractions Agent**.
3.  **Attractions Agent** widzi, że musi sprawdzić pogodę, więc wywołuje `weather_tool`.
4.  Po otrzymaniu pogody, **Attractions Agent** generuje listę atrakcji.
5.  Wynik (atrakcje) trafia do **Planning Agent**, który na ich podstawie tworzy końcowy, ładnie sformatowany plan podróży.

### Przykład przepływu w E-commerce Agent:
1.  **Użytkownik** pyta o dostępne produkty (np. "What can I buy here?").
2.  **E-commerce Agent** używa narzędzia `get_products`, aby pobrać aktualną listę z katalogu produktów.
3.  **Użytkownik** decyduje się na zakup i podaje nazwę przedmiotu.
4.  **E-commerce Agent** wywołuje narzędzie `make_order`, które tworzy nowe zamówienie, nadaje mu unikalny identyfikator (ID) oraz losuje status przesyłki.
5.  **Użytkownik** chce sprawdzić, co dzieje się z jego paczką, podając ID zamówienia.
6.  **E-commerce Agent** używa `get_order_status`, aby sprawdzić i podać aktualny status zamówienia (np. "Wysłano" lub "Dostarczono").
