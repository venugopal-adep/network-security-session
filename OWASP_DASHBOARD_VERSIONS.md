# OWASP Dashboard — Two Versions

This repository contains **two versions** of the OWASP Top 10 interactive demo dashboard:

## 1️⃣ Original Flask Version (`owasp-dashboard/`)

**When to use:** Development, customization, adding backend features

```bash
cd owasp-dashboard
pip install flask
python app.py
# Open http://localhost:5001
```

**Features:**
- ✅ Full Python Flask backend
- ✅ Real database connections possible
- ✅ Server-side logic
- ✅ Advanced customization
- ✅ Can add authentication, logging, etc.

**Files:**
- `app.py` — Flask server (660 lines)
- `templates/index.html` — Frontend template
- `__pycache__/` — Python cache

**Best for:**
- Custom integrations
- Adding real backend features
- Learning Flask
- Deploying to a web server

---

## 2️⃣ Static GitHub Pages Version (`owasp-dashboard-static/`)

**When to use:** Quick deployment, no server needed, GitHub Pages hosting

```bash
cd owasp-dashboard-static
python3 -m http.server 8000
# Open http://localhost:8000
```

**Features:**
- ✅ Single 83 KB HTML file
- ✅ Zero dependencies (no backend, no database)
- ✅ Instant deployment to GitHub Pages
- ✅ Works offline (except Tailwind CSS)
- ✅ All data embedded (no API calls)

**Files:**
- `index.html` — Everything in one file (1113 lines, 83 KB)
- `README.md` — Full documentation
- `DEPLOY.md` — Deployment options (6 methods)
- `QUICKSTART.md` — 2-minute quick start
- `.nojekyll` — GitHub Pages config

**Best for:**
- GitHub Pages hosting
- Teaching/training
- Sharing with teams
- Zero-infrastructure deployment
- Offline presentations

---

## Comparison Table

| Feature | Flask (`app.py`) | Static (`index.html`) |
|---------|---|---|
| **Backend** | ✅ Python Flask | ❌ None |
| **Database** | ✅ Possible | ❌ No |
| **Server Required** | ✅ Yes | ❌ No |
| **Dependencies** | ✅ Flask, Jinja2 | ❌ None |
| **File Size** | 47 KB (app.py) | 83 KB (index.html) |
| **GitHub Pages** | ❌ No | ✅ Yes |
| **Deployment Time** | 10+ minutes | 5 minutes (or instant) |
| **Local Testing** | `python app.py` | `python3 -m http.server` |
| **Customization** | Advanced | Easy (just edit HTML) |
| **API Calls** | ✅ Server-side | ❌ All client-side |
| **Scalability** | ✅ High | ⚠️ Limited (client-side) |
| **Offline** | ❌ No | ✅ Yes (except Tailwind CSS) |

---

## Quick Start (Choose One)

### Flask Version
```bash
cd owasp-dashboard
pip install -r requirements.txt  # if exists
python app.py
# http://localhost:5001
```

### Static Version
```bash
cd owasp-dashboard-static
python3 -m http.server 8000
# http://localhost:8000
```

---

## Deployment Options

### Flask Version
- **Heroku** (with free tier ending)
- **Railway** (free tier available)
- **Render** (free tier)
- **DigitalOcean App Platform**
- **AWS Elastic Beanstalk**
- **Your own VPS**

### Static Version
- **GitHub Pages** (free, instant, no server)
- **Netlify** (free, instant)
- **Vercel** (free, instant)
- **Cloudflare Pages** (free)
- **AWS S3 + CloudFront**
- **Docker container**
- **Any static file hosting**

---

## Data Sync

Both versions share the same vulnerability data:

```python
# Flask version (app.py)
OWASP = [
    {"id": "a01", "title": "Broken Access Control", ...},
    ...
]

# Static version (index.html)
const OWASP = [
    {"id":"a01","title":"Broken Access Control",...},
    ...
]
```

**When to sync:**
1. Edit Flask version data
2. Update static version's JavaScript array
3. Commit both changes

---

## Choose Your Version

### ✅ Use **Static Version** if:
- You want to deploy to **GitHub Pages**
- You need **zero setup** (just one HTML file)
- You want **instant deployment**
- You're using this for **teaching/training**
- You want to **share quickly** (just a link)
- You prefer **no server maintenance**
- You want to work **offline** (mostly)

### ✅ Use **Flask Version** if:
- You want to **customize extensively**
- You need a **real backend**
- You want to add **authentication/logging**
- You need **database connections**
- You want to **scale to production**
- You're building a **full web app**
- You need **advanced features**

---

## File Organization

```
network-security-session/
├── owasp-dashboard/                    (Flask version)
│   ├── app.py                          (Main server — 660 lines)
│   ├── templates/
│   │   └── index.html                  (Jinja2 template)
│   └── __pycache__/
│
├── owasp-dashboard-static/             (GitHub Pages version) ← YOU ARE HERE
│   ├── index.html                      (Standalone — 83 KB)
│   ├── README.md
│   ├── DEPLOY.md
│   ├── QUICKSTART.md
│   └── .nojekyll
│
└── OWASP_DASHBOARD_VERSIONS.md         (This file)
```

---

## Next Steps

### For Static Version (Recommended for GitHub Pages):
1. **Quick test:** `cd owasp-dashboard-static && python3 -m http.server 8000`
2. **Deploy:** See `DEPLOY.md` for 6 deployment options
3. **Customize:** Edit `index.html` directly

### For Flask Version:
1. **Setup:** `pip install flask`
2. **Run:** `python owasp-dashboard/app.py`
3. **Deploy:** Follow Flask deployment guides

---

## Support & Issues

- **Static version not working?** Check `QUICKSTART.md`
- **Deployment issues?** Check `DEPLOY.md`
- **Want to customize?** Edit the HTML/JavaScript directly
- **Found a bug?** Compare with Flask version for correct logic

---

## Summary

| Goal | Use This |
|------|----------|
| Deploy to GitHub Pages instantly | **Static version** |
| Teach security basics | **Static version** |
| Quick sharing via link | **Static version** |
| Advanced customization | **Flask version** |
| Production deployment | **Flask version** |
| Zero dependencies needed | **Static version** |

**Start with the Static version if you're unsure — it's zero-setup and instant!** 🚀

---

*Last Updated: May 9, 2026*
