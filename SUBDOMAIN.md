# forge.miyelin.com kurulum

## DNS / cPanel

1. `miyelin.com` DNS paneline gir
2. Alt alan adı oluştur: **forge**
3. Geçici olarak (lokal test): bilgisayar IP’si yerine sonra VPS/Railway
4. Production önerisi:
   - Küçük VPS (Hetzner/DigitalOcean) → A kaydı: `forge` → sunucu IP
   - veya Railway/Render → CNAME: `forge` → platform hostname
5. SSL (Let’s Encrypt / Cloudflare proxy)

Kontrol:
```bash
nslookup forge.miyelin.com
curl https://forge.miyelin.com/health
```

## GitHub token

1. GitHub → Settings → Developer settings → Personal access tokens
2. Classic: `repo` scope
3. `.env` içine yapıştır + `FORGE_REPO=owner/repo`
