#!/usr/bin/env python3
"""Build LoboStack sales playbooks (00 one-pager + 4 campaigns). Dec 22."""
import re, os, html as H

OUT = os.path.dirname(os.path.abspath(__file__))
LOGO_SRC = "/Users/anthonylobosco/Desktop/00 Bunker/3 Marketing/Lobo Stack/Lobo Stack logo - LoboAI colors (dark bg).svg"
svg = open(LOGO_SRC).read()
svg = svg[svg.find("<svg"):]
svg = re.sub(r'width="[^"]+" height="[^"]+"', 'height="40" width="93"', svg, count=1)

BOOK = "https://brand.loboit.com/widget/bookings/lobostack-stack-review"
BASE = "https://neighborbee.github.io/lobostack-preview/"
SAMPLE = BASE + "sample-stack-review.html"
LIB = BASE + "library.html"
SEAT = BASE + "playbook-new-in-the-seat.html"
BILL = BASE + "bill-check.html"
RENEW = BASE + "renewal-playbook.html"

CSS = """
:root{--navy:#0B1F3A;--navy2:#14213D;--org:#E8622C;--org2:#F6B08F;--ink:#14213D;--sub:#4A5568;--line:#E2E8F0;--bg:#F5F7FB}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,system-ui,sans-serif;color:var(--ink);background:var(--bg);-webkit-font-smoothing:antialiased;font-size:15px;line-height:1.55}
h1,h2,h3{font-family:"Plus Jakarta Sans",Inter,sans-serif;letter-spacing:-.02em;line-height:1.15}
a{color:var(--org);font-weight:600;word-break:break-word}
.doc{max-width:900px;margin:32px auto;background:#fff;box-shadow:0 10px 40px rgba(11,31,58,.08);border-radius:14px;overflow:hidden}
.cover{background:var(--navy);color:#fff;padding:30px 48px 30px}
.cover .top{display:flex;justify-content:space-between;align-items:center}
.pill{display:inline-block;border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:5px 12px;font-size:10.5px;font-weight:700;letter-spacing:.14em}
.cover .lib{font-family:"Plus Jakarta Sans";font-size:12px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:var(--org2);margin-top:22px}
.cover h1{font-size:38px;font-weight:800;margin:8px 0 10px}
.cover .sub{font-size:16.5px;color:#D5DDEA;max-width:700px;line-height:1.5}
section{padding:26px 48px 8px}
.eb{font-size:11px;font-weight:800;letter-spacing:.14em;color:var(--org);text-transform:uppercase;margin-bottom:6px}
h2{font-size:23px;font-weight:700;margin-bottom:10px}
h3{font-size:15.5px;font-weight:700;margin:14px 0 6px}
p{margin-bottom:8px} .lead{font-size:16px;color:var(--sub)}
ul.dot{margin:2px 0 8px 20px} ul.dot li{margin:3px 0} ul.dot li::marker{color:var(--org)}
.box{background:var(--bg);border-left:4px solid var(--org);border-radius:8px;padding:12px 16px;margin:12px 0;font-size:14px}
.box b{font-family:"Plus Jakarta Sans"}
.warn{background:#FFF5F0;border:1px solid #F6B08F;border-left:5px solid #D64545;border-radius:8px;padding:10px 16px;margin:14px 0 4px;font-size:13px}
.warn b:first-child{font-family:"Plus Jakarta Sans";color:#B23A2E}
.warn ul{margin:4px 0 0 18px} .warn li{margin:2px 0}
table{width:100%;border-collapse:collapse;font-size:13px}
th{background:var(--navy);color:#fff;text-align:left;font-family:"Plus Jakarta Sans";font-weight:700;padding:8px 9px;font-size:11.5px}
td{border:1px solid var(--line);padding:8px 9px;vertical-align:top}
td.k{font-weight:700;font-family:"Plus Jakarta Sans";background:#FBFCFE;white-space:nowrap}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:8px}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:8px}
.card{border:1px solid var(--line);border-radius:12px;padding:12px 14px;border-top:4px solid var(--org)}
.card.b{border-top-color:var(--navy)} .card h3{margin-top:0}
.card .n{font-family:"Plus Jakarta Sans";font-weight:800;color:var(--org);font-size:12px;letter-spacing:.12em;text-transform:uppercase}
.big{font-family:"Plus Jakarta Sans";font-size:19px;font-weight:700;color:var(--navy);line-height:1.35;border-left:5px solid var(--org);padding:4px 0 4px 14px;margin:8px 0 10px}
.step{display:flex;gap:14px;padding:12px 0;border-bottom:1px solid var(--line)}
.step:last-child{border-bottom:0}
.step .d{flex:0 0 92px}
.step .d b{display:block;background:var(--navy);color:#fff;font-family:"Plus Jakarta Sans";font-weight:800;border-radius:8px;padding:6px 8px;font-size:12px;text-align:center}
.step .d small{display:block;text-align:center;font-size:10.5px;color:var(--sub);margin-top:4px;font-weight:600}
.step .c{flex:1;min-width:0}
.step h3{margin:2px 0 4px}
.tpl{border:1px dashed #9AA8BD;border-radius:10px;padding:10px 14px;background:#FBFCFE;font-size:13.5px;margin:6px 0 6px;line-height:1.5}
.tpl p{margin-bottom:6px}.tpl p:last-child{margin-bottom:0}
.tpl.alt{border-color:var(--org2);background:#FFF9F5}
.tag{display:inline-block;font-size:9.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;border-radius:999px;padding:2px 8px;margin-right:6px;vertical-align:1px}
.tag.src{background:#E6ECF5;color:var(--navy)} .tag.test{background:#FCE3D7;color:#B4471C} .tag.draft{background:#FFF0C2;color:#7A5A00}
.note{font-size:12.5px;color:var(--sub)}
.obj td:first-child{width:30%;font-weight:600}
.ladder{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.ladder .r{background:var(--bg);border-radius:12px;padding:12px 14px;position:relative}
.ladder .r b{font-family:"Plus Jakarta Sans";font-size:15px;color:var(--navy);display:block}
.ladder .r small{font-size:10.5px;font-weight:800;letter-spacing:.12em;color:var(--org);text-transform:uppercase}
.nums{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:6px}
.nums div{background:var(--navy);color:#fff;border-radius:12px;padding:12px 14px}
.nums b{font-family:"Plus Jakarta Sans";font-size:15px;color:var(--org2);display:block}
.nums span{font-size:12.5px;color:#D5DDEA}
.cta{background:var(--navy);color:#fff;padding:22px 48px;text-align:center;margin-top:18px}
.cta b{font-family:"Plus Jakarta Sans";font-size:17px}
.cta p{color:#D5DDEA;margin:4px 0 0;font-size:13.5px}
.cta a{color:var(--org2)}
@page{size:Letter;margin:0.42in 0.45in 0.55in}
@media print{
 body{background:#fff;font-size:11px;line-height:1.42}
 .doc{margin:0;box-shadow:none;border-radius:0;max-width:none}
 .cover{padding:18px 26px 18px;border-radius:12px}
 .cover h1{font-size:28px;margin:4px 0 6px} .cover .lib{margin-top:12px;font-size:10px} .cover .sub{font-size:13px}
 section{padding:12px 4px 0}
 h2{font-size:18px;margin-bottom:6px} h3{font-size:13px;margin:8px 0 4px}
 .lead{font-size:13px} .big{font-size:15px}
 table{font-size:10.6px} td,th{padding:5px 7px}
 .tpl{font-size:10.6px;padding:6px 10px;margin:3px 0 4px} .tpl p{margin-bottom:3px}
 .step{padding:7px 0} .step .d{flex-basis:78px}
 .box,.warn{font-size:11px;padding:8px 12px;margin:8px 0}
 .card{padding:9px 11px}
 .cta{border-radius:12px;padding:12px 20px;margin-top:10px} .cta b{font-size:14px} .cta p{font-size:11.5px}
 .pb{break-before:page}
 .cta.np{display:none}
 .note{font-size:10px} .warn ul{columns:2;column-gap:18px} .warn li{break-inside:avoid} .card p{margin-bottom:2px}
 .step,.card,tr,.box,.warn,.tpl,.nums div,.ladder .r{break-inside:avoid}
 h2,h3,.eb{break-after:avoid}
 a{text-decoration:none}
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
@media(max-width:700px){section,.cover,.cta{padding:22px 18px}.two,.three,.ladder,.nums{grid-template-columns:1fr}.step{flex-direction:column}.step .d{flex-basis:auto;width:110px}}
"""

