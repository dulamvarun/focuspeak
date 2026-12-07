"""
Focuspeak — Lightweight Python Server with Supabase Database Proxy
Handles ADHD Music/Video API (GET, POST, DELETE) for Main Web App & Admin Portal.
Runs with standard Python 3. No external dependencies required!
"""

import http.server
import socketserver
import urllib.request
import urllib.error
import json
import os
import webbrowser
import re
import threading
import secrets
import time
from http.cookies import SimpleCookie
from datetime import datetime, timezone, timedelta
from uuid import UUID
from urllib.parse import urlsplit, unquote, urlencode

from styles import get_stylesheet
from templates import (
    render_admin_page,
    render_ai_coach_page,
    render_analytics_page,
    render_index_page,
    render_timer_page,
)

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

def _read_config(name, default=""):
    val = os.environ.get(name, "")
    if not val and os.environ.get("VERCEL") != "1":
        env_path = os.path.join(DIRECTORY, ".env")
        if os.path.exists(env_path):
            with open(env_path, encoding="utf-8") as env_file:
                for line in env_file:
                    if line.startswith(f"{name}="):
                        val = line.partition("=")[2].strip().strip("\"'")
                        break
    return val or default

SUPABASE_URL = _read_config("SUPABASE_URL", "https://iebrbiqssxhqeowjqnkp.supabase.co").rstrip("/")
SUPABASE_KEY = _read_config("SUPABASE_PUBLISHABLE_KEY", "sb_publishable_Lnc8v_dTb1A1P8tHXsXI0g_2NKSaCsy")
GEMINI_MODEL = _read_config("GEMINI_MODEL", "gemini-flash-lite-latest")
HOSTED = os.environ.get("VERCEL") == "1"
SESSIONS = {}
LOGIN_ATTEMPTS = {}
MEDIA_LOCK = threading.RLock()
LOCAL_STORE = os.path.join(DIRECTORY, "media_store.json")

DEFAULT_MEDIA = []

