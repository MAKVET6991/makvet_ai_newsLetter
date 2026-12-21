import os, json, re, random, urllib.request, urllib.parse, urllib.error
from datetime import datetime

STORE_URL = "https://" + "makvetmarket.com"

MY_APPS = [
    {
        "name": "GovBid OS — Autonomous Federal & Legal Intelligence Suite",
        "pitch": "Automate SAM.gov RFP proposals, contract risk audits, and compliance matrices in seconds. Start free or activate Pro ($299/mo).",
        "cta_text": "Launch GovBid OS →",
        "cta_url": "https://" + "govbid-os." + "onrender.com"
    },
    {
        "name": "Malik AI Recovery Agent — 24/7 Claims & Billing Recovery",
        "pitch": "Recover denied insurance claims and overdue clinic invoices automatically with zero upfront cost (20% performance fee only).",
        "cta_text": "Start Recovering Revenue →",
        "cta_url": "https://" + "makvet-recovery-agent." + "onrender.com"
    },
    {
        "name": "MakLingo AI — Master Fluent Business English Faster",
        "pitch": "Practice real-world conversations, improve pronunciation, and speak confident English anytime with your personal AI language coach.",
        "cta_text": "Start Learning with MakLingo AI →",
        "cta_url": "https://" + "maklingo-production.up." + "railway.app"
    },
    {
        "name": "MakVetAIOS — Autonomous Veterinary Hospital OS",
        "pitch": "All-in-one AI operating system built to streamline veterinary clinic workflows, scheduling, and client communications.",
        "cta_text": "Explore MakVetAIOS →",
        "cta_url": "https://" + "www." + "makvetaios.com"
    },
    {
        "name": "VetAI OS Live Workspace — Interactive Clinic Portal",
        "pitch": "Access the cloud-based VetAI OS workspace for instant veterinary diagnostics assistance and smart practice management.",
        "cta_text": "Open VetAI OS Workspace →",
        "cta_url": "https://" + "vetai-os." + "vercel.app"
    }
]

def fetch_live_store_products():
    products = []
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    try:
        api_url = f"{STORE_URL}/wp-json/wc/store/v1/products?per_page=30"
        raw = urllib.request.urlopen(urllib.request.Request(api_url, headers=headers), timeout=20).read().decode("utf-8", errors="ignore")
        items = json.loads(raw)
        for item in items:
            title = re.sub(r"<[^>]+>", "", item.get("name", "")).strip()
            link = item.get("permalink", f"{STORE_URL}/shop/")
            desc = re.sub(r"<[^>]+>", " ", item.get("short_description") or item.get("description") or "")
            desc = re.sub(r"\s+", " ", desc).strip()[:160]
            price_raw = item.get("prices", {}).get("price", "")
            price_str = f"${int(price_raw)/100:.2f}" if price_raw.isdigit() else ""
            if title and link:
                products.append({
                    "headline": f"{title} {f'({price_str})' if price_str else ''}".strip(),
                    "takeaway": desc if desc else "Curated smart essential with fast worldwide shipping from MAKVET Marketplace. Use code WELCOME15 for 15% OFF your first order.",
                    "url": link
                })
    except Exception:
        pass

    if len(products) >= 3:
        return random.sample(products, 3)

    fallback_products = [
        {
            "headline": "14-Drawer Rolling Storage Cart ($149.99)",
            "takeaway": "Organize your home, office, or studio effortlessly with 14 smooth-glide drawers and fast worldwide shipping. Use code WELCOME15 for 15% OFF.",
            "url": f"{STORE_URL}/shop/"
        },
        {
            "headline": "2-in-1 Fir Wood Elevated Greenhouse ($159.17)",
            "takeaway": "Extend your growing season with a durable fir wood cold frame and slatted shelf. Fast worldwide delivery from MAKVET Marketplace.",
            "url": f"{STORE_URL}/shop/"
        },
        {
            "headline": "18 x 11 Inch Black Metal Kitchen Spice Rack ($34.99)",
            "takeaway": "Heavy-duty countertop and cabinet organizer designed to maximize kitchen space. Get 15% OFF your first order with code WELCOME15.",
            "url": f"{STORE_URL}/shop/"
        },
        {
            "headline": "2-Tier Kitchen Dish Drying Rack with Cover ($59.18)",
            "takeaway": "Keep your dishes clean, dry, and dust-free with a sleek two-tier covered drying station shipped fast worldwide.",
            "url": f"{STORE_URL}/shop/"
        }
    ]
    return random.sample(fallback_products, 3)