ONEPAGE_CSS = """
@page{size:Letter;margin:0.32in 0.4in 0.42in}
@media print{
 body{font-size:8.9px;line-height:1.3}
 .ladder{gap:7px} .nums{gap:7px}
 .cover{padding:11px 18px 11px} .cover h1{font-size:21px;margin:2px 0 3px} .cover .lib{margin-top:4px;font-size:8.5px} .cover .sub{font-size:10.4px}
 .cover svg{height:26px;width:60px}
 section{padding:6px 2px 0}
 h2{font-size:12.5px;margin-bottom:3px} .eb{font-size:8px;margin-bottom:1px}
 .big{font-size:11.5px;margin:3px 0 4px;padding:2px 0 2px 9px}
 p{margin-bottom:3px}
 table{font-size:8.6px} td,th{padding:3px 5px} th{font-size:8.4px}
 .ladder .r{padding:6px 8px} .ladder .r b{font-size:10.5px}
 .nums div{padding:6px 9px} .nums b{font-size:10.5px} .nums span{font-size:8.8px}
 .warn{font-size:8.6px;padding:5px 10px;margin:5px 0 0}
 .two{gap:10px;margin-top:2px}
 ul.dot{margin:1px 0 3px 14px} ul.dot li{margin:1px 0}
 .cta{padding:6px 14px;margin-top:6px} .cta b{font-size:10.5px} .cta p{font-size:8.8px;margin:0}
 .note{font-size:8.8px} .warn ul{columns:2;column-gap:18px} .warn li{break-inside:avoid}
}
"""

def esc(s):
    return s  # copy is hand-written HTML-safe

def page(title, eyebrow, h1, sub, body, extra_css="", pill="SALES PLAYBOOK"):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{title} | LoboStack</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}{extra_css}</style></head><body><div class="doc">
<header class="cover"><div class="top">{svg}<span class="pill">{pill} · DEC 22, 2026</span></div>
<div class="lib">{eyebrow}</div><h1>{h1}</h1><div class="sub">{sub}</div></header>
{body}
</div></body></html>"""

def constraints(extra=""):
    return f"""<div class="warn"><b>Right now (check before any send)</b>
<ul>
<li><b>DM hold Dec 23 to Jan 4.</b> No LinkedIn DMs and no MSP DMs or connects. Everything restarts Monday, Jan 5.</li>
<li><b>LinkedIn invites: 150 max per rolling 7 days</b>, shared across every campaign here and LoboAI. Count manual and automated invites.</li>
<li><b>Personal contacts:</b> every DM or reply to someone Anthony knows needs Anthony's yes first.</li>
<li><b>Target lists:</b> sends wait for Anthony's yes on the list.{extra}</li>
</ul></div>"""

def tpl(text, kind="src", label="Script"):
    paras = "".join(f"<p>{p}</p>" for p in text.strip().split("\n\n"))
    cls = "tpl" if kind == "src" else "tpl alt"
    return f'<div><span class="tag {kind}">{label}</span></div><div class="{cls}">{paras}</div>'

def step(day, when, title, content):
    return f"""<div class="step"><div class="d"><b>{day}</b><small>{when}</small></div><div class="c"><h3>{title}</h3>{content}</div></div>"""

def cta(np=False):
    return f"""<div class="cta{' np' if np else ''}"><b>Every play ends in one place: the free 15-minute Stack Review.</b>
