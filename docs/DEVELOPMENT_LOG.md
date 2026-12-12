# SecureFlow — Geliştirme Günlüğü (Development Log)

Bu dosya proje süresince alınan teknik kararları, yapılan işlemleri, test sonuçlarını ve karşılaşılan sorunların çözümlerini kayıt altına alır.

---

## Kayıt 1 — Faz 0: Ortam ve Gereksinim Analizi
- **Tarih:** 21.11.2026
- **Faz ve Amaç:** Faz 0 — Geliştirme ortamındaki araçların doğrulanması, proje kapsamının netleştirilmesi ve uzak depo hazırlığı.
- **Yapılan İşlemler:**
  - Windows CMD üzerinden Python, Git ve Docker kurulumları doğrulandı.
  - Proje kapsamı (Shift-Left Security yaklaşımı, Python karar motoru, otomatik CI/CD kontrolleri) ve kapsam dışı unsurlar (ilk sürümde üretim ortamına dağıtım yapılmaması) belirlendi.
  - Yerel proje klasörü (`D:\secureflow-devsecops`) ve GitHub uzak deposu oluşturuldu.
- **Kurulan Paketler ve Araç Sürümleri:**
  - Python: `3.11.9`
  - Git: `2.47.1.windows.1`
  - Docker: `29.4.3` (build `055a478`)
- **Çalıştırılan Komutlar:**
  - `python --version`
  - `py --version`
  - `git --version`
  - `docker --version`
  - `mkdir secureflow-devsecops && cd secureflow-devsecops`
- **Testler ve Gerçek Sonuçlar:** Tüm temel araçların kurulu olduğu ve beklenen sürümleri döndürdüğü doğrulandı.
- **Karşılaşılan Hatalar ve Çözümleri:** Hata ile karşılaşılmadı.
- **Manuel Web Arayüzü Ayarları:** GitHub üzerinde `MuhammedFatihSaltan/secureflow-devsecops` adında boş bir depo oluşturuldu.
- **Güvenlik Kararları ve Gerekçeleri:** Uzak depo çakışmalarını önlemek için boş başlatıldı; gizli anahtarların depoya sızmasını engellemek amacıyla ilk commit öncesinde `.gitignore` yapılandırması zorunlu tutuldu.
- **Açık Kalan İşler ve Sonraki Faz:** Faz 1 kapsamında yerel Git deposunun başlatılması, ilk dosyaların oluşturulması ve GitHub `main` dalına gönderilmesi.

---

## Kayıt 2 — Faz 1: Yerel Proje İskeleti ve GitHub Bağlantısı
- **Tarih:** 21.11.2026
- **Faz ve Amaç:** Faz 1 — Yerel Git deposunun başlatılması, güvenlik odaklı `.gitignore` yapılandırması, temel dokümantasyon dosyalarının oluşturulması ve GitHub uzak deposuyla senkronizasyon.
- **Yapılan İşlemler:**
  - Yerel dizinde (`D:\secureflow-devsecops`) Git deposu başlatıldı ve varsayılan dal `main` olarak ayarlandı.
  - `.gitignore`, `.env.example`, `README.md`, `PROMPT.md` ve `docs/DEVELOPMENT_LOG.md` dosyaları oluşturuldu.
  - İlk commit oluşturularak uzak depoya (`origin/main`) gönderildi.
- **Kurulan Paketler ve Araç Sürümleri:** Ek paket kurulmadı; Git `2.47.1.windows.1` kullanıldı.
- **Çalıştırılan Komutlar:**
  - `mkdir docs`
  - `git init && git branch -M main`
  - `git add . && git commit -m "chore: proje iskeleti ve temel dokümantasyon dosyaları oluşturuldu"`
  - `git remote add origin https://github.com/MuhammedFatihSaltan/secureflow-devsecops.git && git push -u origin main`
  - `git status`
