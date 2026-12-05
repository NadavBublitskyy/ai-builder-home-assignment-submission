import os
import re
from hmac import compare_digest, digest
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, send_file, send_from_directory, session, url_for
from markdown_it import MarkdownIt
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent
REVIEW_SECRET = os.environ["REVIEW_SECRET"].encode()
LINK_KEY = digest(REVIEW_SECRET, b"submission-review-link", "sha256").hex()
app = Flask(__name__)
app.config.update(
    SECRET_KEY=digest(REVIEW_SECRET, b"submission-session-signing", "sha256"),
    SESSION_COOKIE_NAME="submission_review",
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=bool(os.getenv("RENDER")),
    SESSION_COOKIE_SAMESITE="Lax",
    MAX_CONTENT_LENGTH=1024,
)
FILES = {
    "video": ("dashboard-walkthrough.mp4", "video/mp4"),
    "findings": ("data-findings.pdf", "application/pdf"),
    "conversations": ("ai-conversations.md", "text/plain"),
}
PUBLIC_ROUTES = {"health", "access", "static"}
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")
CHAT_ITEM = re.compile(r"^@(chat|me|ai|html)\b\s*(.*)$")


@app.before_request
def protect_materials():
    if request.endpoint not in PUBLIC_ROUTES and not session.get("reviewer"):
        if request.endpoint in {"index", "watch", "findings", "conversations"}:
            return redirect(url_for("access"))
        abort(404)


@app.after_request
def review_headers(response):
    response.headers["Cache-Control"] = "private, no-store"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-Robots-Tag"] = "noindex, nofollow"
    response.headers["X-Content-Type-Options"] = "nosniff"
    if request.endpoint == "conversation_artifact":
        response.headers["Content-Security-Policy"] = (
            "sandbox allow-scripts; default-src 'none'; script-src 'unsafe-inline'; "
            "style-src 'unsafe-inline' https://fonts.googleapis.com; "
            "font-src https://fonts.gstatic.com; img-src data:; "
            "frame-ancestors 'self'; base-uri 'none'; form-action 'none'"
        )
    else:
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; object-src 'none'; base-uri 'none'; "
            "frame-ancestors 'self'; form-action 'none'"
        )
    return response


@app.get("/health")
def health():
    return "ok"


@app.route("/access", methods=["GET", "POST"])
def access():
    if request.method == "POST":
        token = request.get_data() if request.mimetype == "application/octet-stream" else b""
        if not compare_digest(token, LINK_KEY.encode()):
            abort(403)
        session["reviewer"] = True
        return "", 204
    return render_template("review.html", page="access")


@app.get("/")
def index():
    return render_template("review.html", page="home")


@app.get("/recording")
def watch():
    return render_template("review.html", page="recording")


@app.get("/findings")
def findings():
    return render_template("review.html", page="findings")


@app.get("/conversations")
def conversations():
    raw = (ROOT / FILES["conversations"][0]).read_text(encoding="utf-8")
    transcript = raw.removeprefix("````ai-chat\n").removesuffix("````\n")
    items = []
    for line in transcript.splitlines():
        match = CHAT_ITEM.match(line)
        if match:
            kind, value = match.groups()
            items.append((kind, [part.strip() for part in value.split("|")], []))
        elif items:
            items[-1][2].append(line)

    chat = []
    tool = "AI"
    for kind, args, lines in items:
        if kind == "chat":
            title, tool, *_ = args + ["AI"]
            tool = tool or "AI"
            chat.append({"title": title, "tool": tool})
            continue
        text = "\n".join(lines).strip()
        item = {
            "author": "Me" if kind == "me" else tool,
            "is_me": kind == "me",
            "raw": text,
            "body": Markup(MARKDOWN.render(text)) if text else "",
        }
        if kind == "html":
            name, title, height, *_ = args + ["", "", ""]
            item["artifact"] = name
            item["caption"] = title or name
            item["height"] = int(height) if height.isdecimal() else 4000
        chat.append(item)
    return render_template("review.html", page="conversations", chat=chat)


@app.get("/conversation-artifacts/<name>")
def conversation_artifact(name):
    if not name.endswith(".html"):
        abort(404)
    return send_from_directory(ROOT / "conversation-artifacts", name, mimetype="text/html")


@app.get("/files/<kind>")
def material(kind):
    file_info = FILES.get(kind)
    if file_info is None:
        abort(404)
    name, mime_type = file_info
    return send_file(
        ROOT / name,
        mimetype=mime_type,
        as_attachment="download" in request.args or kind == "conversations",
        conditional=True,
    )
