# Stalker Strike

All-in-one OSINT investigation CLI tool. Enter a username, email, or phone → auto‑detect input type → run targeted investigation across 600+ social networks, 30+ email platforms, 6 phone carriers, breach intelligence, face recognition (5 engines), Telegram profiling, smart dorking, recursive discovery, and social graph — auto‑saved as interactive HTML report.

```
  _____ _______       _      _  ________ _____
 / ____|__   __|/\   | |    | |/ /  ____|  __ \
| (___    | |  /  \  | |    | ' /| |__  | |__) |
 \___ \   | | / /\ \ | |    |  < |  __| |  _  /
 ____) |  | |/ ____ \| |____| . \| |____| | \ \
|_____/   |_/_/    \_\______|_|\_\______|_|  \_\
```

---

## Features

### Core Investigation
- **Username Search** — 600+ social platforms via Maigret engine (ids_data extraction, avatars, bios)
- **Custom API Enrichment** — Instagram, TikTok, Twitter/X, YouTube, GitHub via Xemoz API
- **Smart Dork** — Auto-generated Google + DuckDuckGo queries from all extracted data
- **Recursive Search** — Re-runs username search on newly discovered usernames/IDs (depth 2)
- **Social Graph** — Interactive network visualization of found accounts (pyvis)
- **Auto‑detection** — Automatically detects username / email / phone from input
- **Stealth Mode** — Random User-Agent rotation, request jitter
- **HTML + JSON Reports** — Auto-saved with timestamps, local avatar images

### Email & Breach Intelligence
- **Email Scanner** — Check registration on 30+ platforms (from holehe)
- **Breach Check** — Hudson Rock infostealer intelligence (free API)
- **Password Leak** — Pwned Passwords k-anonymity check (free, no key)

### Phone Intelligence
- **Phone Scanner** — Check registration on 6 platforms: Instagram, Snapchat, Amazon, WhatsApp, Telegram, Signal
- **Dedicated Phone Mode** — Auto‑routed when phone number detected in input

### Visual Intelligence
- **Face Search** — 5 engines in parallel: Yandex, Google Lens, Bing, TinEye, Search4Faces
- **Reverse Image** — Yandex image search on profile photos
- **EXIF Extraction** — Metadata analysis via ExifTools.com API

### Platform Intelligence
- **Telegram Profiler** — Display name, numeric ID, bio, avatar, group/channel info
- **Text Profiler** — Auto-extract emails, phones, crypto addresses, social handles from bio

### Termux Support
- **Telegram Bot Output** — Auto-send full investigation summary + HTML/JSON reports via Telegram
- **No C‑compilation** — Maigret installed with minimal pure‑Python deps on Termux

---

## Quick Start

```bash
git clone https://github.com/lessugarcode/stalker-strike
cd stalker-strike
```

**Windows:** Double-click `stalker.bat`

**Termux / Linux:**
```bash
chmod +x stalker.sh
./stalker.sh
```

Or manually:
```bash
pip install -r requirements.txt
pip install -e maigret/
python -m stalker.menu
```

---

## Investigation Modes

Input auto‑detection routes to the correct menu:

```
Enter username, email, or phone: adityagnwan
Detected: USERNAME

[1] Full Investigation       — All modules (comprehensive)
[2] Quick Profile            — Username + Custom APIs + Breach + Telegram
[3] Deep Telegram            — Telegram profiler only
[4] Smart Dork Only          — Quick search → Dork → Report
[5] Face Search              — 5 engines on avatar images
[6] Guided Mode              — Pick specific modules

Enter username, email, or phone: test@gmail.com
Detected: EMAIL

[1] Full Investigation       — Email Scanner + Breach + Dork
[2] Email Scanner Only       — 30+ platforms
[3] Breach Check + Dork      — Hudson Rock + Smart Dork
[4] Guided Mode              — Pick specific modules

Enter username, email, or phone: +62812345678
Detected: PHONE

[1] Phone Investigation      — Phone Scanner (6 platforms) + Full Intel
[2] Phone Scanner Only       — Check 6 social platforms
[3] Anti-Scam Toolkit        — Report to platforms + Expose scammer
[4] Guided Mode              — Pick specific modules
```

Use `[p]` at the menu to view full pipeline diagrams.

---

## Configuration