<p>Booking calendar: <a href="{BOOK}">{BOOK}</a></p></div>"""

HAROON_OBJ = """<table class="obj"><tr><th>They say</th><th>Haroon says</th></tr>
<tr><td>"We have an MSP."</td><td>"Great, we work alongside MSPs. They run the tech; we watch the contracts and bills they usually don't touch."</td></tr>
<tr><td>"No budget."</td><td>"There's no cost. Providers pay us and your price is the same as buying direct."</td></tr>
<tr><td>"Is this an audit? We're fine."</td><td>"Not a grade, just a map. Most teams find at least one renewal date they'd lost track of."</td></tr>
<tr><td>"Send me something."</td><td>"Happy to. I'll send a one-page sample. Can I hold 15 minutes for after you've looked?" (Send the sample Stack Review.)</td></tr>
<tr><td>"Not a priority."</td><td>"Fair. When's your next big renewal? I'll reach out 90 days before it." (Log the date.)</td></tr>
<tr><td>"Who are you again?"</td><td>"LoboStack, technology advisors. Anthony has worked with teams like MBIA, Tronox and the NYC Department of Correction." Save "almost three decades in tech, always on the customer's side" for here.</td></tr>
</table>"""

QUALIFY = """<ol class="dot" style="margin-left:22px">
<li>How many people and locations?</li>
<li>Who makes the tech calls: you, IT or an outside MSP?</li>
<li>What renews in the next 12 months?</li>
<li>How many mobile lines?</li>
<li>What's not working that costs you time or customers?</li></ol>"""

VOICEMAIL = tpl("Hi {First}, Haroon from LoboStack. We help IT leaders stay ahead of phone, mobile and internet renewals, at no cost to you. I'll send a quick note on LinkedIn. Talk soon.", label="Voicemail, under 20 seconds")

def haroon_block(question_line, question_label):
    return f"""<h3>Haroon's call (get to the question in 15 seconds)</h3><div class="two"><div>
{tpl('Hi {First}, this is Haroon from LoboStack. I\'ll be quick. Did I catch you at an OK time for 30 seconds?', label='Opener')}
{tpl('We help IT leaders get every vendor and renewal date on one page. ' + question_line, label='Why I\'m calling + ' + question_label)}
{tpl('That\'s what we hear most. Here\'s what we\'d suggest: a free Stack Review. One 15-minute call with Anthony. Within 5 days you get one page with every vendor, every renewal date, a check of your bills and your top 3 moves. Providers pay us, so your price is the same as buying direct. Does {day} or {day} work?', label='If they don\'t know or say never')}
</div><div><h3 style="margin-top:0">Qualify: ask 2 or 3, write the answers in the Haroon sheet</h3>{QUALIFY}{VOICEMAIL}</div></div>
"""

