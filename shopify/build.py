"""Builds the Sacred Scents section for the GiggleMe Shopify store.

    python3 shopify/build.py

Writes dist/<handle>.html (the body of each Shopify page), dist/products.json
(the four memberships) and dist/preview.html (a clickable sample of the lot).
Dashed gold blanks, made with blank(), are facts only the owner can supply.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
DIST = HERE / "dist"
CSS = (HERE / "style.css").read_text()
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:'
         'ital,wght@0,400;1,400&family=Inter:wght@400;600&display=swap">')

TABS = [
    ("sacred-scents", "Home", "Sacred Scents"),
    ("sacred-scents-membership", "Membership", "Sacred Scents Membership"),
    ("sacred-scents-story", "Our story", "Sacred Scents Our Story"),
    ("sacred-scents-mission", "Mission", "Sacred Scents Mission and Goals"),
    ("sacred-scents-perks", "Member perks", "Sacred Scents Member Perks"),
    ("sacred-scents-questions", "Questions", "Sacred Scents Questions"),
]

TIERS = [
    dict(handle="sacred-scents-votive", name="The Votive", n=1, price=58, tag="Start here",
         blurb="One candle a month, for you.",
         extra=["The Scent Letter in every box"]),
    dict(handle="sacred-scents-vigil", name="The Vigil", n=3, price=162, tag="Good for gifting",
         blurb="Keep one and give two away.",
         extra=["The Scent Letter in every box", "Free gift note"]),
    dict(handle="sacred-scents-altar", name="The Altar", n=6, price=294, tag="Our pick",
         blurb="Enough for a whole home.",
         extra=["The Scent Letter in every box", "Free gift notes",
                "First access if a past scent returns"]),
    dict(handle="sacred-scents-sanctuary", name="The Sanctuary", n=10, price=440, tag="Lowest price per candle",
         blurb="For studios, shops and big households.",
         extra=["The Scent Letter in every box", "Free gift notes",
                "First access if a past scent returns", "A direct line to the makers"]),
]

GLYPH = "M70,4 L124,40 L124,80 L70,110 L124,140 L124,180 L70,216 L16,180 L16,140 L70,110 L16,80 L16,40 Z"


def mark(x=0, y=0, scale=1.0):
    one = (f'<path d="{GLYPH}" stroke-width="8"/><path d="{GLYPH}" stroke-width="6" '
           'transform="translate(70,110) scale(.72) translate(-70,-110)"/>'
           '<path d="M95,24V96M45,124V196" stroke-width="6"/>')
    return (f'<g transform="translate({x},{y}) scale({scale})" fill="none" stroke="currentColor" '
            f'stroke-linejoin="round" stroke-linecap="round">{one}<g transform="translate(135,0)">{one}</g></g>')


LOGO = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="6 -6 253 232" color="#C9A66B" aria-hidden="true">{mark()}</svg>'


def candle(x, y, s=1.0):
    """One small lit candle, 60 wide and 100 tall before scaling."""
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="30" cy="20" r="26" fill="#D4783A" opacity=".22"/>'
            '<path d="M30 4C38 14 38 24 30 28C22 24 22 14 30 4Z" fill="#F3C77A"/><path d="M30 28V38" stroke="#0B0A0D" stroke-width="2"/>'
            '<rect x="5" y="36" width="50" height="62" rx="5" fill="#8A6A3A"/><rect x="5" y="36" width="50" height="13" rx="5" fill="#F0DDB8"/>'
            '<path d="M42 49H55V93Q55 98 50 98H42Z" fill="#5F4724"/><rect x="13" y="60" width="26" height="24" rx="1" fill="#0B0A0D"/>'
            f'<g color="#C9A66B">{mark(16.5, 63.5, .072)}</g></g>')


def group(n):
    rows = {1: [1], 3: [3], 6: [6], 10: [5, 5]}[n]
    s = {1: 1.0, 3: .9, 6: .72, 10: .72}[n]
    out = []
    for r, count in enumerate(rows):
        gap = 62 * s
        x0 = 150 - gap * count / 2 + (12 if r else -12) * (len(rows) > 1)
        y = 104 - 98 * s - (len(rows) - 1 - r) * 30
        out += [candle(round(x0 + i * gap, 1), round(y, 1), s) for i in range(count)]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -8 300 114" role="img" aria-label="{n} candle{"s" if n > 1 else ""}">{"".join(out)}</svg>'


HERO = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 440" role="img" aria-label="Illustration of a lit Sacred Scents candle">'
    '<defs><radialGradient id="ssGlow"><stop stop-color="#E8944A" stop-opacity=".6"/><stop offset="1" stop-color="#E8944A" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="ssJar"><stop stop-color="#5F4724"/><stop offset=".3" stop-color="#B38A4E"/><stop offset=".65" stop-color="#7E5F33"/><stop offset="1" stop-color="#3B2C17"/></linearGradient>'
    '<linearGradient id="ssWax" x2="0" y2="1"><stop stop-color="#FBE6BD"/><stop offset="1" stop-color="#D9B277"/></linearGradient>'
    '<linearGradient id="ssFire" x2="0" y2="1"><stop stop-color="#FFF3D2"/><stop offset=".6" stop-color="#F6BE5F"/><stop offset="1" stop-color="#D4643A"/></linearGradient></defs>'
    '<circle cx="200" cy="130" r="195" fill="url(#ssGlow)"/><ellipse cx="206" cy="418" rx="160" ry="16" fill="#000" opacity=".55"/>'
    '<path d="M80 176H320V390Q320 418 292 418H108Q80 418 80 390Z" fill="url(#ssJar)"/>'
    '<ellipse cx="200" cy="176" rx="120" ry="25" fill="#2A1F10"/><ellipse cx="200" cy="184" rx="110" ry="20" fill="url(#ssWax)"/>'
    '<ellipse cx="200" cy="183" rx="48" ry="9" fill="#FFF3D2"/><path d="M200 182V152" stroke="#1B1821" stroke-width="5" stroke-linecap="round"/>'
    '<path d="M200 52C232 94 230 140 200 156C170 140 172 94 200 52Z" fill="url(#ssFire)"/>'
    '<rect x="126" y="232" width="148" height="146" rx="2" fill="#0B0A0D"/><rect x="133" y="239" width="134" height="132" fill="none" stroke="#C9A66B"/>'
    f'<g color="#C9A66B">{mark(158, 254, .32)}</g>'
    '<text x="200" y="354" text-anchor="middle" fill="#F4EFE6" font-family="Cormorant Garamond,Georgia,serif" font-size="19">Sacred Scents</text></svg>')


def blank(text):
    return f'<span class="ss-blank">{text}</span>'


def photo(text):
    return f'<div class="ss-photo">{text}</div>'


def band(inner, alt=False, cls=""):
    return f'<section class="ss-band{" ss-alt" if alt else ""} {cls}"><div class="ss-in">{inner}</div></section>'


def top(title, text="", h="h2"):
    return f'<div class="ss-top"><{h}>{title}</{h}>{f"<p>{text}</p>" if text else ""}</div>'


def button(label, handle, ghost=False):
    return f'<a class="ss-btn{" ss-ghost" if ghost else ""}" href="/pages/{handle}">{label}</a>'


def tiers():
    cards = []
    for t in TIERS:
        perks = "".join(f"<li>{e}</li>" for e in t["extra"])
        cards.append(
            f'<li class="ss-tier{" ss-pick" if t["tag"] == "Our pick" else ""}">{group(t["n"])}'
            f'<div class="ss-tag">{t["tag"]}</div><h3>{t["name"]}</h3>'
            f'<div class="ss-price">${t["price"]} <small>a month</small></div>'
            f'<p>{t["n"]} candle{"s" if t["n"] > 1 else ""}, ${t["price"] // t["n"]} each</p>'
            f'<ul>{perks}</ul><a class="ss-btn" href="/products/{t["handle"]}">Choose {t["name"].removeprefix("The ")}</a></li>')
    return (f'<ul class="ss-tiers">{"".join(cards)}</ul>'
            '<p class="ss-terms">Your card is charged when you join, then every month until you cancel. '
            'Skip, pause or cancel online from your account at any time.</p>')


def faq(items):
    return "".join(f"<details><summary>{q}</summary>{''.join(f'<p>{p}</p>' for p in a)}</details>" for q, a in items)


SPECS = blank("size in oz, wax, wick, burn hours")
CUTOFF = ("When does my first box ship?",
          ["Join by the 25th and your first box ships in the first week of the next month. "
           "Join after the 25th and you start with the box after that."])
CANCEL = ("Can I skip or cancel?",
          ["Yes. Sign in to your account, open Subscriptions, and skip, pause or cancel in a few clicks. "
           "Do it before your renewal date and you will not be charged for that month."])
SPEC_Q = ("What are the candles made of?", [f"Every candle is hand-poured in small batches: {SPECS}."])
END = ('<section class="ss-band ss-end"><div class="ss-in"><h2>Join by the 25th for the next pour</h2>'
       '<p>Memberships start at $58 a month. Skip or cancel online.</p>'
       f'<div class="ss-act">{button("Choose a membership", "sacred-scents-membership")}</div></div></section>')

HOW = ('<ol class="ss-three"><li><h3>We test hundreds</h3><p>More than 300 scents go across our Selection Table each cycle. '
       'We burn them, compare them and rule them out.</p></li><li><h3>We choose one</h3><p>One scent makes it. It is the only '
       'candle we pour that month, by hand, in small batches.</p></li><li><h3>It comes to you</h3><p>Your box ships in the first '
       'week of the month with The Scent Letter, which tells you what the scent is and why it won.</p></li></ol>')

PAGES = {
    "sacred-scents":
        '<section class="ss-hero"><div class="ss-in"><div><h1>Hundreds are tested. One is chosen.</h1>'
        '<p>A new hand-poured candle at your door every month, picked from more than 300 scents. When the month closes, that scent leaves the shop.</p>'
        f'<div class="ss-act">{button("Choose a membership", "sacred-scents-membership")}{button("See member perks", "sacred-scents-perks", True)}</div>'
        f'<p class="ss-small">From $58 a month. Skip or cancel online.</p></div>{HERO}</div></section>'
        '<div class="ss-stats"><div><b>300+</b>scents tested each cycle</div><div><b>1</b>chosen each month</div><div><b>10 years</b>of pouring by hand</div></div>'
        + band(top("How it works") + HOW)
        + band(top("Choose how many", "Every member gets the same scent. You decide how much of it you want.") + tiers(), alt=True)
        + band('<div class="ss-two"><div><h2>Made by someone who studied scent before candles</h2>'
               '<p style="margin-top:20px">Sacred Scents comes from ten years of pouring candles for shop shelves and, before that, technical work in botanical extraction.</p>'
               f'<div class="ss-act">{button("Read our story", "sacred-scents-story", True)}</div></div>{photo("Photo: you pouring a candle")}</div>')
        + band(top("Before you join") + faq([CUTOFF, CANCEL, SPEC_Q]), alt=True) + END,

    "sacred-scents-membership":
        band(top("One scent a month. You choose how many.", "The price per candle drops as your box gets bigger.", "h1") + tiers())
        + band(top("What happens after you join") +
               '<ul class="ss-line"><li><b>Today</b><div><h3>Your spot is saved</h3><p>You get a confirmation email with a link to manage your membership.</p></div></li>'
               '<li><b>By the 25th</b><div><h3>We close the list and pour</h3><p>We make that month’s candles for the members on the list.</p></div></li>'
               '<li><b>First week</b><div><h3>Your box ships</h3><p>Tracking arrives by email. The scent stays secret until you open the box.</p></div></li>'
               '<li><b>Each month</b><div><h3>You stay in control</h3><p>Shopify emails you before each renewal, so there is time to skip, pause or cancel.</p></div></li></ul>', alt=True)
        + band(top("In every box") +
               f'<ul class="ss-three"><li><h3>The candle</h3><p>{SPECS}</p></li><li><h3>The Scent Letter</h3><p>The name, the notes and where the scent came from.</p></li>'
               f'<li><h3>Shipping</h3><p>US delivery with tracking. {blank("free, or a flat rate?")}</p></li></ul>') + END,

    "sacred-scents-story":
        band(f'<div class="ss-two"><div><h1>Hi, I’m {blank("your name")}</h1>'
             '<p style="margin-top:24px">I have been pouring candles by hand for ten years. They have sat on shop shelves, and they have sold out.</p>'
             '<p>Before candles, I worked in botanical extraction. That is the study of how delicate aromas behave under heat: what survives, what goes flat and what turns bitter. A candle asks the same question every time you light it.</p>'
             f'<p>I started Sacred Scents because {blank("the moment or reason you started, in one or two sentences")}.</p>'
             f'</div>{photo("Photo: your portrait")}</div>')
        + band('<blockquote>Most candles smell best in the jar. Ours are made for hour three, in a real room, with the door open.</blockquote>', alt=True)
        + band(top("How we got here") +
               f'<ul class="ss-line"><li><b>{blank("year")}</b><div><h3>Botanical extraction</h3><p>Learning how heat and pressure change a scent. {blank("where you worked or studied")}</p></div></li>'
               f'<li><b>{blank("year")}</b><div><h3>The first candles</h3><p>Hand-poured and sold in shops. {blank("shop names or cities")}</p></div></li>'
               '<li><b>Now</b><div><h3>Sacred Scents</h3><p>One scent a month, chosen from hundreds and sent to members.</p></div></li></ul>'
               f'<p style="margin-top:28px">The name matters to me because {blank("what “sacred” means to you")}.</p>') + END,

    "sacred-scents-mission":
        band('<h1>Our mission</h1><blockquote style="margin-top:28px;max-width:30ch">To make one candle a month that is worth stopping for.</blockquote>'
             '<p style="margin-top:28px">Most candle shops ask you to scroll through dozens of scents. We do that work for you, and only send the one we would keep for ourselves.</p>')
        + band(top("What we hold ourselves to") +
               '<ul class="ss-three"><li><h3>Choose carefully</h3><p>If a scent does not hold up after hours of burning, it does not ship.</p></li>'
               '<li><h3>Pour by hand</h3><p>Small batches, made for the members on that month’s list.</p></li>'
               '<li><h3>Be easy to leave</h3><p>Skipping and cancelling take a few clicks. We want you here because you like the candles.</p></li></ul>', alt=True)
        + band(top("Our goals for the first year", blank("Suggested goals: keep, change or remove any")) +
               '<ul class="ss-line"><li><b>12 scents</b><div><p>One new candle every month, each chosen from more than 300.</p></div></li>'
               '<li><b>On time</b><div><p>Every box out in the first week of the month.</p></div></li>'
               '<li><b>In the open</b><div><p>The size, wax, wick and burn time listed for every candle we send.</p></div></li>'
               f'<li><b>Giving back</b><div><p>{blank("a cause you want to support, or remove this line")}</p></div></li></ul>') + END,

    "sacred-scents-perks":
        band(top("The longer you stay, the more you get", "Every member earns these, whichever box they choose. " + blank("Suggested perks: keep, change or remove any"), "h1") +
             '<ul class="ss-line"><li><b>Day one</b><div><h3>Your price is locked</h3><p>Join as a founding member and your monthly price stays the same for as long as you stay.</p></div></li>'
             '<li><b>Every box</b><div><h3>The Scent Letter</h3><p>The story of the scent, sent only to members.</p></div></li>'
             '<li><b>Month 3</b><div><h3>A candle care kit</h3><p>A wick trimmer and care card, to help every candle burn evenly.</p></div></li>'
             '<li><b>Month 6</b><div><h3>A bonus candle</h3><p>One extra candle in your box, on us.</p></div></li>'
             '<li><b>Month 12</b><div><h3>A seat at the Selection Table</h3><p>Try the finalists for a coming month and vote on the winner.</p></div></li></ul>')
        + band('<div class="ss-two" style="align-items:start"><div><h2>Bring a friend</h2><p style="margin-top:18px">When a friend joins with your link, you both get '
               + blank("your reward, such as $10 off the next box") + '.</p></div><div><h2>Send it as a gift</h2>'
               '<p style="margin-top:18px">Gift notes are free with The Vigil, The Altar and The Sanctuary. Tell us what to write and we will put it in the box.</p></div></div>', alt=True) + END,

    "sacred-scents-questions":
        band(top("Questions", "Straight answers before you join.", "h1") + faq([
            CUTOFF, CANCEL,
            ("When am I charged?", ["When you join, then once a month on your renewal date until you cancel. You get an email before each renewal."]),
            SPEC_Q,
            ("What if I don’t like a scent?", ["Tell us. We read every message, and it shapes what we choose next. You can also skip any month before your renewal date."]),
            ("Can I buy a past scent again?", ["Not from the shop. If one ever returns, members of The Altar and The Sanctuary hear first."]),
            ("Do you ship outside the United States?", ["Not yet. We ship across the United States with tracking."]),
            ("What if something arrives broken?", ["Send us a photo within 14 days of delivery. We will replace it or refund it, and you don’t need to send it back."]),
            ("Why does my receipt say GiggleMe?", ["Sacred Scents is sold through our GiggleMe store, so you will see that name at checkout and on order emails."]),
        ]) + f'<p style="margin-top:32px">Anything else? Write to {blank("your Sacred Scents email")}.</p>') + END,
}


def tabs(current):
    links = "".join(f'<a href="/pages/{h}"{" aria-current=\"page\"" if h == current else ""}>{label}</a>' for h, label, _ in TABS)
    return (f'<div class="ss-tabs"><div class="ss-in"><a class="ss-brand" href="/pages/sacred-scents">{LOGO}Sacred Scents</a>'
            f'<nav aria-label="Sacred Scents">{links}</nav></div></div>')


def description(t):
    items = "".join(f"<li>{e}</li>" for e in [f'{t["n"]} hand-poured candle{"s" if t["n"] > 1 else ""} of the month’s chosen scent'] + t["extra"])
    return (f'<p>{t["blurb"]} Each month we test more than 300 scents and pour only one.</p><ul>{items}</ul>'
            '<p>Join by the 25th and your first box ships in the first week of the next month.</p>'
            f'<p>${t["price"]} is charged when you join, then every month until you cancel. Skip, pause or cancel online from your account at any time.</p>')


def product_view(t):
    return (f'<section class="ss-band"><div class="ss-in"><div class="ss-two"><div class="ss-photo" style="aspect-ratio:1">'
            f'<div style="width:100%">{group(t["n"])}<p style="margin:20px auto 0">Photo: your {t["n"]}-candle box</p></div></div><div><h1>{t["name"]}</h1>'
            f'<div class="ss-price">${t["price"]} <small>a month</small></div><div class="ss-desc" style="margin:20px 0">{description(t)}</div>'
            '<div style="border:1px solid var(--gold);border-radius:6px;padding:16px 18px"><b>Deliver every month</b><p>Skip, pause or cancel anytime</p></div>'
            '<div class="ss-act"><button class="ss-btn" type="button" data-buy>Subscribe now</button></div>'
            '<p class="ss-small" data-msg role="status">This box and button come from the Shopify Subscriptions app once you add it.</p></div></div></div></section>')


PREVIEW = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sacred Scents store sample</title>
<meta name="claude:search" content="Clickable sample of a candle membership section inside an online store. Tabs for home, membership, story, mission, perks and questions, plus four product pages. Dark with gold lettering and drawn candles. A website mockup or storefront preview.">
%s<style>:root{color-scheme:dark}body{margin:0;background:#0B0A0D;overflow-x:clip}
.note{background:#E8CFA0;color:#0B0A0D;font:15px/1.45 Inter,Arial,sans-serif;padding:10px 18px;text-align:center}
.shop{background:#fff;color:#111;font:600 15px Inter,Arial,sans-serif;display:flex;gap:22px;align-items:center;padding:14px clamp(18px,5vw,56px);overflow-x:auto}
.shop b{font-size:21px;margin-right:auto}.shop span{flex:none}.shop .on{border-bottom:2px solid #111}
.ss button.ss-btn{cursor:pointer;font-family:inherit}[hidden]{display:none!important}
%s</style></head><body><div class="note">Sample only, not live. Dashed gold boxes are for you to fill in.</div>
<div class="shop"><b>GiggleMe</b><span>New Drops</span><span>Best Sellers</span><span>Shop All</span><span class="on">Sacred Scents</span></div>
%s<script>{
const views=[...document.querySelectorAll('[data-view]')];
const show=()=>{const id=location.hash.slice(1),v=views.find(x=>x.dataset.view===id)||views[0];
views.forEach(x=>x.hidden=x!==v);scrollTo(0,0);const c=v.querySelector('nav [aria-current]');if(c)c.parentNode.scrollLeft=c.offsetLeft-c.parentNode.offsetLeft-20};
addEventListener('hashchange',show);show();
document.addEventListener('click',e=>{if(e.target.matches('[data-buy]'))e.target.closest('.ss').querySelector('[data-msg]').textContent='Sample only. In the live store this goes to checkout.'});
}</script></body></html>"""