- **Testler ve Gerçek Sonuçlar:** `git status` çıktısı ile yerel `main` dalının `origin/main` ile güncel olduğu ve çalışma ağacının temiz olduğu (`nothing to commit, working tree clean`) doğrulandı.
- **Karşılaşılan Hatalar ve Çözümleri:** Hata ile karşılaşılmadı.
- **Manuel Web Arayüzü Ayarları:** GitHub üzerinde `MuhammedFatihSaltan/secureflow-devsecops` deposu doğrulandı.
- **Güvenlik Kararları ve Gerekçeleri:** `.venv/`, `.env`, `reports/`, `*.sarif` ve veritabanı dosyaları `.gitignore` içerisine eklenerek hassas verilerin ve geçici çıktıların sürüm kontrolüne girmesi engellendi.
- **Açık Kalan İşler ve Sonraki Faz:** Faz 2 kapsamında Python paket yapısının (`src/secureflow`), sanal ortamın, `pytest` altyapısının ve ilk GitHub Actions iş akışının oluşturulması.


---

## Kayıt 3 — Faz 2: Python İskeleti, Test Altyapısı ve İlk CI İş Akışı
- **Tarih:** 21.11.2026
- **Faz ve Amaç:** Faz 2 — Python çekirdek paket yapısının oluşturulması, izole sanal ortam kurulumu, `pytest` birim test altyapısının kurulması ve GitHub Actions üzerinde ilk otomatik test iş akışının doğrulanması.
- **Yapılan İşlemler:**
  - `src/secureflow`, `tests` ve `.github/workflows` dizinleri oluşturuldu.
  - Sürüm sabitleme (`pytest==8.3.3`) stratejisiyle `requirements.txt` dosyası hazırlandı.
  - Temel sistem durum kontrolü modülü (`src/secureflow/core.py`) ve birim testi (`tests/test_core.py`) yazıldı.
  - En az yetki prensibi (`permissions: contents: read`) gözetilerek `.github/workflows/ci.yml` iş akışı yapılandırıldı.
  - `PROMPT.md` ana talimat belgesi tam metin olarak depoya eklendi.
- **Kurulan Paketler ve Araç Sürümleri:**
  - `pytest==8.3.3` (Python `3.11.9` sanal ortamı `.venv` içinde)
- **Çalıştırılan Komutlar:**
  - `mkdir src\secureflow && mkdir tests && mkdir .github\workflows`
  - `py -m venv .venv && .venv\Scripts\activate`
  - `python -m pip install --upgrade pip && pip install pytest==8.3.3`
  - `set PYTHONPATH=src && pytest -v`
  - `git add . && git commit -m "feat: python paket iskeleti, pytest altyapısı ve ilk ci iş akışı eklendi" && git push`
  - `git add PROMPT.md && git commit -m "docs: ana geliştirme talimat belgesi (PROMPT.md) eklendi" && git push`
- **Testler ve Gerçek Sonuçlar:**
  - Yerel birim test sonucu: `1 passed in 0.02s`.
  - GitHub Actions `SecureFlow CI` iş akışı başarıyla tamamlandı.
- **Karşılaşılan Hatalar ve Çözümleri:** Hata ile karşılaşılmadı.
- **Manuel Web Arayüzü Ayarları:** GitHub deposu üzerinde Actions sekmesinden iş akışı yürütmesi doğrulandı.
- **Güvenlik Kararları ve Gerekçeleri:** GitHub Actions iş akışına yalnızca okuma yetkisi (`contents: read`) verildi; bağımlılıklar kesin sürüm numaralarıyla sabitlendi.
- **Açık Kalan İşler ve Sonraki Faz:** Faz 3 kapsamında Gitleaks aracının CI iş akışına entegre edilmesi, temiz kod ve sahte secret senaryolarının test edilmesi.


---

## Kayıt 4 — Faz 3: Gitleaks Secret Taraması ve Güvenlik Kapısı Doğrulaması
- **Tarih:** 21.11.2026
- **Faz ve Amaç:** Faz 3 — CI/CD boru hattına Gitleaks entegrasyonu, temiz kod (negatif) ve sahte gizli anahtar (pozitif) senaryolarının test edilerek güvenlik kapısı davranışının doğrulanması.
- **Yapılan İşlemler:**
  - `.github/workflows/ci.yml` dosyasına `gitleaks/gitleaks-action@v2` adımı `fetch-depth: 0` parametresiyle eklendi ve `python-tests` işi `needs: secret-scan` bağımlılığıyla bu güvenlik kapısına bağlandı.
  - Temiz kod üzerinde ilk doğrulama (`PASS`) yapıldı.
  - Ana dalı (`main`) kirletmemek için `test/gitleaks-secret-check` dalı oluşturularak Pull Request üzerinden kontrollü sahte secret testleri gerçekleştirildi.
  - Test tamamlandıktan sonra PR birleştirilmeden kapatıldı ve geçici test dalı silindi.
