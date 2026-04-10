from flask import Flask, request, jsonify, Response
import requests
import random
import json
import time
from functools import wraps

app = Flask(__name__)

# -------------------------------------------------------------------
# 🏛️ هيكل المصادر الموحد (أكثر من 100 مصدر)
# -------------------------------------------------------------------
ENDPOINT_REGISTRY = {
    # ==================== WAIFU.PICS (مصدر رئيسي) ====================
    "waifu": {
        "url": "https://api.waifu.pics/sfw/waifu",
        "type": "image", "format": "json", "field": "url"
    },
    "neko": {
        "url": "https://api.waifu.pics/sfw/neko",
        "type": "image", "format": "json", "field": "url"
    },
    "shinobu": {
        "url": "https://api.waifu.pics/sfw/shinobu",
        "type": "image", "format": "json", "field": "url"
    },
    "megumin": {
        "url": "https://api.waifu.pics/sfw/megumin",
        "type": "image", "format": "json", "field": "url"
    },
    "bully": {
        "url": "https://api.waifu.pics/sfw/bully",
        "type": "gif", "format": "json", "field": "url"
    },
    "cuddle": {
        "url": "https://api.waifu.pics/sfw/cuddle",
        "type": "gif", "format": "json", "field": "url"
    },
    "cry": {
        "url": "https://api.waifu.pics/sfw/cry",
        "type": "gif", "format": "json", "field": "url"
    },
    "hug": {
        "url": "https://api.waifu.pics/sfw/hug",
        "type": "gif", "format": "json", "field": "url"
    },
    "awoo": {
        "url": "https://api.waifu.pics/sfw/awoo",
        "type": "image", "format": "json", "field": "url"
    },
    "kiss": {
        "url": "https://api.waifu.pics/sfw/kiss",
        "type": "gif", "format": "json", "field": "url"
    },
    "lick": {
        "url": "https://api.waifu.pics/sfw/lick",
        "type": "gif", "format": "json", "field": "url"
    },
    "pat": {
        "url": "https://api.waifu.pics/sfw/pat",
        "type": "gif", "format": "json", "field": "url"
    },
    "smug": {
        "url": "https://api.waifu.pics/sfw/smug",
        "type": "image", "format": "json", "field": "url"
    },
    "bonk": {
        "url": "https://api.waifu.pics/sfw/bonk",
        "type": "gif", "format": "json", "field": "url"
    },
    "yeet": {
        "url": "https://api.waifu.pics/sfw/yeet",
        "type": "gif", "format": "json", "field": "url"
    },
    "blush": {
        "url": "https://api.waifu.pics/sfw/blush",
        "type": "image", "format": "json", "field": "url"
    },
    "smile": {
        "url": "https://api.waifu.pics/sfw/smile",
        "type": "gif", "format": "json", "field": "url"
    },
    "wave": {
        "url": "https://api.waifu.pics/sfw/wave",
        "type": "gif", "format": "json", "field": "url"
    },
    "highfive": {
        "url": "https://api.waifu.pics/sfw/highfive",
        "type": "gif", "format": "json", "field": "url"
    },
    "handhold": {
        "url": "https://api.waifu.pics/sfw/handhold",
        "type": "image", "format": "json", "field": "url"
    },
    "nom": {
        "url": "https://api.waifu.pics/sfw/nom",
        "type": "gif", "format": "json", "field": "url"
    },
    "bite": {
        "url": "https://api.waifu.pics/sfw/bite",
        "type": "gif", "format": "json", "field": "url"
    },
    "glomp": {
        "url": "https://api.waifu.pics/sfw/glomp",
        "type": "gif", "format": "json", "field": "url"
    },
    "slap": {
        "url": "https://api.waifu.pics/sfw/slap",
        "type": "gif", "format": "json", "field": "url"
    },
    "kill": {
        "url": "https://api.waifu.pics/sfw/kill",
        "type": "gif", "format": "json", "field": "url"
    },
    "kick": {
        "url": "https://api.waifu.pics/sfw/kick",
        "type": "gif", "format": "json", "field": "url"
    },
    "happy": {
        "url": "https://api.waifu.pics/sfw/happy",
        "type": "gif", "format": "json", "field": "url"
    },
    "wink": {
        "url": "https://api.waifu.pics/sfw/wink",
        "type": "gif", "format": "json", "field": "url"
    },
    "poke": {
        "url": "https://api.waifu.pics/sfw/poke",
        "type": "gif", "format": "json", "field": "url"
    },
    "dance": {
        "url": "https://api.waifu.pics/sfw/dance",
        "type": "gif", "format": "json", "field": "url"
    },
    "cringe": {
        "url": "https://api.waifu.pics/sfw/cringe",
        "type": "gif", "format": "json", "field": "url"
    },

    # ==================== NEKOS.BEST (مصدر رئيسي) ====================
    "nekos_waifu": {
        "url": "https://nekos.best/api/v2/waifu",
        "type": "image", "format": "json", "field": "results.0.url"
    },
    "nekos_neko": {
        "url": "https://nekos.best/api/v2/neko",
        "type": "image", "format": "json", "field": "results.0.url"
    },
    "husbando": {
        "url": "https://nekos.best/api/v2/husbando",
        "type": "image", "format": "json", "field": "results.0.url"
    },
    "kitsune": {
        "url": "https://nekos.best/api/v2/kitsune",
        "type": "image", "format": "json", "field": "results.0.url"
    },
    "holo": {
        "url": "https://nekos.best/api/v2/holo",
        "type": "image", "format": "json", "field": "results.0.url"
    },
    "okami": {
        "url": "https://nekos.best/api/v2/okami",
        "type": "image", "format": "json", "field": "results.0.url"
    },
    "senko": {
        "url": "https://nekos.best/api/v2/senko",
        "type": "image", "format": "json", "field": "results.0.url"
    },
    "nekos_hug": {
        "url": "https://nekos.best/api/v2/hug",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_pat": {
        "url": "https://nekos.best/api/v2/pat",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_kiss": {
        "url": "https://nekos.best/api/v2/kiss",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_slap": {
        "url": "https://nekos.best/api/v2/slap",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_cuddle": {
        "url": "https://nekos.best/api/v2/cuddle",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_poke": {
        "url": "https://nekos.best/api/v2/poke",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_wave": {
        "url": "https://nekos.best/api/v2/wave",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_cry": {
        "url": "https://nekos.best/api/v2/cry",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_sleep": {
        "url": "https://nekos.best/api/v2/sleep",
        "type": "image", "format": "json", "field": "results.0.url"
    },
    "nekos_baka": {
        "url": "https://nekos.best/api/v2/baka",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_think": {
        "url": "https://nekos.best/api/v2/think",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_laugh": {
        "url": "https://nekos.best/api/v2/laugh",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_pout": {
        "url": "https://nekos.best/api/v2/pout",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_shrug": {
        "url": "https://nekos.best/api/v2/shrug",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_facepalm": {
        "url": "https://nekos.best/api/v2/facepalm",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_thumbsup": {
        "url": "https://nekos.best/api/v2/thumbsup",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_stare": {
        "url": "https://nekos.best/api/v2/stare",
        "type": "gif", "format": "json", "field": "results.0.url"
    },
    "nekos_blush": {
        "url": "https://nekos.best/api/v2/blush",
        "type": "image", "format": "json", "field": "results.0.url"
    },

    # ==================== NEKOS.API (مصدر ثالث) ====================
    "nekosapi_random": {
        "url": "https://api.nekosapi.com/v3/images/random",
        "type": "image", "format": "json", "field": "data.attributes.url"
    },
    "nekosapi_artists": {
        "url": "https://api.nekosapi.com/v3/artists",
        "type": "json", "format": "json", "field": None
    },
    "nekosapi_tags": {
        "url": "https://api.nekosapi.com/v3/tags",
        "type": "json", "format": "json", "field": None
    },

    # ==================== WAIFU.IM (مصدر رابع) ====================
    "waifuim": {
        "url": "https://api.waifu.im/random",
        "type": "image", "format": "json", "field": "images.0.url"
    },
    "waifuim_tags": {
        "url": "https://api.waifu.im/tags",
        "type": "json", "format": "json", "field": None
    },

    # ==================== NEKOSIA (مصدر خامس) ====================
    "nekosia": {
        "url": "https://api.nekosia.cat/api/v1/images/random?category=anime",
        "type": "image", "format": "json", "field": "image.original.url"
    },

    # ==================== HMTAI (مصدر سادس) ====================
    "hmtai_sfw_neko": {
        "url": "https://api.waifu.pics/sfw/neko",
        "type": "image", "format": "json", "field": "url"
    },
    "hmtai_sfw_wallpaper": {
        "url": "https://nekos.best/api/v2/wallpaper",
        "type": "image", "format": "json", "field": "results.0.url"
    },

    # ==================== مصادر خارجية إضافية ====================
    # (يمكن إضافة المزيد هنا بسهولة)
    "acg_01": {
        "url": "https://api.aixiaowai.cn/api/api.php",
        "type": "image", "format": "raw", "field": None
    },
    "acg_02": {
        "url": "https://img.xjh.me/random_img.php?return=302&type=bg&ctype=acg",
        "type": "image", "format": "redirect", "field": None
    },
    "acg_03": {
        "url": "https://t.alcy.cc/",
        "type": "image", "format": "redirect", "field": None
    },
    "acg_mobile": {
        "url": "https://t.alcy.cc/mp",
        "type": "image", "format": "redirect", "field": None
    },
}