# Drawings and styles are uploaded once to Shopify > Content > Files, so each page body stays short.
ASSETS = {"ss-logo.svg": LOGO, "ss-hero.svg": HERO, **{f"ss-box-{t['n']}.svg": group(t["n"]) for t in TIERS}}
ALTS = {"ss-logo.svg": "", "ss-hero.svg": "Illustration of a lit Sacred Scents candle",
        **{f"ss-box-{t['n']}.svg": f"{t['n']} candle{'s' if t['n'] > 1 else ''}" for t in TIERS}}


def for_shopify(body):
    """Swap the drawings and styles for their Shopify file URLs, listed in assets.json after upload."""
    urls = json.loads((HERE / "assets.json").read_text()) if (HERE / "assets.json").exists() else {}
    for name, svg in ASSETS.items():
        if name in urls:
            body = body.replace(svg, f'<img src="{urls[name]}" alt="{ALTS[name]}">')
    style = f'<link rel="stylesheet" href="{urls["ss-style.css"]}">' if "ss-style.css" in urls else f"<style>{CSS}</style>"
    return FONTS + style + body


def main():
    (DIST / "assets").mkdir(parents=True, exist_ok=True)
    for name, svg in ASSETS.items():
        (DIST / "assets" / name).write_text(svg)
    (DIST / "assets" / "ss-style.css").write_text(CSS)
    views = []
    for handle, _, _ in TABS:
        body = f'<div class="ss">{tabs(handle)}{PAGES[handle]}</div>'
        (DIST / f"{handle}.html").write_text(for_shopify(body))
        views.append((handle, body))
    views += [(t["handle"], f'<div class="ss">{tabs("sacred-scents-membership")}{product_view(t)}</div>') for t in TIERS]
    html = "".join(f'<main data-view="{h}" {"" if i == 0 else "hidden"}>{b}</main>' for i, (h, b) in enumerate(views))
    html = html.replace('href="/pages/', 'href="#').replace('href="/products/', 'href="#')
    (DIST / "preview.html").write_text(PREVIEW % (FONTS, CSS, html))
    products = [dict(handle=t["handle"], title=f'Sacred Scents: {t["name"]}', price=t["price"], descriptionHtml=description(t)) for t in TIERS]
    (DIST / "products.json").write_text(json.dumps(products, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
