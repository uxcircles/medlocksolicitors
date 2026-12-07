#!/usr/bin/env python3
"""Builds the Medlock Solicitors concept site: English at /, 繁體 at /zh/, 简体 at /sc/.
Run: python3 _build/pages.py   (then python3 _build/fonts.py after changing Chinese text)"""
import json, os, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V = "13"  # cache-bust: bump on every CSS/JS change
LANGS = ["en", "zh", "sc", "ur", "pa"]
PREFIX = {"en": "", "zh": "zh/", "sc": "sc/", "ur": "ur/", "pa": "pa/"}
HTML_LANG = {"en": "en-GB", "zh": "zh-Hant-HK", "sc": "zh-Hans", "ur": "ur", "pa": "pa"}
RTL = {"ur"}

try:
    import opencc
    _t2s = opencc.OpenCC("t2s").convert
except Exception:  # pragma: no cover
    _t2s = lambda s: s
# Hong Kong wording in /zh/ -> mainland wording in /sc/
SC_WORDS = [("睇", "看"), ("買樓", "买房"), ("賣樓", "卖房"), ("樓價", "房价"), ("物業", "房产"),
            ("搵", "找"), ("嘅", "的"), ("咗", "了"), ("唔", "不"), ("係", "是"), ("間辦公室", "个办公室"),
            ("一手樓", "新房"), ("首置", "首次购房"), ("律師樓", "律师楼"), ("簽證", "签证")]

def sc_of(zh):
    s = zh
    for a, b in SC_WORDS:
        s = s.replace(a, b)
    return _t2s(s)

LANG = "en"
# Urdu and Punjabi (Gurmukhi): translations keyed by the English text, in _build/i18n/<lang>.json
TR = {l: json.loads((Path(__file__).resolve().parent / f"i18n/{l}.json").read_text()) for l in ("ur", "pa")}
MISSING = {"ur": set(), "pa": set()}

def L(en, zh, sc=None, key=None):
    if LANG in TR:
        k = key or en
        if k not in TR[LANG]:
            MISSING[LANG].add(k)
            return en
        return TR[LANG][k]
    if LANG == "en":
        return en
    if LANG == "zh":
        return zh
    return sc if sc is not None else sc_of(zh)

def esc(s):
    return html.escape(s, quote=True)

# ---------------------------------------------------------------- facts (sources in README)
TEL_M = ("(0161) 505 1878", "+441615051878")
TEL_S = ("(0114) 303 5478", "+441143035478")
EMAIL = "info@medlocklaw.co.uk"
OFFICIAL = "https://www.medlocklaw.co.uk/"
UXC = "https://ux-circles.com/professionals"
ROUTES = json.loads((ROOT / "_build/routes.json").read_text())
MIN = {k: v["min"] for k, v in ROUTES.items()}

RES_BANDS = [(100000, 750), (200000, 1000), (300000, 1250), (400000, 1500), (500000, 1750), (750000, 2100)]
COM_BANDS = [(300000, 1500), (500000, 1800)]

# Immigration fees as published on medlocklaw.co.uk/fees/ ("Last Revised 14/09/2020"),
# keeping only routes the Home Office still runs. Closed routes are listed in the README.
IMM = [
    (("Partner and family", "伴侶及家人", "伴侣及家人"), [
        (("Spouse, fiancé(e), unmarried or civil partner visa", "配偶、未婚夫妻、同居或民事伴侶簽證", "配偶、未婚夫妻、同居或民事伴侣签证"), 1000),
        (("Further leave to remain as a partner (FLR(M))", "以伴侶身份續簽 FLR(M)", "以伴侣身份续签 FLR(M)"), 1000),
        (("Further leave to remain, family or private life (FLR(FP))", "家庭或私人生活續簽 FLR(FP)", "家庭或私人生活续签 FLR(FP)"), 1000),
        (("Dependent child visa", "受養子女簽證", "受抚养子女签证"), 1000),
        (("Adult dependent relative visa", "成年受養親屬簽證", "成年受抚养亲属签证"), 2000),
        (("Settlement as a partner", "伴侶永居", "伴侣永居"), 1000),
    ]),
    (("Settlement and citizenship", "永居及入籍", "永居及入籍"), [
        (("Settlement, long residence", "長期居留永居", "长期居留永居"), 1000),
        (("Settlement, other (SET(O))", "其他永居 SET(O)", "其他永居 SET(O)"), 1000),
        (("Settlement, refugee or humanitarian protection", "難民或人道保護永居", "难民或人道保护永居"), 1000),
        (("Settlement, domestic violence", "家暴受害者永居", "家暴受害者永居"), 1000),
        (("EU Settlement Scheme, settled status", "歐盟定居計劃（定居身份）", "欧盟定居计划（定居身份）"), 1000),
        (("EU Settlement Scheme, pre-settled status", "歐盟定居計劃（預定居身份）", "欧盟定居计划（预定居身份）"), 500),
        (("EU Settlement Scheme family permit", "歐盟定居計劃家庭許可", "欧盟定居计划家庭许可"), 1000),
        (("Naturalisation (AN, MN1 and other forms)", "入籍（AN、MN1 等表格）", "入籍（AN、MN1 等表格）"), 1000),
        (("No time limit or transfer of conditions", "NTL 或 TOC 申請", "NTL 或 TOC 申请"), 500),
        (("Travel document", "旅行證件", "旅行证件"), 200),
        (("Returning resident visa", "回流居民簽證", "回流居民签证"), 1000),
    ]),
    (("Other leave and visits", "其他續簽及探訪", "其他续签及探访"), [
        (("Further leave to remain, human rights (FLR(HRO))", "人權理由續簽 FLR(HRO)", "人权理由续签 FLR(HRO)"), 1000),
        (("Further leave to remain after refused asylum (FLR(DL))", "庇護被拒後續簽 FLR(DL)", "庇护被拒后续签 FLR(DL)"), 1000),
        (("Further leave to remain, other routes (FLR(IR))", "其他途徑續簽 FLR(IR)", "其他途径续签 FLR(IR)"), 1000),
        (("Visitor visa, short term", "短期訪客簽證", "短期访客签证"), 800),
        (("Visitor visa, long term", "長期訪客簽證", "长期访客签证"), 1000),
    ]),
    (("Asylum and appeals", "庇護及上訴", "庇护及上诉"), [
        (("Initial asylum claim", "首次庇護申請", "首次庇护申请"), 1000),
        (("Further submissions", "補充陳述", "补充陈述"), 500),
        (("Chasing up a claim", "跟進申請進度", "跟进申请进度"), 200),
        (("Appeal to the First-tier Tribunal", "第一級審裁處上訴", "第一级审裁处上诉"), 2500),
    ]),
]