def build_html_email(products, apps, date_str):
    products_html = ""
    for p in products:
        products_html += f"""
        <div style="background:#ffffff;border:1px solid #e2e8f0;border-radius:12px;padding:18px;margin-bottom:14px;">
          <div style="font-size:11px;font-weight:bold;color:#16a34a;text-transform:uppercase;margin-bottom:4px;">MAKVET Marketplace Pick</div>
          <h3 style="margin:0 0 8px 0;color:#0f172a;font-size:18px;">{p['headline']}</h3>
          <p style="margin:0 0 12px 0;color:#334155;font-size:14px;line-height:1.6;">{p['takeaway']}</p>
          <a href="{p['url']}" style="display:inline-block;background:#0f172a;color:#ffffff;padding:9px 16px;border-radius:8px;text-decoration:none;font-weight:bold;font-size:13px;">Shop Now (15% OFF: WELCOME15) &rarr;</a>
        </div>"""

    apps_html = ""
    for app in apps:
        apps_html += f"""
        <div style="background:#eff6ff;border-left:4px solid #2563eb;border-radius:10px;padding:16px;margin-bottom:14px;">
          <div style="font-size:11px;font-weight:bold;color:#1d4ed8;text-transform:uppercase;">MALIK ANAS HOLDINGS AI Suite</div>
          <h3 style="margin:6px 0;color:#0f172a;font-size:17px;">{app['name']}</h3>
          <p style="margin:0 0 12px 0;color:#334155;font-size:14px;line-height:1.5;">{app['pitch']}</p>
          <a href="{app['cta_url']}" style="display:inline-block;background:#2563eb;color:#ffffff;padding:9px 16px;border-radius:8px;text-decoration:none;font-weight:bold;font-size:13px;">{app['cta_text']}</a>
        </div>"""

    return f"""<!DOCTYPE html>
<html><body style="margin:0;padding:0;background:#f1f5f9;font-family:Arial,sans-serif;">
  <div style="max-width:600px;margin:24px auto;background:#f8fafc;border-radius:16px;overflow:hidden;border:1px solid #cbd5e1;">
    <div style="background:#0f172a;color:#ffffff;padding:28px 24px;text-align:center;">
      <div style="font-size:12px;letter-spacing:2px;color:#38bdf8;font-weight:bold;">MALIK ANAS HOLDINGS LLC</div>
      <h1 style="margin:8px 0 4px 0;font-size:25px;">MakVet Smart Store & AI Ecosystem</h1>
      <div style="color:#94a3b8;font-size:13px;">{date_str} • Worldwide Shipping + Autonomous Business AI</div>
    </div>
    <div style="padding:24px;">
      <p style="color:#1e293b;font-size:15px;line-height:1.6;margin-top:0;">Welcome! Explore today's featured essentials from <strong>MAKVET Marketplace</strong> (use code <strong>WELCOME15</strong> for 15% OFF) and our autonomous AI platforms built to grow your business globally:</p>
      <h2 style="font-size:16px;color:#0f172a;border-bottom:2px solid #e2e8f0;padding-bottom:6px;margin-top:20px;">Trending Products at MakVetMarket.com</h2>
      {products_html}
      <h2 style="font-size:16px;color:#0f172a;border-bottom:2px solid #e2e8f0;padding-bottom:6px;margin-top:24px;">Our Autonomous AI Applications & Ventures</h2>
      {apps_html}
    </div>
    <div style="background:#e2e8f0;color:#475569;padding:16px;text-align:center;font-size:12px;">
      Sent by <strong>MALIK ANAS HOLDINGS LLC</strong> • Endicott, NY • <a href="{STORE_URL}" style="color:#2563eb;">MakVetMarket.com</a>
    </div>
  </div>
</body></html>"""

def send_via_brevo(subject, html_content):
    api_key = os.environ.get('BREVO_API_KEY', '').strip()
    sender_email = os.environ.get('SENDER_EMAIL', '').strip()
    list_id = int(os.environ.get('BREVO_LIST_ID', '2'))
    if not api_key or not sender_email:
        print('Missing secrets: BREVO_API_KEY or SENDER_EMAIL')
        return
    hdrs = {
        'api-key': api_key,
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }
    contacts = [{'email': sender_email}]
    brevo_base = "https://" + "api." + "brevo.com"
    try:
        u_list = f"{brevo_base}/v3/contacts/lists/{list_id}/contacts?limit=300"
        r = urllib.request.urlopen(urllib.request.Request(u_list, headers=hdrs), timeout=20).read().decode()
        for item in json.loads(r).get('contacts', []):
            if item.get('email') and item['email'] != sender_email:
                contacts.append({'email': item['email']})
    except Exception as ex:
        print('Contacts fetch note:', ex)

    u_send = f"{brevo_base}/v3/smtp/email"
    sent_count = 0
    for person in contacts:
        try:
            pl = json.dumps({
                'sender': {'name': 'MAKVET Marketplace & AI', 'email': sender_email},
                'to': [person],
                'subject': subject,
                'htmlContent': html_content
            }).encode('utf-8')
            urllib.request.urlopen(urllib.request.Request(u_send, data=pl, headers=hdrs), timeout=25)
            sent_count += 1
        except urllib.error.HTTPError as he:
            print(f'Brevo HTTP {he.code} for {person["email"]}:', he.read().decode('utf-8', errors='ignore'))
            raise
    print(f'BREVO_SENT_OK_TO_{sent_count}_SUBSCRIBERS!')

def main():
    date_str = datetime.utcnow().strftime('%B %d, %Y')
    products = fetch_live_store_products()
    subject = "🎁 15% OFF Smart Essentials + Autonomous AI Tools"
    html_out = build_html_email(products, MY_APPS, date_str)
    os.makedirs('docs', exist_ok=True)
    open('docs/index.html', 'w', encoding='utf-8').write(html_out)
    send_via_brevo(subject, html_out)
    print('NEWSLETTER_EDITION_GENERATED:', subject)

if __name__ == '__main__':
    main()