def get_local_media():
    if os.path.exists(LOCAL_STORE):
        try:
            with open(LOCAL_STORE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return DEFAULT_MEDIA

def save_local_media(items):
    if HOSTED:
        return  # Vercel filesystem is read-only; hosted writes persist in Supabase.
    with open(LOCAL_STORE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2)

def supabase_request(endpoint, method="GET", data=None, token=None, ignore_duplicates=False):
    url = f"{SUPABASE_URL}/rest/v1/{endpoint}"
    headers = {
        "apikey": SUPABASE_KEY,
        "Content-Type": "application/json",
        "Prefer": "return=representation"
    }
    if ignore_duplicates:
        headers["Prefer"] = "resolution=ignore-duplicates,return=representation"
    if token:
        headers["Authorization"] = f"Bearer {token}"
    payload = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(url, data=payload, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            content = resp.read().decode("utf-8")
            return json.loads(content) if content else {}, resp.status
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8")
        return {"error": body, "status": e.code}, e.code
    except Exception as e:
        return {"error": str(e)}, 500


class FocuspeakHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
        if unquote(urlsplit(self.path).path) in ("/", "/index.html", "/client.py", "/style.css", "/manifest.json", "/sw.js", "/timer", "/timer.html", "/ai-coach", "/ai-coach.html", "/analytics", "/analytics.html", "/admin", "/admin/", "/admin.html"):
            self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def _theme_prefs(self):
        cookie = SimpleCookie()
        try:
            cookie.load(self.headers.get("Cookie", ""))
        except Exception:
            pass
        return cookie["focuspeak-theme"].value if "focuspeak-theme" in cookie else "dark"

    def _send_bytes(self, payload, content_type, send_body=True):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        if send_body:
            self.wfile.write(payload)

    def _serve_python_page_or_asset(self, path, send_body=True):
        theme = self._theme_prefs()
        pages = {
            "/": render_index_page,
            "/index.html": render_index_page,
            "/timer": render_timer_page,
            "/timer.html": render_timer_page,
            "/ai-coach": render_ai_coach_page,
            "/ai-coach.html": render_ai_coach_page,
            "/analytics": render_analytics_page,
            "/analytics.html": render_analytics_page,
        }
        if path in ("/admin", "/admin/", "/admin.html"):
            if not self._require_admin():
                return True
            self._send_bytes(render_admin_page(theme).encode("utf-8"), "text/html; charset=utf-8", send_body)
            return True
        if path in pages:
            self._send_bytes(pages[path](theme).encode("utf-8"), "text/html; charset=utf-8", send_body)
            return True
        if path == "/style.css":
            self._send_bytes(get_stylesheet(), "text/css; charset=utf-8", send_body)
            return True
        if path == "/client.py":
            client_path = os.path.join(DIRECTORY, "client.py")
            with open(client_path, "rb") as f:
                self._send_bytes(f.read(), "text/x-python; charset=utf-8", send_body)
            return True
        static_assets = {
            "/manifest.json": ("manifest.json", "application/manifest+json; charset=utf-8"),
            "/sw.js": ("sw.js", "application/javascript; charset=utf-8"),
            "/media/icon.svg": (os.path.join("media", "icon.svg"), "image/svg+xml"),
            "/media/icon-192.png": (os.path.join("media", "icon-192.png"), "image/png"),
            "/media/icon-512.png": (os.path.join("media", "icon-512.png"), "image/png"),
        }
        if path in static_assets:
            rel_path, mime = static_assets[path]
            asset_path = os.path.join(DIRECTORY, rel_path)
            if os.path.isfile(asset_path):
                with open(asset_path, "rb") as f:
                    self._send_bytes(f.read(), mime, send_body)
                return True
        return False

    def _auth_request(self, endpoint, data=None, token=None):
        headers = {"apikey": SUPABASE_KEY, "Content-Type": "application/json"}
        if token:
            headers["Authorization"] = "Bearer " + token
        req = urllib.request.Request(SUPABASE_URL + "/auth/v1/" + endpoint,
            data=json.dumps(data).encode() if data is not None else None, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=10) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            try:
                details = json.loads(error.read())
            except (ValueError, UnicodeError):
                details = {}
            return {"auth_error": details.get("error_code", "auth_failed"), "auth_status": error.code}
        except Exception:
            return {"auth_error": "auth_unavailable", "auth_status": 503}

    def _send_auth_error(self, result):
        if not isinstance(result, dict) or not result.get("auth_error"):
            return False
        messages = {
            "over_email_send_rate_limit": "Confirmation email limit reached. Please wait before trying again. The site owner needs to configure Supabase email delivery (SMTP).",
            "over_request_rate_limit": "Too many authentication requests. Please wait before trying again.",
            "email_not_confirmed": "Please confirm your email before logging in. Check your inbox and spam folder for the confirmation link.",
            "invalid_credentials": "Incorrect email or password.",
            "user_already_exists": "This account already exists. Please log in.",
            "email_exists": "This account already exists. Please log in.",
            "email_address_invalid": "Please enter a valid email address.",
            "weak_password": "Please choose a stronger password with at least eight characters.",
            "signup_disabled": "Account registration is disabled in Supabase. Please contact the site owner.",
            "auth_unavailable": "The sign-in service is temporarily unavailable. Please try again shortly."
        }
        status = result.get("auth_status", 400)
        self._send_json({"error": messages.get(result["auth_error"], "Authentication failed. Please try again or contact the site owner."),
            "code": result["auth_error"]}, status if 400 <= status <= 599 else 400)
        return True

    def _session(self):
        cookie = SimpleCookie()
        try:
            cookie.load(self.headers.get("Cookie", ""))
            sid = cookie["focuspeak_session"].value
        except (KeyError, ValueError):
            return None
        if HOSTED:
            user = self._auth_request("user", token=sid)
            return {"token": sid, "user": user} if user and user.get("id") else None
        session = SESSIONS.get(sid)
        if not session or session["expires"] <= time.time():
            SESSIONS.pop(sid, None)
            return None
        user = self._auth_request("user", token=session["token"])
        if not user or not user.get("id"):
            SESSIONS.pop(sid, None)
            return None
        return {**session, "user": user}

    def _require_admin(self):
        session = self._session()
        if not session:
            self._send_json({"error": "Login required"}, 401)
        elif session["user"].get("app_metadata", {}).get("role") != "admin":
            self._send_json({"error": "Admin access required"}, 403)
        else:
            return session
        return None

    def _same_origin(self):
        origin = self.headers.get("Origin")
        fetch_site = self.headers.get("Sec-Fetch-Site")
        host = self.headers.get("X-Forwarded-Host", self.headers.get("Host")) if HOSTED else self.headers.get("Host")
        return fetch_site not in ("cross-site", "same-site") and (not origin or urlsplit(origin).netloc == host)

    def _body(self, max_bytes=16384):
        length = int(self.headers.get("Content-Length", "0"))
        if not 0 < length <= max_bytes:
            raise ValueError("Invalid request size")
        body = json.loads(self.rfile.read(length))
        if not isinstance(body, dict):
            raise ValueError("Expected an object")
        return body

    def do_GET(self):
        path = unquote(urlsplit(self.path).path)
        if path == "/api/session":
            session = self._session()
            user = session["user"] if session else None
            self._send_json({"user": {"name": user.get("user_metadata", {}).get("name") or user.get("email", "User").split("@")[0],
                "admin": user.get("app_metadata", {}).get("role") == "admin", "id": user["id"]} if user else None})
            return
        if path == "/api/tasks":
            session = self._session()
            if not session:
                self._send_json({"error": "Log in to sync tasks."}, 401)
                return
            rows, code = supabase_request("user_tasks?select=id,text,completed&order=position.asc,id.desc", token=session["token"])
            if code >= 400 or not isinstance(rows, list):
                self._send_json({"error": "Tasks database needs setup. Run the user_tasks section of schema.sql in Supabase."}, 503)
            else:
                self._send_json({"tasks": [{"id": r["id"], "text": r["text"], "completed": bool(r.get("completed"))} for r in rows]})
            return
        if path == "/api/analytics":
            session = self._session()
            if not session:
                self._send_json({"error": "Log in to view your analytics."}, 401)
                return
            rows, code = supabase_request("rpc/my_analytics", method="POST", data={}, token=session["token"])
            if code >= 400:
                self._send_json({"error": "Analytics database needs setup. Run the analytics section of schema.sql in Supabase."}, 503)
            else:
                self._send_json({"daily": rows})
            return
        if path == "/api/media":
            res, code = supabase_request("media?select=*&order=id.desc")
            if code == 200 and isinstance(res, list):
                local_items = [item for item in get_local_media() if item.get("local_managed")]
                merged = local_items + [item for item in res if str(item.get("id")) not in {str(i.get("id")) for i in local_items}]
                save_local_media(merged)
                self._send_json(merged)
            else:
                self._send_json(get_local_media())
            return
        # Explicit allowlist prevents source, credentials, cache and path alias leaks.
        if self._serve_python_page_or_asset(path, send_body=True):
            return
        if path == "/media/adhd-focus-lofi.mp3":
            self.path = "/media/adhd-focus-lofi.mp3"
            super().do_GET()
            return
        self.send_error(404)

    def do_HEAD(self):
        path = unquote(urlsplit(self.path).path)
        if self._serve_python_page_or_asset(path, send_body=False):
            return
        if path == "/media/adhd-focus-lofi.mp3":
            self.path = "/media/adhd-focus-lofi.mp3"
            super().do_HEAD()
            return
        self.send_error(404)

    def do_POST(self):
        if not self._same_origin():
            self._send_json({"error": "Cross-origin request denied"}, 403)
            return
        if self.path == "/api/tasks":
            session = self._session()
            if not session:
                self._send_json({"error": "Log in to sync tasks."}, 401)
                return
            try:
                body = self._body(max_bytes=65536)
                tasks = body.get("tasks")
                if not isinstance(tasks, list) or len(tasks) > 200:
                    raise ValueError()
                clean = []
                seen_ids = set()
                for task in tasks:
                    if not isinstance(task, dict):
                        raise ValueError()
                    tid = task.get("id")
                    text = task.get("text")
                    completed = task.get("completed")
                    if type(tid) is not int or tid < 0 or tid in seen_ids or not isinstance(text, str) or type(completed) is not bool:
                        raise ValueError()
                    trimmed = text.strip()
                    if not 1 <= len(trimmed) <= 90:
                        raise ValueError()
                    seen_ids.add(tid)
                    clean.append({"id": tid, "text": trimmed, "completed": completed})
            except (ValueError, TypeError, KeyError, UnicodeError):
                self._send_json({"error": "Invalid tasks payload."}, 400)
                return
            uid = str(UUID(session["user"]["id"]))
            _, del_code = supabase_request(f"user_tasks?user_id=eq.{uid}", method="DELETE", token=session["token"])
            if del_code >= 400:
                self._send_json({"error": "Tasks could not sync. Run the user_tasks section of schema.sql in Supabase."}, 503)
                return
            if clean:
                rows = [{"user_id": uid, "id": t["id"], "text": t["text"], "completed": t["completed"], "position": idx} for idx, t in enumerate(clean)]
                _, ins_code = supabase_request("user_tasks", method="POST", data=rows, token=session["token"])
                if ins_code >= 400:
                    self._send_json({"error": "Tasks could not sync to Supabase."}, 503)
                    return
            self._send_json({"saved": True})
            return
        if self.path == "/api/analytics":
            session = self._session()
            if not session:
                self._send_json({"error": "Log in to save analytics."}, 401)
                return
            try:
                body = self._body()
                if body.get("expected_user_id") != session["user"]["id"]:
                    self._send_json({"error": "Analytics account changed. Please log in again."}, 409)
                    return
                events = body.get("events")
                if not isinstance(events, list) or not 1 <= len(events) <= 32:
                    raise ValueError()
                records = []
                today = datetime.now(timezone.utc).date()
                for event in events:
                    if not isinstance(event, dict):
                        raise ValueError()
                    event_id = str(UUID(event["id"]))
                    day = datetime.strptime(event["day"], "%Y-%m-%d").date()
                    kind = event["kind"]
                    seconds = event["seconds"]
                    if (kind not in ("focus_mode", "pomodoro_focus", "short_break", "long_break", "completed_session")
                            or type(seconds) is not int or not 0 <= seconds <= 300
                            or (seconds != 0 if kind == "completed_session" else seconds == 0)
                            or not today - timedelta(days=366) <= day <= today + timedelta(days=1)):
                        raise ValueError()
                    records.append({"user_id": session["user"]["id"], "id": event_id, "day": day.isoformat(), "kind": kind, "seconds": seconds})
            except (ValueError, TypeError, KeyError, UnicodeError):
                self._send_json({"error": "Invalid analytics events."}, 400)
                return
            _, code = supabase_request("analytics_events?on_conflict=user_id,id", method="POST", data=records, token=session["token"], ignore_duplicates=True)
            if code >= 400:
                self._send_json({"error": "Analytics could not sync. The analytics database may need setup."}, 503)
                return
            self._send_json({"saved": True})
            return
        if self.path == "/api/coach":
            key = _read_config("GEMINI_API_KEY")
            if not key:
                self._send_json({"error": "FocusBot is not configured. Set GEMINI_API_KEY on the server."}, 503)
                return
            try:
                body = self._body()
            except (ValueError, UnicodeError):
                self._send_json({"error": "Invalid chat request"}, 400)
                return
            model = _read_config("GEMINI_MODEL", GEMINI_MODEL)
            request = urllib.request.Request(
                f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                data=json.dumps(body).encode("utf-8"),
                headers={"Content-Type": "application/json", "x-goog-api-key": key}, method="POST")
            try:
                with urllib.request.urlopen(request, timeout=20) as response:
                    self._send_json(json.load(response))
            except urllib.error.HTTPError as error:
                self._send_json({"error": "AI service request failed"}, error.code)
            except Exception:
                self._send_json({"error": "AI service is temporarily unavailable"}, 502)
            return
        if self.path == "/api/logout":
            cookie = SimpleCookie(self.headers.get("Cookie", ""))
            if "focuspeak_session" in cookie:
                sid = cookie["focuspeak_session"].value
                if HOSTED:
                    self._auth_request("logout?scope=local", data={}, token=sid)
                else:
                    session = SESSIONS.pop(sid, None)
                    if session and session.get("token"):
                        self._auth_request("logout?scope=local", data={}, token=session["token"])
            secure = "; Secure" if HOSTED or os.environ.get("FOCUSPEAK_SECURE_COOKIE") == "1" else ""
            self._send_json({"success": True}, cookie="focuspeak_session=; Path=/; HttpOnly; SameSite=Strict; Max-Age=0" + secure)
            return
        if self.path not in ("/api/login", "/api/signup", "/api/media"):
            self.send_error(404)
            return
        session = None
        if self.path == "/api/media":
            session = self._require_admin()
            if not session:
                return
        try:
            body = self._body()
        except (ValueError, UnicodeError):
            self._send_json({"error": "Invalid request body"}, 400)
            return
        if self.path in ("/api/login", "/api/signup"):
            now = time.time()
            address = self.client_address[0]
            attempts = [t for t in LOGIN_ATTEMPTS.get(address, []) if now - t < 300]
            LOGIN_ATTEMPTS[address] = attempts
            if len(attempts) >= 10:
                self._send_json({"error": "Too many login attempts. Try again in five minutes."}, 429)
                return
            attempts.append(now)
            if not isinstance(body.get("email"), str) or not isinstance(body.get("password"), str):
                self._send_json({"error": "Email and password required"}, 400)
                return
            if self.path == "/api/signup":
                name = body.get("name")
                if (not isinstance(name, str) or not 1 <= len(name.strip()) <= 80
                        or not 8 <= len(body["password"]) <= 1024
                        or "@" not in body["email"] or len(body["email"]) > 254):
                    self._send_json({"error": "Enter your name, a valid email and a password of at least 8 characters."}, 400)
                    return
                email = body["email"].strip().casefold()
                host = self.headers.get("X-Forwarded-Host", self.headers.get("Host", f"localhost:{PORT}")) if HOSTED else self.headers.get("Host", f"localhost:{PORT}")
                scheme = "https" if HOSTED else "http"
                redirect = f"{scheme}://{host}/"
                result = self._auth_request(
                    "signup?" + urlencode({"redirect_to": redirect}),
                    {"email": email, "password": body["password"], "data": {"name": name.strip()}},
                )
                if self._send_auth_error(result):
                    return
                if not result or not (result.get("id") or result.get("user", {}).get("id")):
                    self._send_json({"error": "Unable to register with Supabase. Check your details or log in if you already registered."}, 400)
                    return
                if not result.get("access_token"):
                    login_res = self._auth_request("token?grant_type=password", {"email": email, "password": body["password"]})
                    if login_res and login_res.get("access_token"):
                        result = login_res
                    else:
                        self._send_json({"success": True, "confirmation_required": True})
                        return
            else:
                email = body["email"].strip().casefold()
                if len(body["password"]) > 1024:
                    self._send_json({"error": "Invalid login details"}, 400)
                    return
                result = self._auth_request("token?grant_type=password", {"email": email, "password": body["password"]})
            if self._send_auth_error(result):
                return
            if not result or not result.get("access_token"):
                self._send_json({"error": "Unable to sign in. Check your email and password."}, 401)
                return
            LOGIN_ATTEMPTS.pop(address, None)
            for expired in [key for key, value in SESSIONS.items() if value["expires"] <= time.time()]:
                SESSIONS.pop(expired, None)
            sid = result["access_token"] if HOSTED else secrets.token_urlsafe(32)
            lifetime = min(int(result.get("expires_in", 3600)), 3600)
            if not HOSTED:
                SESSIONS[sid] = {"token": result["access_token"], "expires": time.time() + lifetime}
            secure = "; Secure" if HOSTED or os.environ.get("FOCUSPEAK_SECURE_COOKIE") == "1" else ""
            self._send_json({"success": True}, cookie=f"focuspeak_session={sid}; Path=/; HttpOnly; SameSite=Strict; Max-Age={lifetime}" + secure)
            return
        if (not all(isinstance(body.get(k), str) and 0 < len(body[k]) <= 2048 for k in ("title", "url", "type"))
                or body["type"] not in ("audio", "video") or (urlsplit(body["url"]).scheme != "https" and body["url"] != "/media/adhd-focus-lofi.mp3")):
            self._send_json({"error": "A title, HTTPS media URL and audio/video type are required"}, 400)
            return
        item = {k: body[k] for k in ("title", "url", "type", "category") if k in body}
        if item["type"] == "video":
            parsed = urlsplit(item["url"])
            host = parsed.hostname or ""
            if host in ("youtube.com", "www.youtube.com", "m.youtube.com", "youtube-nocookie.com", "www.youtube-nocookie.com", "youtu.be"):
                from urllib.parse import parse_qs
                parts = parsed.path.strip("/").split("/")
                video_id = parts[0] if host == "youtu.be" and len(parts) == 1 else parts[1] if len(parts) == 2 and parts[0] in ("embed", "shorts", "live") else parse_qs(parsed.query).get("v", [""])[0]
                valid = re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id or "")
            else:
                valid = re.search(r"\.(mp4|webm|ogv|ogg|mov)$", parsed.path, re.I)
            if not host or not valid:
                self._send_json({"error": "Use a valid YouTube video URL or a direct MP4, WebM or Ogg video URL."}, 400)
                return
        res, code = supabase_request("media", method="POST", data=item, token=session["token"])
        # Never turn database authorization failures into successful local writes.
        if code >= 400:
            self._send_json({"error": "Database write failed"}, code)
            return
        new_item = res[0] if isinstance(res, list) and res else res
        items = get_local_media()
        items.insert(0, new_item)
        save_local_media(items)
        self._send_json(new_item, 201)

    def do_DELETE(self):
        if not self._same_origin():
            self._send_json({"error": "Cross-origin request denied"}, 403)
            return
        session = self._require_admin()
        if not session:
            return
        item_id = self.path.removeprefix("/api/media/")
        if not self.path.startswith("/api/media/") or not item_id.isdigit():
            self.send_error(404)
            return
        _, code = supabase_request(f"media?id=eq.{item_id}", method="DELETE", token=session["token"])
        if code >= 400:
            self._send_json({"error": "Database delete failed"}, code)
            return
        save_local_media([i for i in get_local_media() if str(i.get("id")) != item_id])
        self._send_json({"success": True, "deleted_id": item_id})

    def _send_json(self, data, status=200, cookie=None):
        payload = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(payload)

def main():
    socketserver.ThreadingTCPServer.allow_reuse_address = os.name != "nt"
    with socketserver.ThreadingTCPServer(("", PORT), FocuspeakHandler) as httpd:
        url = f"http://localhost:{PORT}"
        print(f"[Focuspeak] Website running at: {url}")
        print(f"[Focuspeak] Admin Portal running at: {url}/admin")
        project_ref = (urlsplit(SUPABASE_URL).hostname or "").split(".")[0] or "supabase"
        print(f"[Focuspeak] Connected to Supabase Project: {project_ref}")
        print("[Focuspeak] Press Ctrl+C to stop the server.")
        try:
            webbrowser.open(url)
        except Exception:
            pass
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n[Focuspeak] Server stopped.")

if __name__ == "__main__":
    main()