AREAS = [
    ("residential", ("Residential property", "住宅物業", "住宅房产"),
     ("Buying a family home, a first flat or a shop: we liaise with your broker, estate agent and lender so the conveyancing stays simple.",
      "無論買家庭住宅、第一個單位定係商舖，我們會同你的按揭經紀、地產代理和銀行聯絡，令過戶過程簡單順利。",
      "无论买家庭住宅、第一套公寓还是商铺，我们都会与您的贷款经纪、房产中介和银行联络，让过户流程简单顺利。"),
     [("Residential conveyancing", "住宅轉讓", "住宅过户"), ("Freehold and leasehold purchases", "永久業權及租賃業權買賣", "永久产权及租赁产权买卖"),
      ("Landlord and tenant", "業主與租客", "房东与租客"), ("Property litigation", "物業訴訟", "房产诉讼")]),
    ("commercial", ("Commercial property", "商業物業", "商业地产"),
     ("Specialist commercial property work for business clients, including leasehold enfranchisement and lease extensions.",
      "為商業客戶提供專業的商業物業服務，包括租賃業權擴權及延長租約。",
      "为商业客户提供专业的商业地产服务，包括租赁产权扩权及延长租约。"),
     [("Business leases", "商業租約", "商业租约"), ("Licence to assign", "轉讓許可", "转让许可"),
      ("Rent deposit deeds", "租金按金契據", "租金押金契据"), ("Property development", "物業發展", "房产开发")]),
    ("immigration", ("Immigration", "移民", "移民"),
     ("From inviting a family member to visit to sponsoring your spouse to join you, our multilingual team guides you through each stage of the application.",
      "由邀請家人來英探親，到擔保配偶來英團聚，我們的多語言團隊會陪你走過申請的每一步。",
      "从邀请家人来英探亲，到担保配偶来英团聚，我们的多语言团队会陪您走过申请的每一步。"),
     [("Spouse and family visas", "配偶及家庭簽證", "配偶及家庭签证"), ("Settlement and citizenship", "永居及入籍", "永居及入籍"),
      ("Visit visas", "訪客簽證", "访客签证"), ("Asylum and human rights", "庇護及人權", "庇护及人权")]),
    ("family", ("Family law", "家庭法", "家庭法"),
     ("Children, divorce and financial separation, handled in an approachable way, with the most appropriate and efficient route for your case.",
      "子女、離婚及財產分割等家事，我們會以平易近人的方式處理，為你的案件選擇最合適、最有效率的方法。",
      "子女、离婚及财产分割等家事，我们会以平易近人的方式处理，为您的案件选择最合适、最高效的途径。"),
     [("Divorce and dissolution", "離婚及解除民事伴侶關係", "离婚及解除民事伴侣关系"), ("Financial matters", "財產分割", "财产分割"),
      ("Children arrangements", "子女安排", "子女安排"), ("Prenuptial and cohabitation agreements", "婚前及同居協議", "婚前及同居协议")]),
    ("injury", ("Personal injury", "人身傷害", "人身伤害"),
     ("Road traffic accidents, accidents at work, slips and trips: if it was not your fault, we build the case for the full compensation you are entitled to.",
      "交通意外、工傷、滑倒絆倒：如果責任不在你，我們會為你爭取應得的全部賠償。",
      "交通事故、工伤、滑倒绊倒：如果责任不在您，我们会为您争取应得的全部赔偿。"),
     [("Road traffic accidents", "交通意外", "交通事故"), ("Accidents at work", "工傷", "工伤"),
      ("Slips and trips", "滑倒絆倒", "滑倒绊倒"), ("Criminal injuries", "刑事傷害", "刑事伤害")]),
    ("business", ("Business law", "商業法", "商业法"),
     ("Commercial agreements for business-to-business and consumer terms, drafted and explained clearly for day-to-day trading.",
      "起草及解釋企業之間和面向消費者的各類商業協議，配合日常營運所需。",
      "起草及解释企业之间和面向消费者的各类商业协议，配合日常经营所需。"),
     [("Company formation and shareholders' agreements", "成立公司及股東協議", "成立公司及股东协议"), ("Franchising and distribution", "特許經營及分銷", "特许经营及分销"),
      ("Business sales and asset transfers", "業務出售及資產轉讓", "业务出售及资产转让"), ("Intellectual property transfers", "知識產權轉讓", "知识产权转让")]),
]

PARTNERS = [
    ("ish", "Ishthaiq Ahmed", ("Partner and Solicitor", "合夥人、律師", "合伙人、律师"),
     ("Commercial litigation, intellectual property, personal injury", "商業訴訟、知識產權、人身傷害", "商业诉讼、知识产权、人身伤害"), None),
    ("mia2", "Xuelian (Mia) Li", ("Partner and Solicitor", "合夥人、律師", "合伙人、律师"),
     ("Family law, wills and probate, immigration", "家庭法、遺囑及遺產認證、移民", "家庭法、遗嘱及遗产认证、移民"),
     ("Passed China's National Judicial Examination in 2012; partner since 2019", "2012 年通過中國國家司法考試，2019 年成為合夥人", "2012 年通过中国国家司法考试，2019 年成为合伙人")),
    ("singh", "Gurpreet Singh", ("Partner and Solicitor", "合夥人、律師", "合伙人、律师"),
     ("Commercial conveyancing, immigration", "商業物業轉讓、移民", "商业房产过户、移民"), None),
    ("stephen", "Stephen Chung", ("Senior Consultant Solicitor", "資深顧問律師", "资深顾问律师"),
     ("Conveyancing, landlord and tenant, immigration and appeals, wills and probate", "物業轉讓、業主與租客、移民及上訴、遺囑及遺產認證", "房产过户、房东与租客、移民及上诉、遗嘱及遗产认证"),
     ("Admitted in 1982, practising since 1985; fluent in Mandarin and Cantonese", "1982 年取得律師資格，1985 年起執業；精通普通話及廣東話", "1982 年取得律师资格，1985 年起执业；精通普通话及粤语")),
]
TEAM = [
    ("Warren Ho", ("Director and Solicitor", "董事、律師", "董事、律师"), ("Family law, personal injury", "家庭法、人身傷害", "家庭法、人身伤害")),
    ("Kenny Chin", ("Consultant", "顧問", "顾问"), ("Commercial and property law", "商業及物業法", "商业及房产法")),
    ("Aaron Marsden", ("Senior Consultant", "資深顧問", "资深顾问"), ("Immigration", "移民", "移民")),
    ("Rachel Kan", ("Senior Consultant", "資深顧問", "资深顾问"), ("Commercial and residential conveyancing", "商業及住宅物業轉讓", "商业及住宅房产过户")),
    ("Jeanie Hiew", ("Solicitor", "律師", "律师"), ("Commercial and residential conveyancing", "商業及住宅物業轉讓", "商业及住宅房产过户")),
    ("Zaynab Nazir", ("Solicitor", "律師", "律师"), ("Family law, immigration", "家庭法、移民", "家庭法、移民")),
    ("Iram Fiaz", ("Solicitor", "律師", "律师"), ("Civil litigation, conveyancing", "民事訴訟、物業轉讓", "民事诉讼、房产过户")),
    ("Xing Yin Chai", ("Solicitor", "律師", "律师"), ("Commercial and residential conveyancing", "商業及住宅物業轉讓", "商业及住宅房产过户")),
    ("Ibrahim Elsharda", ("Solicitor", "律師", "律师"), ("Commercial and residential conveyancing", "商業及住宅物業轉讓", "商业及住宅房产过户")),
]
SUPPORT = ["Yu Deng", "Kimberley Lau", "Zain Asghar", "Leanne Quah", "Elene Tang Shining", "Sylvie Xiong"]

