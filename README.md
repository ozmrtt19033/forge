# Forge — forge.miyelin.com

Miyelin altında Issue → clone → (sonra) fix → PR ajanı.

## Subdomain (senin panelin)

1. Miyelin DNS / cPanel → Alt alan adı: `forge`
2. Hedef: bu API’nin çalışacağı sunucu IP (veya Vercel/Railway CNAME)
3. SSL aç (Let’s Encrypt)
4. Sonuç: `https://forge.miyelin.com`

## Aşamalar

| Aşama | Ne | Durum |
|---|---|---|
| 1 | GitHub token + Issue → repo clone | şimdi |
| 2 | Ajan: oku / yaz / test çalıştır | sonra |
| 3 | Test geçince PR aç | sonra |

## Hızlı başlangıç (aşama 1)

```bash
cd forge-mvp
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# .env içine GITHUB_TOKEN ve FORGE_REPO yaz
python scripts\clone_from_issue.py 1
```

Issue numarası (`1`) örnek — kendi repo’ndaki açık issue ID’si.
