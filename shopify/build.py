"""Builds the Sacred Scents section for the GiggleMe Shopify store.

    python3 shopify/build.py

Writes dist/<handle>.html (the body of each Shopify page), dist/product.json
(the monthly box) and dist/preview.html (a clickable sample of the lot).
Dashed gold blanks, made with blank(), are facts only the owner can supply.
"""
import json
import shutil
from pathlib import Path

HERE = Path(__file__).parent
DIST = HERE / "dist"
CSS = (HERE / "style.css").read_text()
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:'
         'ital,wght@0,400;1,400&family=Inter:wght@400;600&display=swap">')
STYLE_FILE = "ss-style-3.css"

TABS = [
    ("sacred-scents", "Home", "Sacred Scents"),
    ("sacred-scents-membership", "Monthly box", "Sacred Scents Monthly Box"),
    ("sacred-scents-shop", "The scents", "Sacred Scents 2027 Collection"),
    ("sacred-scents-story", "Our story", "Sacred Scents Our Story"),
    ("sacred-scents-mission", "Mission", "Sacred Scents Mission and Goals"),
    ("sacred-scents-perks", "Member perks", "Sacred Scents Member Perks"),
    ("sacred-scents-questions", "Questions", "Sacred Scents Questions"),
]

BOX = dict(handle="sacred-scents-monthly-box", title="Sacred Scents Monthly Box", candles=10, ounces=4)

GLYPH = "M70,4 L124,40 L124,80 L70,110 L124,140 L124,180 L70,216 L16,180 L16,140 L70,110 L16,80 L16,40 Z"


def mark(x=0, y=0, scale=1.0):
    one = (f'<path d="{GLYPH}" stroke-width="8"/><path d="{GLYPH}" stroke-width="6" '
           'transform="translate(70,110) scale(.72) translate(-70,-110)"/>'
           '<path d="M95,24V96M45,124V196" stroke-width="6"/>')
    return (f'<g transform="translate({x},{y}) scale({scale})" fill="none" stroke="currentColor" '
            f'stroke-linejoin="round" stroke-linecap="round">{one}<g transform="translate(135,0)">{one}</g></g>')


LOGO = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="6 -6 253 232" color="#C9A66B" aria-hidden="true">{mark()}</svg>'


def blank(text):
    return f'<span class="ss-blank">{text}</span>'


def photo(name, alt, cls=""):
    """A real photo from shopify/photos, or its Shopify file once uploaded."""
    return f'<img class="{f"ss-pic {cls}".strip()}" src="{name}" alt="{alt}">'


def space(text):
    return f'<div class="ss-photo">{text}</div>'


def band(inner, alt=False, cls=""):
    classes = " ".join(c for c in ["ss-band", "ss-alt" if alt else "", cls] if c)
    return f'<section class="{classes}"><div class="ss-in">{inner}</div></section>'


def top(title, text="", h="h2"):
    return f'<div class="ss-top"><{h}>{title}</{h}>{f"<p>{text}</p>" if text else ""}</div>'


def button(label, handle, ghost=False):
    return f'<a class="ss-btn{" ss-ghost" if ghost else ""}" href="/pages/{handle}">{label}</a>'


def faq(items):
    return "".join(f"<details><summary>{q}</summary>{''.join(f'<p>{p}</p>' for p in a)}</details>" for q, a in items)


LIT = photo("ss-candles-lit.jpg", "Three lit Sacred Scents candles in black tins")
SEALS = photo("ss-seals-top.jpg", "Sacred Scents candles from above, each with a sacred-geometry seal in the wax")
SHELF = photo("ss-testing-shelf.jpg", "Shelves of test candles in different colors and scents", "ss-wide")

# Launch prices the owner set on 31 December 2026: (dates, monthly, yearly). They end March 15, 2027.
# The owner's likely standard price after that is not final, so no page names it.
SALES = [("Through January 15", 55, 550), ("January 16 to February 15", 65, 650), ("February 16 to March 15", 75, 750)]
PRICES = ('<ul class="ss-prices">' + "".join(
    f"<li><span>{when}</span><b>${month} a month</b><span>or ${year} for the year</span></li>" for when, month, year in SALES) + "</ul>")
TERMS = ("Your card is charged when you join, then every month or every year, whichever you pick, until you cancel. "
         "Skip, pause or cancel online from your account at any time.")
