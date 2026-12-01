import os, json
from flask import Flask, send_from_directory, jsonify, Response, redirect, request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
app = Flask(__name__, static_folder=None)

from ultima_ai import bp as ultima_ai_bp
app.register_blueprint(ultima_ai_bp)

from update_matrix import bp as update_matrix_bp
app.register_blueprint(update_matrix_bp)

@app.after_request
def inject_aurealis_vision(response):
    if response.mimetype == "text/html" and response.direct_passthrough is False:
        try:
            html = response.get_data(as_text=True)
            if "aurealis-vision.js" not in html and "</body>" in html:
                html = html.replace("</body>", '<script defer src="https://astralis-game-engine.onrender.com/aurealis-vision.js"></script></body>', 1)
                response.set_data(html)
        except (UnicodeDecodeError, RuntimeError):
            pass
    return response

@app.after_request
def security_headers(response):
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
    response.headers.setdefault("Cache-Control", "no-store" if response.mimetype == "application/json" else "public, max-age=300")
    return response

@app.get("/")
def home():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    nav = """
    <a href="/ultima-ai/" style="display:inline-block;margin-left:10px;padding:8px 12px;border:1px solid #e4c477;border-radius:9px;color:#e4c477;text-decoration:none;letter-spacing:.04em;font-size:12px">ULTIMA AI ↗</a>\n    <a href="/ideas/" style="display:inline-block;margin-left:10px;padding:8px 12px;border:1px solid #65dce0;border-radius:9px;color:#65dce0;text-decoration:none;letter-spacing:.04em;font-size:12px">IDEENBIBLIOTHEK ↗</a>\n    <a href="https://ate-rea-characterverse.onrender.com/creator.html" style="display:inline-block;margin-left:10px;padding:8px 12px;border:1px solid #65dce0;border-radius:9px;color:#65dce0;text-decoration:none;letter-spacing:.04em;font-size:12px">AI CHARACTER CREATOR ↗</a>\n    <a href="https://aurealis-omnia.onrender.com/" style="display:inline-block;margin-left:10px;padding:8px 12px;border:1px solid #e4c477;border-radius:9px;color:#e4c477;text-decoration:none;letter-spacing:.04em;font-size:12px">AUREALIS OMNIA ↗</a>
    <a href="/cosmican/" style="display:inline-block;margin-left:18px;padding:8px 12px;border:1px solid #65dce0;border-radius:9px;color:#65dce0;text-decoration:none;letter-spacing:.04em;font-size:12px">COSMICAN LUX SYNDICATE ↗</a>
    <a href="https://ultima-membership-api.onrender.com/portal" style="display:inline-block;margin-left:10px;padding:8px 12px;border:1px solid #e4c477;border-radius:9px;color:#e4c477;text-decoration:none;letter-spacing:.04em;font-size:12px">ULTIMA KONTO & WEBSITE-STUDIO ↗</a>
    <a href="/unify/" style="display:inline-block;margin-left:10px;padding:8px 12px;border:1px solid #65dce0;border-radius:9px;color:#65dce0;text-decoration:none;letter-spacing:.04em;font-size:12px">ULTIMA UNIFY · APP ↗</a>\n    <a href="/merge/" style="display:inline-block;margin-left:10px;padding:8px 12px;border:1px solid #e4c477;border-radius:9px;color:#e4c477;text-decoration:none;letter-spacing:.04em;font-size:12px">ULTIMA UNITY · MERGE HUB ↗</a>
    <a href="/supermax/" style="display:inline-block;margin-left:10px;padding:8px 12px;border:1px solid #e4c477;border-radius:9px;color:#e4c477;text-decoration:none;letter-spacing:.04em;font-size:12px">SUPERMAX · CONTROL TOWER ↗</a>
    <a href="/update-matrix/" style="display:inline-block;margin-left:10px;padding:8px 12px;border:1px solid #65dce0;border-radius:9px;color:#65dce0;text-decoration:none;letter-spacing:.04em;font-size:12px">UPDATE MATRIX · SHORTCUT AI ↗</a>
    """
    html = html.replace("</header>", nav + "</header>", 1)
    section = """
    <section style="margin:18px 0;padding:18px;border:1px solid #65dce055;border-radius:15px;background:#101d2d">
      <div style="color:#65dce0;font-size:11px;letter-spacing:.18em">COMMUNITY · NEU IM NETZWERK</div>
      <h2 style="margin:8px 0">Cosmican Lux Syndicate</h2>
      <p style="color:#9caac0">Das neue Blog- und Beitragsarchiv mit manuellem Import aus der privaten Facebook-Gruppe.</p>
      <a href="/cosmican/" style="display:inline-block;padding:10px 14px;border-radius:8px;background:#e4c477;color:#111827;text-decoration:none;font-weight:700">Blog öffnen ↗</a>
    </section>
    """
    html = html.replace('<h2>Projektübersicht</h2>', section + '<h2>Projektübersicht</h2>', 1)
    html = html.replace("</main>", "\n    <section id=\"ultima-community-sites\" style=\"margin:18px 0;padding:20px;border:1px solid #65dce055;border-radius:15px;background:#101d2d\">\n      <div style=\"color:#65dce0;font-size:11px;letter-spacing:.18em\">ULTIMA COMMUNITY · PUBLIC DIRECTORY</div>\n      <h2 style=\"margin:8px 0\">Websites aus dem Netzwerk</h2>\n      <p style=\"color:#9caac0\">Entdecke öffentliche Projekte von Mitgliedern. Registrierte Nutzer können ihre eigenen Websites eintragen, bearbeiten und veröffentlichen.</p>\n      <div id=\"ultima-community-projects\" style=\"display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px\"><p style=\"color:#9caac0\">Öffentliche Websites werden geladen …</p></div>\n      <a href=\"https://ultima-membership-api.onrender.com/portal\" style=\"display:inline-block;margin-top:14px;padding:10px 14px;border-radius:8px;background:#e4c477;color:#111827;text-decoration:none;font-weight:700\">Website eintragen / Profil öffnen ↗</a>\n    </section>\n" + "</main>", 1)
    html = html.replace("</body>", """<script>
(async()=>{const root=document.getElementById('ultima-community-projects');if(!root)return;try{const r=await fetch('https://ultima-membership-api.onrender.com/api/global/public-projects');const d=await r.json();root.innerHTML=(d.projects||[]).map(p=>'<article style="padding:14px;border:1px solid #334761;border-radius:12px;background:#0b1524"><b>'+String(p.name).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))+'</b><p style="color:#9caac0">'+String(p.description||'').replace(/[&<>"']/g,'')+'</p><small>'+String(p.category||'Website')+'</small><p><a rel="noopener noreferrer" target="_blank" href="'+p.url+'">Website öffnen ↗</a></p></article>').join('')||'<p style="color:#9caac0">Noch keine öffentlichen Websites.</p>'}catch(e){root.textContent='Das öffentliche Verzeichnis ist gerade nicht erreichbar.'}})();
</script></body>""", 1)
    return Response(html, mimetype="text/html")