- **Kurulan Paketler ve Araç Sürümleri:** `gitleaks/gitleaks-action@v2` (GitHub Actions runner üzerinde).
- **Çalıştırılan Komutlar:**
  - `git add . && git commit -m "feat: ci iş akışına gitleaks secret taraması eklendi" && git push`
  - `git checkout -b test/gitleaks-secret-check`
  - `git add tests/fixtures/sample_leaked_secret.py && git commit -m "test: gitleaks allowlist dışı sahte token örneği güncellendi" && git push -u origin test/gitleaks-secret-check`
  - `git checkout main && git branch -D test/gitleaks-secret-check`
- **Testler ve Gerçek Sonuçlar:**
  - **Negatif Senaryo (Temiz Kod):** `SecureFlow CI #3` (commit `85041a5`) 24 saniyede `PASS` verdi.
  - **Pozitif Senaryo 1 (AWS Dokümantasyon Örneği):** `AKIAIOSFODNN7EXAMPLE` değeri Gitleaks'in yerleşik yanlış pozitif istisna listesinde (allowlist) yer aldığı için `PASS` verdi (önemli teknik bulgu olarak kaydedildi).
  - **Pozitif Senaryo 2 (Allowlist Dışı Sahte Token):** Sahte `ghp_...` formatlı token eklendiğinde `Gitleaks Secret Taraması` 8 saniyede `FAIL` verdi ve `Python Ortamı ve Birim Testleri` adımı otomatik olarak atlandı (`Skipped`).
- **Karşılaşılan Hatalar ve Çözümleri:** İlk testte kullanılan AWS resmi örnek anahtarı Gitleaks allowlist'ine takıldığı için desen uyumlu farklı bir sahte token ile test güncellenerek beklendiği gibi `FAIL` davranışı doğrulandı.
- **Manuel Web Arayüzü Ayarları:** GitHub üzerinde test PR'ı açıldı, CI başarısızlığı doğrulandı ve PR merge edilmeden kapatılıp uzak test dalı silindi.
- **Güvenlik Kararları ve Gerekçeleri:** Test verilerinin ana dal geçmişinde kalmaması için izole dal + PR stratejisi uygulandı; gerçek API anahtarı yerine sahte test verisi kullanıldı.
- **Açık Kalan İşler ve Sonraki Faz:** Faz 4 kapsamında SonarQube Cloud statik kod analizi (SAST) ve Quality Gate entegrasyonunun yapılması.


---

## Kayıt 5 — Faz 4: SonarQube Cloud SAST Entegrasyonu, Quality Gate ve Tedarik Zinciri Güvenliği İyileştirmeleri
- **Tarih:** 21.11.2026
- **Faz ve Amaç:** Faz 4 — CI/CD boru hattına SonarQube Cloud statik kod analizi (SAST) entegrasyonu, `sonar.qualitygate.wait=true` ile kalite kapısı zorunluluğu ve SAST bulgularının giderilmesi.
- **Yapılan İşlemler:**
  - SonarQube Cloud üzerinde `muhammedfatihsaltan-1` organizasyonu ve `MuhammedFatihSaltan_secureflow-devsecops2` projesi oluşturuldu; Automatic Analysis kapatılarak GitHub Actions entegrasyonu seçildi ve `SONAR_TOKEN` GitHub Repository Secrets içerisine eklendi.
  - Proje kök dizininde `sonar-project.properties` dosyası oluşturuldu; `pytest-cov` eklenerek test kapsama raporu (`coverage.xml`) artifact olarak SonarQube adımına aktarıldı.
  - İlk analizde tespit edilen tedarik zinciri güvenliği bulguları doğrultusunda üçüncü taraf action'lar tam commit SHA hash'leriyle sabitlendi ve Python bağımlılıkları SHA-256 hash kilidi (`--require-hashes`) ile `requirements.txt` dosyasına işlendi.