# Google reviews as shown on medlocklaw.co.uk (verbatim, shortened with an ellipsis where marked)
REVIEWS = [
    ("I have recently bought a house and Rachel Kan was my Conveyancing Solicitor. Rachel guided me through the process and gave amazing advice on several points. I am amazed how quickly she managed to arrange everything, and we managed to complete in a number of weeks.", "Usman Riaz", "2020-09-14", "conveyancing"),
    ("Very good. We have instructed Ms Li for around 10 years regarding my immigration matters and property matters. Especially my sons case, she applied status for him several days before he turn to 18. Very greatful.", "Feng Ni", "2024-07-29", "immigration"),
    ("Racheal was so helpful throughout my case. Highly recommended. Also, she is a cantonese speaker which helps me to understand everything a lot.", "Norika Shiu", "2024-04-16", "conveyancing"),
    ("My wife and I can't thank Mr Aaron Marsden enough for the professional manner in which he handled my wife's FLR visa application. Aaron made the application process super easy for us from start to finish, explaining every step involved in detail and guiding us to a successful outcome.", "Keith Williams", "2022-07-12", "immigration"),
    ("The solicitor Mr Ishthaiq Ahmed has advised us on numerous matters and the advice has always been for our benefit. We would definitely recommended the services of this law firm especially Mr Ahmed.", "Ego Shoes", "2020-09-14", "business"),
    ("Kevin Liu handled my property purchase and the completion is much earlier than usual.", "Tim Tim", "2021-06-22", "conveyancing"),
]
# Kevin Liu is not on the current team page; swap that review for one about a current member.
REVIEWS[5] = ("Mr Singh dealt with our family immigration matter and he was great. Would highly recommend the firm. Very effective and responsive to any queries we had.", "Sally So", "2020-09-08", "immigration")

# ---------------------------------------------------------------- shared pieces
MARK = '<img class="mark" src="{root}assets/img/mark.png" alt="" width="120" height="120">'

def ribbon(cls, d, w=44):
    return (f'<svg class="{cls}" viewBox="0 0 600 600" aria-hidden="true" focusable="false" preserveAspectRatio="xMidYMid meet">'
            f'<path d="{d}" stroke="var(--cyan)" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>')

HERO_RIBBON = "M640 -40 L420 180 C380 220 430 270 470 230 L560 140 C600 100 650 150 610 190 L330 470 C290 510 340 560 380 520 L470 430"

def divider():
    return ('<div class="bend" aria-hidden="true"><svg viewBox="0 0 1200 60" preserveAspectRatio="none">'
            '<path d="M0 44 H560 L600 16 L640 44 H1200" stroke="var(--cyan)" stroke-width="6" fill="none" '
            'stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg></div>')

def fmt(n):
    return f"£{n:,}"

def head(page, title, desc, root, extra=""):
    alts = "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="https://uxcircles.github.io/medlocksolicitors/{PREFIX[l]}{page}">' for l in LANGS)
    cjk = "" if LANG == "en" else f'<link rel="stylesheet" href="{root}assets/fonts/script-{LANG}.css?v={V}">'
    return f'''<!DOCTYPE html>
<html lang="{HTML_LANG[LANG]}" dir="{'rtl' if LANG in RTL else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{root}assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">
{alts}
<link rel="preload" href="{root}assets/fonts/redhatdisplay.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}assets/fonts/redhattext.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/site.css?v={V}">
{cjk}{extra}
</head>
<body class="lang-{LANG}">
<a class="skip" href="#main">{L("Skip to content", "跳到主要內容", "跳到主要内容")}</a>
<div class="concept">
  <div class="wrap concept__in">
    <span class="concept__tag">Concept / 概念</span>
    <span class="concept__txt" lang="en" dir="ltr"><span class="c-long">Redesign concept. </span>Not the <a href="{OFFICIAL}">official<span class="c-long"> Medlock Solicitors</span> website</a>.</span>
    <a class="concept__by" lang="en" dir="ltr" href="{UXC}"><span class="c-long">Designed by </span>UX CIRCLES ↗</a>
  </div>
</div>'''

def langswitch(page, root):
    names = {"en": "EN", "zh": "繁", "sc": "简", "ur": "اردو", "pa": "ਪੰਜਾਬੀ"}
    full = {"en": "English", "zh": "繁體中文", "sc": "简体中文", "ur": "اردو", "pa": "ਪੰਜਾਬੀ"}
    out = []
    for l in LANGS:
        cur = ' aria-current="true"' if l == LANG else ""
        out.append(f'<a href="{root}{PREFIX[l]}{page}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}"{cur} title="{full[l]}">{names[l]}</a>')
    return '<nav class="langs" aria-label="Language">' + "".join(out) + "</nav>"

def header(page, root):
    home = f"{root}{PREFIX[LANG]}"
    nav = [(f"{home}fees.html", L("Fees", "收費", "收费")),
           (f"{home}#areas", L("Practice areas", "服務範疇", "服务领域")),
           (f"{home}#team", L("Team", "團隊", "团队")),
           (f"{home}#offices", L("Offices", "辦公室", "办公室")),
           (f"{home}#contact", L("Contact", "聯絡", "联系"))]
    links = "".join(f'<a href="{h}">{t}</a>' for h, t in nav)
    return f'''<header class="hdr" id="top">
  <div class="wrap hdr__in">
    <a class="brand" href="{home}" aria-label="Medlock Solicitors, {L('home', '首頁', '首页')}">
      <img src="{root}assets/img/logo.png" alt="Medlock Solicitors" width="200" height="60">
      {'<span class="brand__zh">曼城律師樓</span>' if LANG == 'zh' else '<span class="brand__zh">曼城律师楼</span>' if LANG == 'sc' else ''}
    </a>
    <nav class="nav" id="nav" aria-label="{L('Main', '主選單', '主菜单')}">
      {links}
      {langswitch(page, root)}
    </nav>
    <a class="hdr__call" href="tel:{TEL_M[1]}"><span class="hdr__call-l">{L("Manchester", "曼徹斯特", "曼彻斯特")}</span> <bdi dir="ltr">{TEL_M[0]}</bdi></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="nav"><span></span><span></span><span class="sr">{L("Menu", "選單", "菜单")}</span></button>
  </div>
</header>'''