# ---------------------------------------------------------------- 00 one-pager
def build_00():
    body = f"""
<section>
<div class="two">
<div>
<div class="eb">What it is</div>
<p><b>LoboStack is a technology advisory that puts every vendor, contract and renewal date on one page for IT leaders at companies of 50 to 1,000 people, then helps them choose and renegotiate before anything renews.</b> Phones, mobility, network, security, cloud and AI.</p>
<div class="eb" style="margin-top:6px">Who buys</div>
<p>Director of IT, VP of IT, CIO and IT Manager at companies of 50 to 1,000 people. COO or owner only when there is no IT leader. <b>Mainly new in the seat</b> (they inherited the stack and need a map fast), then leaders who've run it for years.</p>
<div class="eb" style="margin-top:6px">The problem</div>
<ul class="dot"><li>They can't name every vendor, contract and renewal date, especially if they just took over</li><li>Contracts quietly auto-renew at higher prices</li><li>Bills carry unused seats, idle mobile lines and billing errors</li><li>No time to shop the market</li></ul>
</div>
<div>
<div class="eb">Positioning line</div>
<div class="big">Every vendor, contract and renewal date. On one page. Before the next one renews.</div>
<div class="eb">30-second pitch</div>
<p>"We help IT leaders get every vendor, contract and renewal date on one page. When you took the role, did anyone hand you that list? Most say no. So we start with a free Stack Review: a 15-minute call, then within 5 business days you get one page with every vendor, every renewal date with its notice deadline, a bill check and your top 3 moves. Anthony walks you through it in a second 15 minutes. Providers pay us the same fee they pay any partner, so your price is the same as buying direct. You see every option and you pick."</p>
</div></div>
</section>
<section>
<div class="eb">The offer ladder and how money is made</div>
<div class="ladder">
<div class="r"><small>1 · Free</small><b>Stack Review</b>15-minute call. In 5 business days: every vendor and contract on one page, every renewal and notice deadline, a bill check and the top 3 moves. Second 15-minute walkthrough.</div>
<div class="r"><small>2 · When something needs replacing</small><b>Choose</b>At least 3 provider options side by side. They pick; we negotiate before anything renews.</div>
<div class="r"><small>3 · Ongoing</small><b>Renewal Watch</b>Alerts 180, 90 and 30 days out, a quarterly bill check and problems handled. One letter of agency starts it. Cancel anytime.</div>
</div>
<p class="note" style="margin-top:4px"><b>Money:</b> providers pay us through Telarus, the same fee from any provider, so the buyer pays the same as buying direct. Telarus residuals are the core income. Bill recovery: a planned pilot with Anders Mikkelsen (Berlin Pacific, not contacted yet); BCOM and other expense management firms for bigger jobs.</p>
</section>
<section>
<div class="eb">The 4 campaigns</div>
<table><tr><th>Campaign</th><th>Who</th><th>Trigger</th><th>Hook asset</th><th>First message</th><th>Goal</th></tr>
<tr><td class="k">01 New in the Seat<br><span class="note">PRIMARY</span></td><td>IT leaders, 50 to 1,000 people</td><td>New role in the last 90 to 180 days</td><td>New in the Seat guide (90-day playbook) + sample Stack Review</td><td>"Congrats on the new role, {{First}}. Taking over a tech stack you didn't build is a lot..."</td><td>Stack Review booked</td></tr>
<tr><td class="k">02 Renewal + Bill Check</td><td>IT leaders in the seat for years</td><td>No new-role signal; a renewal coming up</td><td>The Bill Check (front door) + Renewal Playbook</td><td>"When does your next big contract come up?"</td><td>Review booked, then Renewal Watch</td></tr>
<tr><td class="k">03 Warm Network</td><td>IT leaders Anthony sort of knows or knows well</td><td>On the ranked LoboIT warm list</td><td>Anthony himself + "you keep the page either way"</td><td>"Could I run it on your stack and have you tell me what's missing?"</td><td>First reviews + referrals</td></tr>
<tr><td class="k">04 MSP Partners<br><span class="note">Lobo Partners</span></td><td>MSP owners, 1 to 200 staff</td><td>Little or no voice/internet on their site</td><td>The question itself</td><td>"Hi {{first}}, how are sales going? I saw {{Company}} supports {{hook}}..."</td><td>Owner meeting with Anthony</td></tr>
</table>
</section>
<section>
<div class="two">
<div>
<div class="eb">5 discovery questions (Stack Review call)</div>
{QUALIFY}
<div class="eb" style="margin-top:4px">Weekly rhythm</div>
<p><b>Anthony:</b> Monday, yes/no on target lists and the warm batch. Sends warm notes himself. Runs every Stack Review call, delivers each review within 5 business days and walks it through. Reviews the scoreboard at the 8:30 AM and 5 PM calls with Haroon.</p>
<p><b>Haroon:</b> 25 to 30 dials a day (Jan 5 week target), Day 3 emails, logs every call in the Haroon sheet and books reviews on Anthony's calendar.</p>
</div>
<div>
<div class="eb">Top 5 objections</div>
<table class="obj">
<tr><td>"We have an MSP."</td><td>"We work alongside MSPs. They run the tech; we watch the contracts and bills they usually don't touch."</td></tr>
<tr><td>"No budget."</td><td>"There's no cost. Providers pay us and your price is the same as buying direct."</td></tr>
<tr><td>"Is this an audit?"</td><td>"Not a grade, just a map."</td></tr>
<tr><td>"Send me something."</td><td>"I'll send a one-page sample. Can I hold 15 minutes for after you've looked?"</td></tr>
<tr><td>"Not a priority."</td><td>"When's your next big renewal? I'll reach out 90 days before it."</td></tr>
</table>
</div></div>
</section>
<section>
<div class="eb">The 3 numbers to watch (all at 0 today)</div>
<div class="nums"><div><b>Reviews booked</b><span>Jan 5 week goal: 4 to 6</span></div><div><b>Reviews delivered</b><span>Within 5 business days, every time</span></div><div><b>Renewal Watch letters of agency signed</b><span>The recurring revenue</span></div></div>
<p class="note" style="margin-top:4px"><b>Booking link for every campaign:</b> <a href="{BOOK}">{BOOK}</a></p>
{constraints()}
</section>
"""
    return page("How to sell it (one page)", "LoboStack · Playbook 00", "LoboStack: how to sell it",
                "One page. Four campaigns. One offer: the free 15-minute Stack Review.", body, ONEPAGE_CSS, pill="ONE PAGE")

