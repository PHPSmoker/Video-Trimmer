# ✂️ EventCut Studio — Lossless Batch Video Trimmer (EN / PL)

[![Platform: Windows 10/11](https://img.shields.io/badge/Windows-10%20%2F%2011-0078D6?logo=windows&logoColor=white)](#-quick-start-english)
[![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f)](LICENSE)
[![Release: v1.2.1](https://img.shields.io/badge/Release-v1.2.1-orange)](https://github.com/PHPSmoker/Video-Trimmer/releases/latest)
[![UI: EN | PL](https://img.shields.io/badge/UI-EN%20%7C%20PL-555)](#-szybki-start-polski)
[![YouTube Tutorial: EN | PL](https://img.shields.io/badge/YouTube-Tutorial%20EN%20%7C%20PL-FF0000?logo=youtube&logoColor=white)](#video-tutorial)

**Batch-trim dozens of gameplay replays or event clips in seconds with 0% quality loss — 100% locally on Windows, with zero setup, no account, and no watermarks.**
Double-click `START.bat` to load an entire 4K folder straight from disk, jump straight to action peaks, approve clips with `Enter`, and safely reclaim gigabytes of SSD space.

- **⚡ Lossless Stream Copy + GPU Smart Cut:** Export 15–20 clips in ~1–2 seconds bit-for-bit (`-c copy`), or enable hybrid **Smart Cut** (auto-detected **NVENC / QSV / AMF** with CPU fallback) to re-encode *only* the tiny lead-in to the next keyframe for `0.01s` precision.
- **✨ Auto Best Moment (Audio + Motion) & Waveform:** Fast local RMS audio + FFmpeg `scdet` motion scan finds top 3 peaks per clip, paired with a crisp waveform, golden I-frame markers, `20x` timeline zoom, and 1-frame stepping.
- **🛡️ Non-Destructive + Safe Disk Cleanup:** Originals are never overwritten. After verified export, reclaim gigabytes in one confirmed click by moving processed source clips to the Windows Recycle Bin.
- **🎬 Zero-Setup & 1-Click Montage Handoff:** `START.bat` auto-fetches portable Python 3.12 and FFmpeg locally without admin rights (keeping the repo ZIP tiny; 100% offline afterwards). Optional 1-click handoff sends exported clips + detected **Action DNA** peaks straight into [Video Montage Studio](https://github.com/PHPSmoker/Video-Montage).

<p align="center">
  <img src="docs/demo-workflow.gif" alt="EventCut Studio batch trimming workflow demo (10 clips, 3.29 GB trimmed losslessly in seconds)" width="880" />
</p>

<p align="center">
  <a href="https://github.com/PHPSmoker/Video-Trimmer/releases/latest"><strong>⬇️ Download Latest Release (v1.2.1)</strong></a>
  &nbsp;&nbsp;•&nbsp;&nbsp;
  <a href="#video-tutorial"><strong>▶️ Video Tutorial (EN / PL)</strong></a>
  &nbsp;&nbsp;•&nbsp;&nbsp;
  <a href="#-quick-start-english">🇬🇧 Quick Start (EN)</a>
  &nbsp;&nbsp;•&nbsp;&nbsp;
  <a href="#-szybki-start-polski">🇵🇱 Szybki start (PL)</a>
</p>

<details>
<summary><strong>📸 Full UI Screenshot & Scope / Technical Notes</strong></summary>

<p align="center">
  <img src="docs/screenshot-main.png" alt="EventCut Studio timeline, audio waveform, I-frame markers and Auto Best Moment" width="880" />
</p>

- **OS & First Run:** Built for **Windows 10 / 11** (`START.bat`, native file dialogs, Recycle Bin integration). First launch fetches portable FFmpeg (~80 MB) and Python 3.12 (if missing) into local folders so the download stays tiny — 100% offline afterwards.
- **Zero-Copy vs Drag & Drop:** Native **Add Videos / Add Folder** buttons read directly from disk with zero copying. Browser Drag & Drop is also supported and uploads dropped files into local `.cache/uploads/`.
- **Smart Cut & GPU Scope:** Hybrid Smart Cut works on **H.264 / HEVC** (outside `.webm / .avi / .wmv`), automatically falling back to Frame-Exact when needed. Hardware GPU acceleration (`NVENC / QSV / AMF`) covers 8-bit H.264 (`Smart Cut` lead-in & `Frame-Exact`), with automatic CPU fallback otherwise.
- **Best Moment:** Fast signal-based audio (RMS/spikes) + motion (`scdet`) heuristic — lightweight and instant, with no heavy ML vision weights required.
</details>

---

<a id="video-tutorial"></a>
## ▶️ Video Tutorial (EN / PL)

| 🇬🇧 English Walkthrough | 🇵🇱 Poradnik po polsku |
| :---: | :---: |
| [![EventCut Studio — English Tutorial](https://img.youtube.com/vi/Qdg-Hk1onyE/maxresdefault.jpg)](https://www.youtube.com/watch?v=Qdg-Hk1onyE) | [![EventCut Studio — Polski poradnik](https://img.youtube.com/vi/DbnSZsbC_gs/maxresdefault.jpg)](https://www.youtube.com/watch?v=DbnSZsbC_gs) |
| **[▶️ Watch on YouTube (EN)](https://www.youtube.com/watch?v=Qdg-Hk1onyE)** | **[▶️ Obejrzyj na YouTube (PL)](https://www.youtube.com/watch?v=DbnSZsbC_gs)** |

---

## 🇬🇧 Quick Start (English)

### Requirements
- **None!** On Windows 10 / 11, double-clicking `START.bat` automatically downloads a local portable **Python 3.12** into `.tools/` (if you don't have Python 3.10+ installed), installs dependencies, and fetches portable **FFmpeg + FFprobe** into `bin/` on first run — no admin rights needed.

### Option 1: Download ZIP (Windows — zero setup)
1. Download **`EventCut-Studio-1.2.1-Windows.zip`** from **[Releases](https://github.com/PHPSmoker/Video-Trimmer/releases/latest)** and extract the folder.
2. Double-click **`START.bat`**.
3. Wait a moment for automatic first-time setup — **EventCut Studio** will open automatically in a clean standalone app window.

### Option 2: Git Clone
```bash
git clone https://github.com/PHPSmoker/Video-Trimmer.git
cd Video-Trimmer
```
- Double-click **`START.bat`** (or run `python run_app.py` if you already have Python & dependencies installed).

### Features
- **100% Lossless Cutting (`Stream Copy` / `-c copy`)**: Copies original video and all audio tracks bit-for-bit without re-encoding. Resolution, FPS, codec, and bitrate remain untouched, and exporting 15 clips takes ~1–2 seconds.
- **Smart Cut (Hybrid Frame-Exact Mode)**: Re-encodes *only* the tiny leading fraction between your exact `IN` point and the next keyframe, then bit-for-bit stream-copies the rest of the clip — combining `0.01s` precision with near-instant lossless speed.
- **Hardware GPU Encoding (New in v1.2.0)**: Automatically detects and uses your GPU encoder (**NVIDIA NVENC**, **AMD AMF**, or **Intel QSV**) with seamless CPU fallback for **Smart Cut** and **Frame-Exact** exports, while displaying the active encoder badge directly in the UI.
- **1-Click Handoff to Video Montage Studio (New in v1.2.0)**: Send exported clips straight to **Video Montage Studio** with one click (**Open in Montage Studio**), including detected **Action DNA** metadata (action peak timestamp, audio/motion score & reason) for instant Auto-FX placement — either into a running instance or launching it automatically.
- **Audio Waveform, Timeline Zoom & Frame/I-Frame Stepping**: Crisp single-pass audio waveform & RMS curve overlaid on the filmstrip, smooth mouse-wheel zoom up to `20x` with pan bar, full rotation metadata support (vertical phone videos), exact 1-frame stepping (`,` / `.`), and direct jumping between keyframes (`Ctrl + ← / →`).
- **Keyframe (I-Frame) Visualization & Snapping**: Shows exact keyframe ticks along the timeline and optionally snaps the start cut to the nearest I-frame to avoid black/frozen lead-in frames.
- **Frame-Exact Mode (Optional)**: Need strictly `5.00s` on any codec? Switch to visually lossless mode (`H.264 CRF 15` / GPU accelerated + sample-accurate synced audio).
- **1-Click Batch Trimming + Auto Best Moment + Fast Review Flow**: Apply one rule to all selected clips (*Last N sec*, *✨ Best moment (Auto — audio & motion)*, *First N sec*, *Middle*, or *Custom range*), cycle top 3 detected moments on the timeline, step through clips rapidly with `Enter` (*Approve & Next unreviewed*), and auto-save/restore your session automatically across restarts.
- **Zero-Copy File & Folder Import + Automatic Cache Cleanup**: Native **Add videos / Add folder** pickers read dozens of large 4K/60fps videos straight from disk without copying them (standard browser Drag & Drop is also supported via local cache), with background cleanup of stale thumbnails/waveforms.
- **Safe Non-Destructive Export + Optional Recycle Bin Cleanup**: Originals are never overwritten — trimmed clips are saved into a `Trimmed` (`Przyciete`) subfolder or any custom output folder. After a successful export, an explicit confirmation button lets you safely move processed originals to the Windows Recycle Bin to reclaim disk space.

### Keyboard Shortcuts
| Key | Action |
| --- | --- |
| `Space` | Play / Pause |
| `I` | Set trim start (IN) at playhead |
| `O` | Set trim end (OUT) at playhead |
| `,` / `.` | Step backward / forward by 1 exact frame |
| `←` / `→` | Seek 0.5s (`+Shift`: 0.1s) |
| `Ctrl + ←` / `→` | Jump to previous / next keyframe (I-frame) |
| `↑` / `↓` | Previous / Next clip in queue |
| `Enter` | Mark clip reviewed & jump to next unreviewed (`+Shift`: toggle) |
| `L` | Toggle selection loop playback |
| `M` | Mute / Unmute audio |
| `Mouse Wheel` | Zoom timeline (`+Shift`: pan zoomed timeline) |

### FAQ (English)

<details>
<summary><strong>Windows shows "Unknown publisher" / SmartScreen warning when opening <code>START.bat</code></strong></summary>

This is normal for any unsigned `.bat` script downloaded in a `.zip` file from GitHub (Windows tags browser downloads with *Mark of the Web*). You have three safe options:
1. Click **Run** (or **More info → Run anyway**).
2. Before extracting the `.zip`, right-click it → **Properties** → check **Unblock** → **OK**, then extract.
3. Download via `git clone` (or run `python run_app.py` if you have Python installed), which avoids the `.bat` prompt completely.

All source code is plain-text Python/HTML/JS in this repository so you can inspect everything before running.
</details>

<details>
<summary><strong>Do I need Python or FFmpeg installed on my computer?</strong></summary>

No! If Python 3.10+ is missing on your laptop, `START.bat` automatically downloads a lightweight portable Python 3.12 into a local `.tools/` folder (no admin rights needed, nothing added to system `PATH`). Likewise, if FFmpeg is not found in `bin/` or `PATH`, `START.bat` downloads portable `ffmpeg.exe` and `ffprobe.exe` into `bin/` automatically on first launch.
</details>

<details>
<summary><strong>Does EventCut Studio overwrite or delete my original videos?</strong></summary>

Never. The app always creates **new files** (by default inside a `Trimmed` / `Przyciete` subfolder next to your originals, with a `_cut` suffix). Even if you clear the suffix and pick the same folder, a safety guard prevents overwriting source files. Removing clips from the queue only clears them from the UI list.
</details>

<details>
<summary><strong>Why can lossless Stream Copy length differ by ~0.2–1.5 seconds?</strong></summary>

Lossless stream copying (`-c copy`) does zero re-encoding, so cuts must start on a keyframe (I-frame) encoded in the original video. Enabling **Snap start point to nearest keyframe** ensures clean playback without black/frozen lead-in frames. If you need exact `0.01s` precision without a full re-encode, switch to **Smart Cut (Hybrid)** — it re-encodes *only* the tiny lead-in to the next keyframe (GPU-accelerated on H.264) and stream-copies the rest. For any other codec, **Frame-Exact (Visually Lossless)** (`H.264 CRF 15` / GPU + sample-accurate synced audio) is also available.
</details>

<details>
<summary><strong>Where are trimmed videos saved?</strong></summary>

By default, next to your source videos in a subfolder named `Trimmed` (EN) or `Przyciete` (PL). You can also uncheck that option in the right panel and pick any custom output folder. After export completes, click **Open output folder** to jump straight to your files in Windows Explorer.
</details>

---

## 🇵🇱 Szybki start (Polski)

### Wymagania
- **Brak wymagań!** Nie musisz mieć zainstalowanego ani Pythona, ani FFmpeg. Przy pierwszym uruchomieniu **`START.bat`** automatycznie pobierze lokalną, przenośną wersję **Pythona 3.12** do folderu `.tools/` (bez uprawnień administratora i bez zaśmiecania systemu), zainstaluje zależności oraz pobierze przenośne **FFmpeg + FFprobe** do folderu `bin/`.

### Uruchomienie (Windows 10 / 11)
1. Pobierz paczkę **`EventCut-Studio-1.2.1-Windows.zip`** z zakładki **[Releases](https://github.com/PHPSmoker/Video-Trimmer/releases/latest)** i rozpakuj — albo sklonuj przez `git clone https://github.com/PHPSmoker/Video-Trimmer.git`.
2. Kliknij dwukrotnie **`START.bat`**.
3. Przy pierwszym uruchomieniu skrypt pobierze wszystko automatycznie i otworzy **EventCut Studio** w czystym oknie aplikacji.

### Najważniejsze funkcje
- **100% bezstratne cięcie (`Stream Copy` / `-c copy`)**: Kopiuje oryginalne strumienie wideo oraz wszystkie ścieżki audio bit w bit, bez rekompresji. Rozdzielczość, FPS, kodek i bitrate zostają identyczne, a eksport 15 klipów trwa ok. 1–2 sekundy.
- **Smart Cut (Hybrydowe cięcie co do klatki)**: Rekompresuje *wyłącznie* krótki początkowy fragment od punktu `IN` do najbliższej klatki kluczowej, a resztę pliku kopiuje bit w bit (`-c copy`) — łącząc dokładność `0.01s` z prędkością i jakością bliską Stream Copy.
- **Sprzętowe kodowanie GPU (Nowość w v1.2.0)**: Automatyczne wykrywanie enkodera GPU (**NVIDIA NVENC**, **AMD AMF**, **Intel QSV**) z bezpiecznym fallbackiem na CPU dla trybów **Smart Cut** i **Co do klatki** oraz wskaźnikiem aktywnego enkodera w interfejsie.
- **Przekazanie klipów 1 kliknięciem do Video Montage Studio (Nowość w v1.2.0)**: Przycisk **Zmontuj w Montage Studio** po eksporcie przekazuje przycięte pliki razem z metadanymi **Action DNA** (wykryte szczyty akcji audio/ruchu) prosto do otwartego lub automatycznie uruchamianego **Video Montage Studio**.
- **Audio Waveform, Zoom osi czasu i skoki po klatkach**: Szybki, jednoprzebiegowy wykres fali dźwiękowej i krzywej RMS na osi czasu, płynne przybliżanie kółkiem myszy do `20x` z paskiem przewijania, pełna obsługa metadanych rotacji (nagrania pionowe z telefonów), skok o dokładnie 1 klatkę (`,` / `.`) oraz przeskakiwanie między klatkami kluczowymi (`Ctrl + ← / →`).
- **Podgląd i wyrównanie do klatek kluczowych (I-frame)**: Złote znaczniki na osi czasu pokazują klatki kluczowe, a wyrównanie punktu startu zapobiega czarnym/zamrożonym pierwszym klatkom.
- **Tryb „Co do klatki” (opcjonalny)**: Gdy potrzebujesz idealnie `5.00s` na dowolnym kodeku — dostępny jest tryb wizualnie bezstratny (`H.264 CRF 15` / akceleracja GPU + zsynchronizowane audio).
- **Masowe przycinanie 1 kliknięciem + ✨ Najlepszy moment + auto-zapis sesji**: Ustawiasz jedną regułę dla wszystkich filmów (*Ostatnie N s*, *✨ Najlepszy moment (Auto — dźwięk i ruch)*, *Pierwsze N s*, *Środek* lub *Własny zakres*), na osi czasu możesz przełączać 3 najciekawsze piki jednym przyciskiem, zatwierdzać klipy klawiszem `Enter`, a cała kolejka i ustawienia zapisują się automatycznie między uruchomieniami.
- **Bezpieczny eksport + opcjonalne przenoszenie oryginałów do Kosza**: Oryginały nigdy nie są nadpisywane — po udanym eksporcie ręczny przycisk z potwierdzeniem i licznikiem GB pozwala bezpiecznie przenieść przycięte oryginały do Kosza Windows.
- **Natywny wybór plików/folderów bez kopiowania + auto-czyszczenie cache**: Natywne przyciski **Dodaj filmy / Dodaj folder** błyskawicznie wczytują dziesiątki dużych plików 4K prosto z dysku bez kopiowania (działa też Drag & Drop przez lokalny cache), z automatycznym sprzątaniem starych miniatur i waveformów.
- **Przełącznik języka `PL | EN`** w prawym górnym rogu.

### Skróty klawiszowe
| Klawisz | Działanie |
| --- | --- |
| `Spacja` | Odtwórz / Pauza |
| `I` | Ustaw początek wycinka (IN) |
| `O` | Ustaw koniec wycinka (OUT) |
| `,` / `.` | Przesuń kursor o dokładnie 1 klatkę |
| `←` / `→` | Przesuń kursor o 0.5s (`+Shift`: 0.1s) |
| `Ctrl + ←` / `→` | Poprzednia / Następna klatka kluczowa (I-frame) |
| `↑` / `↓` | Poprzedni / Następny film z listy |
| `Enter` | Zatwierdź klip jako sprawdzony i przejdź do następnego (`+Shift`: przełącz) |
| `L` | Włącz / Wyłącz pętlę wycinka |
| `M` | Wycisz / Włącz dźwięk |
| `Kółko myszy` | Przybliżenie osi czasu (`+Shift`: przewijanie) |

### FAQ (Polski)

<details>
<summary><strong>Windows pokazuje komunikat „Nie można zweryfikować wydawcy” / SmartScreen przy <code>START.bat</code></strong></summary>

To standardowe zabezpieczenie systemu Windows dla każdego niepodpisanego pliku `.bat` pobranego z przeglądarki w archiwum `.zip`. Masz trzy bezpieczne rozwiązania:
1. Kliknij **Uruchom** (lub **Więcej informacji → Uruchom mimo to**).
2. Przed rozpakowaniem pliku `.zip` kliknij go prawym przyciskiem → **Właściwości** → zaznacz **Odblokuj** → **OK** i dopiero rozpakuj.
3. Pobierz repozytorium przez `git clone` (lub uruchom `python run_app.py`, jeśli masz Pythona) — wtedy komunikat w ogóle się nie pojawia.

Cały kod projektu jest jawny w tym repozytorium i możesz go przejrzeć przed uruchomieniem.
</details>

<details>
<summary><strong>Czy muszę mieć zainstalowanego Pythona albo FFmpeg?</strong></summary>

Nie! Jeśli nie masz Pythona 3.10+ na laptopie, skrypt `START.bat` automatycznie pobierze lekką, przenośną wersję Pythona 3.12 do lokalnego folderu `.tools/` (bez uprawnień administratora i bez zmian w systemie). Tak samo, jeśli brakuje FFmpeg w `bin/` lub `PATH`, skrypt pobierze przenośne `ffmpeg.exe` i `ffprobe.exe` automatycznie przy pierwszym uruchomieniu.
</details>

<details>
<summary><strong>Czy aplikacja nadpisuje lub usuwa moje oryginalne filmy?</strong></summary>

Nigdy. Program zawsze tworzy **nowe pliki** (domyślnie w podfolderze `Przyciete` obok oryginałów, z dopiskiem `_cut`). Nawet przy usunięciu dopisku kod posiada twardą blokadę przed nadpisaniem pliku źródłowego. Usunięcie klipu z kolejki usuwa go wyłącznie z listy w aplikacji.
</details>

<details>
<summary><strong>Dlaczego w trybie bezstratnym długość może się różnić o ok. 0.2–1.5 sekundy?</strong></summary>

Bezstratne cięcie (`Stream Copy`) nie rekompresuje wideo, dlatego musi zaczynać się od klatki kluczowej (I-frame) zapisanej w oryginalnym pliku. Włączona opcja **Wyrównaj początek do klatki kluczowej** gwarantuje płynny start bez czarnych klatek. Jeśli potrzebujesz dokładności `0.01s` bez pełnego renderowania, przełącz tryb na **Smart Cut (Hybrydowy)** — przekodowuje *tylko* krótki początek do najbliższego I-frame (z akceleracją GPU dla H.264), a resztę kopiuje 1:1. Dla dowolnego innego kodeka dostępny jest też tryb **Co do klatki (Wizualnie bezstratny)** (`H.264 CRF 15` / GPU + zsynchronizowane audio).
</details>

<details>
<summary><strong>Gdzie zapisują się przycięte filmy?</strong></summary>

Domyślnie obok oryginalnych nagrań w podfolderze `Przyciete` (lub `Trimmed` w wersji EN). Możesz też odznaczyć tę opcję w prawym panelu i wybrać dowolny własny folder docelowy. Po zakończeniu eksportu kliknij **Otwórz folder z wynikami**, aby od razu otworzyć go w Eksploratorze Windows.
</details>

---

## 🧩 PHPSmoker Studio Ecosystem

**EventCut Studio (`Video-Trimmer`)** is part of **[PHPSmoker Studio](https://github.com/PHPSmoker)** — it works standalone and powers our local-first open-source video editing pipeline:
- ✂️ **[EventCut Studio (`Video-Trimmer`)](https://github.com/PHPSmoker/Video-Trimmer)** *(this repo)* — lossless & frame-exact batch video trimmer.
- 🎞️ **[Video Montage Studio (`Video-Montage`)](https://github.com/PHPSmoker/Video-Montage)** — batch video compilation builder with 30+ `xfade` & organic optical transitions, **ActionLock Smart Framing**, **RhythmDNA beat sync**, **Impact FX & SFX**, **AI Kinetic Song Lyrics**, `.ecmix` project recipes, and continuous background music.
- 🤖 **[AI Video Director MCP (`Video-Director-MCP`)](https://github.com/PHPSmoker/Video-Director-MCP)** — local MCP server, AI Director skill & Social Media Trends specialist that connects both apps so an AI agent can detect highlights, inspect storyboards, trim clips, and render finished edits automatically.

---

## License
[MIT](LICENSE)