def footer(page, root):
    home = f"{root}{PREFIX[LANG]}"
    return f'''<footer class="ftr">
  <div class="wrap ftr__grid">
    <div class="ftr__brand">
      {MARK.format(root=root)}
      <p><strong>Medlock Solicitors Ltd</strong><br>{L("A multilingual law firm in Manchester and Sheffield. Regulated by the Solicitors Regulation Authority.", "位於曼徹斯特和謝菲爾德的多語言律師事務所，受英國律師監管局（SRA）監管。", "位于曼彻斯特和谢菲尔德的多语言律师事务所，受英国律师监管局（SRA）监管。")}</p>
    </div>
    <div>
      <h2 class="ftr__h">{L("Manchester", "曼徹斯特", "曼彻斯特")}</h2>
      <p><bdi dir="ltr">3-6 Oldham Road</bdi><br><bdi dir="ltr">Manchester M4 5DB</bdi><br><a href="tel:{TEL_M[1]}"><bdi dir="ltr">{TEL_M[0]}</bdi></a></p>
    </div>
    <div>
      <h2 class="ftr__h">{L("Sheffield", "謝菲爾德", "谢菲尔德")}</h2>
      <p><bdi dir="ltr">Unit 2, The Forge, Denby St</bdi><br><bdi dir="ltr">Highfield, Sheffield S2 4QH</bdi><br><a href="tel:{TEL_S[1]}"><bdi dir="ltr">{TEL_S[0]}</bdi></a></p>
    </div>
    <div>
      <h2 class="ftr__h">{L("More", "更多", "更多")}</h2>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a><br>
      <a href="{home}fees.html">{L("Fees and price information", "收費及價格資料", "收费及价格信息")}</a><br>
      <a href="https://www.medlocklaw.co.uk/complaints-procedure/">{L("Complaints procedure", "投訴程序", "投诉程序")}</a><br>
      <a href="{home}privacy.html">{L("Privacy notice", "私隱聲明", "隐私声明")}</a><br>
      <a href="https://www.sra.org.uk/consumers/register/">{L("SRA register", "SRA 律師名冊", "SRA 律师名册")}</a></p>
      {langswitch(page, root)}
    </div>
  </div>
  <div class="wrap ftr__base">
    <span>{L("Unofficial redesign concept by UX CIRCLES", "UX CIRCLES 非官方重新設計概念", "UX CIRCLES 非官方重新设计概念")}</span>
    <a href="{UXC}">ux-circles.com ↗</a>
  </div>
</footer>
<nav class="mbar" aria-label="{L('Quick actions', '快速操作', '快捷操作')}">
  <a href="tel:{TEL_M[1]}"><b>{L("Call", "致電", "致电")}</b> {L("Manchester", "曼城", "曼城")}</a>
  <a href="tel:{TEL_S[1]}"><b>{L("Call", "致電", "致电")}</b> {L("Sheffield", "謝菲爾德", "谢菲尔德")}</a>
  <a class="mbar__q" href="{home}#contact"><b>{L("Quote", "報價", "报价")}</b></a>
</nav>
<script src="{root}assets/app.js?v={V}" defer></script>
</body>
</html>'''

# ---------------------------------------------------------------- tool (hero)
def imm_options():
    out = [f'<option value="">{L("Choose an application", "選擇申請類別", "选择申请类别")}</option>']
    for g, items in IMM:
        out.append(f'<optgroup label="{esc(L(*g))}">')
        for name, fee in items:
            out.append(f'<option value="{fee}">{esc(L(*name))}</option>')
        out.append("</optgroup>")
    return "".join(out)

def tool():
    i18n = {
        "from": L("from", "起", "起"),
        "vat": L("VAT", "增值稅", "增值税"),
        "legal": L("Our legal fee, from", "律師費（起）", "律师费（起）"),
        "total": L("Legal fee with VAT", "律師費連增值稅", "律师费含增值税"),
        "sdlt": L("Stamp Duty Land Tax (estimate)", "印花稅估算", "印花税估算"),
        "nosdlt": L("No Stamp Duty when you sell", "賣樓毋須繳付印花稅", "卖房无需缴纳印花税"),
        "extra_lease": L("includes £150 leasehold supplement", "已包括租賃業權附加費 £150", "已包括租赁产权附加费 £150"),
        "extra_new": L("includes £200 new-build supplement", "已包括一手樓附加費 £200", "已包括新房附加费 £200"),
        "pct": L("0.5% of the price", "樓價的 0.5%", "房价的 0.5%"),
        "enter": L("Enter a price to see the fee", "輸入樓價即可計算", "输入房价即可计算"),
        "pick": L("Choose an application to see the fee", "選擇申請類別即可查看收費", "选择申请类别即可查看收费"),
        "homeoffice": L("Home Office fee and Immigration Health Surcharge are extra", "內政部申請費及移民健康附加費另計", "内政部申请费及移民健康附加费另计"),
        "ask": L("Ask for this quote", "以此索取報價", "以此索取报价"),
        "q_conv": L("Conveyancing quote", "物業轉讓報價", "房产过户报价"),
        "q_imm": L("Immigration quote", "移民申請報價", "移民申请报价"),
    }
    return f'''<div class="tool" id="tool">
  <div class="tool__tabs" role="tablist" aria-label="{L('Fee calculators', '收費計算機', '收费计算器')}">
    <button role="tab" id="t-conv" aria-controls="p-conv" aria-selected="true">{L("Buying or selling property", "買樓或賣樓", "买房或卖房")}</button>
    <button role="tab" id="t-imm" aria-controls="p-imm" aria-selected="false" tabindex="-1">{L("Visa or immigration application", "簽證或移民申請", "签证或移民申请")}</button>
  </div>
  <form class="tool__panel" id="p-conv" role="tabpanel" aria-labelledby="t-conv" novalidate>
    <div class="tool__fields">
      <fieldset class="seg">
        <legend>{L("I am", "我想", "我想")}</legend>
        <label><input type="radio" name="side" value="buy" checked><span>{L("Buying", "買", "买")}</span></label>
        <label><input type="radio" name="side" value="sell"><span>{L("Selling", "賣", "卖")}</span></label>
      </fieldset>
      <fieldset class="seg">
        <legend>{L("Property", "物業類別", "房产类别")}</legend>
        <label><input type="radio" name="kind" value="res" checked><span>{L("Home", "住宅", "住宅")}</span></label>
        <label><input type="radio" name="kind" value="com"><span>{L("Commercial", "商業", "商业")}</span></label>
      </fieldset>
      <label class="field field--price"><span>{L("Price", "樓價", "房价")}</span>
        <span class="money"><span aria-hidden="true">£</span><input id="price" name="price" inputmode="numeric" autocomplete="off" placeholder="250,000" aria-describedby="price-hint"></span>
        <small id="price-hint">{L("England only for Stamp Duty", "印花稅只適用於英格蘭", "印花税仅适用于英格兰")}</small>
      </label>
      <div class="checks">
        <label class="chk res-only"><input type="checkbox" name="lease"> {L("Leasehold", "租賃業權", "租赁产权")}</label>
        <label class="chk buy-res"><input type="checkbox" name="newbuild"> {L("New build", "一手樓", "新房")}</label>
        <label class="field field--sel buy-res"><span class="sr">{L("Buyer", "買家類別", "买家类别")}</span>
          <select name="buyer">
            <option value="std">{L("My only home", "唯一住所", "唯一住房")}</option>
            <option value="ftb">{L("First-time buyer", "首置買家", "首次购房者")}</option>
            <option value="add">{L("Additional property or buy-to-let", "額外物業或投資出租", "额外房产或投资出租")}</option>
          </select></label>
        <label class="chk buy-only"><input type="checkbox" name="nonres"> {L("Not UK resident", "非英國居民", "非英国居民")}</label>
      </div>
    </div>
    <div class="tool__out" aria-live="polite">
      <div class="out__row out__big"><span>{i18n["legal"]}</span><output id="o-fee" class="num">–</output></div>
      <p class="out__note" id="o-note">{i18n["enter"]}</p>
      <div class="out__row"><span>{L("Legal fee with VAT at 20%", "律師費連 20% 增值稅", "律师费含 20% 增值税")}</span><output id="o-total" class="num">–</output></div>
      <div class="out__row"><span id="o-sdlt-l">{i18n["sdlt"]}</span><output id="o-sdlt" class="num">–</output></div>
      <a class="btn btn--line" id="o-ask" href="#contact">{i18n["ask"]} →</a>
    </div>
  </form>
  <form class="tool__panel" id="p-imm" role="tabpanel" aria-labelledby="t-imm" hidden novalidate>
    <div class="tool__fields">
      <label class="field field--sel field--wide"><span>{L("Application", "申請類別", "申请类别")}</span>
        <select id="imm">{imm_options()}</select></label>
      <p class="tool__small">{L("Our fee covers advice on the Immigration Rules, checking your evidence, preparing and submitting the application, and advice on the outcome.",
          "收費包括講解移民條例、審核證明文件、準備及遞交申請，以及就結果提供意見。",
          "收费包括讲解移民条例、审核证明文件、准备及递交申请，以及就结果提供意见。")}</p>
    </div>
    <div class="tool__out" aria-live="polite">
      <div class="out__row out__big"><span>{i18n["legal"]}</span><output id="i-fee" class="num">–</output></div>
      <p class="out__note" id="i-note">{i18n["pick"]}</p>
      <div class="out__row"><span>{L("Legal fee with VAT at 20%", "律師費連 20% 增值稅", "律师费含 20% 增值税")}</span><output id="i-total" class="num">–</output></div>
      <p class="out__note">{i18n["homeoffice"]}: <a href="https://www.gov.uk/government/publications/visa-regulations-revised-table">GOV.UK</a></p>
      <a class="btn btn--line" id="i-ask" href="#contact">{i18n["ask"]} →</a>
    </div>
  </form>
  <p class="tool__foot">{L("Fees “from”, as published by Medlock Solicitors. Disbursements such as Land Registry, searches and Home Office fees are extra. Stamp Duty is an estimate for England (rates from 1 April 2025), not advice; check it on",
     "以上為 Medlock Solicitors 公佈的起價。土地註冊處、查冊及內政部等雜費另計。印花稅只為英格蘭的估算（2025 年 4 月 1 日起稅率），並非法律意見，請以",
     "以上为 Medlock Solicitors 公布的起价。土地注册处、查册及内政部等杂费另计。印花税仅为英格兰的估算（2025 年 4 月 1 日起税率），并非法律意见，请以")}
     <a href="https://www.tax.service.gov.uk/calculate-stamp-duty-land-tax/">{L("HMRC's calculator", "HMRC 計算機", "HMRC 计算器")}</a>{L("", " 為準。", " 为准。", key="@hmrc_tail")}</p>
  <script type="application/json" id="i18n">{json.dumps(i18n, ensure_ascii=False)}</script>
</div>'''

