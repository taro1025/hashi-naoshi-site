"""はしなおしの公開ページ（ja と en）を作る。python3 tools/build.py → リポジトリ直下に HTML・ファビコン・sitemap を書く。"""
import json, os, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://taro1025.github.io/hashi-naoshi-site/"
ICON = pathlib.Path.home() / "hashi-naoshi/HashiNaoshi/Resources/Assets.xcassets/AppIcon.appiconset/icon.png"
STORE = "https://apps.apple.com/app/id6841174531"
MAIL = "rintaro.sakino@process-craft-ai.com"
UPDATED = {"ja": "2026年11月30日", "en": "November 30, 2026"}

T = {
 "ja": {"name": "はしなおし", "alt": ["Hashinaoshi", "はしなおし - 箸の持ち方をカメラで直す"],
  "tagline": "箸の持ち方をカメラで直す", "nav": ["トップ", "サポート", "プライバシーポリシー", "利用規約"],
  "desc": "はしなおしは、箸を持った手を iPhone のカメラに映すだけで、交差箸・握り箸・下の箸のぶれを見つけて、直す順に指す iPhone アプリです。練習はいつもの箸のままで進めます。",
  "pages": {
   "index": ("はしなおし - 箸の持ち方をカメラで直す", [
     ("", "<p class=lead>箸を持った手をカメラに映すだけで、交差・握り・下の箸のぶれを見つけて、直す順に指します。</p>"),
     ("", f"<p><a class=store href=\"{STORE}\">App Store で入手する（無料）</a></p>"),
     ("できること", "<ul><li><b>見立て</b>：3 秒ほど箸を開け閉めするだけで、正しい持ち方と違う所に番号をつけて並べます。</li><li><b>4 段の練習</b>：下の箸を固定する → 上の箸を鉛筆のように動かす → 2 本で開け閉めする → 本物をつまんで移す。カメラが合格を見て、回数を数えます。</li><li><b>崩れの知らせ</b>：練習中に形が崩れたら、その場で音と線の色で知らせます。</li><li><b>初日と今の比較</b>：手元の写真を左右に並べて残せます。</li><li><b>お子さんの練習</b>：親が外カメラで映すと、子ども向けの言葉で進みます。</li></ul>"),
     ("映像は外に出しません", "<p>カメラの映像はこの iPhone の中で読むだけで、送信も保存もしません。残るのは比較用の静止画だけで、設定からいつでも消せます。</p>"),
     ("料金", "<p>見立てと 1 段目の練習は無料です。2 段目からの練習・比較の書き出し・家族の追加は、週 300 円（はじめの 3 日間無料）か、買い切り 1,500 円でご利用いただけます。</p>"),
   ]),
   "support": ("サポート｜はしなおし", [
     ("よくある質問", "<h3>箸の線が出ません</h3><p>手首から箸の先までが画面に入るように、スマホを 40 cm ほど離して立ててください。机と箸の色が近いと線を見つけにくくなります。10 秒たっても出ないときは「線を手で合わせる」から、静止画の上で線を合わせられます。</p><h3>週ごとの購入を解約したい</h3><p>iPhone の「設定」→ 自分の名前 →「サブスクリプション」から解約できます。はじめの 3 日のうちに解約すれば請求されません。</p><h3>機種を変えたら使えなくなった</h3><p>アプリの「設定」→「購入を復元」を押してください。同じ Apple ID で購入したものが戻ります。</p><h3>写真を消したい</h3><p>アプリの「設定」→「見立ての画像をすべて消す」で、端末に残した静止画と記録を消せます。</p>"),
     ("お問い合わせ", f"<p>メール：<a href=\"mailto:{MAIL}\">{MAIL}</a><br>返信まで数日いただくことがあります。</p>"),
   ]),
   "privacy": ("プライバシーポリシー｜はしなおし", [
     ("", "<p>Process Craft AI（以下「私たち」）は、iPhone アプリ「はしなおし」（以下「本アプリ」）での利用者の情報の扱いを、次のとおり定めます。</p>"),
     ("集める情報", "<p>私たちは、本アプリを通じて利用者の個人情報を集めません。アカウント登録・解析ツール・広告はありません。</p>"),
     ("カメラ", "<p>カメラの映像は、箸を持った手の位置と箸の線を読み取るために端末の中だけで使い、送信・保存しません。見立ての結果を比べるための静止画 1 枚ずつだけを、端末の中のアプリの領域に保存します。</p>"),
     ("写真", "<p>「初日と今」の画像を保存するときだけ、写真ライブラリへの追加を許可していただきます。写真ライブラリの読み取りはしません。</p>"),
     ("端末に残る情報", "<p>練習する人の呼び名・利き手・直したい日・見立ての結果・段の進み・静止画は、端末の中だけに保存されます。アプリの設定から消せます。アプリを削除するとすべて消えます。</p>"),
     ("購入", "<p>購入は Apple の App Store で処理されます。私たちは支払いの情報を受け取りません。</p>"),
     ("お問い合わせ", f"<p><a href=\"mailto:{MAIL}\">{MAIL}</a></p>"),
   ]),
   "terms": ("利用規約｜はしなおし", [
     ("", "<p>この利用規約は、Process Craft AI（以下「私たち」）が提供する iPhone アプリ「はしなおし」（以下「本アプリ」）の利用条件を定めます。本アプリには、この規約に加えて Apple の<a href=\"https://www.apple.com/legal/internet-services/itunes/dev/stdeula/\">標準使用許諾契約（EULA）</a>が適用されます。</p>"),
     ("購入", "<p>週ごとの購入（週 300 円、はじめの 3 日間無料）は、期間が終わる 24 時間前までに解約しない限り、同じ料金で自動更新されます。お支払いは Apple ID に請求されます。解約は App Store のアカウント設定からいつでもできます。買い切り（1,500 円）は一度のお支払いで、更新はありません。価格は地域によって異なります。</p>"),
     ("見立てについて", "<p>見立ては、カメラに映った手と箸の形から、一般に正しいとされる持ち方との違いを示すものです。映り方や明るさによって正しく読めないことがあります。けがや病気の診断・治療を目的としたものではありません。</p>"),
     ("禁止すること", "<p>本アプリの改変・解析・再配布、法令や公序良俗に反する使い方を禁じます。</p>"),
     ("免責", "<p>私たちは、本アプリの利用によって生じた損害について、私たちに故意または重大な過失がある場合を除き、責任を負いません。</p>"),
     ("変更", "<p>この規約を変えるときは、このページでお知らせします。</p>"),
     ("お問い合わせ", f"<p><a href=\"mailto:{MAIL}\">{MAIL}</a></p>"),
   ])}},
 "en": {"name": "Hashinaoshi", "alt": ["はしなおし", "Hashinaoshi: Chopstick Coach"],
  "tagline": "Chopstick Coach", "nav": ["Home", "Support", "Privacy Policy", "Terms of Use"],
  "desc": "Hashinaoshi is an iPhone app that watches the hand holding your chopsticks through the camera, spots crossed tips, a fist grip or a wobbling lower stick, and shows you what to fix first.",
  "pages": {
   "index": ("Hashinaoshi: Chopstick Coach", [
     ("", "<p class=lead>Point your camera at the hand holding your chopsticks. Hashinaoshi spots crossed tips, a fist grip or a wobbling lower stick, and shows you what to fix first.</p>"),
     ("", f"<p><a class=store href=\"{STORE}\">Download on the App Store (free)</a></p>"),
     ("What it does", "<ul><li><b>Check</b>: open and close your chopsticks for 3 seconds. Each issue gets a number, in the order to fix it.</li><li><b>4 steps</b>: steady the lower stick, move only the upper stick, open and close, then pick up real things. The camera checks each step and counts for you.</li><li><b>Live alerts</b> when your grip slips during practice.</li><li><b>Day one vs. today</b>, side by side.</li><li><b>Kids</b>: film your child with the back camera.</li></ul>"),
     ("Video stays on your iPhone", "<p>Camera video is read only on your iPhone and is never sent or recorded. Only one still per check is kept for comparison, and you can delete them anytime.</p>"),
     ("Pricing", "<p>The check and step 1 are free. Steps 2–4, comparison export and family members are available weekly (3-day free trial) or as a one-time purchase.</p>"),
   ]),
   "support": ("Support | Hashinaoshi", [
     ("FAQ", "<h3>The chopstick lines don't appear</h3><p>Stand your phone about 16 in (40 cm) away so everything from your wrist to the chopstick tips is on screen. Chopsticks the same color as the table are harder to find. After 10 seconds you can place the lines by hand on a still image.</p><h3>How do I cancel the weekly plan?</h3><p>Open Settings on your iPhone, tap your name, then Subscriptions. Cancel within the first 3 days and you won't be charged.</p><h3>I changed phones</h3><p>Tap Settings → Restore Purchases in the app, using the same Apple ID.</p><h3>How do I delete my photos?</h3><p>In the app, tap Settings → Delete all check images.</p>"),
     ("Contact", f"<p>Email: <a href=\"mailto:{MAIL}\">{MAIL}</a></p>"),
   ]),
   "privacy": ("Privacy Policy | Hashinaoshi", [
     ("", "<p>This policy explains how Process Craft AI (\"we\") handles information in the iPhone app Hashinaoshi (the \"App\").</p>"),
     ("What we collect", "<p>We do not collect personal information through the App. There are no accounts, analytics or ads.</p>"),
     ("Camera", "<p>Camera video is used only on your device to find your hand and chopsticks, and is never sent or recorded. One still image per check is saved in the App's storage on your device for comparison.</p>"),
     ("Photos", "<p>We ask for permission to add to your photo library only when you save the day-one vs. today image. The App never reads your photos.</p>"),
     ("Data on your device", "<p>Names, dominant hand, target date, check results, step progress and still images are stored only on your device. You can delete them in Settings, and deleting the App removes everything.</p>"),
     ("Purchases", "<p>Purchases are processed by Apple. We do not receive your payment information.</p>"),
     ("Contact", f"<p><a href=\"mailto:{MAIL}\">{MAIL}</a></p>"),
   ]),
   "terms": ("Terms of Use | Hashinaoshi", [
     ("", "<p>These terms govern your use of the iPhone app Hashinaoshi (the \"App\") provided by Process Craft AI (\"we\"). Apple's <a href=\"https://www.apple.com/legal/internet-services/itunes/dev/stdeula/\">Standard License Agreement (EULA)</a> also applies.</p>"),
     ("Purchases", "<p>The weekly plan (3-day free trial) renews automatically at the same price unless cancelled at least 24 hours before the period ends. Payment is charged to your Apple ID, and you can cancel anytime in your App Store account settings. The lifetime purchase is a one-time payment with no renewals. Prices vary by region.</p>"),
     ("About the check", "<p>The check compares the shape of your hand and chopsticks on camera with the commonly taught grip. Lighting and framing can affect accuracy. It is not intended to diagnose or treat any injury or condition.</p>"),
     ("Prohibited use", "<p>Do not modify, reverse engineer or redistribute the App, or use it in violation of law.</p>"),
     ("Disclaimer", "<p>We are not liable for damages arising from use of the App, except in cases of our intent or gross negligence.</p>"),
     ("Changes", "<p>We will post any changes to these terms on this page.</p>"),
     ("Contact", f"<p><a href=\"mailto:{MAIL}\">{MAIL}</a></p>"),
   ])}},
}
FILES = ["index", "support", "privacy", "terms"]