SAGE = ("Every candle has pure sage extract in it. People have long turned to sage to clear the energy of a space. "
        "We tested ours to make sure it never gets in the way of the month’s scent.")

CUTOFF = ("When does my first box ship?",
          ["Join by the 25th and your first box ships in the first week of the next month. "
           "Join after the 25th and you start with the box after that."])
CANCEL = ("Can I skip or cancel?",
          ["Yes. Sign in to your account, open Subscriptions, and skip, pause or cancel in a few clicks. "
           "Do it before your renewal date and you will not be charged for that month."])
WHY_TEN = ("Why ten candles?",
           ["So you can light one every day. Each 4 oz candle burns for more than 24 hours. At about 8 hours a day, "
            "one candle lasts around 3 days and ten last the month.",
            "Burn for up to 4 hours at a time, then let the candle cool for 2 hours before you light it again."])

BUY = ('<div class="ss-buy"><h3>The Monthly Box</h3>'
       f'<p>Launch prices</p>{PRICES}<p class="ss-small">Pay for the year and get 12 months for the price of 10.</p>'
       '<ul><li>Ten 4 oz candles in the month’s chosen scent</li><li>More than 24 hours of burn time in each one</li>'
       '<li>Pure sage extract in every candle</li><li>The Scent Letter, with the story behind the scent</li></ul>'
       f'<a class="ss-btn" href="/products/{BOX["handle"]}">Start my monthly box</a><p class="ss-small">{TERMS}</p></div>')

END = band('<h2>Join by the 25th for the next box</h2><p>Ten candles a month. Skip or cancel online.</p>'
           f'<div class="ss-act">{button("See the monthly box", "sacred-scents-membership")}</div>', cls="ss-end")

HOW = ('<ol class="ss-three"><li><h3>We test hundreds</h3><p>Hundreds of scents are poured, cured and burned side by side '
       'on our testing shelf.</p></li><li><h3>We choose the month’s scent</h3><p>Then we pour it by hand in small batches, '
       'from a recipe we keep secret.</p></li><li><h3>You get a month of candles</h3><p>Ten candles ship to your door in the '
       'first week of the month.</p></li></ol>')

DAYS = ('<div class="ss-days" role="img" aria-label="Ten candles, about three days each, cover a 30-day month">'
        + "".join(f'<div><b>{i + 1}</b><span>Days {i * 3 + 1}–{i * 3 + 3}</span></div>' for i in range(10)) + "</div>")

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
YEAR = '<ol class="ss-year">' + "".join(
    f'<li><b>{m}</b><span>{"First scent, coming soon" if i == 0 else "To be chosen"}</span></li>' for i, m in enumerate(MONTHS)) + "</ol>"