# ---------------------------------------------------------------- pages
def page_home():
    root = "" if LANG == "en" else "../"
    page = ""
    title = L("Medlock Solicitors, Manchester and Sheffield (concept)", "Medlock Solicitors 曼城律師樓（概念）", "Medlock Solicitors 曼城律师楼（概念）")
    desc = L("Concept redesign: Medlock Solicitors' published fees as a calculator, six practice areas and two offices.",
             "重新設計概念：Medlock Solicitors 的公開收費計算機、六個服務範疇和兩間辦公室。")
    h = [head(page, title, desc, root), header(page, root)]
    h.append('<main id="main">')
    # hero
    h.append(f'''<section class="hero">
  {ribbon("hero__ribbon", HERO_RIBBON, 46)}
  <div class="wrap">
    <h1 class="hero__h">{L("See what we charge before you call", "未打電話，先睇收費", "先看收费，再打电话")}</h1>
    <p class="hero__sub">{L("Medlock Solicitors publishes its fees. Work out the legal fee for a property purchase or a visa application here, then speak to our multilingual team in Manchester or Sheffield.",
        "Medlock Solicitors 公開列出收費。你可以先在這裏計算買賣物業或簽證申請的律師費，再同我們在曼徹斯特或謝菲爾德的多語言團隊傾談。",
        "Medlock Solicitors 公开列出收费。您可以先在这里计算买卖房产或签证申请的律师费，再与我们在曼彻斯特或谢菲尔德的多语言团队沟通。")}</p>
    {tool()}
    <div class="hero__calls">
      <a href="tel:{TEL_M[1]}"><span>{L("Manchester", "曼徹斯特", "曼彻斯特")}</span><b class="num"><bdi dir="ltr">{TEL_M[0]}</bdi></b></a>
      <a href="tel:{TEL_S[1]}"><span>{L("Sheffield", "謝菲爾德", "谢菲尔德")}</span><b class="num"><bdi dir="ltr">{TEL_S[0]}</bdi></b></a>
      <a href="mailto:{EMAIL}"><span>{L("Email", "電郵", "邮箱")}</span><b><bdi dir="ltr">{EMAIL}</bdi></b></a>
    </div>
  </div>
</section>''')
    h.append(divider())
    # areas
    cards = []
    for i, (aid, name, desc_, items) in enumerate(AREAS, 1):
        lis = "".join(f"<li>{L(*it)}</li>" for it in items)
        cards.append(f'''<article class="area" id="area-{aid}">
      <span class="area__n num">0{i}</span>
      <h3>{L(*name)}</h3>
      <p>{L(*desc_)}</p>
      <ul>{lis}</ul>
    </article>''')
    h.append(f'''<section class="sec" id="areas">
  <div class="wrap">
    <h2 class="sec__h">{L("Six areas of law, from one front door", "六個法律範疇，一個入口", "六个法律领域，一个入口")}</h2>
    <p class="sec__lead">{L("Daily legal issues for individuals and businesses: whether you are buying a house, applying for a visa, claiming for an injury or need family advice.",
        "我們處理個人和企業日常遇到的法律問題：買樓、申請簽證、意外索償，或者家事諮詢。",
        "我们处理个人和企业日常遇到的法律问题：买房、申请签证、意外索赔，或者家事咨询。")}</p>
    <div class="areas">{''.join(cards)}</div>
  </div>
</section>''')
    h.append(divider())
    # team
    pcards = []
    for img, name, role, areas, note in PARTNERS:
        pcards.append(f'''<li class="person">
      <img src="{root}assets/img/{img}.webp" alt="{esc(name)}" width="240" height="290" loading="lazy">
      <h3 lang="en">{name}</h3>
      <p class="person__role">{L(*role)}</p>
      <p>{L(*areas)}</p>
      {f'<p class="person__note">{L(*note)}</p>' if note else ''}
    </li>''')
    rows = "".join(f'<li><span lang="en">{n}</span><span>{L(*r)}</span><span>{L(*a)}</span></li>' for n, r, a in TEAM)
    h.append(f'''<section class="sec" id="team">
  <div class="wrap">
    <h2 class="sec__h">{L("Who will pick up your case", "邊位律師會跟進你的案件", "哪位律师会跟进您的案件")}</h2>
    <p class="sec__lead">{L("Our team has legal experience gained in the United Kingdom and in emerging markets across South East and East Asia.",
        "我們的團隊在英國，以及東亞和東南亞的新興市場累積了多年法律經驗。",
        "我们的团队在英国，以及东亚和东南亚的新兴市场积累了多年法律经验。")}</p>
    <ul class="people">{''.join(pcards)}</ul>
    <ul class="roster">{rows}</ul>
    <p class="roster__more">{L("Supported by paralegals and legal assistants", "協助案件的律師助理：", "协助案件的律师助理：")}{L(": ", "", "", key="@colon")}<bdi lang="en" dir="ltr">{", ".join(SUPPORT)}</bdi></p>
  </div>
</section>''')
    h.append(divider())
    # reviews
    tag = {"conveyancing": L("Conveyancing", "物業轉讓", "房产过户"), "immigration": L("Immigration", "移民", "移民"), "business": L("Business", "商業", "商业")}
    rv = "".join(f'''<figure class="rev"><span class="rev__tag">{tag[t]}</span><blockquote lang="en" dir="ltr">“{esc(q)}”</blockquote>
      <figcaption><span lang="en">{esc(n)}</span>, <time datetime="{d}">{d[8:]}/{d[5:7]}/{d[:4]}</time></figcaption></figure>''' for q, n, d, t in REVIEWS)
    h.append(f'''<section class="sec sec--wash" id="reviews">
  <div class="wrap">
    <h2 class="sec__h">{L("What clients wrote on Google", "客戶在 Google 寫下的評價", "客户在 Google 写下的评价")}</h2>
    {'' if LANG == 'en' else f'<p class="sec__lead">{L("", "評價以英文原文刊出。", "评价以英文原文刊出。", key="@reviews_en")}</p>'}
    <div class="revs">{rv}</div>
    <p class="revs__src"><a href="https://www.google.com/maps/place/Medlock+Solicitors/@53.484996,-2.2342569,17z/data=!4m7!3m6!1s0x0:0x665869a6dcf3b9ec!8m2!3d53.484996!4d-2.2320682!9m1!1b1?hl=en-GB">{L("Read all reviews on Google Maps", "在 Google 地圖查看全部評價", "在 Google 地图查看全部评价")} ↗</a></p>
  </div>
</section>''')
    # offices
    mapdata = {
        "offices": {
            "manchester": {"lng": -2.231869, "lat": 53.485068, "label": L("Medlock Solicitors, Manchester", "Medlock 曼徹斯特辦公室", "Medlock 曼彻斯特办公室")},
            "sheffield": {"lng": -1.476319, "lat": 53.370623, "label": L("Medlock Solicitors, Sheffield", "Medlock 謝菲爾德辦公室", "Medlock 谢菲尔德办公室")},
        },
        "routes": {k: {"office": "sheffield" if k == "sheffield_stn" else "manchester", "label": v["label"], "min": v["min"], "coords": v["coords"]} for k, v in ROUTES.items()},
        "min": L("min walk", "分鐘步行", "分钟步行"),
    }
    def walk(k):
        return f'<li><span class="walk__dot"></span><span lang="en">{ROUTES[k]["label"]}</span><b class="num">{MIN[k]} {L("min", "分鐘", "分钟")}</b></li>'
    h.append(f'''<section class="sec" id="offices">
  <div class="wrap">
    <h2 class="sec__h">{L("Oldham Road, Manchester and The Forge, Sheffield", "曼徹斯特 Oldham Road 及謝菲爾德 The Forge", "曼彻斯特 Oldham Road 及谢菲尔德 The Forge")}</h2>
    <div class="offices">
      <div class="offices__cards">
        <button class="office" type="button" data-office="manchester" aria-pressed="true">
          <span class="office__city">{L("Manchester", "曼徹斯特", "曼彻斯特")}</span>
          <span class="office__addr"><bdi dir="ltr">3-6 Oldham Road, Ancoats</bdi><br><bdi dir="ltr">Manchester M4 5DB</bdi></span>
          <ul class="walk">{walk("shudehill")}{walk("victoria")}{walk("piccadilly")}</ul>
        </button>
        {ribbon("offices__link", "M300 0 L300 120 C300 170 360 170 360 220 L360 260 C360 310 300 310 300 360 L300 600", 26)}
        <button class="office" type="button" data-office="sheffield" aria-pressed="false">
          <span class="office__city">{L("Sheffield", "謝菲爾德", "谢菲尔德")}</span>
          <span class="office__addr"><bdi dir="ltr">Unit 2, The Forge, Denby St</bdi><br><bdi dir="ltr">Highfield, Sheffield S2 4QH</bdi></span>
          <ul class="walk">{walk("sheffield_stn")}</ul>
        </button>
        <p class="offices__tel"><a href="tel:{TEL_M[1]}">{L("Manchester", "曼徹斯特", "曼彻斯特")} <span class="num"><bdi dir="ltr">{TEL_M[0]}</bdi></span></a><a href="tel:{TEL_S[1]}">{L("Sheffield", "謝菲爾德", "谢菲尔德")} <span class="num"><bdi dir="ltr">{TEL_S[0]}</bdi></span></a></p>
      </div>
      <div class="map" id="map" role="region" aria-label="{L('Map of both offices with walking routes', '兩間辦公室及步行路線地圖', '两个办公室及步行路线地图')}">
        <img class="map__fallback" src="{root}assets/img/map-sketch.svg" alt="" width="800" height="600">
      </div>
    </div>
    <p class="map__note">{L("Walking times from OpenStreetMap routing. Map © OpenStreetMap contributors, OpenFreeMap.", "步行時間根據 OpenStreetMap 路線計算。地圖 © OpenStreetMap 貢獻者、OpenFreeMap。", "步行时间根据 OpenStreetMap 路线计算。地图 © OpenStreetMap 贡献者、OpenFreeMap。")}</p>
  </div>
  <script type="application/json" id="map-data">{json.dumps(mapdata, ensure_ascii=False, separators=(",", ":"))}</script>
</section>''')
    h.append(divider())
    # contact
    h.append(f'''<section class="sec" id="contact">
  <div class="wrap contact">
    <div>
      <h2 class="sec__h">{L("Ask for a personalised quote", "索取個人化報價", "索取个性化报价")}</h2>
      <p class="sec__lead">{L("Charges vary between matters. Tell us what you need and we will reply with a quote based on your exact circumstances. The first consultation is free.",
          "每宗案件收費不同。話我們知你的需要，我們會按你的實際情況回覆報價。首次諮詢免費。",
          "每宗案件收费不同。告诉我们您的需要，我们会按您的实际情况回复报价。首次咨询免费。")}</p>
    </div>
    <form class="form" id="enquiry" novalidate data-to="{EMAIL}">
      <label class="field"><span>{L("Name", "姓名", "姓名")}</span><input name="name" autocomplete="name" required></label>
      <label class="field"><span>{L("Phone", "電話", "电话")}</span><input name="phone" type="tel" autocomplete="tel" inputmode="tel" required></label>
      <label class="field"><span>{L("Email (optional)", "電郵（可選）", "邮箱（可选）")}</span><input name="email" type="email" autocomplete="email"></label>
      <label class="field"><span>{L("Office", "辦公室", "办公室")}</span><select name="office">
        <option>{L("Manchester", "曼徹斯特", "曼彻斯特")}</option><option>{L("Sheffield", "謝菲爾德", "谢菲尔德")}</option></select></label>
      <label class="field"><span>{L("Language for the call", "希望使用的語言", "希望使用的语言")}</span><select name="language">
        <option>English</option><option>普通話 Mandarin</option><option>廣東話 Cantonese</option><option>اردو Urdu</option><option>ਪੰਜਾਬੀ Punjabi</option></select></label>
      <label class="field field--wide"><span>{L("What do you need help with?", "需要甚麼協助？", "需要什么帮助？")}</span><textarea name="msg" rows="4" required></textarea></label>
      <p class="form__err" id="form-err" role="alert" hidden>{L("Please add your name, phone number and a short message.", "請填寫姓名、電話及簡短說明。", "请填写姓名、电话及简短说明。")}</p>
      <button class="btn" type="submit">{L("Open in my email app", "用電郵程式發送", "用邮箱应用发送")}</button>
      <p class="form__small">{L("Nothing is stored on this website: the button opens an email to info@medlocklaw.co.uk with your answers filled in.",
          "本網站不會儲存任何資料：按鈕會開啟一封已填好內容、寄往 info@medlocklaw.co.uk 的電郵。",
          "本网站不会保存任何资料：按钮会打开一封已填好内容、发往 info@medlocklaw.co.uk 的邮件。")}</p>
    </form>
  </div>
</section>''')
    h.append("</main>")
    h.append(f'<script src="{root}assets/map.js?v={V}" defer></script>')
    h.append(footer(page, root))
    return "\n".join(h)