@app.get("/update-matrix/")
def update_matrix_home():
    return send_from_directory(ROOT / "update-matrix", "index.html")

@app.get("/update-matrix/<path:filename>")
def update_matrix_assets(filename):
    return send_from_directory(ROOT / "update-matrix", filename)

@app.get("/supermax/")
def supermax_home():
    return send_from_directory(ROOT / "supermax", "index.html")

@app.get("/supermax/<path:filename>")
def supermax_assets(filename):
    return send_from_directory(ROOT / "supermax", filename)

@app.get("/merge/")
def merge_home():
    return send_from_directory(ROOT / "merge", "index.html")

@app.get("/merge/<path:filename>")
def merge_assets(filename):
    return send_from_directory(ROOT / "merge", filename)

@app.get("/unify/")
def unify_home():
    return send_from_directory(ROOT / "unify", "index.html")

@app.get("/unify/<path:filename>")
def unify_assets(filename):
    return send_from_directory(ROOT / "unify", filename)

@app.get("/account/")
def account_home():
    return redirect("https://ultima-membership-api.onrender.com/portal", code=302)

@app.get("/admin/")
def admin_home():
    return send_from_directory(ROOT / "admin", "index.html")

@app.get("/ai-studios/")
def ai_studios_home():
    return send_from_directory(ROOT / "ai-studios", "index.html")

