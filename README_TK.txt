SMART PLANT — AIMLAPI integrasiýasy bolan web programma
========================================================

ZIP APK däl. Bu taslama Android Chrome-da HTTPS hosting arkaly işleýän web app
we Python Flask backend-dir.

Faýllar:
- index.html: Baş Menu / Akylly Ösümlik interfeýsi
- static/app.js, style.css: frontend, BLE we surat ugratmak
- server.py: surat kabul edip AIMLAPI-a iberýän backend
- requirements.txt: Python paketleri

IŞLETMEK (serwerde / hostingde):
1. Python 3.10+ gurşawynda:
   pip install -r requirements.txt
2. AIMLAPI açaryny diňe serweriň environment variable bölüminde goýuň:
   Linux/macOS:
     export AIMLAPI_KEY="TÄZE_API_KEY"
     export AIMLAPI_MODEL="alibaba/qwen3.7-max"
   Windows PowerShell:
     $env:AIMLAPI_KEY="TÄZE_API_KEY"
     $env:AIMLAPI_MODEL="alibaba/qwen3.7-max"
3. Işlediň:
   python server.py
4. Hostingde HTTPS domen ulanyň. Telefonda şol HTTPS salgysyny açyň.

HOWPSUZLYK:
- API açaryny HTML/JS içine ýazmaň. Brauzer kody hemmelere görünýär.
- Ulanyjy API açaryny söhbetdeşlige iberdi; şol açary AIMLAPI panelinde ýatyryp,
  täzesini döretmek maslahat berilýär.
- API açary hiç bir faýla goşulmady.
- AIMLAPI modeliniň surat (vision) goldawy bolmaly. Bu ZIP-de başlangyç model
  alibaba/qwen3.7-max diýip sazlandy. Model surat goldamaýan bolsa, AIMLAPI
  hasabyňyzda vision goldaýan model saýlap AIMLAPI_MODEL üýtgediň.

ÖSÜMLIK TANYMAK:
- Suraty saýlaň / surata düşüriň, soň "Emeli aň bilen tana" basyň.
- Surat backend-e iberilýär; backend ony AIMLAPI chat/completions API-a ugradýar.
- Internet we dogry API açary hökmany.
- Suw, gün we saglyk göterimleri AI-niň takmynan bahalandyrmasydyr; datçik ölçegi däl.

BLUETOOTH:
- Android Chrome intent arkaly Bluetooth sazlamalaryny açmaga synanyşýar.
- Jübütleşdirmek ýeke özi programma BLE maglumat baglanyşygyny döretmeýär.
  Sazlamalardan soň programma dolanyp "Birikdir" düwmesine ýene basyp,
  Web Bluetooth GATT saýlawçysynda ESP32-ni saýlaň.
- Web Bluetooth diňe goldaýan brauzerde, HTTPS-de işleýär. Android WebView
  içinde işlemeýär. Hakyky APK üçin native BLE plugin/bridge gerek.
- ESP32 şu UUID-leri ulanmalydyr:
  Service: 12345678-1234-5678-1234-56789abcdef0
  Characteristic: 12345678-1234-5678-1234-56789abcdef1
- Notification JSON mysaly:
  {"moisture_pct":42,"light_pct":68,"ec_ms_cm":1.25,"salinity_pct":18,"ph":6.4}

APK:
Bu ZIP-i göni APK diýip gurup bolmaýar. APK üçin Capacitor/native Android gaplamasy
we Android build gurşawy gerek. Android telefonyň özi bilen APK gurmak aýratyn
gurallar we sazlama talap edýär.