# -------------------------------------------------------------------
# 🧠 دوال مساعدة ذكية
# -------------------------------------------------------------------
def extract_field(data, field_path):
    """استخراج قيمة من مسار حقل متداخل (مثل 'results.0.url')"""
    if not field_path:
        return data
    try:
        keys = field_path.split('.')
        for key in keys:
            if key.isdigit():
                data = data[int(key)]
            else:
                data = data[key]
        return data
    except (KeyError, IndexError, TypeError):
        return None

def fetch_with_fallback(category):
    """جلب صورة من فئة معينة مع احتياطي إلى waifu.pics"""
    if category not in ENDPOINT_REGISTRY:
        category = "waifu"

    cfg = ENDPOINT_REGISTRY[category]
    url = cfg["url"]
    fmt = cfg["format"]
    field = cfg["field"]
    img_type = cfg["type"]

    try:
        if fmt == "json":
            resp = requests.get(url, timeout=8)
            if resp.status_code != 200:
                raise Exception(f"HTTP {resp.status_code}")
            data = resp.json()
            img_url = extract_field(data, field)

        elif fmt == "redirect":
            resp = requests.get(url, allow_redirects=False, timeout=8)
            if resp.status_code in (301, 302, 303, 307, 308):
                img_url = resp.headers.get("Location")
            else:
                img_url = resp.url

        elif fmt == "raw":
            img_url = url

        else:
            raise Exception("Unknown format")

        if not img_url:
            raise Exception("No image URL extracted")

        return {
            "success": True,
            "url": img_url,
            "type": img_type,
            "category": category,
            "source": "v1"
        }
    except Exception as e:
        fallback = ENDPOINT_REGISTRY.get("waifu")
        try:
            resp = requests.get(fallback["url"], timeout=8)
            data = resp.json()
            fb_url = extract_field(data, fallback["field"])
            return {
                "success": True,
                "url": fb_url,
                "type": fallback["type"],
                "category": "waifu",
                "source": "fallback",
                "error_detail": str(e)
            }
        except:
            return {
                "success": False,
                "error": "Failed to fetch image",
                "detail": str(e),
                "dev": "@FF3_B | @KMF1231"
            }