@app.get("/cosmican/")
def cosmican_home():
    return send_from_directory(ROOT / "cosmican", "index.html")

@app.get("/cosmican/<path:filename>")
def cosmican_assets(filename):
    return send_from_directory(ROOT / "cosmican", filename)

@app.get("/profile-system")
def profile_system_info():
    return jsonify(
        status="enabled",
        service="ULTIMA Central Identity",
        note="Central ULTIMA identity and user-owned website registry are enabled on the membership API. Existing site-scoped member accounts remain separate until each site adopts the global identity widget."
    ), 202

@app.get("/autokrypt/")
def autokrypt_home():
    return send_from_directory(ROOT / "autokrypt", "index.html")

@app.get("/autokrypt/<path:filename>")
def autokrypt_assets(filename):
    return send_from_directory(ROOT / "autokrypt", filename)

@app.get("/data/<path:filename>")
def project_data(filename):
    return send_from_directory(ROOT / "data", filename)

@app.get("/manifest.webmanifest")
def manifest():
    return send_from_directory(ROOT, "manifest.webmanifest")

@app.get("/sw.js")
def service_worker():
    response = send_from_directory(ROOT, "sw.js")
    response.headers["Service-Worker-Allowed"] = "/"
    response.headers["Cache-Control"] = "no-cache"
    return response

@app.get("/icon.svg")
def icon():
    return send_from_directory(ROOT, "icon.svg")

@app.get("/ideas/")
def ideas_home():
    return send_from_directory(ROOT / "ideas", "index.html")

@app.get("/ideas/<path:filename>")
def ideas_assets(filename):
    return send_from_directory(ROOT / "ideas", filename)

@app.get("/updates/")
def updates_home():
    return send_from_directory(ROOT / "updates", "index.html")

@app.get("/updates/<path:filename>")
def updates_assets(filename):
    return send_from_directory(ROOT / "updates", filename)

@app.get("/health")
def health():
    return jsonify(status="ok", service="ultima-central", mode="portfolio-launcher", cosmican="available", identity="global-identity-api", website_registry="public", admin="separate-secure-control-center"), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "10000")))


# Railway-only landing page override. Render's main branch remains unchanged.
@app.before_request
def railway_landing_override():
    if request.path == "/":
        return send_from_directory(ROOT, "railway-home.html")

@app.get("/workspace/")
def railway_original_workspace():
    return send_from_directory(ROOT, "index.html")

@app.get("/ultima-logo.svg")
def railway_ultima_logo():
    return send_from_directory(ROOT, "ultima-logo.svg", mimetype="image/svg+xml")