PAGES = {
    "sacred-scents":
        '<section class="ss-hero"><div class="ss-in"><div><h1>A candle for every day of the month</h1>'
        '<p>We test hundreds of scents, choose one for the month and send you ten hand-poured candles. Each has pure sage extract in it.</p>'
        f'<div class="ss-act">{button("See the monthly box", "sacred-scents-membership")}{button("See the scents", "sacred-scents-shop", True)}</div>'
        f'<p class="ss-small">Launch prices start at $55 a month and end March 15, 2027. Skip or cancel online.</p></div>{LIT}</div></section>'
        '<div class="ss-stats"><div><b>10</b>candles in every box</div><div><b>24+</b>hours of burn time in each</div><div><b>12</b>new scents in 2027</div></div>'
        + band(top("How it works") + HOW)
        + band(top("Ten candles, one month", "Light one for about 8 hours a day, in burns of up to 4 hours, and each candle lasts around 3 days. "
                   "One candle fills a bedroom or living room.") + DAYS, alt=True)
        + band(f'<div class="ss-two">{SEALS}<div><h2>Pure sage in every candle</h2><p style="margin-top:20px">{SAGE}</p>'
               '<p>Light one when you want to reset a room, or take a quiet moment to clear your head.</p></div></div>')
        + band(f'<div class="ss-two"><div>{top("Start with the monthly box", "Every member gets the same ten candles, in the scent chosen for that month.")}</div>{BUY}</div>', alt=True)
        + band(top("Every scent joins the shop", "Members get each new scent first. After that you can buy it in the shop, and by the end of 2027 there will be twelve.")
               + YEAR + f'<div class="ss-act">{button("See the 2027 scents", "sacred-scents-shop", True)}</div>')
        + band(top("Before you join") + faq([WHY_TEN, CUTOFF, CANCEL]), alt=True) + END,

    "sacred-scents-membership":
        band(f'<div class="ss-two"><div><h1>Ten candles. One new scent. Every month.</h1>'
             '<p style="margin-top:22px">Enough to keep a candle going every day, in a scent you haven’t had before.</p>'
             f'<div style="margin-top:28px">{SEALS}</div></div>{BUY}</div>')
        + band(top("How ten candles cover a month", "About 8 hours a day, in burns of up to 4 hours. Each candle lasts around 3 days.") + DAYS, alt=True)
        + band(top("What’s in every candle") +
               f'<ul class="ss-three"><li><h3>4 oz, 24+ hours</h3><p>One candle fills a bedroom or living room. {blank("wax and wick type")}</p></li>'
               f'<li><h3>Pure sage extract</h3><p>{SAGE}</p></li>'
               '<li><h3>A sacred-geometry seal</h3><p>Cast in contrasting wax and set flush with the top, so it melts into the pool as the candle burns.</p></li></ul>')
        + band(top("What happens after you join") +
               '<ul class="ss-line"><li><b>Today</b><div><h3>Your spot is saved</h3><p>You get a confirmation email with a link to manage your membership.</p></div></li>'
               '<li><b>By the 25th</b><div><h3>We close the list and pour</h3><p>We make that month’s candles for the members on the list.</p></div></li>'
               f'<li><b>First week</b><div><h3>Your box ships</h3><p>US delivery with tracking. {blank("free, or a flat rate?")}</p></div></li>'
               '<li><b>Each month</b><div><h3>You stay in control</h3><p>You get an email before each renewal, so there is time to skip, pause or cancel.</p></div></li></ul>', alt=True) + END,

    "sacred-scents-shop":
        band(top("Twelve scents by the end of 2027", "We choose a new scent every month. Members get it first, then it joins the shop so you can come back to your favorites.", "h1") + YEAR)
        + band(f'<div class="ss-two">{SHELF}<div><h2>The recipe stays with us</h2><p style="margin-top:20px">Every scent on this shelf was mixed, poured and burned by hand. '
               'You can buy the candles we choose, but the recipes are our secret, so nobody else can copy them.</p></div></div>', alt=True)
        + band(top("Want them all?", "The monthly box brings you every new scent as it is chosen. Single candles from the shop are " + blank("price for one candle") + " each.")
               + f'<div class="ss-act" style="margin-top:0">{button("See the monthly box", "sacred-scents-membership")}</div>') + END,

    "sacred-scents-story":
        band(f'<div class="ss-two"><div><h1>Hi, I’m {blank("your name")}</h1>'
             '<p style="margin-top:24px">I have been pouring candles by hand for ten years. They have sat on shop shelves, and they have sold out.</p>'
             '<p>Before candles, I worked in botanical extraction. That is the study of how delicate aromas behave under heat: what survives, what goes flat and what turns bitter. A candle asks the same question every time you light it.</p>'
             f'<p>I started Sacred Scents because {blank("the moment or reason you started, in one or two sentences")}.</p>'
             f'</div>{space("Photo: your portrait")}</div>')
        + band('<blockquote>I highly believe the energy that goes in also flows out.</blockquote>', alt=True)
        + band(f'<div class="ss-two">{SHELF}<div><h2>Hundreds of tests, one shelf at a time</h2><p style="margin-top:20px">Every scent is poured, left to cure and then burned. '
               'I judge how it fills a room, how evenly it melts and how it smells an hour later. The best one becomes the scent of the month.</p>'
               '<p>The recipe is mine, and it stays a secret.</p></div></div>')
        + band(top("How we got here") +
               f'<ul class="ss-line"><li><b>{blank("year")}</b><div><h3>Botanical extraction</h3><p>Learning how heat and pressure change a scent. {blank("where you worked or studied")}</p></div></li>'
               f'<li><b>{blank("year")}</b><div><h3>The first candles</h3><p>Hand-poured and sold in shops. {blank("shop names or cities")}</p></div></li>'
               '<li><b>2027</b><div><h3>A new scent every month</h3><p>Twelve hand-poured scents, all in the shop by the end of the year.</p></div></li></ul>'
               f'<p style="margin-top:28px">The name matters to me because {blank("what “sacred” means to you")}.</p>', alt=True) + END,

    "sacred-scents-mission":
        band('<h1>Our mission</h1><blockquote style="margin-top:28px;max-width:30ch">To keep a beautiful candle burning in your home every day.</blockquote>'
             '<p style="margin-top:28px">That is why the box holds ten candles, and why we test hundreds of scents before we choose the next one.</p>')
        + band(top("What we hold ourselves to") +
               '<ul class="ss-three"><li><h3>Choose carefully</h3><p>If a scent does not hold up after hours of burning, it does not ship.</p></li>'
               '<li><h3>Pour by hand</h3><p>Small batches, with pure sage extract in every candle.</p></li>'
               '<li><h3>Be easy to leave</h3><p>Skipping and cancelling take a few clicks. We want you here because you like the candles.</p></li></ul>', alt=True)
        + band(top("Our goals for 2027", blank("Suggested goals: keep, change or remove any")) +
               '<ul class="ss-line"><li><b>12 scents</b><div><p>A new hand-poured scent chosen every month, with all twelve in the shop by the end of the year.</p></div></li>'
               '<li><b>On time</b><div><p>Every box out in the first week of the month.</p></div></li>'
               '<li><b>Every day</b><div><p>Enough candles in each box to light one every day of the month.</p></div></li>'
               f'<li><b>Giving back</b><div><p>{blank("a cause you want to support, or remove this line")}</p></div></li></ul>') + END,

    "sacred-scents-perks":
        band(top("The longer you stay, the more you get", "Every member earns these. " + blank("Suggested perks: keep, change or remove any"), "h1") +
             f'<ul class="ss-line"><li><b>Day one</b><div><h3>A launch price</h3><p>Join by March 15, 2027 and you start at a launch price. {blank("does it stay the same after the sale ends?")}</p></div></li>'
             '<li><b>Every month</b><div><h3>The new scent first</h3><p>Your box arrives before the scent goes on sale in the shop, with The Scent Letter inside.</p></div></li>'
             '<li><b>Month 3</b><div><h3>A candle care kit</h3><p>A wick trimmer and care card, to help every candle burn evenly.</p></div></li>'
             '<li><b>Month 6</b><div><h3>A bonus candle</h3><p>An extra candle from the shop, in the scent you choose.</p></div></li>'
             '<li><b>Month 12</b><div><h3>A vote on the next scent</h3><p>Try the finalists for a coming month and help choose the winner.</p></div></li></ul>')
        + band('<div class="ss-two" style="align-items:start"><div><h2>Bring a friend</h2><p style="margin-top:18px">When a friend joins with your link, you both get '
               + blank("your reward, such as $10 off the next box") + '.</p></div><div><h2>Send it as a gift</h2>'
               '<p style="margin-top:18px">Gift notes are free. Tell us what to write and we will put it in the box.</p></div></div>', alt=True) + END,

    "sacred-scents-questions":
        band(top("Questions", "Straight answers before you join.", "h1") + faq([
            WHY_TEN, CUTOFF, CANCEL,
            ("When am I charged?", ["When you join, then once a month or once a year on your renewal date, depending on the plan you pick, until you cancel. You get an email before each renewal."]),
            ("What do I get if I pay for the year?", ["A box every month for 12 months. During the launch you pay for 10 of them. "
                                                     + blank("your refund rule if a yearly member cancels early")]),
            ("How big a room does one candle fill?", ["One 4 oz candle fills a bedroom or a living room."]),
            ("Will I smell the sage?", [SAGE]),
            ("Can I buy a scent again?", ["Yes. After members get it, each month’s scent joins the shop. By the end of 2027 there will be twelve to choose from."]),
            ("What’s in the recipe?", [f"The exact scent recipe is our secret. Every candle has pure sage extract, and we use {blank('wax and wick type')}. "
                                       "If you have an allergy, write to us before you order."]),
            ("Do you ship outside the United States?", ["Not yet. We ship across the United States with tracking."]),
            ("What if something arrives damaged?", ["Send us a photo within 14 days of delivery. We will replace it or refund it, and you don’t need to send it back."]),
            ("Why does my receipt say GiggleMe?", ["Sacred Scents is sold through our GiggleMe store, so you will see that name at checkout and on order emails."]),
        ]) + f'<p style="margin-top:32px">Anything else? Write to {blank("your Sacred Scents email")}.</p>') + END,
}