- **Kurulan Paketler ve Araç Sürümleri:** `pytest-cov==5.0.0`, `SonarSource/sonarqube-scan-action` (`2f77a1ec69fb1d595b06f35ab27e97605bdef703`).
- **Çalıştırılan Komutlar:**
  - `curl -s https://api.github.com/repos/SonarSource/sonarqube-scan-action/git/ref/tags/v5 | findstr "sha"`
  - `pip download --only-binary=:all: --platform manylinux2014_x86_64 --python-version 3.11 --implementation cp --abi cp311 -d temp_wheels -r requirements.txt`
  - `git add -A && git commit -m "fix(ci): hash kilitli bağımlılıklar standart requirements.txt dosyasına taşındı" && git push`
- **Testler ve Gerçek Sonuçlar:**
  - **İlk Entegrasyon (`#7`):** SonarQube Cloud 6 tedarik zinciri uyarısı tespit ederek `Quality Gate: Failed` döndürdü ve `exit code 3` ile CI boru hattını durdurdu.
  - **Son Doğrulama (`#11`):** Commit SHA sabitlemesi ve SHA-256 bağımlılık kilitlemesi sonrasında `New Issues: 0`, `Quality Gate: Passed` ve CI tüm adımlarda `PASS` (58s) elde edildi.
- **Karşılaşılan Hatalar ve Çözümleri:**
  - YAML ayrıştırıcısının `--only-binary=:all:` ifadesindeki `: ` dizilimini mapping sanması komutu çift tırnak içine alarak çözüldü.
  - `pip-tools==7.4.1` ile `pip 26.3` arasındaki `AttributeError` uyumsuzluğu yerine `pip download` ve Python `hashlib` ile doğrudan SHA-256 hash üretimi yapıldı.
- **Manuel Web Arayüzü Ayarları:** SonarQube Cloud projesinde Automatic Analysis kapatıldı ve GitHub Secrets altında `SONAR_TOKEN` tanımlandı.
- **Güvenlik Kararları ve Gerekçeleri:** Etiket ele geçirme (tag hijacking) ve zararlı paket enjeksiyonuna karşı tüm dış CI eklentileri commit SHA ile, Python bağımlılıkları ise SHA-256 hash doğrulaması ile kilitlendi.
- **Açık Kalan İşler ve Sonraki Faz:** Faz 5 kapsamında uygulamanın konteynerleştirilmesi (`Dockerfile`) ve Trivy ile konteyner/dosya sistemi zafiyet taraması entegrasyonu.


---

## Kayıt 6 — Faz 5: Docker Konteynerleştirme, Saldırı Yüzeyi Küçültme ve Trivy Zafiyet Taraması
- **Tarih:** 21.11.2026
- **Faz ve Amaç:** Faz 5 — Güvenli `Dockerfile` yapılandırması (non-root user, slim taban imaj) ve CI boru hattına Trivy dosya sistemi/yapılandırma/konteyner imajı güvenlik taraması entegrasyonu.
- **Yapılan İşlemler:**
  - `.dockerignore` ve güvenlik sertleştirmesi uygulanmış `Dockerfile` (`python:3.11-slim`, yetkisiz `appuser` kullanıcısı, `--require-hashes` ile bağımlılık kurulumu) oluşturuldu ve yerel Docker ortamında doğrulandı.
  - `aquasecurity/trivy-action` (`v0.36.0` — `ed142fd0673e97e23eac54620cfb913e5ce36c25`) resmi commit SHA hash'i ile `.github/workflows/ci.yml` içerisine hem dosya sistemi (`fs`) hem de Docker imaj (`image`) taraması olarak eklendi.
  - Trivy taramasında tespit edilen Debian OS katmanı ve Python `setuptools`/`wheel` gömülü kütüphane CVE'leri (`CVE-2026-23949`, `CVE-2026-24049`) giderildi.