# ---------------------------------------------------------------- 01 New in the Seat
def build_01():
    body = f"""
<section>
{constraints()}
<div class="eb">Who + how to find them</div>
<h2>IT leaders who took over a stack they didn't build</h2>
<table>
<tr><td class="k">Titles</td><td>Director of IT, VP of IT, CIO, IT Manager. COO or owner only when there is no IT leader.</td></tr>
<tr><td class="k">Company size</td><td>50 to 1,000 people (Navigator headcount 51-200, 201-500 and 501-1,000)</td></tr>
<tr><td class="k">The signal</td><td>Started the role in the last 90 to 180 days. Check the start date on the profile.</td></tr>
<tr><td class="k">Sales Navigator</td><td>Lead filters: current job title (the titles above), function Information Technology, company headcount as above, geography United States, spotlight "Changed jobs in past 90 days". For 91 to 180 days use "Years in current position: less than 1 year" and read the start date.</td></tr>
<tr><td class="k">Seamless</td><td>Enrich each lead with a work email and mobile so Haroon can call and email. Full names only; fill the last name or hold the send.</td></tr>
<tr><td class="k">Skip</td><td>MSPs and IT services firms (those go to Playbook 04), anyone Anthony knows (Playbook 03), current clients.</td></tr>
</table>
</section>
<section>
<div class="eb">Positioning for them</div>
<div class="big">You inherited it. Now you own it. Walk into your first budget meeting with every vendor, contract and renewal date on one page.</div>
<p>The line that works: <b>"When you walked in, did anyone hand you a list of every vendor and renewal date?"</b> It is a question they answer in their head and it doesn't presume a mess. They are the hero; the page is their tool.</p>
<p class="note">Don't say "Do you need managed IT?", don't lead with AI and never say "bill audit". It's a "bill check" and a "Stack Review".</p>
</section>
<section>
<div class="eb">Hook asset</div>
<div class="two">
<div class="card"><div class="n">Give first</div><h3>New in the Seat: your first 90 days owning a tech stack you didn't build</h3><p>Library guide 01. A 90-day plan to learn, fix and own an inherited stack. <a href="{SEAT}">Link</a></p></div>
<div class="card b"><div class="n">Proof</div><h3>Sample Stack Review</h3><p>The one page they get in 5 days (fictional 140-person healthcare group, illustrative). Every reviewer called it the most persuasive asset. <a href="{SAMPLE}">Link</a></p></div>
</div>
</section>
<section>
<div class="eb">The plays, step by step</div>
<h2>Invite, three DMs, two calls, one email</h2>
{step("Day 0","LinkedIn","Connection note", tpl("Congrats on the new role, {First}. Taking over a tech stack you didn't build is a lot. Happy to share what new IT leaders usually find first. Anthony"))}
{step("Day 1-2","Haroon","Call 1", "<p>Talk track below. Leave the voicemail if no answer.</p>")}
{step("On accept","LinkedIn","DM 1: offer the guide", tpl("Thanks for connecting, {First}. Congrats again on {Company}.\n\nMost new IT leaders inherit vendors nobody can name and contracts that renewed without anyone asking. We put together a free 90-day playbook for exactly that. Want me to send it?\n\nAnthony", label="Script (A)") + tpl("Congrats again on {Company}, {First}. Honest question: when you walked in, did anyone hand you a list of every vendor, contract and renewal date? Most new IT leaders say no. I can send you a one-page example of what that list looks like. Want it?\n\nAnthony", "test", "A/B test (B)") + f'<p class="note">When they say yes, send the guide link ({SEAT}) or the sample ({SAMPLE}) within the hour.</p>')}
{step("Day 3","Email","For anyone who hasn't accepted", tpl("Subject: the list nobody handed you\n\nCongrats on the new role at {Company}, {First}. When you walked in, did anyone hand you a list of every vendor, contract and renewal date? If not, we build that page in 5 business days: every vendor, every renewal, a bill check and your top 3 moves. You walk into your first budget meeting with it. Worth 15 minutes in January?\n\nAnthony", label="Email") + '<p class="note">Sent from anthony@loboit.com. Bcc anthony@loboai.ai on every email.</p>')}
{step("Day 7","LinkedIn","DM 2: did it help, then the sample", tpl("{First}, did the playbook help? Once you've had a look, the fastest way to see what you inherited is a free Stack Review. One 15-minute call, then within 5 days you get one page: every vendor, every renewal date, a check of your bills (idle mobile lines are the usual find) and your top 3 moves.\n\nProviders pay us the same fee they pay any partner, so your price is the same as buying direct. Here's what the one page looks like: {sample link}. Worth 15 minutes?\n\nAnthony"))}
{step("Day 8-9","Haroon","Call 2", "<p>Same talk track. Mention the guide or sample Anthony sent.</p>")}
{step("Day 14","LinkedIn","DM 3: last touch", tpl("{First}, last note from me. If a renewal is coming up in the next 6 months, that's the best time to look. Want me to hold a 15-minute slot for you?\n\nAnthony") + f'<p class="note">On any yes, send the booking link: {BOOK}</p>')}
</section>
<section>
<div class="eb">Haroon talk track + objections</div>
{haroon_block("Quick question: when you took the role, did anyone hand you that list?", "the question")}
<h3>Top objections</h3>
{HAROON_OBJ}
</section>
<section>
<div class="eb">What "good" looks like each week</div>
<ul class="dot">
<li>This is the primary campaign: most of LoboStack's invites and most of Haroon's dials go here. Jan 5 week targets for all of LoboStack: 60 to 75 invites (inside the 150 shared cap), 25 to 30 dials a day, about 40 emails, 4 to 6 reviews booked.</li>
<li>Every accept gets DM 1 the same day. Every "yes, send it" gets the guide or sample within the hour.</li>
<li>Every booked review is delivered within 5 business days and walked through.</li>
<li>Scoreboard: invites sent, accepts, conversations, reviews booked, reviews delivered. The first 2 weeks set the baseline; no conversion rates are assumed.</li>
</ul>
<p class="note">Copy source: "LoboStack outreach program" (Dec 22) for the connection note, DM 1 (A) and DM 3; the Dec 22 buyer + advisor panel for DM 1 (B), the email, the DM 2 price line and Haroon's 15-second opener. DM 3 is the Track A last touch; no Track B DM 3 has been written yet.</p>
</section>
{cta(True)}
"""
    return page("Playbook 01: New in the Seat", "LoboStack · Playbook 01 · Primary campaign", "New in the Seat",
                "IT leaders in a new role in the last 90 to 180 days. They inherited the stack. We hand them the map.", body)

