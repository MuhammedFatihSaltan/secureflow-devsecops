# 🛡️ SecureFlow — Otomatik Shift-Left DevSecOps CI/CD Boru Hattı

[![SecureFlow CI/CD](https://github.com/MuhammedFatihSaltan/secureflow-devsecops/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhammedFatihSaltan/secureflow-devsecops/actions/workflows/ci.yml)
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=MuhammedFatihSaltan_secureflow-devsecops2&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=MuhammedFatihSaltan_secureflow-devsecops2)
[![Security Rating](https://sonarcloud.io/api/project_badges/measure?project=MuhammedFatihSaltan_secureflow-devsecops2&metric=security_rating)](https://sonarcloud.io/summary/new_code?id=MuhammedFatihSaltan_secureflow-devsecops2)

**SecureFlow**, yazılım geliştirme yaşam döngüsünün (SDLC) her aşamasına otomatik güvenlik kapıları (*Security Gates*) entegre eden uçtan uca bir **Shift-Left DevSecOps** boru hattı ve sertleştirilmiş Python mikroservis referans mimarisidir.

Güvenliği teslimat sonrasına bırakmak yerine **Fail-Fast (Erken Hata Yakalama)** prensibiyle çalışan boru hattı; gizli anahtar sızıntısı, statik kod zafiyeti, bağımlılık/konteyner açığı veya dinamik çalışma zamanı zafiyeti tespit edildiği anda dağıtımı otomatik olarak durdurur.

---

## 🏗️ Mimari ve 6 Aşamalı Güvenlik Kapısı Akışı

```mermaid
flowchart LR
    A[Git Push / PR] --> B[1. Gitleaks<br/>Secret Scanning]
    B -->|Temiz| C[2. Pytest + Coverage<br/>Birim Testleri]
    C -->|Başarılı| D[3. SonarQube Cloud<br/>SAST & Quality Gate]
    D -->|Geçti| E[4. Trivy<br/>IaC & Container Scan]
    E -->|0 Critical/High| F[5. OWASP ZAP<br/>DAST Baseline Scan]
    F -->|Güvenli| G[6. GHCR Publish & SBOM<br/>SPDX Üretimi]

    B -.->|Sızıntı| X[❌ Pipeline Durduruldu]
    D -.->|Zafiyet| X
    E -.->|Zafiyet| X
    F -.->|Zafiyet| X
```

### Güvenlik Kapıları ve Araç Matrisi

| Aşama | Katman | Kullanılan Araç | Engelleme Kriteri (Fail-Fast) | Çıktı / Kanıt |
|---|---|---|---|---|
| **1. Secret Scanning** | Kaynak Kod & Git Geçmişi | Gitleaks (SHA sabitli) | Herhangi bir API anahtarı, token veya parola sızıntısı | GitHub Code Scanning (SARIF) |
| **2. Unit & Coverage** | Fonksiyonel Doğrulama | Pytest & pytest-cov | Test hatası veya eksik kapsama | `coverage.xml` (Cobertura) |
| **3. SAST & Quality** | Statik Kod Analizi | SonarQube Cloud | Bug, Vulnerability, Security Hotspot (Quality Gate) | SonarCloud Paneli & Rozetler |
| **4. SCA & Container** | Bağımlılık, IaC & İmaj | Trivy (SHA sabitli) | CRITICAL ve HIGH seviye CVE / yanlış yapılandırma | GitHub Code Scanning (SARIF) |
| **5. DAST** | Çalışan Konteyner | OWASP ZAP Baseline | Eksik güvenlik başlıkları ve çalışma zamanı açıkları | HTML / JSON DAST Raporu |
| **6. CD & Supply Chain** | Yayınlama & Envanter | GHCR & Trivy SPDX | Yalnızca tüm kapıları geçen `main` commit'leri | `ghcr.io` İmajı + SPDX SBOM |

---

## 🔒 Uygulanan Savunma ve Sertleştirme Kontrolleri

- **Tedarik Zinciri Güvenliği:** `requirements.txt` paketleri SHA-256 hash değerleriyle sabitlenmiştir (`--only-binary=:all: --require-hashes`); GitHub Actions eklentileri sürüm etiketi yerine 40 karakterlik tam commit SHA değerleriyle çağrılır.
- **En Az Yetki Prensibi (Least Privilege):** Workflow genelinde yazma yetkisi kısıtlanmış, `security-events: write` ve `packages: write` izinleri yalnızca ilgili işlere (job-level) tanımlanmıştır.
- **Konteyner Sertleştirme:** `python:3.11-slim` taban imajı üzerinde yetkisiz `appuser` (non-root) kullanıcısı ve yerleşik Python `HEALTHCHECK` mekanizması kullanılır.
- **HTTP Güvenlik Başlıkları:** API yanıtlarında `Content-Security-Policy`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Permissions-Policy` ve `Cache-Control: no-store` başlıkları zorunlu kılınmıştır.
- **SBOM (Yazılım Malzeme Listesi):** Her üretim derlemesinde SPDX-JSON formatında bağımlılık envanteri üretilerek arşivlenir.

---

## 🧪 Canlı Güvenlik Kapısı Doğrulama Sonuçları

Boru hattının engelleme yeteneği, izole Pull Request dalları üzerinde kontrollü zafiyet enjeksiyonlarıyla doğrulanmıştır:

- **Senaryo 1 — Gizli Anahtar (Secret) Sızıntısı (PR #4):** Kaynak koda eklenen sahte API anahtarı önce sunucu tarafında GitHub Push Protection (GH013) ile reddedilmiş, istisna sonrası Gitleaks tarafından 22. saniyede yakalanarak sonraki 5 aşama (Pytest, SonarQube, Trivy, OWASP ZAP, GHCR) otomatik olarak iptal edilmiştir.
- **Senaryo 2 — SAST Kod Zafiyeti (PR #5):** Koda eklenen kırılmış kriptografi (`hashlib.md5`) ve uzaktan kod çalıştırma (`eval()`) fonksiyonları Gitleaks ve birim testlerini geçtikten sonra SonarQube Cloud Quality Gate tarafından 38. saniyede durdurularak imaj derleme ve dağıtım adımlarına geçişi engellenmiştir.

---

## 🚀 Yerel Kurulum ve Çalıştırma

```bash
# 1. Depoyu klonlayın
git clone https://github.com/MuhammedFatihSaltan/secureflow-devsecops.git
cd secureflow-devsecops

# 2. Sanal ortam oluşturun ve hash doğrulamalı bağımlılıkları kurun
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install --only-binary=:all: --require-hashes -r requirements.txt

# 3. Birim testlerini ve kod kapsama analizini çalıştırın
pytest --cov=src/secureflow --cov-report=term-missing

# 4. API sunucusunu başlatın
python -m secureflow.server
```

### API Uç Noktaları

| Metot | Uç Nokta | Açıklama |
|---|---|---|
| `GET` | `/health` | Servis sağlık durumunu (200 OK) döndürür. |
| `GET` | `/scan-status` | Aktif güvenlik kapıları listesini JSON olarak döndürür. |

---

## 📂 Proje Dizin Yapısı

```text
secureflow-devsecops/
├── .github/workflows/
│   └── ci.yml                  # 6 aşamalı DevSecOps CI/CD boru hattı
├── docs/
│   └── DEVELOPMENT_LOG.md      # Faz 0–10 geliştirme ve güvenlik günlüğü
├── src/secureflow/
│   ├── __init__.py
│   ├── core.py                 # Giriş doğrulama ve çekirdek güvenlik mantığı
│   └── server.py               # Sertleştirilmiş yerleşik HTTP API sunucusu
├── tests/
│   ├── test_core.py            # Çekirdek modül birim testleri
│   └── test_server.py          # API ve güvenlik başlığı testleri
├── Dockerfile                  # Non-root & healthcheck destekli konteyner tanımı
├── requirements.txt            # SHA-256 hash sabitli bağımlılık listesi
├── sonar-project.properties    # SonarQube Cloud SAST yapılandırması
└── README.md                   # Proje mimari dokümantasyonu
```