def tabs(current):
    links = "".join('<a href="/pages/{}"{}>{}</a>'.format(h, ' aria-current="page"' if h == current else "", label) for h, label, _ in TABS)
    return (f'<div class="ss-tabs"><div class="ss-in"><a class="ss-brand" href="/pages/sacred-scents">{LOGO}Sacred Scents</a>'
            f'<nav aria-label="Sacred Scents">{links}</nav></div></div>')


DESCRIPTION = ('<p>Ten hand-poured 4 oz candles a month, in a new scent chosen from hundreds of tests.</p>'
               '<ul><li>More than 24 hours of burn time in each candle, enough to light one every day of the month</li>'
               '<li>One candle fills a bedroom or living room</li><li>Pure sage extract in every candle, tested so it never gets in the way of the scent</li>'
               '<li>The Scent Letter, with the story behind the scent</li></ul>'
               '<p>Burn for up to 4 hours at a time.</p>'
               '<p>Join by the 25th and your first box ships in the first week of the next month.</p>'
               f'<p>{TERMS}</p>')


def product_view():
    return (f'<section class="ss-band"><div class="ss-in"><div class="ss-two" style="align-items:start">{SEALS}<div><h1>Monthly Box</h1>'
            f'{PRICES}<div class="ss-desc" style="margin:20px 0">{DESCRIPTION}</div>'
            '<div style="border:1px solid var(--gold);border-radius:6px;padding:16px 18px"><b>Pay monthly</b><p>Skip, pause or cancel anytime</p></div><div style="border:1px solid var(--line);border-radius:6px;padding:16px 18px;margin-top:10px"><b>Pay yearly</b><p>12 months for the price of 10</p></div>'
            '<div class="ss-act"><button class="ss-btn" type="button" data-buy>Subscribe now</button></div>'
            '<p class="ss-small" data-msg role="status">This box and button come from the Shopify Subscriptions app once the plans are set up.</p></div></div></div></section>')