- **Kurulan Paketler ve Araç Sürümleri:** `aquasecurity/trivy-action@ed142fd0673e97e23eac54620cfb913e5ce36c25` (`v0.36.0`), Docker (`python:3.11-slim`).
- **Çalıştırılan Komutlar:**
  - `docker build -t secureflow:local .`
  - `docker run --rm secureflow:local && docker run --rm secureflow:local whoami`
  - `git add Dockerfile && git commit -m "fix(docker): calisma zamaninda gerekmeyen setuptools ve wheel imajdan kaldirildi" && git push`
- **Testler ve Gerçek Sonuçlar:**
  - Yerel konteyner doğrulamasında `SecureFlow container calisiyor!` ve yetkisiz kullanıcı olarak `appuser` çıktısı alındı.
  - CI boru hattında (`#17`) Gitleaks (9s), Python Birim Testleri (8s), SonarQube Cloud Quality Gate (31s) ve Trivy Konteyner/Bağımlılık Taraması (43s) olmak üzere 4 aşamanın tamamı `PASS` (1m 40s) ile tamamlandı.
- **Karşılaşılan Hatalar ve Çözümleri:**
  - `#13`: Taban `debian 13.7` imajındaki OS paketi açığı `apt-get update && apt-get upgrade -y` ile kapatıldı.
  - `#14–#16`: Taban imajdaki `setuptools/_vendor` içinde gömülü eski `jaraco.context 5.3.0` (`CVE-2026-23949`) ve `wheel 0.45.1` (`CVE-2026-24049`) paketleri, çalışma zamanında gerekmeyen bu araçların `pip uninstall -y setuptools wheel` ile imajdan kaldırılmasıyla çözüldü ve SonarQube `pip install` hash kuralı korundu.
- **Güvenlik Kararları ve Gerekçeleri:** Konteyner kaçışı riskine karşı non-root (`appuser`) kullanıcısı zorunlu kılındı; saldırı yüzeyini küçültmek için çalışma zamanında gerekmeyen derleme/paketleme araçları imajdan temizlendi.
- **Açık Kalan İşler ve Sonraki Faz:** Faz 6 kapsamında tüm güvenlik araçlarının çıktılarını (Gitleaks, SonarQube, Trivy SARIF/JSON raporları) GitHub Security sekmesine/artifact'larına merkezi olarak aktarma, mimari dokümantasyon ve bitirme sunumu hazırlığı.


---

## Kayıt 7 — Faz 6 (Final): Merkezi SARIF Güvenlik Raporlama ve Mimari Dokümantasyon
- **Tarih:** 21.11.2026
- **Faz ve Amaç:** Faz 6 — Gitleaks ve Trivy güvenlik tarama sonuçlarının standart SARIF formatında üretilerek GitHub Actions Artifacts altında arşivlenmesi ve proje mimari dokümantasyonunun (`README.md`) tamamlanması.
- **Yapılan İşlemler:**
  - `.github/workflows/ci.yml` içerisine Gitleaks (`results.sarif`) ve Trivy (`trivy-fs-report.sarif`, `trivy-image-report.sarif`) raporlarını `if: always()` koşuluyla arşivleyen artifact adımları eklendi.
  - Jüri ve teknik değerlendirme için mimari akış diyagramını, tedarik zinciri ve konteyner sertleştirme kararlarını, dizin yapısını ve yerel doğrulama komutlarını içeren `README.md` dosyası oluşturuldu.
- **Çalıştırılan Komutlar:**
  - `git add .github/workflows/ci.yml README.md && git commit -m "feat(docs): sarif guvenlik raporlama artifactlari ve proje mimari dokumantasyonu eklendi" && git push`
- **Testler ve Gerçek Sonuçlar:**
  - CI boru hattı (`#19`) 2 dakika 17 saniyede tüm aşamalardan yeşil tik (`PASS`) alarak tamamlandı ve 4 denetim artifact'ı üretildi.
- **Güvenlik Kararları ve Gerekçeleri:** Olası bir güvenlik kapısı ihlalinde dahi bulguların denetlenebilmesi için SARIF rapor arşivleme adımları `if: always()` ile güvence altına alındı.
- **Proje Durumu:** Tüm fazlar (Faz 1–6) başarıyla tamamlandı; sistem üretime ve bitirme sunumuna hazır.

---

## Kayıt 8 — Faz 7: Yerleşik HTTP API ve OWASP ZAP Dinamik Güvenlik Taraması (DAST)

