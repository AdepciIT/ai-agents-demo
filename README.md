# Adepci IT 2026 - AI Agents Demo

Projekt prezentowany podczas konferencji **Adepci IT 2026**, pokazujący możliwości budowy agentów AI przy użyciu frameworka ADK.

## Wymagania wstępne

*   Python 3.11 lub nowszy możesz go pobrać i zainstalować z [python.org](https://www.python.org/downloads/)
*   [Ollama](https://ollama.com/) (do lokalnego uruchamiania modeli)

## Rozpoczęcie pracy

### 1. Pobranie projektu
Skopiuj repozytorium na swój komputer:
```bash
git clone https://github.com/Szymon-W/ai-agent.git
cd ai-agent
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