# ---------------------------------------------------------------- 02 Renewal + Bill Check
def build_02():
    body = f"""
<section>
{constraints()}
<div class="eb">Who + how to find them</div>
<h2>IT leaders who built the stack and have run it for years</h2>
<table>
<tr><td class="k">Titles</td><td>Director of IT, VP of IT, CIO, IT Manager. COO or owner only when there is no IT leader.</td></tr>
<tr><td class="k">Company size</td><td>50 to 1,000 people (Navigator headcount 51-200, 201-500 and 501-1,000)</td></tr>
<tr><td class="k">Where they come from</td><td>Leaders who show up without a new-role signal: other lists, referrals and accepted invites.</td></tr>
<tr><td class="k">Sales Navigator</td><td>Same titles, function and headcount as Playbook 01, with "Years in current position" set to 3 years or more.</td></tr>
<tr><td class="k">The signal</td><td>A big contract renewing in the next 6 to 12 months. Ask for it; log every renewal date you hear. Enrich with Seamless (work email + mobile) for Haroon.</td></tr>
</table>
</section>
<section>
<div class="eb">Positioning for them</div>
<div class="big">You know your stack better than anyone. We bring what the market is paying today so you win the renewal.</div>
<p class="note">Copy: outreach program (Dec 22) Track A for the A scripts, DM 2 and DM 3; the Dec 22 panel for the B tests, the email and the DM 2 price line.</p><p>They picked those vendors for reasons. Never suggest they've been asleep ("same vendors since day one", "nobody has time to check the bills"). They stay the expert; LoboStack brings market pricing, the renewal calendar and the bill check.</p>
<p>Proof point on the site: <b>87% saw renewal costs go up</b> (Telarus 2026-27 Tech Trends Report, 503 U.S. IT decision-makers).</p>
</section>
<section>
<div class="eb">Hook asset</div>
<div class="three">
<div class="card"><div class="n">Front door</div><h3>The Bill Check</h3><p>Library guide 03. Where tech bills leak and how to find it in an afternoon. <a href="{BILL}">Link</a></p></div>
<div class="card"><div class="n">Renewal angle</div><h3>The Renewal Playbook</h3><p>Library guide 02. Stop getting auto-renewed by accident: the 180/90/30-day rhythm, plus the Renewal Calendar and notice letter templates. <a href="{RENEW}">Link</a></p></div>
<div class="card b"><div class="n">Proof</div><h3>Sample Stack Review</h3><p>The one page they get in 5 days. <a href="{SAMPLE}">Link</a></p></div>
</div>
</section>
<section>
<div class="eb">The plays, step by step: invite, three DMs, two calls, one email</div>
{step("Day 0","LinkedIn","Connection note", tpl("{First}, I help IT leaders keep their phones, mobile, internet and cloud contracts in check before renewals sneak up. Glad to connect. Anthony", label="Script (A)") + tpl("{First}, I follow how IT leaders at companies like {Company} handle renewals. Would be glad to connect. Anthony", "test", "A/B test (B): no pitch"))}
{step("Day 1-2","Haroon","Call 1 (talk track below)", "")}
{step("On accept","LinkedIn","DM 1: one question", tpl("Thanks for connecting, {First}.\n\nMost IT leaders I talk to have had the same vendors for years. Renewals quietly go up and nobody has time to check the bills against the contracts.\n\nWhen does your next big contract come up?\n\nAnthony", label="Script (A)") + tpl("Thanks for connecting, {First}. You built most of what {Company} runs on, so you know it cold. What almost nobody gets is time to price each renewal against what the market pays today. When does your next big contract come up?\n\nAnthony", "test", "A/B test (B): no blame") + f'<p class="note">The Dec 22 panel scored A at 4/10 with tenured leaders ("feels blamed"). If they reply but aren\'t ready, send The Bill Check ({BILL}).</p>')}
{step("Day 3","Email","For anyone who hasn't accepted", tpl("Subject: your next renewal\n\n{First}, you've built a lot at {Company}. The one thing most IT leaders never get time for is pricing each renewal against what the market pays today. We put every contract on one page and benchmark each renewal 180 days out. Providers pay us, so your price is the same as buying direct. What's the next big contract coming up?\n\nAnthony", label="Email") + '<p class="note">Sent from anthony@loboit.com. Bcc anthony@loboai.ai.</p>')}
{step("Day 7","LinkedIn","DM 2: the offer + the sample", tpl("{First}, we do a free Stack Review for IT leaders. One 15-minute call, then within 5 days you get one page: every vendor, every renewal date, a check of your bills (idle mobile lines are the usual find) and your top 3 moves.\n\nProviders pay us the same fee they pay any partner, so your price is the same as buying direct. Here's what the one page looks like: {sample link}. Worth 15 minutes before your next renewal?\n\nAnthony"))}
{step("Day 8-9","Haroon","Call 2 (same talk track, lead with the renewal question)", "")}
{step("Day 14","LinkedIn","DM 3: last touch", tpl("{First}, last note from me. If a renewal is coming up in the next 6 months, that's the best time to look. Want me to hold a 15-minute slot for you?\n\nAnthony") + f'<p class="note">On any yes, send the booking link: {BOOK}</p>')}
<div class="box"><b>The long game:</b> this campaign feeds Renewal Watch (alerts 180, 90 and 30 days out, started with one letter of agency).</div>
</section>
<section>
<div class="eb">Haroon talk track + objections</div>
{haroon_block("Quick question: when does your next big contract come up for renewal? (Or: when did someone last check your phone and mobile bills against the contracts?)", "the question")}
<h3>Top objections</h3>
{HAROON_OBJ}
</section>
<section>
<div class="eb">What "good" looks like each week</div>
<ul class="dot">
<li>Secondary to Playbook 01: it takes the invites and dials left after New in the Seat, inside the same 150-invite shared cap.</li>
<li>Every renewal date heard is logged with a re-touch 90 days before it. Every "send me something" gets The Bill Check or the sample the same day. Scoreboard: reviews booked, reviews delivered, deals in Choose, Renewal Watch signed.</li>
</ul>

</section>
{cta(True)}
"""
    return page("Playbook 02: Renewal + Bill Check", "LoboStack · Playbook 02", "Renewal + Bill Check",
                "IT leaders who have been in the seat for years. They know the stack. We bring the market price before the next renewal.", body)