@app.get("/api/railway-project-registry")
def railway_project_registry():
    source = ROOT / "data" / "project_registry.json"
    if not source.exists():
        return jsonify({"projects": [], "source": "inventory unavailable"})
    data = json.loads(source.read_text(encoding="utf-8"))
    grouped = {}
    for workspace in data.get("render", {}).get("distinct_workspaces", []):
        for item in workspace.get("projects", []):
            repo = (item.get("repository") or "").strip()
            if not repo:
                continue
            key = repo.lower().replace("https://github.com/", "").rstrip("/")
            entry = grouped.setdefault(key, {
                "repository": repo,
                "name": repo.split("/", 1)[-1],
                "deployments": []
            })
            deployment = {"name": item.get("name") or "", "url": item.get("url") or ""}
            if deployment["url"] and deployment not in entry["deployments"]:
                entry["deployments"].append(deployment)
            for sub in item.get("subapps", []):
                subdeployment = {"name": sub.get("name") or "Unterseite", "url": sub.get("url") or ""}
                if subdeployment["url"] and subdeployment not in entry["deployments"]:
                    entry["deployments"].append(subdeployment)
    def category(entry):
        value = (entry["name"] + " " + entry["repository"]).lower()
        if any(x in value for x in ["shop", "bullrun", "sneaker", "parfum", "lyca", "drop-shift", "drop-shipping", "rea.signature"]):
            return "Shops & Commerce"
        if any(x in value for x in ["ate-rea", "novatube", "creative", "characterverse", "signature", "cosmican"]):
            return "Medien & Kreativ"
        if any(x in value for x in ["trading", "krypto", "aurealis", "omega", "autokrypt", "investment"]):
            return "Finanzen"
        if any(x in value for x in ["lichtkrieger", "the-lord", "unify", "community", "membership"]):
            return "Community & Apps"
        if any(x in value for x in ["ionos", "quantum", "neuroforge", "quanten", "ai-", "ultraki", "note-ki", "shield"]):
            return "KI & Forschung"
        return "Community & Apps"
    # Only expose verified Railway destinations here. Render URLs from the
    # source inventory are deliberately not passed to the Railway app launcher.
    # Only services with a verified successful Railway deployment receive a launch URL.
    # Excluded brands and legacy repositories are intentionally not duplicated in this portal.
    excluded_repositories = {
        "ariandomimate-blip/aktiv-lyca",
        "ariandomimate-blip/rothshild-order",
        "ariandomimate-blip/sneaker",
        "ariandomimate-blip/webshop.parfum",
        "gaussa72-boop/bullrun.apparel",
        "gaussa72-boop/ionos-7",
        "gaussa72-boop/ki-game-mod",
        "gaussa72-boop/ultraki.ai",
        "gaussa72-boop/ultra-ki-v2",
        "gaussa72-boop/quantum.k",
        "gaussa72-boop/ionos-8",
        "gaussa72-boop/ipad-app.ionos-7",
    }
    railway_targets = {
        "ariandomimate-blip/drop-shipping": {"url": "https://drop-shipping-production.up.railway.app/", "service": "drop-shipping", "status": "SUCCESS"},
        "gaussa72-boop/quantum.ki.ultra.pro.v2": {"url": "https://quantum-ki-ultra-pro-v2-production.up.railway.app/", "service": "Quantum KI Ultra Pro V2", "status": "SUCCESS"},
        "gaussa72-boop/quantum.ai.": {"url": "https://quantum-ai-production-e93088cc.up.railway.app/", "service": "Quantum AI", "status": "SUCCESS"},
        "gaussa72-boop/quantum-ki-cat.chat.": {"url": "https://quantum-ki-cat-chat-production.up.railway.app/", "service": "Quantum KI Cat Chat", "status": "SUCCESS"},
        "gaussa72-boop/ai-quantumlight": {"url": "https://ai-quantumlight-production.up.railway.app/", "service": "AI Quantumlight", "status": "SUCCESS"},
        "gaussa72-boop/quantenformel": {"url": "https://quantenformel-production.up.railway.app/", "service": "Quantenformel", "status": "SUCCESS"},
        "gaussa72-boop/quantum_singularity": {"url": "https://quantum-singularity-production.up.railway.app/", "service": "Quantum Singularity", "status": "SUCCESS"},
        "gaussa72-boop/ionos-ki": {"url": "https://ionos-ki-production.up.railway.app/", "service": "IONOS KI", "status": "SUCCESS"},
        "gaussa72-boop/galactic-ai-v3": {"url": "https://galactic-ai-v3-production.up.railway.app/", "service": "Galactic AI V3", "status": "SUCCESS"},
        "gaussa72-boop/quantum.mirror.wonderland": {"url": "https://quantum-mirror-wonderland-production.up.railway.app/", "service": "Quantum Mirror Wonderland", "status": "SUCCESS"},
        "gaussa72-boop/ate-rea-characterverse": {"url": "https://ate-rea-characterverse-production.up.railway.app/", "service": "Ate Rea Characterverse", "status": "SUCCESS"},
        "gaussa72-boop/ate-rea-verm-chtnis": {"url": "https://ate-rea-vermachtnis-production.up.railway.app/", "service": "Ate Rea Vermächtnis", "status": "SUCCESS"},
        "gaussa72-boop/note-ki": {"url": "https://note-ki-production.up.railway.app/", "service": "Note KI", "status": "SUCCESS"},
        "gaussa72-boop/quantum-mirror-dark-wonderland": {"url": "https://quantum-mirror-dark-mirror-production.up.railway.app/", "service": "Quantum Mirror Dark Mirror", "status": "SUCCESS"},
        "gaussa72-boop/neuroforge": {"url": "https://neuroforge-systems-production.up.railway.app/", "service": "Neuroforge Systems", "status": "SUCCESS"},
        "gaussa72-boop/lichtkrieger": {"url": "https://lichtkrieger-production.up.railway.app/", "service": "Lichtkrieger", "status": "SUCCESS"},
        "gaussa72-boop/omega.aurealis": {"url": "https://omega-aurealis-production.up.railway.app/", "service": "Omega Aurealis", "status": "SUCCESS"},
        "gaussa72-boop/novatube": {"url": "https://novatube-production.up.railway.app/", "service": "NovaTube", "status": "SUCCESS"},
        "gaussa72-boop/aurelis-creative-ai-studio": {"url": "https://aurealis-creative-ai-studio-production.up.railway.app/", "service": "Aurealis Creative AI Studio", "status": "SUCCESS"},
        "ariandomimate-blip/autokrypt-b-rse": {"url": "https://autokrypt-borse-production.up.railway.app/", "service": "Autokrypt Börse", "status": "SUCCESS"},
        "gaussa72-boop/aurealis-shopping-ai": {"url": "https://aurealis-shopping-ai-production.up.railway.app/", "service": "Aurealis Shopping AI", "status": "SUCCESS"},
        "gaussa72-boop/aurealis-creative-ai": {"url": "https://aurealis-omnia-production.up.railway.app/", "service": "Aurealis Omnia", "status": "SUCCESS"},
        "gaussa72-boop/ultra_ki_merge": {"url": "https://aurealis-omnia-alliance-dashboard-production.up.railway.app/", "service": "Aurealis Omnia Alliance Dashboard", "status": "SUCCESS"},
        "gaussa72-boop/rea.signature": {"url": "https://rea-signature-store-production.up.railway.app/", "service": "Rea Signature Store", "status": "SUCCESS"},
        "gaussa72-boop/quantum-shield": {"url": None, "service": "ULTIMA Membership API", "status": "WAITING_FOR_DATABASE", "reason": "Benötigt eine geprüfte PostgreSQL-Verbindung und SECRET_KEY; vorhandene Render-Datenbanken wurden nicht verändert."},
    }
    projects = []
    for key, entry in grouped.items():
        # ULTIMA Central is the portal itself, not a second app entry.
        if key == "gaussa72-boop/unify-app" or key in excluded_repositories:
            continue
        entry["category"] = category(entry)
        target = railway_targets.get(key)
        entry["railway_url"] = target["url"] if target else None
        entry["railway_service"] = target["service"] if target else None
        entry["railway_status"] = target["status"] if target else "NOT_DEPLOYED"
        entry["railway_reason"] = target.get("reason") if target else None
        entry["deployments"] = ([{
            "name": target["service"],
            "url": target["url"],
            "status": target["status"],
            "platform": "Railway"
        }] if target and target.get("url") else [])
        projects.append(entry)
    projects.sort(key=lambda p: (p["category"], p["name"].lower()))
    return jsonify({"projects": projects, "unique_repositories": len(projects), "source": "project_registry.json", "link_policy": "Railway URLs only; non-migrated projects have no external launch link"})