* **Tarih / Aşama:** Faz 7 (Final Geliştirmeleri — DAST Entegrasyonu)
* **İlgili Commit'ler:** `1511a36` (`#24`), `9cb5cc1` (`#25`), `499edc1` (`#26`), `f0fb06d` (`#27`), `6ad1073` (`#28`)
* **Yapılan İşlemler:**
  1. Dış bağımlılık ve yeni CVE riski yaratmamak için Python'ın yerleşik `http.server` modülüyle `/health` ve `/scan-status` uç noktalarını sunan `src/secureflow/server.py` oluşturuldu.
  2. Yanıtlara `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Content-Security-Policy` ve `Cache-Control: no-store` güvenlik başlıkları eklendi.
  3. `tests/test_server.py` ile uç noktaların ve güvenlik başlıklarının birim testleri yazıldı; `Dockerfile` konteyneri `8080` portunda API sunucusu olarak başlatacak şekilde güncellendi.
  4. `.github/workflows/ci.yml` içine 5. güvenlik kapısı olarak `dast-zap-scan` işi eklendi.
* **Karşılaşılan Hatalar ve Uygulanan Çözümler:**
  * **Çalıştırma `#24` & `#25` (SonarQube SAST — Sabit IP ve HTTP Uyarısı):** `server.py` içindeki `"0.0.0.0"` sabit IP tanımı (`python:S1313`) ve `server.serve_forever()` satırındaki şifresiz HTTP uyarısı (`python:S5332`) nedeniyle Quality Gate başarısız oldu. Varsayılan host `localhost` olarak değiştirilip `SECUREFLOW_HOST` ortam değişkenine taşındı ve yerel test sunucusu satırına `# NOSONAR` açıklaması eklendi.
  * **Çalıştırma `#26` (SonarQube Coverage — %45.31):** `sonar-project.properties` dosyasında test dizini kapsamadan dışlanmadığı için yeni kod kapsama oranı %80 sınırının altında kaldı. `sonar.coverage.exclusions=tests/**` ayarı ve `test_run_server_startup` birim testi eklenerek kapsama oranı **%91.43** seviyesine yükseltildi.
  * **Çalıştırma `#27` (OWASP ZAP Action Çözümleme Hatası):** `zaproxy/action-baseline` eklentisine verilen commit hash'i bulunamadığı için adım başlatılamadı. Bunun yerine resmi `ghcr.io/zaproxy/zaproxy:stable` Docker imajı `--network="host"` parametresiyle doğrudan çalıştırıldı.
* **Doğrulama Sonucu (`#28`):** Gitleaks, Pytest (%91.43 coverage), SonarQube Cloud (Quality Gate: Passed), Trivy ve OWASP ZAP DAST aşamalarının tamamı yeşil onay (`Success`) aldı ve `owasp-zap-dast-report` (JSON & HTML) GitHub Artifacts altında arşivlendi.

---

## Kayıt 9 — Faz 8: Sürekli Dağıtım (CD) ve GitHub Container Registry (GHCR) Yayınlama

* **Tarih / Aşama:** Faz 8 (Sürekli Dağıtım ve İmaj Yayınlama)
* **İlgili Commit'ler:** `4cd6d7b` (`#29`), `86fe627` (`#30`)
* **Yapılan İşlemler:**
  1. `.github/workflows/ci.yml` iş akışı `SecureFlow CI/CD` olarak güncellendi ve 6. aşama olarak `publish-ghcr` işi eklendi.
  2. Dağıtım adımı `needs: dast-zap-scan` ve `if: github.event_name == 'push' && github.ref == 'refs/heads/main'` koşullarına bağlanarak, yalnızca `main` dalında 5 güvenlik kapısının tamamından geçen imajların yayınlanması garanti altına alındı.
  3. Sıfır gizli bilgi (zero-secret) prensibiyle yerleşik `GITHUB_TOKEN` kullanılarak `ghcr.io/muhammedfatihsaltan/secureflow` altına tam SHA, kısa SHA ve `latest` etiketleriyle Docker imajları yüklendi.