# ---------------------------------------------------------------- 03 Warm Network
def build_03():
    body = f"""
<section>
{constraints()}
<div class="eb">Who + how to find them</div>
<h2>IT leaders who already know Anthony</h2>
<div class="two">
<div class="card b"><div class="n">Tier 1</div><h3>Sort of know</h3><p>A LinkedIn connection, maybe one past conversation. CIOs and IT leaders at companies of 50 to 1,000 people.</p></div>
<div class="card"><div class="n">Tier 2</div><h3>Know well</h3><p>Past LoboIT buyers and people who trust Anthony. They are where the first 2 or 3 booked reviews come from fastest.</p></div>
</div>
<table style="margin-top:10px">
<tr><td class="k">The list</td><td>The ranked LoboIT warm list: 445 IT leaders pulled from Anthony's 13,220 connections (Dec 17 export), with rank, title, company, size and a hook. File: LoboIT_warm_best.csv.</td></tr>
<tr><td class="k">How to work it</td><td>Oldest relationships first is fine. Pick about 20 a week (Jan 5 week target: 20 warm notes approved). Skip anyone already in Playbook 01 or 02.</td></tr>
<tr><td class="k">The rule</td><td><b>Every DM to a personal contact needs Anthony's yes first.</b> The batch goes on Today as Yes/No cards. Anthony sends personally or approves the exact text. No automated follow-ups.</td></tr>
</table>
</section>
<section>
<div class="eb">Positioning for them</div>
<div class="big">Same Anthony, same side of the table. New name because he does more than phones now.</div>
<p>Lead with Anthony; the brand comes second. The message is "I'd value your honest take", not a pitch. For people who sort of know him, the line that lands is that after years on the provider side at Cisco and Presidio, he now works only for the buyer.</p>
</section>
<section>
<div class="eb">Hook asset</div>
<div class="two">
<div class="card"><div class="n">The hook</div><h3>Anthony, asking for their read</h3><p>"Could I run it on your stack and have you tell me what's missing? You keep the page either way."</p></div>
<div class="card b"><div class="n">Proof</div><h3>Sample Stack Review</h3><p>Send it if they ask what the page looks like. <a href="{SAMPLE}">Link</a></p></div>
</div>
</section>
<section>
<div class="eb">The plays, step by step</div>
<h2>One personal note. No sequence.</h2>
{step("Monday","Haroon / agent","Build the batch", "<p>About 20 names from the warm list, each with the right tier draft and full name filled. Put them on Today for Anthony's yes.</p>")}
{step("After yes","LinkedIn","Note: sort of know", tpl("{First}, good to see you're still leading IT at {Company}. Quick update from my side: after almost three decades in tech, a lot of it on the provider side at Cisco and Presidio, I now work only for the buyer. I map vendors and contracts so renewals don't sneak up. Is anything big renewing on your end in 2027?\n\nAnthony"))}
{step("After yes","LinkedIn","Note: know well", tpl("{First}, hope you and the family had a great holiday. I've started something and I'd love your honest take. LoboStack puts every vendor, contract and renewal date on one page and flags where the bills don't match. Could I run it on your stack and have you tell me what's missing? You keep the page either way.\n\nAnthony"))}
{step("They reply","Anthony","Answer + book", f"<p>Reply drafted on Today for Anthony's yes the same day. On a yes, send the booking link: {BOOK}</p>")}
{step("After the review","Anthony","Referral ask", tpl("Thanks again for the honest read, {First}. Who else do you know running IT at a company like yours who'd want the same page?\n\nAnthony", "draft", "Draft, needs Anthony's yes") + '<p class="note">The sources say the referral ask comes in the follow-up but give no wording. This draft is a starting point only.</p>')}
<div class="box"><b>No DM 2 or DM 3 on a schedule.</b> If someone who knows Anthony gets the cold sequence, the relationship feels like a list. One note, then follow their lead.</div>
</section>
<section>
<div class="eb">Talk track + objections</div>
<p>Anthony runs these conversations himself, in his own words. Haroon does not cold-call this list unless Anthony asks.</p>
<table class="obj"><tr><th>They say</th><th>Anthony says</th></tr>
<tr><td>"LoboStack, not LoboIT?"</td><td>"Same me, same side of the table. New name because I do more than phones now."</td></tr>
<tr><td>"We have an MSP."</td><td>"Good. They run the tech. We handle the contracts and renewals they usually don't touch."</td></tr>
<tr><td>"What's the catch?"</td><td>"Providers pay us the same fee they pay any partner, so your price is the same as buying direct. You see every option and you pick."</td></tr>
<tr><td>"Not a priority."</td><td>"Fair. When's your next big renewal? I'll check in 90 days before it."</td></tr>
</table>
</section>
<section>
<div class="eb">What "good" looks like each week</div>
<ul class="dot">
<li>About 20 warm notes approved and sent (Jan 5 week target).</li>
<li>Every reply answered within a day, with Anthony's yes.</li>
<li>The first 2 or 3 booked reviews come from here. Each delivered review ends with the referral ask.</li>
<li>Scoreboard: notes sent, replies, reviews booked, reviews delivered, referrals given.</li>
</ul>
<p class="note">Copy source: the warm drafts in the Dec 22 buyer + advisor panel (the Dec 22 site review has an earlier version of each). Holiday line in "know well" fits sends on or after Jan 5.</p>
</section>
{cta()}
"""
    return page("Playbook 03: Warm Network", "LoboStack · Playbook 03", "Warm Network",
                "People who already know Anthony. Fastest meetings, first reviews and the first referrals. Every message gets Anthony's yes.", body)

