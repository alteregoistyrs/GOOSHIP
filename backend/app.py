import os, secrets
from functools import wraps
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from database import db, init_db, close_db

app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app, origins=os.environ.get("ALLOWED_ORIGINS", "*").split(","))
app.teardown_appcontext(close_db)
init_db()

def me():
    t = request.headers.get("Authorization", "")
    return db().execute("SELECT * FROM users WHERE token=?", (t,)).fetchone() if t else None

def auth(f):
    @wraps(f)
    def w(*a, **k):
        u = me()
        if not u: return jsonify(error="Login karo"), 401
        return f(u, *a, **k)
    return w

def uid(name):
    r = db().execute("SELECT id FROM users WHERE name=?", (name,)).fetchone()
    return r["id"] if r else None

def body(): return request.get_json(silent=True) or {}

@app.get("/")
def index(): return app.send_static_file("index.html")

@app.post("/api/login")
def login():
    d = body()
    name, pw = str(d.get("name", "")).strip()[:20], str(d.get("password", ""))
    if not name or len(pw) < 4: return jsonify(error="Username + 4+ char password chahiye"), 400
    c = db(); u = c.execute("SELECT * FROM users WHERE name=?", (name,)).fetchone()
    if u is None:
        c.execute("INSERT INTO users(name,avatar,pw,token) VALUES(?,?,?,?)",
                  (name, str(d.get("avatar", "🥷"))[:4], generate_password_hash(pw), secrets.token_hex(24)))
        c.commit(); u = c.execute("SELECT * FROM users WHERE name=?", (name,)).fetchone()
    elif not check_password_hash(u["pw"], pw): return jsonify(error="Galat password"), 401
    return jsonify(token=u["token"], bio=u["bio"], xp=u["xp"])

@app.route("/api/me", methods=["GET", "PUT"])
@auth
def profile(u):
    if request.method == "PUT":
        db().execute("UPDATE users SET bio=? WHERE id=?", (str(body().get("bio", ""))[:150], u["id"])); db().commit()
        return jsonify(ok=1)
    return jsonify(name=u["name"], avatar=u["avatar"], bio=u["bio"], xp=u["xp"])

@app.get("/api/posts")
def posts():
    r = db().execute("SELECT p.id,u.name u,u.avatar a,p.text t,p.likes l FROM posts p JOIN users u ON u.id=p.uid ORDER BY p.id DESC LIMIT 50").fetchall()
    return jsonify([dict(x) for x in r])

@app.post("/api/posts")
@auth
def new_post(u):
    t = str(body().get("text", "")).strip()[:280]
    if not t: return jsonify(error="Empty"), 400
    db().execute("INSERT INTO posts(uid,text) VALUES(?,?)", (u["id"], t))
    db().execute("UPDATE users SET xp=xp+5 WHERE id=?", (u["id"],)); db().commit()
    return jsonify(ok=1)

@app.post("/api/posts/<int:pid>/like")
@auth
def like(u, pid):
    c = db()
    if not c.execute("SELECT 1 FROM likes WHERE uid=? AND pid=?", (u["id"], pid)).fetchone():
        c.execute("INSERT INTO likes VALUES(?,?)", (u["id"], pid))
        c.execute("UPDATE posts SET likes=likes+1 WHERE id=?", (pid,)); c.commit()
    return jsonify(ok=1)

@app.get("/api/leaderboard")
def board():
    r = db().execute("SELECT name,avatar,xp FROM users ORDER BY xp DESC LIMIT 20").fetchall()
    return jsonify([dict(x) for x in r])

@app.post("/api/xp")
@auth
def add_xp(u):
    try: n = max(0, min(int(body().get("n", 0)), 50))  # demo: client-reported, capped
    except (TypeError, ValueError): n = 0
    db().execute("UPDATE users SET xp=xp+? WHERE id=?", (n, u["id"])); db().commit()
    return jsonify(ok=1)

@app.get("/api/friends")
@auth
def friends(u):
    c, i = db(), u["id"]
    q = lambda s, p: [x["name"] for x in c.execute(s, p).fetchall()]
    return jsonify(
        friends=q("SELECT u.name FROM users u JOIN friends f ON ((f.a=? AND f.b=u.id) OR (f.b=? AND f.a=u.id)) WHERE f.status='ok'", (i, i)),
        pending=q("SELECT u.name FROM users u JOIN friends f ON f.a=u.id WHERE f.b=? AND f.status='wait'", (i,)),
        sent=q("SELECT u.name FROM users u JOIN friends f ON f.b=u.id WHERE f.a=? AND f.status='wait'", (i,)))

@app.post("/api/friends/request")
@auth
def f_req(u):
    o = uid(body().get("name", ""))
    if o and o != u["id"]:
        db().execute("INSERT OR IGNORE INTO friends VALUES(?,?,'wait')", (u["id"], o)); db().commit()
    return jsonify(ok=1)

@app.post("/api/friends/accept")
@auth
def f_acc(u):
    o = uid(body().get("name", ""))
    db().execute("UPDATE friends SET status='ok' WHERE a=? AND b=? AND status='wait'", (o, u["id"]))
    db().execute("UPDATE users SET xp=xp+10 WHERE id=?", (u["id"],)); db().commit()
    return jsonify(ok=1)

@app.post("/api/challenges")
@auth
def challenge(u):
    d = body(); o = uid(d.get("name", ""))
    if not o: return jsonify(error="User nahi mila"), 404
    db().execute("INSERT INTO challenges(frm,too,quiz) VALUES(?,?,?)", (u["id"], o, str(d.get("quiz", "anime"))[:20])); db().commit()
    return jsonify(ok=1)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