def page_fees():
    root = "" if LANG == "en" else "../"
    page = "fees.html"
    title = L("Fees | Medlock Solicitors (concept)", "收費 | Medlock Solicitors 曼城律師樓（概念）", "收费 | Medlock Solicitors 曼城律师楼（概念）")
    desc = L("Conveyancing and immigration fees published by Medlock Solicitors.", "Medlock Solicitors 公開的物業轉讓及移民收費。")
    h = [head(page, title, desc, root), header(page, root), '<main id="main">']
    def band_rows(bands, top):
        rows, lo = [], 0
        for hi, fee in bands:
            rows.append(f'<tr><td class="num">{fmt(lo)} – {fmt(hi)}</td><td class="num">{fmt(fee)} + VAT</td></tr>')
            lo = hi + 1
        rows.append(f'<tr><td class="num">{fmt(lo)} +</td><td>{L("0.5% of the price", "樓價的 0.5%", "房价的 0.5%")}</td></tr>')
        return "".join(rows)
    imm_rows = []
    for g, items in IMM:
        imm_rows.append(f'<tr class="grp"><th colspan="2" scope="rowgroup">{L(*g)}</th></tr>')
        imm_rows += [f'<tr><td>{L(*n)}</td><td class="num">{fmt(f)} + VAT</td></tr>' for n, f in items]
    th_price = L("Sale or purchase price", "買賣價格", "买卖价格")
    th_fee = L("Our fee from", "收費起", "收费起")
    h.append(f'''<section class="sec sec--first">
  <div class="wrap narrow">
    <h1 class="page__h">{L("Our fees", "收費", "收费")}</h1>
    <p class="sec__lead">{L("These fees show how we work. Charges vary considerably between matters, so please contact us for a personalised quote based on your exact circumstances. To work out a figure, use the",
        "以下收費只供參考，每宗案件的收費差異可以很大，請聯絡我們按你的實際情況報價。想即時計算，可以使用",
        "以下收费仅供参考，每宗案件的收费差异可能很大，请联系我们按您的实际情况报价。想即时计算，可以使用")}
      <a href="{root}{PREFIX[LANG]}#tool">{L("fee calculator", "收費計算機", "收费计算器")}</a>{L(".", "。", "。")}</p>

    <h2 class="sec__h2" id="conveyancing">{L("Conveyancing", "物業轉讓", "房产过户")}</h2>
    <p>{L("Disbursements such as Land Registry fees and Stamp Duty Land Tax are not included.", "不包括土地註冊處費用及印花稅等雜費。", "不包括土地注册处费用及印花税等杂费。")}</p>
    <h3 class="sec__h3">{L("Residential sale or purchase", "住宅買賣", "住宅买卖")}</h3>
    <table class="fees"><thead><tr><th scope="col">{th_price}</th><th scope="col">{th_fee}</th></tr></thead><tbody>{band_rows(RES_BANDS, True)}</tbody></table>
    <ul class="fees__extra">
      <li>{L("New-build properties: an additional £200 + VAT", "一手樓：另加 £200 + 增值稅", "新房：另加 £200 + 增值税")}</li>
      <li>{L("Leasehold properties: an additional £150 + VAT, for the extra work leasehold titles need", "租賃業權物業：另加 £150 + 增值稅（租賃業權需要額外工作）", "租赁产权房产：另加 £150 + 增值税（租赁产权需要额外工作）")}</li>
    </ul>
    <h3 class="sec__h3">{L("Commercial sale or purchase", "商業物業買賣", "商业地产买卖")}</h3>
    <table class="fees"><thead><tr><th scope="col">{th_price}</th><th scope="col">{th_fee}</th></tr></thead><tbody>{band_rows(COM_BANDS, True)}</tbody></table>
    <table class="fees"><tbody>
      <tr><td>{L("Licence to assign", "轉讓許可", "转让许可")}</td><td class="num">{L("from", "", "", key="@from_pre")} £1,000 + VAT{L("", " 起", " 起", key="@from_post")}</td></tr>
      <tr><td>{L("Rent deposit deed", "租金按金契據", "租金押金契据")}</td><td class="num">{L("from", "", "", key="@from_pre")} £500 + VAT{L("", " 起", " 起", key="@from_post")}</td></tr>
      <tr><td>{L("Commercial lease", "商業租約", "商业租约")}</td><td class="num">{L("from", "", "", key="@from_pre")} £1,200 + VAT{L("", " 起", " 起", key="@from_post")}</td></tr>
    </tbody></table>
    <p class="fees__rev">{L("Conveyancing fees last revised by the firm on 8 October 2026.", "物業轉讓收費最後更新：2026 年 10 月 8 日。", "房产过户收费最后更新：2026 年 10 月 8 日。")}</p>

    <h2 class="sec__h2" id="immigration">{L("Immigration", "移民", "移民")}</h2>
    <p>{L("Fees exclude VAT and disbursements such as Home Office application fees, the Immigration Health Surcharge, barrister fees and translation fees.",
        "收費不包括增值稅，以及內政部申請費、移民健康附加費、大律師費及翻譯費等雜費。",
        "收费不包括增值税，以及内政部申请费、移民健康附加费、大律师费及翻译费等杂费。")}
      <a href="https://www.gov.uk/visa-processing-times">{L("Home Office processing times", "內政部處理時間", "内政部处理时间")}</a> ·
      <a href="https://www.gov.uk/government/publications/visa-regulations-revised-table">{L("Home Office fees", "內政部收費", "内政部收费")}</a></p>
    <table class="fees"><thead><tr><th scope="col">{L("Application", "申請類別", "申请类别")}</th><th scope="col">{th_fee}</th></tr></thead><tbody>{''.join(imm_rows)}</tbody></table>
    <p class="fees__rev">{L("Concept note: routes the Home Office has closed (Tier 1, Tier 2, Tier 4, EEA registration certificates, EEA family permits and the Surinder Singh route) are left out here. Prices for their replacements, such as Skilled Worker and Student, are for the firm to confirm.",
        "概念說明：內政部已關閉的簽證類別（Tier 1、Tier 2、Tier 4、EEA 登記證、EEA 家庭許可及 Surinder Singh 途徑）已從此表移除。取代它們的類別（如技術工人及學生簽證）收費，有待律師行確認。",
        "概念说明：内政部已关闭的签证类别（Tier 1、Tier 2、Tier 4、EEA 登记证、EEA 家庭许可及 Surinder Singh 途径）已从此表移除。取代它们的类别（如技术工人及学生签证）收费，有待律师行确认。")}</p>
  </div>
</section>
</main>''')
    h.append(footer(page, root))
    return "\n".join(h)