def url(lang, page):
    return BASE + ("en/" if lang == "en" else "") + ("" if page == "index" else page + ".html")

def jsonld(lang):
    t = T[lang]
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": BASE + "#website", "name": t["name"], "alternateName": t["alt"], "url": url(lang, "index"),
         "inLanguage": lang},
        {"@type": "MobileApplication", "name": t["name"], "alternateName": t["alt"][0], "operatingSystem": "iOS",
         "applicationCategory": "EducationalApplication", "description": t["desc"], "url": url(lang, "index"),
         "image": BASE + "icon-512.png", "downloadUrl": STORE, "installUrl": STORE, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"},
         "publisher": {"@type": "Organization", "name": "Process Craft AI"}}]}
    return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=1) + "\n</script>"

def head(lang, page, title, up):
    t = T[lang]
    alt = "en" if lang == "ja" else "ja"
    ld = jsonld(lang) if page == "index" else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{url(lang, page)}">
<link rel="alternate" hreflang="{alt}" href="{url(alt, page)}">
<link rel="alternate" hreflang="{lang}" href="{url(lang, page)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{t['name']}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{url(lang, page)}">
<meta property="og:image" content="{BASE}icon-512.png">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{up}favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="{up}icon-192.png">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="stylesheet" href="{up}style.css">
{ld}
</head>"""

def page_html(lang, page):
    t = T[lang]
    title, sections = t["pages"][page]
    up = "../" if lang == "en" else ""
    nav = " · ".join(f'<a href="{"./" if p == "index" else p + ".html"}">{label}</a>' for p, label in zip(FILES, t["nav"]))
    other = ("English" if lang == "ja" else "日本語")
    other_href = (f"en/{'' if page == 'index' else page + '.html'}" if lang == "ja" else f"../{'' if page == 'index' else page + '.html'}") or "./"
    body = "".join((f"<h2>{h}</h2>" if h else "") + c for h, c in sections)
    h1 = f'<h1><img src="{up}icon-192.png" alt="" width="56" height="56">{t["name"]}<small>{t["tagline"]}</small></h1>' if page == "index" else f"<h1>{title.split('｜')[0].split(' | ')[0]}</h1>"
    upd = "" if page in ("index", "support") else f"<p class=updated>{'最終更新' if lang == 'ja' else 'Last updated'}: {UPDATED[lang]}</p>"
    return f"""{head(lang, page, title, up)}
<body>
<header><nav>{nav} · <a href="{other_href or './'}">{other}</a></nav></header>
<main>
{h1}
{body}
{upd}
</main>
<footer>© 2026 Process Craft AI</footer>
</body>
</html>
"""

def icons():
    icon = Image.open(ICON).convert("RGB")
    icon.resize((180, 180), Image.LANCZOS).save(ROOT / "apple-touch-icon.png")
    icon.resize((192, 192), Image.LANCZOS).save(ROOT / "icon-192.png")
    icon.resize((512, 512), Image.LANCZOS).save(ROOT / "icon-512.png")
    icon.save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

def main():
    icons()
    (ROOT / "en").mkdir(exist_ok=True)
    urls = []
    for lang in ("ja", "en"):
        for page in FILES:
            path = ROOT / ("en" if lang == "en" else "") / ("index.html" if page == "index" else page + ".html")
            path.write_text(page_html(lang, page))
            urls.append(url(lang, page))
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    print("\n".join(urls))

main()