PREVIEW = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sacred Scents store sample</title>
<meta name="claude:search" content="Clickable sample of a candle membership section inside an online store. Tabs for home, the monthly box, a year of scents, story, mission, perks and questions, plus a product page. Dark with gold lettering and candle photos. A website mockup or storefront preview.">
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


# The logo, photos and styles are uploaded once to Shopify > Content > Files, so each page body stays short.
def for_shopify(body):
    """Point a page body at its Shopify file URLs, listed in assets.json after upload."""
    urls = json.loads((HERE / "assets.json").read_text())
    body = body.replace(LOGO, f'<img src="{urls["ss-logo.svg"]}" alt="">')
    for name, url in urls.items():
        body = body.replace(f'src="{name}"', f'src="{url}"')
    return f'{FONTS}<link rel="stylesheet" href="{urls.get(STYLE_FILE, STYLE_FILE)}">{body}'


def main():
    shutil.rmtree(DIST, ignore_errors=True)
    (DIST / "assets").mkdir(parents=True)
    (DIST / "assets" / "ss-logo.svg").write_text(LOGO)
    (DIST / "assets" / STYLE_FILE).write_text(CSS)
    for picture in (HERE / "photos").iterdir():
        shutil.copy(picture, DIST / picture.name)
    views = []
    for handle, _, _ in TABS:
        body = f'<div class="ss">{tabs(handle)}{PAGES[handle]}</div>'
        (DIST / f"{handle}.html").write_text(for_shopify(body))
        views.append((handle, body))
    views.append((BOX["handle"], f'<div class="ss">{tabs("sacred-scents-membership")}{product_view()}</div>'))
    html = "".join(f'<main data-view="{h}" {"" if i == 0 else "hidden"}>{b}</main>' for i, (h, b) in enumerate(views))
    html = html.replace('href="/pages/', 'href="#').replace('href="/products/', 'href="#')
    (DIST / "preview.html").write_text(PREVIEW % (FONTS, CSS, html))
    (DIST / "product.json").write_text(json.dumps({**BOX, "descriptionHtml": DESCRIPTION}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