def page_privacy():
    root = "" if LANG == "en" else "../"
    page = "privacy.html"
    title = L("Privacy notice | Medlock Solicitors (concept)", "私隱聲明 | Medlock Solicitors（概念）", "隐私声明 | Medlock Solicitors（概念）")
    h = [head(page, title, title, root), header(page, root), '<main id="main">']
    items = [
        (L("Who we are", "我們是誰", "我们是谁"), L("Medlock Solicitors Ltd, 3-6 Oldham Road, Manchester M4 5DB, is the controller of personal data you give us. Contact: info@medlocklaw.co.uk, (0161) 505 1878.",
            "Medlock Solicitors Ltd（地址：3-6 Oldham Road, Manchester M4 5DB）是你提供的個人資料的控制者。聯絡：info@medlocklaw.co.uk，(0161) 505 1878。",
            "Medlock Solicitors Ltd（地址：3-6 Oldham Road, Manchester M4 5DB）是您提供的个人资料的控制者。联系：info@medlocklaw.co.uk，(0161) 505 1878。")),
        (L("What this website collects", "本網站收集甚麼", "本网站收集什么"), L("Nothing directly. The fee calculator runs in your browser. The enquiry form opens your own email app; we only receive what you choose to send. The map loads tiles from OpenFreeMap, which sees your IP address.",
            "本網站不直接收集任何資料。收費計算機在你的瀏覽器內運行；查詢表格只會開啟你自己的電郵程式，我們只會收到你選擇發送的內容。地圖從 OpenFreeMap 載入，對方會看到你的 IP 位址。",
            "本网站不直接收集任何资料。收费计算器在您的浏览器内运行；查询表格只会打开您自己的邮箱应用，我们只会收到您选择发送的内容。地图从 OpenFreeMap 加载，对方会看到您的 IP 地址。")),
        (L("How we use enquiries", "我們如何使用查詢資料", "我们如何使用查询资料"), L("To reply to you, give a quote and, if you instruct us, to act for you. The lawful basis is taking steps at your request before a contract, and our legal obligations as a regulated law firm (including anti-money-laundering checks).",
            "用於回覆你、提供報價，以及在你委託我們後代表你處理案件。法律依據是應你要求在訂立合約前採取的步驟，以及我們作為受監管律師行的法律責任（包括反洗錢審查）。",
            "用于回复您、提供报价，以及在您委托我们后代表您处理案件。法律依据是应您要求在订立合同前采取的步骤，以及我们作为受监管律师事务所的法律责任（包括反洗钱审查）。")),
        (L("Your rights", "你的權利", "您的权利"), L("You can ask to see, correct or delete your data, or object to how we use it. If you are unhappy, you can complain to the Information Commissioner's Office at ico.org.uk.",
            "你可以要求查閱、更正或刪除你的資料，或反對我們使用資料的方式。如有不滿，可以向資訊專員辦公室（ico.org.uk）投訴。",
            "您可以要求查阅、更正或删除您的资料，或反对我们使用资料的方式。如有不满，可以向信息专员办公室（ico.org.uk）投诉。")),
    ]
    body = "".join(f"<h2 class='sec__h2'>{a}</h2><p>{b}</p>" for a, b in items)
    h.append(f'''<section class="sec sec--first"><div class="wrap narrow">
    <h1 class="page__h">{L("Privacy notice", "私隱聲明", "隐私声明")}</h1>
    <p class="fees__rev">{L("Draft written for this concept, for Medlock Solicitors to review. It replaces a generator template on the current site that mentions advertising partners and US (CCPA) rights.",
        "此為概念網站草擬的版本，需由 Medlock Solicitors 審閱。它取代現有網站上由產生器製作、提及廣告夥伴及美國 CCPA 權利的範本。",
        "此为概念网站草拟的版本，需由 Medlock Solicitors 审阅。它取代现有网站上由生成器制作、提及广告伙伴及美国 CCPA 权利的模板。")}</p>
    {body}</div></section></main>''')
    h.append(footer(page, root))
    return "\n".join(h)