Copy `.env.example` to `.env` and configure:

| Variable | Default | Description |
|----------|---------|-------------|
| `EXIFTOOLS_API_KEY` | — | API key for ExifTools.com |
| `TELEGRAM_BOT_TOKEN` | — | Bot token for Telegram output |
| `TELEGRAM_CHAT_ID` | — | Chat ID for Telegram output |
| `DORK_MAX_RESULTS` | 20 | Max results per dork query |
| `MAIGRET_TIMEOUT` | 60 | Timeout per site check (seconds) |
| `MAIGRET_MAX_SITES` | 500 | Max sites to check |
| `OUTPUT_DIR` | output | Report output directory |
| `IMAGE_DIR` | output/images | Downloaded avatar directory |
| `STEALTH_MODE` | false | Enable random delays + header rotation |
| `STEALTH_RANDOM_UA` | true | Rotate User-Agent per request |
| `REQUEST_DELAY` | 0.5 | Base delay between requests (seconds) |
| `FACE_SEARCH_MAX_AVATARS` | 3 | Max avatars to search |

---

## Modules

| Module | Source | Platforms / Data |
|--------|--------|-----------------|
| `maigret` | soxoj/maigret | 600+ social networks |
| `custom_apis` | Xemoz API | Instagram, TikTok, Twitter, YouTube, GitHub |
| `email_scanner` | megadose/holehe | 30+ (GitHub, Spotify, Discord, Snapchat, Pinterest, Yahoo, ProtonMail, etc.) |
| `phone_scanner` | megadose/ignorant | Instagram, Snapchat, Amazon, WhatsApp, Telegram, Signal |
| `face_search` | Yandex/Google/Bing/TinEye/S4F | 5 reverse image engines |
| `breach_check` | Hudson Rock | Infostealer intelligence |
| `password_leak` | Pwned Passwords | SHA-1 k-anonymity |
| `telegram_profiler` | t.me public data | Display name, numeric ID, group/channel |
| `text_profiler` | Regex extraction | Emails, phones, crypto, social handles |
| `google_dork` | Google + DuckDuckGo | Smart dork queries |
| `recursive_search` | Maigret recursion | Username discovery depth 2 |
| `reverse_image` | Yandex | Profile photo search |
| `social_graph` | pyvis + networkx | Interactive network visualization |
| `flaresolverr` | FlareSolverr binary | Cloudflare bypass |
| `stealth_profile` | UA pool | 13 browser profiles for stealth mode |
| `anti_scammer` | Platform APIs | Report + expose phone numbers |

## Requirements

- Python 3.10+
- Windows, Linux, or Termux
- No Docker required

---

## CLI Commands

```bash
python -m stalker.cli search johndoe          # Full investigation
python -m stalker.cli quick johndoe           # Quick profile
python -m stalker.cli telegram johndoe        # Telegram profiler
python -m stalker.cli dork "John Doe"         # Smart dork
python -m stalker.cli email test@email.com    # Email scanner
python -m stalker.cli phone +62812345678      # Phone scanner
```

---

## Acknowledgments

| Project | Author | Used For |
|---------|--------|----------|
| [Maigret](https://github.com/soxoj/maigret) | soxoj | Username search engine |
| [holehe](https://github.com/megadose/holehe) | megadose | Email verification modules |
| [ignorant](https://github.com/megadose/ignorant) | megadose | Phone number lookup |
| [cb‑phonehunter](https://github.com/ciberbrigada/cb-phonehunter) | ciberbrigada | Phone lib + Truecaller |
| [IntelHub](https://github.com/tomsec8/IntelHub) | tomsec8 | Telegram profiler + text extraction |
| [user‑scanner](https://github.com/kaifcodec/user-scanner) | kaifcodec | Hudson Rock breach check |
| [Xemoz API](https://api-xemoz-official.my.id) | — | Social media enrichment |
| [FlareSolverr](https://github.com/FlareSolverr/FlareSolverr) | FlareSolverr | Cloudflare bypass |
| [ExifTools.com](https://exiftools.com) | — | Image metadata |
| [Pwned Passwords](https://haveibeenpwned.com/API/v3) | Troy Hunt | Password leak check |
| [phonenumbers](https://github.com/daviddrysdale/python-phonenumbers) | David Drysdale | Phone E164/carrier/geo |
