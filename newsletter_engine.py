import os, json, re, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from datetime import datetime

RSS_FEEDS = [
    "https://" + "https://techcrunch.com",
    "https://" + "https://theverge.com",
    "https://" + "https://venturebeat.com"
]

def fetch_latest_ai_news():
    articles = []
    headers = {"User-Agent": "MakVetAIDaily/1.0"}
    for feed_url in RSS_FEEDS:
        try:
            xml_data = urllib.request.urlopen(urllib.request.Request(feed_url, headers=headers), timeout=20).read()
            root = ET.fromstring(xml_data)
            for item in root.findall(".//item")[:4]:
                title = (item.findtext("title") or "").strip()
                link = (item.findtext("link") or "").strip()
                desc = re.sub(r"<[^>]+>", " ", item.findtext("description") or "")
                desc = re.sub(r"\s+", " ", desc).strip()[:280]
                if title and link:
                    articles.append({"title": title, "link": link, "summary": desc})
        except Exception:
            pass
    return articles[:6]

def write_newsletter_edition(articles):
    news_blob = "\n".join([f"- {a['title']}: {a['summary']} ({a['link']})" for a in articles])
    prompt = (
        "You are the editor of 'MakVet AI Daily', a sharp, practical American business & AI newsletter.\n"
        f"Today's top stories:\n{news_blob}\n\n"
        "Write an engaging daily email newsletter edition. Return ONLY valid JSON with keys:\n"
        "- 'subject' (catchy 45-char email subject line with 1 emoji)\n"
        "- 'intro' (2 punchy welcoming sentences for entrepreneurs & creators)\n"
        "- 'stories' (list of 3 objects, each with 'headline', 'takeaway' (45 words explaining why it matters & how to profit/save time), and 'url')\n"
        "- 'tool_spotlight' (object with 'name', 'pitch' (35 words on a high-value AI productivity/business workflow), and 'cta_url')"
    )
    url = "https://" + "text.pollinations.ai/" + urllib.parse.quote(prompt) + "?json=true"
    try:
        raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "MakVetEditor/1.0"}), timeout=30).read().decode("utf-8", errors="ignore")
        data = json.loads(raw[raw.find("{"):raw.rfind("}")+1])
        if "subject" in data and len(data.get("stories", [])) >= 3:
            return data
    except Exception:
        pass

    top3 = articles[:3] if len(articles) >= 3 else [
        {"title": "AI Automation Transforms Small Business Margins in 2026", "summary": "Entrepreneurs are cutting content and customer support costs by 70% using automated cloud workflows.", "link": "https://makvetmarket.com"},
        {"title": "New Multimodal AI Agents Handle Daily Store Operations", "summary": "E-commerce stores now automate product videos, social scheduling, and email digests 24/7.", "link": "https://makvetmarket.com"},
        {"title": "Voice & Video AI Tools Unlock Global Audiences", "summary": "Creators scale across YouTube, TikTok, and Reels simultaneously with zero studio overhead.", "link": "https://railway.app"}
    ]
    return {
        "subject": "🚀 3 AI Moves Saving Businesses Hours Today",
        "intro": "Good morning! Here are today's highest-impact AI breakthroughs and practical tools you can put to work in your business right now.",
        "stories": [{"headline": s["title"], "takeaway": s["summary"], "url": s["link"]} for s in top3],
        "tool_spotlight": {
            "name": "MakLingo AI & MakVet Smart Store Suite",
            "pitch": "Master fluent business English faster with MakLingo AI, and explore trending smart essentials curated daily at MakVet Market.",
            "cta_url": "https://makvetmarket.com"
        }
    }