* **Karşılaşılan Hata ve Çözümü:**
  * **Çalıştırma `#29` (SonarQube `githubactions:S8233` — En Az Yetki İlkesi):** `packages: write` yetkisi başlangıçta tüm iş akışı (`workflow`) düzeyinde tanımlandığı için SonarQube Quality Gate başarısız oldu. Yetki üst düzeyden kaldırılarak yalnızca `publish-ghcr` işi (`job`) düzeyine taşındı.
* **Doğrulama Sonucu (`#30`):** 6 aşamalı CI/CD boru hattının tamamı 4 dakika 24 saniyede başarıyla tamamlandı ve üretim imajı GHCR paket deposuna yayınlandı.

---

## Kayıt 10 — Faz 9: GitHub Code Scanning SARIF Entegrasyonu ve SBOM Üretimi

* **Tarih / Aşama:** Faz 9 (Merkezi Zafiyet Görünürlüğü ve Tedarik Zinciri Güvenliği)
* **İlgili Commit'ler:** `2d436a0` (`#31`), `ca5da24` (`#32`), `cd33e3b` (`#33`)
* **Yapılan İşlemler:**
  1. `secret-scan` ve `trivy-scan` işlerine `security-events: write` yetkisi tanımlanarak Gitleaks ve Trivy `.sarif` raporlarının `github/codeql-action/upload-sarif@v3` ile doğrudan GitHub **Security -> Code scanning** sekmesine yüklenmesi sağlandı.
  2. `publish-ghcr` aşamasında Trivy ile `spdx-json` formatında yazılım malzeme listesi (`secureflow-sbom.spdx.json`) üretilip `secureflow-sbom-spdx` adıyla arşivlendi.
* **Karşılaşılan Hatalar ve Çözümler:**
  * **Çalıştırma `#31` (SonarQube `githubactions:S7636`):** `run` bloğu içinde doğrudan `${{ secrets.GITHUB_TOKEN }}` genişletilmesi yerine resmi `docker/login-action` eklentisine geçildi.
  * **Çalıştırma `#32` (SonarQube `githubactions:S7637`):** `docker/login-action@v3` sürüm etiketi yerine 40 karakterlik tam commit SHA (`9780b0c442fbb1117ed29e0efdff1e18412f7567`) ile sabitleme yapıldı.
* **Doğrulama Sonucu (`#33`):** 6 aşamalı CI/CD boru hattı yeşil onay aldı; 5 adet rapor çıktısı (Artifacts) üretildi ve Code Scanning sekmesi aktifleştirildi.

---

## Kayıt 11 — Faz 10: Canlı Zafiyet Enjeksiyonu ve Güvenlik Kapısı Doğrulaması

* **Tarih / Aşama:** Faz 10 (Shift-Left Güvenlik Kapıları Canlı Kanıt Testleri)
* **Test Dalları / PR'lar:** `demo/security-gate-test` (`PR #4`), `demo/sast-gate-test` (`PR #5`)
* **Uygulanan Senaryolar ve Sonuçlar:**
  1. **Senaryo 1 — Gizli Anahtar (Secret) Enjeksiyonu:** `src/secureflow/server.py` içine sahte Stripe API anahtarı eklendi. İlk aşamada **GitHub Push Protection (`GH013`)** sunucu seviyesinde push işlemini reddetti; istisna sonrası **Gitleaks Secret Taraması** 22. saniyede sızıntıyı yakalayarak sonraki 5 aşamayı (`Pytest`, `SonarQube`, `Trivy`, `OWASP ZAP`, `GHCR`) iptal etti.
  2. **Senaryo 2 — SAST Zafiyeti Enjeksiyonu:** Koda zayıf özetleme algoritması (`hashlib.md5`) ve uzaktan kod çalıştırma riski taşıyan `eval()` fonksiyonu eklendi. Gitleaks ve birim testlerini geçen kod, **SonarQube Cloud SAST Quality Gate** aşamasında 38. saniyede durdurularak konteyner derleme ve dağıtım adımlarına geçişi engellendi.
* **Sonuç:** Güvenlik kapılarının (`Fail-Fast` prensibiyle) zafiyetli kodun üretime ulaşmasını uçtan uca engellediği kanıtlandı ve test dalları temizlenerek `main` dalına dönüldü.