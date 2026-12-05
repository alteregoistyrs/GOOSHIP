# 🎌 GOOSHIP
Anime • Movies • Games • Friends. Static frontend + Flask/SQLite backend.

## Local chalao
    cd backend && pip install -r requirements.txt && python app.py
    # http://localhost:5000 kholo. API URL ke liye frontend/js/config.js me window.GOOSHIP_API = "http://localhost:5000"

## GitHub par daalo
    git init && git add . && git commit -m "GOOSHIP v1"
    git branch -M main
    git remote add origin https://github.com/YOUR-USERNAME/GOO-SHIP.git
    git push -u origin main
Repo -> Settings -> Pages -> Source: **GitHub Actions**. Site: https://YOUR-USERNAME.github.io/GOO-SHIP/

## Backend online (Render)
New Web Service -> repo select. Build: `pip install -r backend/requirements.txt`. Start: `cd backend && gunicorn app:app`.
Env: `ALLOWED_ORIGINS=https://YOUR-USERNAME.github.io`. Phir config.js me Render URL daalo aur push karo.
(Free plan par SQLite reset ho sakti hai; serious use ke liye Postgres / persistent disk.)

## Google par launch
1. `YOUR-USERNAME` ko robots.txt aur sitemap.xml me apne username se badlo.
2. search.google.com/search-console -> Add property (URL prefix) -> HTML tag verify: tag index.html ke head me paste, push, Verify.
3. Sitemaps -> sitemap.xml submit. Indexing me kuch din lag sakte hain.
