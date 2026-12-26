# Course Resources

Publiczne repozytorium z dodatkowymi materiałami i plikami roboczymi do warsztatów z prowadzonych kursów (AI, Big Data, streaming danych).

## Struktura katalogów

Materiały są pogrupowane według nazwy kursu i modułu:

```text
course-resources/
└── <nazwa-kursu>/
    └── <nazwa-modułu>/
        └── ... pliki do warsztatu ...
```

## Jak pobrać materiały

Najprostszy sposób to płytkie klonowanie repozytorium do katalogu tymczasowego:

```bash
git clone --depth 1 https://github.com/cackoarek/course-resources.git /tmp/course-resources
```

Następnie skopiuj folder konkretnego modułu do swojego katalogu roboczego (dokładne polecenia znajdują się na slajdach warsztatowych danego modułu).

## Dostępne kursy

### `ai-course-advanced`
- `13-kodowanie-i-debugowanie/` — zepsuty skrypt `broken_sorter.py`, log `media_sorter.log` oraz przykładowe pliki `sample_files/` do ćwiczeń z debugowania
- `15-rag-podstawy-i-zaawansowany/` — paczka dokumentów Markdown (`01-zwroty.md` – `04-onboarding.md`) do budowy mini-RAG
- `16-hooki-bezpieczenstwo-ewaluacja/` — plik `nota-z-pulapka.md` do testów odporności na *prompt injection*

### `apache-kafka`
- `0-setup/` — lokalne środowisko Docker Compose (`apache/kafka:4.0.0` KRaft, Schema Registry, Kafbat UI) oraz skrypt weryfikacyjny `verify.sh`
- `10-architektura-podsumowanie/` — schemat Avro (`platnosc.avsc`), `requirements.txt`, idempotentny `producer.py` oraz `consumer.py` (`CooperativeStickyAssignor`, ręczny `commit()`)