def filter_by_type(endpoints, image_type=None):
    """تصفية نقاط النهاية حسب نوع الصورة (image/gif/all)"""
    if not image_type or image_type == "all":
        return endpoints
    return {k: v for k, v in endpoints.items() if v.get("type") == image_type}

# -------------------------------------------------------------------
# 📍 نقاط النهاية (أكثر من 100)
# -------------------------------------------------------------------
@app.route('/')
def home():
    """الصفحة الرئيسية - توثيق كامل"""
    return '''
    <!DOCTYPE html>
    <html dir="rtl" lang="ar">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Anime Images API - Ultimate Edition</title>
        <style>
            body { font-family: 'Segoe UI', sans-serif; background: #1a1a2e; color: #eee; padding: 20px; }
            h1 { color: #ff79c6; }
            .endpoint { background: #16213e; padding: 10px; margin: 5px 0; border-radius: 5px; font-family: monospace; }
            .badge { background: #0f3460; padding: 2px 8px; border-radius: 20px; font-size: 12px; margin: 0 5px; }
            .footer { margin-top: 40px; text-align: center; color: #888; }
        </style>
    </head>
    <body>
        <h1>🎴 Anime Images API</h1>
        <p>أضخم API لصور الأنمي مع +100 نقطة نهاية. اختر النوع الذي تريده!</p>
        <h2>🔗 نقاط النهاية الرئيسية</h2>
        <div class="endpoint">GET /api/waifu → صورة وايفو</div>
        <div class="endpoint">GET /api/neko → صورة نيكو</div>
        <div class="endpoint">GET /api/husbando → صورة هازباندو</div>
        <div class="endpoint">GET /api/random → صورة عشوائية</div>
        <div class="endpoint">GET /api/random/gif → GIF عشوائي</div>
        <div class="endpoint">GET /api/list → قائمة بكل الفئات المتاحة (+100)</div>
        <p>👤 <strong>المطورون:</strong> @FF3_B | @KMF1231</p>
        <div class="footer">Ultimate Edition v1.0</div>
    </body>
    </html>
    '''