def page_404():
    root = "/medlocksolicitors/"
    h = [head("404.html", "Page not found | Medlock Solicitors (concept)", "Page not found", root), header("", root), '<main id="main">']
    h.append(f'''<section class="sec sec--first lost"><div class="wrap narrow">
    {ribbon("lost__ribbon", "M60 540 L300 300 C340 260 290 210 250 250 L160 340", 40)}
    <h1 class="page__h">This page has wandered off</h1>
    <p><span lang="zh-Hant">找不到這個頁面</span> · <span lang="zh-Hans">找不到这个页面</span></p>
    <p><a class="btn" href="{root}">Back to the fee calculator</a></p>
  </div></section></main>''')
    h.append(footer("", root))
    return "\n".join(h)

def main():
    global LANG
    for LANG in LANGS:
        d = ROOT / PREFIX[LANG]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page_home())
        (d / "fees.html").write_text(page_fees())
        (d / "privacy.html").write_text(page_privacy())
    LANG = "en"
    (ROOT / "404.html").write_text(page_404())
    print("built", [PREFIX[l] or "/" for l in LANGS])
    for l, m in MISSING.items():
        if m:
            print(f"MISSING {l}: {len(m)}")
            (ROOT / f"_build/i18n/missing-{l}.txt").write_text("\n".join(sorted(m)))

if __name__ == "__main__":
    main()
