# ⚡ FocusPulse — Minimal AI Study Partner

A lightweight, minimal, and beautiful study partner web application. Includes an interactive Pomodoro timer, AI study coach tips, and habit stats in a clean glassmorphic UI.

---

## 🚀 How to Run

You only need **Python** (built-in standard library, zero `pip install` needed!):

```bash
python app.py
```

It will automatically launch in your default browser at `http://localhost:8000`.

---

## 📁 File Structure

Everything is minimal and easy to understand:

```
├── app.py            # Python server, REST/Auth proxy & asset allowlist (stdlib)
├── templates.py      # Python HTML page builders (Main, Admin, AI Coach, Analytics)
├── styles.py         # Python-served glassmorphism & dark/light theme stylesheet
├── client.py         # Python browser client (PyScript/Pyodide) + Markdown renderer
├── media_store.json  # Fallback local media library
├── schema.sql        # Supabase database schema & RLS setup
└── README.md         # Quick start guide
```

---

## ✨ Features

- **Live Pomodoro Timer** — 25-minute focus intervals with 5m and 15m breaks.
- **Instant AI Study Coach** — Quick study tips, 2-hour study plans, and motivation.
- **Dark & Light Mode** — Eye-friendly themes with glassmorphic visuals.
- **Zero Dependencies** — Runs out of the box with standard Python.


## Local authentication & configuration

Local development keeps a private `students.sqlite3` database with salted scrypt password hashes, and optionally connects to Supabase for media and admin authentication. Sessions use `HttpOnly`, `SameSite=Strict` cookies and expire within one hour.

Set `GEMINI_API_KEY` (and optionally `GEMINI_MODEL`, `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY`) in a local `.env` file or environment variables. Run `schema.sql` in your Supabase SQL editor if you want to initialize the Supabase media and analytics tables. Never put service-role keys or admin passwords in frontend code. Back up local account data separately if needed; do not commit `.env` or `students.sqlite3` to Git.
