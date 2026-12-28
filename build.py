"""Generate the portfolio pages with Python 3. No packages needed."""
from pathlib import Path
from html import escape
import os

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
SITE = "https://zenteh.vercel.app"
EMAIL = "zen418888@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/zenteh"

def page(web3, zh, home=False):
    def t(en, cn):
        return cn if zh else en

    def route(w, z):
        return ('zh/' if z else '') + ('web3/' if w else 'web2/')

    directory = Path() if home else Path(route(web3, zh))
    directory.mkdir(exist_ok=True, parents=True)
    root = '../' * len(directory.parts)
    def link(w, z):
        return root + route(w, z) + 'index.html'

    lang = t('en', 'zh-Hans')
    cv = 'Zen-Teh-Web' + ('3' if web3 else '2') + '-' + t('EN', 'ZH') + '.pdf'
    if web3:
        heading = t('Web3 growth<br><em>& community.</em>', 'Web3 增长<br><em>与社区运营</em>')
        title = t('Web3 Marketing & Community', 'Web3 营销与社区运营')
        bio = t('I’m Zen. I write in English and Chinese, build communities and work with ecosystem partners. Over five years, I’ve worked with nine teams to introduce Web3 products to users.', '我是 Zen。我有五年 Web3 营销经历，曾为九个项目负责中英文内容、社群运营与生态合作，帮助用户了解产品并参与社区。')
        highlight = f"""<div class="label">MOVA Chain Labs　/　RWA</div>
          <h2>{t('Building a community on X','从零搭建 X 社区')}</h2>
          <div class="num">64K+ <small>{t('followers','关注者')}</small></div>
          <p>{t('I started the account from scratch and worked with 38+ ecosystem partners on campaigns and content.', '我从零运营项目账号，并与 38 个以上的生态伙伴开展联合推广和内容合作。')}</p>"""
    else:
        heading = t('Paid media &<br><em>e-commerce.</em>', '广告投放<br><em>与电商增长</em>')
        title = t('Digital Marketing & E-commerce Growth','数字营销与电商增长')
        bio = t('I’m Zen, a digital marketer with 12 years of experience. I run Meta and Google Ads, set up conversion tracking and plan product launches across Asia Pacific.', '我是 Zen，有 12 年数字营销经验。我负责亚太市场的 Meta 和 Google 广告投放、转化追踪及新品上市推广。')
        highlight = f"""<div class="label">{t('Australia　/　Smart home','澳洲市场　/　智能家居')}</div>
          <h2>{t('Average return on ad spend','平均广告支出回报率')}</h2>
          <div class="num"><em>2.0×</em><i>→</i>5.0×</div>
          <div class="bars" aria-hidden="true"><div></div><div></div></div>
          <p>{t('I took over the account from an agency, set up tracking and reviewed daily campaign results to guide budget decisions.', '从代理商接手广告账户后，我搭建了转化追踪系统，每天根据广告表现调整预算。')}</p>"""

    cases = []
    def case(id, category, title, story, images=''):
        cases.append((id, category, title, story, images.split()))

    if not web3:
        case('commerce',t('E-commerce','电商营销'),
            t('Managing campaigns for 70+ smart home SKUs across Asia Pacific','在亚太市场为 70 多个智能家居 SKU 策划推广'),
            t('At Space Walker PLT Ltd, I ran campaigns across Hong Kong and Macau, Taiwan, Australia and New Zealand. I coordinated paid media, creators and retailers from teaser to preorder to launch. In Australia, average ROAS rose from 2.0× to 5.0× and monthly sales grew 7.1× in nine months. In Taiwan, one launch attracted over 3,000 leads and recorded 10.22× ROAS in its first week.', '在 Space Walker PLT Ltd，我负责港澳、台湾、澳洲和新西兰市场的广告投放。从预热、预购到开售，我协调付费广告、达人合作及零售推广。澳洲市场平均 ROAS 从 2.0 倍升至 5.0 倍，月销售额在九个月内达到原来的 7.1 倍。台湾一场新品活动收集了超过 3,000 条潜在客户线索，开售首周 ROAS 达 10.22 倍。'))
        case('messenger',t('Meta Ads · Messenger','Meta 广告 · Messenger 私信'),
            t('2,956 conversations at an average cost of RM 2.90','2,956 次私信对话，平均每次成本 RM 2.90'),
            t('I planned budgets and designed Chinese-language ads for small businesses in food, beauty, wellness and retail. Across 14 distinct campaigns, the ads generated 430,010 impressions. The busiest campaign started 473 conversations at RM 2.68 each. I counted each campaign once across overlapping reports and weighted costs by conversation volume.', '我为餐饮、美容、健康和零售行业的中小企业制定预算、设计中文广告。14 个广告系列共获得 430,010 次展示，对话量最高的系列以每次 RM 2.68 的成本带来 473 次对话。统计时已去除截图中的重复记录，平均成本按对话次数加权。'),
            'results/meta-000.png results/meta-002.png results/meta-001.png abundance-ads-1.webp abundance-ads-2.webp abundance-clients.webp')
        case('google',t('Google Ads','谷歌广告'),
            t('Cost per conversion fell 49.5% from September to November 2026','2026 年 9 月至 11 月，单次转化成本降低 49.5%'),
            t('I worked across Performance Max, Search and YouTube. Monthly conversions grew from approximately 6,690 to 15,100 as the conversion rate rose from 1.27% to 2.60%. These are account totals across tracked actions. The reports do not isolate purchases or individual channels.', '我负责 PMax、搜索及 YouTube 广告。账户月转化量从约 6,690 次增至 15,100 次，转化率从 1.27% 提升到 2.60%。数据包含账户追踪的各类转化操作，未按购买或单一渠道拆分。'),
            'results/sep.webp results/oct.webp results/nov.webp')
        case('meta',t('Meta Ads · Purchases','Meta 广告 · 购买转化'),
            t('492 attributed purchases across 12 product campaigns','12 个产品广告系列带来 492 次归因购买'),
            t('I used Meta Pixel and Conversions API to track purchases, compared creative performance and adjusted spend. The campaign with the most purchases recorded 222 at 11.64× ROAS. The highest ROAS was 12.18× on eight purchases.', '我使用 Meta Pixel 和 Conversions API 跟踪购买，比较广告素材表现并调整预算。购买量最高的系列带来 222 次购买，ROAS 达 11.64 倍。回报率最高的系列带来 8 次购买，ROAS 为 12.18 倍。'),
            'results/meta-003.png')
        case('creators',t('Social media','社交媒体'),
            t('Local store visits with Xiaohongshu and TikTok creators','小红书和 TikTok 达人探店合作'),
            t('For Abundance 55 clients, I matched local creators to each brand and coordinated store visits. One example was QQ Cut Premium at Mid Valley, where creators shared their salon experience with potential customers.', '我为 Abundance 55 的客户筛选合适的本地达人，协调线下探店和内容发布。例如在 Mid Valley 的 QQ Cut Premium，达人以顾客视角分享了到店体验。'),
            'abundance-xhs.webp')
    else:
        case('mova','MOVA Chain Labs',t('From a new X account to 64K+ followers','从零建立拥有 6.4 万以上关注者的 X 账号'),
             t('I handled partner outreach, negotiations and co-marketing. I also planned an 11-post rebrand across five phases and turned RWA research into training materials for local communities.', '我负责生态合作洽谈及联合推广，策划了分五阶段发布的 11 篇品牌升级内容，并将真实世界资产研究转化为线下社群培训材料。'))
        case('abelian','Abelian',t('Growing a bilingual community by more than 50%','中英文社群的社交媒体关注量增长超过 50%'),
             t('I ran a daily content calendar across X, Telegram, Discord and LinkedIn. I hosted AMAs, wrote educational posts and coordinated announcements with exchange partners including SuperEx.', '我为 X、Telegram、Discord 和 LinkedIn 制定每日内容计划，主持 AMA，撰写用户教育内容，并与 SuperEx 等合作伙伴协调公告。'), 'abelian-superex-listing.webp abelian-nivex-partnership.webp abelian-network-upgrade.webp abelian-pizza-day.webp')
        case('qday','QDay Network',t('Setting up Telegram and Discord for a new Layer 2','为 Layer 2 项目搭建 Telegram 和 Discord 社群'),
             t('I set up community rules, verification and anti-spam tools, explained the project in everyday language and developed partnerships across payments and gaming.', '我制定社群规则，设置验证与反垃圾信息工具，用通俗语言介绍产品，并拓展支付和游戏领域的合作。'))
        case('klk','KLK Foundation',t('Launching a payments community','从零建立支付项目社区'),
             t('I set the posting schedule for X and coordinated partner promotions, a genesis NFT campaign and a points programme.', '我规划 X 账号的内容节奏，协调外部合作方并策划创世 NFT 活动与积分计划。'))
        case('lightcycle','LightCycle',t('Launching Radiance Miles with ecosystem partners','与生态伙伴合作推出 Radiance Miles'),
             t('I led the marketing team that built an X audience of 54,000. I worked with Mantle and Gate Web3 Wallet on campaign rules, launch content and user guides.', '我带领营销团队将 X 账号关注者增至 5.4 万，并与 Mantle 和 Gate Web3 Wallet 合作制定活动规则、推广内容和用户指引。'), 'lightcycle-og-nft.webp lightcycle-deposit2earn-mantle.webp lightcycle-gate-wallet.webp lightcycle-mantle.webp')
        case('caduceus','Caduceus',t('A launchpad campaign with 1,286% oversubscription','认购超额 1,286% 的 Launchpad 活动'),
             t('I coordinated teasers, countdowns and AMAs for the launch on DAOLaunch and BitKeep LaunchPad, then supported exchange listings and partner promotions.', '我统筹 DAOLaunch 和 BitKeep LaunchPad 的预热、倒数与 AMA，并支持交易所上线及联合推广。'), 'caduceus-bitkeep-launchpad.webp caduceus-mexc-listing.webp caduceus-bybit-trade-earn.webp caduceus-cmc-airdrop.webp')
        case('metarace','MetaRace',t('Building an audience ahead of a sold-out IDO','在代币发行前建立社区'),
             t('I built the X account, planned social content and coordinated activities before the DAOStarter sale. The full IDO allocation sold out.', '我从零运营 X 账号，策划社交内容与社区预热活动，DAOStarter 上的 IDO 份额全部售罄。'), 'metarace-ido-sold-out.webp metarace-ido-daostarter.webp metarace-hero.webp')
        case('agb','Apes Go Bananas',t('Coordinating exchange announcements and AMAs','协调交易所上线公告与 AMA'),
             t('I managed social content and creator partnerships, supported MEXC and Bitget listings and helped run the KuCoin AMA.', '我负责社交内容及达人合作，配合 MEXC、Bitget 上线宣传，并参与 KuCoin AMA。'), 'agb-mexc-listing.webp agb-bitget-listing.webp agb-kucoin-ama.webp')
        case('bitcherry','BitCherry',t('Daily content for a blockchain community','区块链社区日常内容运营'),
             t('I wrote updates on X and Telegram and responded to questions from community members.', '我负责 X 和 Telegram 日常内容发布及社群互动。'))

    labels = {
        'results/sep.webp':t('Google Ads · September 2026','Google Ads · 2026 年 9 月'),
        'results/oct.webp':t('Google Ads · October 2026','Google Ads · 2026 年 10 月'),
        'results/nov.webp':t('Google Ads · November 2026','Google Ads · 2026 年 11 月'),
        'results/meta-003.png':t('Meta purchase results','Meta 购买成效'),
        'abundance-ads-1.webp':t('Local business ads','本地商家广告'),
        'abundance-ads-2.webp':t('Food and retail ads','餐饮与零售广告'),
        'abundance-clients.webp':t('Client brands','客户品牌'),
        'abundance-xhs.webp':t('Store visit posts','探店内容')
    }
    for order,i in enumerate((0,2,1),1):
        labels[f'results/meta-{i:03}.png']=t('Meta Ads · Messenger','Meta 广告 · Messenger 私信')+f' {order}'
    # Keep each site's work visible even when scripting is unavailable.
    projects=[
        ('holdrs','Holdrs','holdrs.xyz',t('Web3 launchpad','Web3 发行平台'),
         t('I built a launchpad for Robinhood Chain. Visitors can browse tokens and use the points calculator to see how the amount and holding period affect their score.',
           '我为 Robinhood Chain 生态搭建了代币发行平台。访客可以浏览代币，调整金额和持有天数，查看预计积分的变化。')),
        ('infinitymystic','Infinity Mystic','infinitymystic.myshopify.com',t('Shopify store','Shopify 电商'),
         t('I built a Chinese-language Shopify store for Thai pendants and amulets. Shoppers can browse collections, compare prices in MYR and ask questions via WhatsApp.',
           '我用 Shopify 搭建了中文电商网站，展示泰国水龙珠和佛牌。顾客可以按系列浏览商品、查看马币价格，也可以通过 WhatsApp 咨询。'))
    ]
    if not web3:
        projects.reverse()
    cards=[]
    for key,brand,domain,category,copy in projects:
        desktop = t('Desktop','电脑版')
        phone = t('Mobile','手机版')
        cards.append(f"""<article class="project" id="{key}">
          <button type="button" class="screen" aria-label="{t('Enlarge preview of','放大预览')} {brand}">
            <img src="{root}img/sites/{key}.png" width="1360" height="860" alt="{brand} · {desktop}">
            <img src="{root}img/sites/{key}m.png" width="390" height="844" alt="{brand} · {phone}" hidden>
            <span class="enlarge" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 4H4v5m11-5h5v5M4 15v5h5m11-5v5h-5"/></svg></span>
          </button>
          <div class="project-copy"><div class="label">{category}</div>
          <h3><a href="https://{domain}/" rel="noopener noreferrer" target="_blank">{brand} <span aria-hidden="true" class="arrow">&#8599;</span></a></h3>
          <p>{copy}</p>
          <a class="visit" href="https://{domain}/" rel="noopener noreferrer" target="_blank">{t('Visit website','访问网站')} <span aria-hidden="true" class="arrow">&#8599;</span></a></div>
        </article>""")
    groups = [
        ('community',t('Community','社群运营'),{'mova','abelian','qday','klk','lightcycle','metarace','bitcherry'}),
        ('partners',t('Partnerships','生态合作'),{'mova','qday','klk','lightcycle','abelian','agb'}),
        ('launches',t('Launches','发行活动'),{'caduceus','metarace','agb','lightcycle'})
    ] if web3 else [
        ('ads',t('Paid media','广告投放'),{'messenger','google','meta'}),
        ('meta-ads',t('Meta Ads','Meta 广告'),{'messenger','meta'}),
        ('commerce',t('E-commerce','电商营销'),{'commerce','meta'}),
        ('social',t('Social media','社交媒体'),{'creators','messenger'})
    ]
    filters=''.join(f'<button type="button" data-filter="{code}" aria-pressed="{str(code=="all").lower()}">{caption}</button>' for code,caption,_ in [('all',t('All','全部'),None),*groups])
    tiles=[]
    for j,(id,category,name,story,images) in enumerate(cases,1):
        gallery=''
        for k,img in enumerate(images,1):
            alt=labels.get(img,category+' · '+t('Campaign visual','活动素材')+' '+str(k))
            gallery+=f'<button class="thumb" type="button"><img loading="lazy" src="{root}img/{img}" alt="{alt}"><small>{alt} <span aria-hidden="true" class="arrow">&#8599;</span></small></button>'
        categories=' '.join(code for code,_,members in groups if id in members)
        tiles.append(f"""<article class="case" id="{id}" data-groups="{categories}">
          <div class="case-head"><span class="label">{j:02}　{category}</span><h3 class="title">{name}</h3></div>
          <div class="body"><p>{story}</p><div class="gallery">{gallery}</div></div>
        </article>""")
    experience=[
      ('2025.12 – 2026.12','Space Walker PLT Ltd',t('Digital Marketing Lead','数字营销负责人'),t('Led a four-person team and planned monthly ad budgets. Coordinated KOL campaigns, wrote Traditional Chinese ad copy and helped plan and run monthly promotions on the e-commerce site. Reported results to senior management.','带领四人团队，规划月度广告预算，协调 KOL 合作，撰写繁体中文广告文案，参与电商网站每月促销活动的策划与执行，并向管理层汇报成效。')),
      ('2025.09 – 2025.11','UWANT',t('Digital Marketing Specialist','数字营销专员'),t('Managed Meta and Google Ads in Hong Kong and Macau. Adjusted budgets and creative to cut advertising costs by 40%.','负责港澳市场的 Meta 和 Google 广告投放，优化预算和素材，广告成本降低 40%。')),
      ('2020 – 2025','Abundance 55 Enterprise',t('Co-founder','联合创办人'),t('Managed Messenger ads, landing pages and creator campaigns for more than 20 small businesses.','为超过 20 家中小企业投放 Messenger 广告，搭建落地页并策划达人合作。')),
      ('2018 – 2020','Anovia Bridal',t('Marketing Manager','市场经理'),t('Helped build a sales website and marketed wedding photography packages with hotel partners.','参与搭建销售网站，与酒店合作推广旅拍套餐。')),
      ('2016 – 2018','Trip4Asia',t('Digital Media Manager','数字媒体经理'),t('Built a travel media team, managed social channels and tracked campaigns in Google Analytics. Edited five magazine issues that sold over 10,000 copies in total.','组建旅游媒体团队，运营社交平台，用 Google Analytics 追踪营销成效。参与编辑 5 期杂志，累计销量超过 1 万本。')),
      ('2015 – 2016','Game Pro International',t('Game Product Manager','游戏产品经理'),t('Coordinated promotions and in-game announcements for four web games in Malaysia.','负责马来西亚市场四款网页游戏的推广和游戏内公告。')),
      ('2013 – 2014','Gameview',t('Game Operations Assistant','游戏运营助理'),t('Ran Facebook ads and social campaigns for more than 10 game launches.','为十多款游戏投放 Facebook 广告并运营社交媒体。'))]
    if web3:
        experience=[
        ('2025.12 – '+t('Present','至今'),'MOVA Chain Labs',t('Marketing, BD & Ecosystem Growth','市场、商务拓展与生态增长'),t('Managed outreach, partnerships and marketing for a real-world asset project.','负责真实世界资产项目的合作拓展、营销策划与执行。')),
        ('2025.01 – 2025.12','QDay Network',t('BD & Marketing','商务拓展与市场营销'),t('Developed ecosystem partnerships and established communities.','拓展生态合作，搭建线上社群。')),
        ('2024.11 – 2025.12','Abelian',t('Community Lead','社群负责人'),t('Managed bilingual channels, educational content and partner communications.','负责双语社群、教育内容和合作伙伴沟通。')),
        ('2020 – 2024','Chain Tech Sdn Bhd',t('Marketing Manager','市场经理'),t('Supported client launches, listings and international campaigns.','为客户策划项目上线、交易所公告与海外推广活动。'))]
    roles=''.join(f'<div class="role"><time>{date}</time><div><h3>{org} · {position}</h3><p>{desc}</p></div></div>' for date,org,position,desc in experience)
    skills=t('Community management · X · Telegram · Discord · Partnerships · AMAs · Launchpad campaigns · Bilingual copywriting','社区运营 · X · Telegram · Discord · 生态合作 · AMA · Launchpad 活动 · 双语文案') if web3 else t('Meta Ads · Google Ads (Search, PMax, Shopping, YouTube) · TikTok Ads · Shopee Ads · GA4 · Search Console · Meta Pixel · Conversions API · KOL marketing','Meta Ads · Google Ads（搜索、PMax、购物、YouTube）· TikTok Ads · Shopee Ads · GA4 · Search Console · Meta Pixel · Conversions API · 达人营销')
    skills+='<br>ChatGPT · Claude · Gemini · Codex · Canva · CapCut<br>'+t('English · Mandarin · Cantonese','英语 · 普通话 · 粤语')
    skills+='<br><a class="coding" href="#websites">Vibe Coding · Shopify · '+t('AI-assisted web development','AI 辅助网站开发')+'</a>'
    web3_label=t('Web3 Experience','Web3 经历')
    experience_label=web3_label if web3 else t('Work Experience','工作经历')
    other=t('Back to Web2','返回 Web2') if web3 else web3_label
    back_icon='<span aria-hidden="true">← </span>' if web3 else ''
    cross_label=back_icon+other
    work_link=cross_label if web3 else other+' <span aria-hidden="true" class="arrow">&#8599;</span>'
    cross=link(not web3,zh)
    links=f'<a href="#experience" aria-current="page">{experience_label}</a><a href="{cross}" class="portfolio-link">{cross_label}</a><a href="#websites">{t("Websites","网站作品")}</a><a href="#work">{t("Selected work","精选案例")}</a><a href="#contact">{t("Contact","联系我")}</a>'
    description=escape(bio,quote=True)
    tags=''.join(f'<link rel="alternate" hreflang="{code}" href="{SITE}/{route(web3,z)}">' for code,z in [('en',False),('zh-Hans',True)])
    content=f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Zen Teh | {title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="Zen Teh | {title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<link rel="canonical" href="{SITE}/{route(web3,zh)}">{tags}
<link rel="icon" href="{root}icon.svg">
<link rel="stylesheet" href="{root}style.css">
<script defer src="{root}main.js"></script>
</head>
<body id="top"><a class="skip" href="#experience">{t('Skip to experience','跳至工作经历')}</a>
<header><nav aria-label="{t('Main','主菜单')}">
<a class="mark" href="{root}{'zh/web2/' if zh else ''}index.html"><span class="logo">ZT</span>Zen Teh</a>
<div class="links" id="links">{links}</div>
<div class="actions"><a class="mobile-cross" href="{cross}" aria-label="{other}">{back_icon}{'Web2' if web3 else 'Web3'}</a><a class="lang" href="{link(web3,not zh)}" lang="{t('zh-Hans','en')}">{t('中文','English')}</a>
<button aria-expanded="false" aria-controls="links" id="menu">{t('Menu','菜单')} ☰</button></div>
</nav><div class="reading" aria-hidden="true"></div></header>
<main>
<div class="hero"><div class="intro">
<div class="availability">{t('Kuala Lumpur','吉隆坡')}</div>
<h1>{heading}</h1>
<p>{bio}</p>
<div class="tags"><a class="primary" href="#experience">{t('View experience','查看经历')}　↓</a><a href="{root}cv/{cv}" download>{t('Download CV','下载简历')}　↓</a></div>
</div><div class="graph">{highlight}</div></div>
<section id="experience"><div class="head"><h2>{experience_label}</h2></div>{roles}</section>
<section id="websites">
  <div class="head"><div><div class="label code-label"><span aria-hidden="true">&lt;/&gt;</span> Vibe Coding</div>
    <h2>{t('Websites I built','我搭建的网站')}</h2></div>
    <div class="switch" role="group" aria-label="{t('Preview size','切换预览尺寸')}" hidden>
      <button type="button" aria-pressed="true" data-device="desktop"><svg aria-hidden="true" viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="14" rx="2"/><path d="M8 21h8m-4-3v3"/></svg>{desktop}</button>
      <button type="button" aria-pressed="false" data-device="mobile"><svg aria-hidden="true" viewBox="0 0 24 24"><rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 19h2"/></svg>{phone}</button>
    </div>
  </div>
  <p class="build-note">{t('I use AI-assisted coding to build websites, from a Shopify storefront to an interactive Web3 launchpad.', '我用 Vibe Coding（AI 辅助开发）搭建网站，作品包括 Shopify 电商店铺和 Web3 代币发行平台。')}</p>
  <div class="projects">{''.join(cards)}</div>
</section>
<section id="work"><div class="head"><h2>{t('Selected work','精选案例')}</h2><a href="{cross}">{work_link}</a></div>
<div class="filters" role="group" aria-label="{t('Filter work','筛选案例')}" hidden>{filters}<span class="count" aria-live="polite"></span></div>
{''.join(tiles)}</section>
<section class="skills"><h2>{t('Skills & tools','技能与工具')}</h2><p>{skills}</p></section>
<section class="skills" id="certifications">
<h2>{t('Certifications','专业认证')}</h2>
<div class="credentials">
<a href="https://app-na2.hubspot.com/academy/achievements/n98qxc2x/en/1/abundance55-na/aeo-fundamentals" target="_blank" rel="noopener noreferrer"><img src="{root}img/hubspot-aeo.webp" alt="" width="64" height="64"><small>HubSpot Academy</small>AEO Fundamentals<span>{t('View credential','查看证书')} <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 10L10 2M2 2H10V10"/></svg></span></a>
<a href="https://ahrefs.com/academy/aeo-course/exam" target="_blank" rel="noopener noreferrer"><img src="{root}img/ahrefs-aeo.svg" alt="" width="64" height="64"><small>Ahrefs Academy</small>Answer Engine Optimization (AEO)<span>{t('View exam','查看考试')} <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 10L10 2M2 2H10V10"/></svg></span></a>
<a href="https://academy.claude.com/verify/4a387346e68c31e703cd398db9743e75" target="_blank" rel="noopener noreferrer"><img src="{root}img/claude-101.svg" alt="" width="64" height="64"><small>Claude Academy</small>Claude 101<span>{t('View badge','查看徽章')} <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 10L10 2M2 2H10V10"/></svg></span></a>
</div>
</section>
<footer id="contact"><h2>{t('Get in touch','联系我')}</h2><div class="tags"><a class="primary" href="mailto:{EMAIL}">{EMAIL}</a><a href="{LINKEDIN}">LinkedIn <span aria-hidden="true" class="arrow">&#8599;</span></a></div></footer>
</main>
<a id="to-top" href="#top" aria-label="{t('Back to top','回到顶部')}" hidden>↑</a>
<dialog aria-label="{t('Campaign gallery','案例图片')}"><div class="controls"><span id="caption"></span><button id="close">{t('Close','关闭')} ×</button></div>
<img id="photo" alt=""><div class="controls"><button id="prev">← {t('Previous','上一张')}</button><span id="counter" aria-live="polite"></span><button id="next">{t('Next','下一张')} →</button></div></dialog>
</body></html>"""
    (directory/'index.html').write_text(content,encoding='utf-8')

if __name__ == '__main__':
    page(False,False,True)
    for w in (False,True):
        for z in (False,True):
            page(w,z)