# ---------------------------------------------------------------- 04 MSP Partners
def build_04():
    body = f"""
<section>
{constraints(" MSP DMs and connects are paused in the hold too.")}
<div class="box"><b>What this campaign is:</b> MSPs run their clients' IT but often don't sell voice, internet or mobility. Anthony sells those to the MSP's clients alongside the MSP and the MSP owner shares the recurring residual. Owners hear this as "Lobo Partners". Don't say "LoboIT" or "LoboStack" on the opener.</div>
<div class="eb">Who + how to find them</div>
<h2>MSP owners with little or no voice practice</h2>
<table>
<tr><td class="k">Titles</td><td>Owner, CEO, president, founder, COO or VP of sales. Decision makers first.</td></tr>
<tr><td class="k">Company</td><td>US IT services firms, 1 to 200 staff, that sell ongoing managed IT (help desk, monitoring, managed security, IT support plans). Confirm on their website, not the LinkedIn tag.</td></tr>
<tr><td class="k">Exclude</td><td>Software/SaaS, VARs with no managed services, consultancies, staffing, data centers and telecom carriers.</td></tr>
<tr><td class="k">Sort by website</td><td><b>Bucket A, open field:</b> no voice, phones, UCaaS, internet or WAN offered. <b>Bucket B, lists it:</b> telecom is one service among many. <b>Bucket C, real UC practice</b> (voice page, case studies, carrier badges): skip, no DM.</td></tr>
<tr><td class="k">The hook</td><td>One real detail on who they serve, from their site ("dental and medical practices across Connecticut"). Generic site, no hook: no DM.</td></tr>
<tr><td class="k">Lists</td><td>Sales Navigator: first-degree owners and CEOs at US IT services firms (msp_1st_next_list.csv) and the "MSP Owners US - LoboIT" list once invites accept. Master file: msp_telecom_master.csv.</td></tr>
<tr><td class="k">Where it stands</td><td>As of Dec 22: 413 researched, 102 DMs sent, 15 invited and waiting to accept, 296 skipped.</td></tr>
</table>
</section>
<section>
<div class="eb">Positioning for them</div>
<div class="big">Grow revenue from the clients you already have. Or another MSP will come in and sell them UC, bandwidth or mobility.</div>
<ul class="dot">
<li>Them first: ask how sales are going and listen. Credentials ("decades selling this") come only after they reply.</li>
<li>Anthony is a free salesperson for voice and internet: no cost to the MSP and new revenue on every client.</li>
<li>Many MSPs already have a Telarus or Avant agreement and do nothing with it. That's revenue sitting unused.</li>
</ul>
<p class="note"><b>How the money works (context only, never quote numbers on calls):</b> Anthony sells to the MSP's clients alongside the MSP, the owner shares the recurring residual and the MSP's reps get a signing bonus on each deal.</p>
</section>
<section>
<div class="eb">Hook asset</div>
<p>No guide. The question is the hook. On their clients' side, the LoboStack line for MSP-run shops is ready: "Have an MSP? Good. They run the tech. We handle the contracts and renewals they usually don't touch."</p>
<div class="eb" style="margin-top:12px">The plays, step by step</div>
<h2>One DM, then Haroon calls</h2>
{step("Invite","LinkedIn","Connect (2nd-degree owners)", "<p>No note is written in the sources. Invites count toward the 150 shared cap. Accepted invites get DM 1 first in each run.</p>")}
{step("On accept","LinkedIn","DM 1, Bucket A (open field)", tpl("Hi {first}, how are sales going? I saw {Company} supports {hook}. Are those clients getting their voice and internet from you, or from someone else?\n\nAnthony", label="Approved Dec 8, send exactly"))}
{step("On accept","LinkedIn","DM 1, Bucket B (lists it)", tpl("Hi {first}, how are sales going? I saw {Company} offers voice alongside managed IT for {hook}. Is that turning into real revenue for you, or more of a checkbox?\n\nAnthony", label="Approved Dec 8, send exactly") + '<p class="note">Use the short company name people use. No links, no em dashes, no edits to the wording. Weekdays 2:30 to 5:30 PM ET, human rhythm.</p>')}
{step("They reply","Anthony","Reply + credentials", "<p>Now Anthony can say what he does: help them sell voice and internet to their clients, no cost to them. Book a meeting with the owner.</p>")}
{step("Calls","Haroon","MSP call", "<p>Calls only for MSPs (no cold email in this lane). Talk track below.</p>")}
<p class="note">Missing in the sources: no DM 2 or DM 3 and no email for MSP owners.</p>
</section>
<section>
<div class="eb">Haroon talk track</div>
{tpl("How are sales going?", label="Opener (same as always)")}
<h3>Then the three questions</h3>
<ol class="dot" style="margin-left:22px">
<li>"Besides managed IT, what else do you sell your clients today: voice, internet, mobility, security?"</li>
<li>"Do you have a carrier or master-agent agreement, like Telarus or Avant? What did it sell last year?" (Log the answer in the "Carrier agreement / sold last year" column.)</li>
<li>"When a client asks about phones or internet, who handles it: you, or someone else?"</li></ol>
<table><tr><th>They say</th><th>What it means</th><th>Next step</th></tr>
<tr><td>"We have Telarus/Avant but don't really use it"</td><td>Revenue sitting unused</td><td>Book Anthony: "He's done this 30 years and can help you sell it, no cost to you."</td></tr>
<tr><td>"We send phone stuff to someone else"</td><td>A competitor is already in their client base</td><td>Book Anthony: "Keep competitors out of your clients."</td></tr>
<tr><td>"We don't sell anything outside IT"</td><td>Open field</td><td>Book Anthony</td></tr>
<tr><td>"We already sell UC and do well"</td><td>Not a fit for this offer</td><td>Stay on the LoboAI sales-system conversation</td></tr>
</table>
<p class="note">Rules: don't say "Lobo IT" on the opener. Don't pitch phones; ask the three questions and listen.</p>
</section>
<section>
<div class="eb">What "good" looks like each week</div>
<ul class="dot">
<li>The MSP DM job researches up to 40 new MSPs and sends up to 30 DMs per weekday window, accepted invites first. If fewer than 10 go out, Anthony gets one text with the count and why.</li>
<li>Haroon keeps MSP calls going hard and logs every Q2 answer.</li>
<li>The number that matters: owner meetings booked with Anthony, then MSPs actively referring client voice and internet work.</li>
</ul>
<p class="note">Copy source: msp_telecom_dm_prompt.md (Bucket A and B DMs approved by Anthony, Dec 8), "Haroon: MSP calls, revenue beyond their core" and the Dec 8 Anthony Cavotta (Nextiva) call notes. Decisions ledger (Dec 14): "Lobo Partners" for MSP owners, "LoboStack" for IT people.</p>
</section>
<div class="cta"><b>For MSP owners, the goal is a meeting with Anthony, not a Stack Review.</b><p>Their clients still go to the 15-minute Stack Review: <a href="{BOOK}">{BOOK}</a></p></div>
"""
    return page("Playbook 04: MSP Partners", "LoboStack · Playbook 04 · Lobo Partners", "MSP Partners",
                "MSP owners who run their clients' IT but don't sell voice, internet or mobility. Anthony sells it alongside them and they share the residual.", body)

FILES = {
    "00-how-to-sell-it": ("LoboStack Playbook 00 - How to Sell It, One Page (Dec 22)", build_00),
    "01-new-in-the-seat": ("LoboStack Playbook 01 - New in the Seat (Dec 22)", build_01),
    "02-renewal-bill-check": ("LoboStack Playbook 02 - Renewal + Bill Check (Dec 22)", build_02),
    "03-warm-network": ("LoboStack Playbook 03 - Warm Network (Dec 22)", build_03),
    "04-msp-partners": ("LoboStack Playbook 04 - MSP Partners (Dec 22)", build_04),
}
if __name__ == "__main__":
    for slug, (name, fn) in FILES.items():
        open(os.path.join(OUT, slug + ".html"), "w").write(fn())
        print(slug)