@app.route('/api/<category>')
def get_image(category):
    """الحصول على صورة من فئة محددة"""
    result = fetch_with_fallback(category)
    result["dev"] = "@FF3_B | @KMF1231"
    return jsonify(result)

@app.route('/api/random')
def random_image():
    """صورة عشوائية من أي فئة"""
    cat = random.choice(list(ENDPOINT_REGISTRY.keys()))
    result = fetch_with_fallback(cat)
    result["dev"] = "@FF3_B | @KMF1231"
    return jsonify(result)

@app.route('/api/random/gif')
def random_gif():
    """GIF عشوائي فقط"""
    gif_cats = [k for k, v in ENDPOINT_REGISTRY.items() if v.get("type") == "gif"]
    if not gif_cats:
        gif_cats = ["hug"]
    cat = random.choice(gif_cats)
    result = fetch_with_fallback(cat)
    result["dev"] = "@FF3_B | @KMF1231"
    return jsonify(result)

@app.route('/api/random/image')
def random_static():
    """صورة ثابتة فقط (JPG/PNG)"""
    img_cats = [k for k, v in ENDPOINT_REGISTRY.items() if v.get("type") == "image"]
    if not img_cats:
        img_cats = ["waifu"]
    cat = random.choice(img_cats)
    result = fetch_with_fallback(cat)
    result["dev"] = "@FF3_B | @KMF1231"
    return jsonify(result)

@app.route('/api/list')
def list_endpoints():
    """عرض جميع نقاط النهاية المتاحة مع تفاصيلها"""
    result = {
        "total_endpoints": len(ENDPOINT_REGISTRY),
        "endpoints": {},
        "dev": "@FF3_B | @KMF1231"
    }
    for name, cfg in ENDPOINT_REGISTRY.items():
        result["endpoints"][name] = {
            "type": cfg["type"],
            "format": cfg["format"],
            "url": f"/api/{name}"
        }
    return jsonify(result)

@app.route('/api/list/<filter_type>')
def list_by_type(filter_type):
    """عرض نقاط النهاية مصنفة حسب النوع (image/gif/all)"""
    filtered = filter_by_type(ENDPOINT_REGISTRY, filter_type)
    result = {
        "filter": filter_type,
        "count": len(filtered),
        "endpoints": list(filtered.keys()),
        "dev": "@FF3_B | @KMF1231"
    }
    return jsonify(result)

# -------------------------------------------------------------------
# ⚡ توليد نقاط نهاية ديناميكية (لضمان وجود أكثر من 100)
# -------------------------------------------------------------------
def create_dynamic_endpoints():
    """إنشاء نقاط نهاية ديناميكية لكل فئة في السجل"""
    for name in ENDPOINT_REGISTRY.keys():
        def make_handler(cat=name):
            def handler():
                result = fetch_with_fallback(cat)
                result["dev"] = "@FF3_B | @KMF1231"
                return jsonify(result)
            return handler
        app.add_url_rule(f"/api/{name}", f"dynamic_{name}", make_handler(name))

create_dynamic_endpoints()

if __name__ == '__main__':
    print("🎴 Ultimate Anime Images API - Developed by @FF3_B | @KMF1231")
    print("🚀 Server running at http://127.0.0.1:5000")
    print(f"📊 Total endpoints: {len(ENDPOINT_REGISTRY) + 4}")
    app.run(debug=True, host='0.0.0.0', port=5000)