def build_html_email(edition, date_str):
    stories_html = ""
    for st in edition["stories"]:
        stories_html += f"""
        <div style="background:#ffffff;border:1px solid #e2e8f0;border-radius:12px;padding:18px;margin-bottom:16px;">
          <h3 style="margin:0 0 8px 0;color:#0f172a;font-size:18px;">{st['headline']}</h3>
          <p style="margin:0 0 12px 0;color:#334155;font-size:15px;line-height:1.6;">{st['takeaway']}</p>
          <a href="{st['url']}" style="color:#2563eb;font-weight:bold;text-decoration:none;font-size:14px;">Read Full Story &rarr;</a>
        </div>"""

    spot = edition["tool_spotlight"]
    return f"""<!DOCTYPE html>
<html><body style="margin:0;padding:0;background:#f1f5f9;font-family:Arial,sans-serif;">
  <div style="max-width:600px;margin:24px auto;background:#f8fafc;border-radius:16px;overflow:hidden;border:1px solid #cbd5e1;">
    <div style="background:#0f172a;color:#ffffff;padding:28px 24px;text-align:center;">
      <div style="font-size:12px;letter-spacing:2px;color:#38bdf8;font-weight:bold;">MALIK ANAS HOLDINGS LLC</div>
      <h1 style="margin:8px 0 4px 0;font-size:26px;">MakVet AI Daily Brief</h1>
      <div style="color:#94a3b8;font-size:13px;">{date_str} • Automated Intelligence for Builders</div>
    </div>
    <div style="padding:24px;">
      <p style="color:#1e293b;font-size:16px;line-height:1.6;margin-top:0;">{edition['intro']}</p>
      {stories_html}
      <div style="background:#eff6ff;border-left:4px solid #2563eb;border-radius:10px;padding:18px;margin-top:20px;">
        <div style="font-size:12px;font-weight:bold;color:#1d4ed8;text-transform:uppercase;">Featured Partner Spotlight</div>
        <h3 style="margin:6px 0;color:#0f172a;">{spot['name']}</h3>
        <p style="margin:0 0 12px 0;color:#334155;font-size:14px;line-height:1.5;">{spot['pitch']}</p>
        <a href="{spot['cta_url']}" style="display:inline-block;background:#2563eb;color:#ffffff;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:bold;font-size:14px;">Explore Now &rarr;</a>
      </div>
    </div>
    <div style="background:#e2e8f0;color:#475569;padding:16px;text-align:center;font-size:12px;">
      Sent by <strong>MakVet AI Daily</strong> • Endicott, NY • <a href="https://makvetmarket.com" style="color:#2563eb;">MakVetMarket.com</a>
    </div>
  </div>
</body></html>"""

def send_via_brevo(subject, html_content):
    api_key = os.environ.get("BREVO_API_KEY", "").strip()
    sender_email = os.environ.get("SENDER_EMAIL", "malik@makvetmarket.com").strip()
    list_id = int(os.environ.get("BREVO_LIST_ID", "2"))
    if not api_key:
        print("BREVO_API_KEY not set yet - saved HTML archive locally.")
        return
    payload = json.dumps({
        "name": f"MakVet AI Daily {datetime.utcnow().strftime('%Y-%m-%d')}",
        "subject": subject,
        "sender": {"name": "MakVet AI Daily", "email": sender_email},
        "type": "classic",
        "htmlContent": html_content,
        "recipients": {"listIds": [list_id]},
        "scheduledAt": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://" + "https://brevo.com",
        data=payload,
        headers={"api-key": api_key, "Content-Type": "application/json", "Accept": "application/json"}
    )
    resp = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", errors="ignore")
    camp = json.loads(resp)
    camp_id = camp.get("id")
    if camp_id:
        send_req = urllib.request.Request(
            "https://" + f"https://brevo.com{camp_id}/sendNow",
            data=b"{}",
            headers={"api-key": api_key, "Content-Type": "application/json"}
        )
        urllib.request.urlopen(send_req, timeout=25)
        print(f"BREVO_CAMPAIGN_SENT_SUCCESSFULLY! ID: {camp_id}")

def main():
    date_str = datetime.utcnow().strftime("%B %d, %Y")
    articles = fetch_latest_ai_news()
    edition = write_newsletter_edition(articles)
    html_out = build_html_email(edition, date_str)
    with open("docs/index.html", "w", encoding="utf-8") as f:
        f.write(html_out)
    send_via_brevo(edition["subject"], html_out)
    print("NEWSLETTER_EDITION_GENERATED:", edition["subject"])

if __name__ == "__main__":
    main()

