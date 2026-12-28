"""T11: Etsy Seller Pro Kit 2027 (USD 12, launch). Buy line on /en/tools/etsy-fee-calculator/ (build.tool_page calls cta_tool)
+ 3 long-tail EN pages with Article + FAQ + breadcrumb schema and a buy box to the checkout. Called from build.py: T11.construir(build).
Product sources: productos/_build/etsy_pro.py (numbers in the examples come from its sample shop)."""
import html

import precios as PR
import t1conv as T1

E = html.escape
SLUG = "etsy-seller-pro-kit"
CHECKOUT = "https://planillas-agendas-ar.impultienda.ar/checkout/etsy-seller-pro-kit"
NOMBRE = "Etsy Seller Pro Kit 2027"
IMG = "etsy-pro-kit"   # /img/etsy-pro-kit.jpg (1200x1200)
FECHA = "2026-12-27"
TOOL = "/en/tools/etsy-fee-calculator/"
ITEMS = ["<b>Products:</b> price each item from materials, packaging, minutes of work and shipping. See profit, margin, break-even and a suggested price.",
         "<b>Materials + recipes:</b> enter each supply once (pack price, units) and list what every product uses.",
         "<b>Every 2027 Etsy fee:</b> USD 0.20 listing, 6.5% transaction, payment processing for 13 countries, Offsite Ads 12% or 15% (USD 100 cap), currency conversion, VAT on fees.",
         "<b>Sales log + expenses</b> (1,500 orders, 500 expenses) feeding a <b>monthly dashboard</b> with a chart.",
         "<b>Tax estimate:</b> how much to set aside each quarter for income and self-employment tax.",
         "Excel and Google Sheets, a blank file plus a filled-in example shop, PDF guide. No macros, no subscription."]


def buy(pag, texto=None, cls="btn big"):
    u = f"{CHECKOUT}?utm_source=sitio&utm_medium=organico&utm_campaign=etsy-pro-kit&utm_content={pag}"
    t = texto or f"Get the Pro Kit · {PR.usd(SLUG)}"
    return f'<a class="{cls}" href="{E(u)}" rel="nofollow noopener" data-buy="{SLUG}">{t} <span class="arr">→</span></a>'


def cta_tool():
    """Buy line shown right under the free Etsy fee calculator (EN)."""
    return (f'<section><div class="wrap" style="text-align:center"><p style="font-size:1.05rem;margin:0 0 10px"><b>Selling more than a few products?</b> '
            f'The {NOMBRE} prices every product from your materials and time, logs every sale and sets money aside for taxes.</p>'
            f'{buy("tool-etsy-en", "Get the Etsy Seller Pro Kit", "btn big")}<p class="meta" style="margin-top:8px">{PR.html(SLUG, "en")}</p></div></section>\n')


def box(pag):
    li = "".join(f"<li>{i}</li>" for i in ITEMS)
    return f"""<div class="final rv t-etsy" style="text-align:left;display:grid;grid-template-columns:minmax(0,260px) 1fr;gap:26px;align-items:center">
<img src="/img/{IMG}.jpg" alt="{NOMBRE}: Etsy pricing, fees, taxes and profit spreadsheet" width="1200" height="1200" loading="lazy" style="width:100%;height:auto;border-radius:14px">
<div><h2 style="margin-top:0">{NOMBRE}</h2><p>One spreadsheet for pricing, Etsy fees, taxes and monthly profit.</p><ul>{li}</ul>
<div class="cta-row">{buy(pag)}<div class="price"><b>{PR.html(SLUG, "en")}</b></div></div>{T1.confianza("en")}</div></div>"""


P = [
    dict(slug="etsy-pricing-calculator-for-handmade", kw="etsy pricing calculator for handmade",
         title="Etsy Pricing Calculator for Handmade Items (2027 Formula)",
         desc="How to price handmade items on Etsy: materials, labor, packaging, shipping and every Etsy fee, with the break-even and target-margin formula and a worked example.",
         h1="Etsy pricing calculator for handmade items",
         lead="Most handmade sellers price from materials and a gut feeling, then lose their margin to fees and shipping. Here is the full formula, a worked example and the numbers to check before you list.",
         cuerpo=f"""<h2>What goes into the price of a handmade item</h2>
<ul><li><b>Materials per unit:</b> what you pay per pack divided by how many units you get, times how much one item uses. 7 oz of a $32 bag of 160 oz soy wax is $1.40, not "about a dollar".</li>
<li><b>Packaging:</b> box, tissue, sticker, thank-you card.</li>
<li><b>Your time:</b> minutes per item times the hourly rate you want. Leaving it out means you work for free.</li>
<li><b>Shipping label</b> you pay, even when the buyer sees "free shipping".</li>
<li><b>Etsy fees:</b> $0.20 listing, 6.5% transaction on item + shipping, payment processing (US: 3% + $0.25) and, on some orders, Offsite Ads (15%, or 12%).</li></ul>
<h2>The formula</h2>
<p>Etsy takes a percentage of the order total plus a few flat amounts, so the price that leaves a target margin is:</p>
<p><b>Price = (flat fees + total cost per unit) ÷ (1 − % fees − target margin) − shipping you charge</b></p>
<p>Set the margin to 0 and you get your <b>break-even price</b>: anything below it loses money on every sale. "% fees" is 9.5% for a US shop (6.5% + 3%), plus your Offsite Ads share times 15%.</p>
<h2>Worked example: an 8 oz soy candle</h2>
<p>Materials $3.29 (wax, fragrance, jar, wick), packaging $1.20, 15 minutes at $20/hour = $5.00, other $0.50 and a $5.10 label: <b>$15.09 per candle</b>. You charge $5.95 shipping and about 10% of sales come from Offsite Ads.</p>
<ul><li>Break-even price: <b>$11.51</b>.</li><li>Price for a 30% margin: <b>$20.39</b>.</li>
<li>At $24 the order is $29.95, Etsy fees are about $3.74 and you keep <b>$11.12 (37.1%)</b>, on top of the $5 you paid yourself for the time.</li></ul>
<p>Check one product with the free <a href="{TOOL}">Etsy fee calculator</a>. To do it for your whole catalog, with materials worked out from recipes, the {NOMBRE} does the same math for up to 100 products.</p>
<h2>Three pricing mistakes that eat handmade margins</h2>
<ol><li><b>Free shipping without raising the price.</b> The label still comes out of your pocket, and Etsy still charges 6.5% on the total.</li>
<li><b>Ignoring Offsite Ads.</b> One 15% sale can wipe out the profit of a low-margin item. Price so your margin survives it.</li>
<li><b>Never repricing.</b> When a supplier raises prices, update the material cost once and see which products dropped below target.</li></ol>""",
         faq=[("How do I calculate the price of a handmade item for Etsy?", "Add materials, packaging, your labor (minutes × hourly rate), other costs and the shipping label. Then divide that plus Etsy's flat fees by (1 − Etsy's % fees − your target margin) and subtract the shipping you charge."),
              ("What profit margin should handmade sellers aim for?", "Many sellers aim for 30% or more after every fee and after paying themselves for their time. Below 15%, one Offsite Ads sale or a supplier price increase can leave you with nothing."),
              ("Should I include my time in the price?", "Yes. If you leave labor out, your 'profit' is really your wage, and you can't grow or outsource without losing money."),
              ("Does Etsy charge fees on shipping?", "Yes. The 6.5% transaction fee and payment processing are charged on the order total, including the shipping you charge.")]),
    dict(slug="etsy-fees-2027", kw="etsy fees 2027",
         title="Etsy Fees 2027: Every Fee Explained With Examples",
         desc="Etsy fees in 2027: $0.20 listing, 6.5% transaction, payment processing by country, Offsite Ads 12–15%, currency conversion and regulatory fees, with real examples.",
         h1="Etsy fees in 2027: every fee, explained",
         lead="Etsy doesn't take one flat percentage. These are the fees that apply to a sale in 2027, what each is charged on, and what they add up to on a real order.",
         cuerpo=f"""<h2>The fees on every sale</h2>
<table><thead><tr><th>Fee</th><th>Amount</th><th>Charged on</th></tr></thead><tbody>
<tr><td>Listing fee</td><td>$0.20</td><td>Each listing for 4 months, and again for each unit sold (auto-renew)</td></tr>
<tr><td>Transaction fee</td><td>6.5%</td><td>Item price + shipping + gift wrap</td></tr>
<tr><td>Payment processing</td><td>US: 3% + $0.25 · UK: 4% + £0.20 · EU: 4% + €0.30</td><td>Order total, including sales tax</td></tr>
<tr><td>Offsite Ads</td><td>15% (12% above $10,000 in 12 months)</td><td>Only orders from Etsy's ads on other sites, max $100 per order</td></tr>
<tr><td>Currency conversion</td><td>2.5%</td><td>When your listing currency differs from your bank currency</td></tr>
<tr><td>Regulatory operating fee</td><td>0.48% to 1.14% (UK, Canada, France, Italy, Spain...)</td><td>Item + shipping + gift wrap</td></tr></tbody></table>
<p>Payment processing rates for each bank country are on our <a href="/en/etsy-fees-by-country/">Etsy fees by country</a> page.</p>
<h2>Example: a $24 item with $5.95 shipping (US shop)</h2>
<p>Order total $29.95. Listing $0.20 + transaction $1.95 + processing $1.15 = <b>$3.30, about 11% of the order</b>. If that order came from Offsite Ads, add $4.49 and fees reach <b>$7.79, 26%</b>. A UK seller with 20% VAT on Etsy fees pays more on the same order, because VAT is added to the listing, transaction, regulatory and Offsite Ads fees.</p>
<h2>Fees people forget</h2>
<ul><li><b>Shipping is not fee-free.</b> 6.5% plus processing apply to the shipping you charge.</li>
<li><b>Multi-quantity orders</b> pay $0.20 per extra unit sold.</li>
<li><b>Etsy Ads</b> (on Etsy) are a separate daily budget; count them as a monthly expense.</li>
<li><b>Etsy Plus</b> and shipping labels bought on Etsy come out of your payment account too.</li></ul>
<h2>How to see your real Etsy fees</h2>
<p>For one product, use the free <a href="{TOOL}">Etsy fee calculator</a>. To track fees across every order and month, the {NOMBRE} logs each sale, splits out Offsite Ads, and shows fees as a share of revenue on a monthly dashboard. Every rate sits on one Settings tab, so if Etsy changes a fee you update it once.</p>""",
         faq=[("How much does Etsy take per sale in 2027?", "For a typical US order: $0.20 to list, 6.5% of the order total and 3% + $0.25 for payment processing, about 10–12% of the order. Offsite Ads add 15% (or 12%) on the orders they bring."),
              ("Is the Etsy listing fee still $0.20?", "Yes, $0.20 per listing for four months. When an item sells it auto-renews, so you pay $0.20 again for each unit sold."),
              ("Can I avoid Offsite Ads fees?", "Shops under $10,000 in sales over the last 12 months can opt out in their settings. Above that, Offsite Ads are mandatory at 12%."),
              ("Does Etsy charge a currency conversion fee?", "Yes, 2.5% when your listings are in a different currency than your payment account.")]),
    dict(slug="etsy-tax-spreadsheet", kw="etsy tax spreadsheet",
         title="Etsy Tax Spreadsheet: How Much to Set Aside (2027)",
         desc="How much Etsy sellers should set aside for taxes: profit after fees and costs, income and self-employment tax rates, quarterly amounts and what to track in a spreadsheet.",
         h1="Etsy tax spreadsheet: how much to set aside",
         lead="Taxes are charged on profit, not on sales, so the first step is knowing your real profit after Etsy fees, materials and expenses. Then set aside a fixed share every month. Here's how.",
         cuerpo=f"""<h2>Step 1: get to your real profit</h2>
<p><b>Profit = revenue − Etsy fees − product costs − other expenses.</b> Revenue is what buyers paid you (items + shipping). Fees include listing, transaction, processing and Offsite Ads. Product costs are materials, packaging and labels. Other expenses are Etsy Ads, Etsy Plus, equipment, software and photography. Keep a receipt for each one.</p>
<h2>Step 2: pick your set-aside rate</h2>
<ul><li><b>Income tax:</b> your marginal rate, the rate on your last dollar of income.</li>
<li><b>Self-employment tax (US):</b> 15.3% on 92.35% of net self-employment earnings, about <b>14.1% of profit</b>.</li>
<li>Add them up. A seller in a 15% bracket sets aside about <b>29%</b> of profit. Outside the US, use your income tax rate plus any social contributions for the self-employed.</li></ul>
<h2>Example</h2>
<p>A month with $3,200 in sales, $410 of Etsy fees, $1,150 of product costs and $140 of expenses leaves <b>$1,500 of profit</b>. At 15% + 14.1%, move <b>$437</b> to a separate savings account and plan with the rest. Do that every month and the quarterly payment is already there.</p>
<h2>Step 3: pay quarterly (US)</h2>
<p>US sellers who expect to owe $1,000 or more usually pay estimated taxes four times a year: around April 15, June 15, September 15 and January 15. Add up your set-aside for each quarter. Other countries have their own schedules, so check with your tax office or an accountant.</p>
<h2>What your Etsy tax spreadsheet should track</h2>
<ol><li>Every order: date, product, quantity, order total, fees, product cost.</li>
<li>Every expense with a date and category.</li>
<li>Monthly totals: revenue, fees, costs, expenses, profit before tax, set-aside, profit after tax.</li>
<li>A quarterly summary you can hand to your accountant.</li></ol>
<p>The {NOMBRE} has all four: Sales Log, Expenses, Monthly Dashboard and a Tax Estimate tab that uses the rates you set. It's a planning tool, not tax advice. Etsy's own CSV exports (Shop Manager → Settings → Options → Download Data) help you check the totals.</p>""",
         faq=[("How much should I set aside for taxes from Etsy sales?", "A common rule in the US is 25–30% of profit: your income tax rate plus about 14.1% self-employment tax. Set it aside from profit, not from sales."),
              ("Are Etsy fees tax deductible?", "In most countries, yes: Etsy fees, materials, packaging, shipping and other business costs reduce your taxable profit. Keep records and ask your accountant what applies to you."),
              ("Do I have to pay taxes on a small Etsy shop?", "Profit from selling is generally taxable income even when the shop is small. Rules and thresholds differ by country, so check your local tax office."),
              ("Is this tax advice?", "No. It's a method to estimate and set money aside. An accountant can tell you exactly what you owe.")]),
]


def path(p):
    return f"/en/{p['slug']}/"


def construir(B):
    hechos = []
    for p in P:
        pth, home, U = path(p), "/en/", B.I.UI["en"]
        pag = "t11-" + p["slug"][:30]
        alt = {"en": pth}
        sch = [{"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"], "inLanguage": "en",
                "image": [B.SITE + f"/img/{IMG}.jpg"], "datePublished": FECHA, "dateModified": FECHA,
                "author": {"@type": "Organization", "name": B.MARCA}, "publisher": {"@type": "Organization", "name": B.MARCA, "logo": {"@type": "ImageObject", "url": B.SITE + "/favicon.svg"}},
                "mainEntityOfPage": B.SITE + pth},
               B.faq_ld(p["faq"]), B.crumbs_ld([(B.MARCA, home), (U["tools_name"], U["tools_path"]), (p["h1"], pth)])]
        h = B.head("en", p["title"], p["desc"], pth, f"{IMG}.jpg", "t-etsy", sch, alt, og_type="article")
        h += B.header("en", alt)
        otros = "".join(f'<li><a href="{path(o)}">{E(o["h1"])}</a></li>' for o in P if o is not p)
        h += f"""<main><section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap" style="grid-template-columns:1fr">
<div><div class="crumbs"><a href="{home}">{U['home_name']}</a> › <a href="{U['tools_path']}">{U['tools_name']}</a></div><h1>{p['h1']}</h1><p class="lead">{p['lead']}</p>
<div class="cta-row">{buy(pag + '-hero')}<a class="btn ghost" href="{TOOL}">Free Etsy fee calculator</a></div>
<p style="margin-top:12px;font-size:.85rem;opacity:.8">{PR.nota(SLUG, 'en') + ': ' + PR.usd(SLUG) + ' (regular USD ' + PR.regular(SLUG) + ') · ' if PR.regular(SLUG) else ''}Updated December 27, 2026</p></div></div></section>
<section><div class="wrap"><article class="art">{p['cuerpo']}</article></div></section>
<section><div class="wrap">{box(pag + '-box')}</div></section>
<section class="alt"><div class="wrap"><article class="art"><h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(p['faq'])}</div>
<h2>Related</h2><ul>{otros}<li><a href="{TOOL}">Etsy fee calculator (free)</a></li><li><a href="/en/etsy-fees-by-country/">Etsy fees by country</a></li></ul></article></div></section></main>"""
        h += B.footer("en")
        B.URLS.append((pth, "0.8", alt))
        hechos.append(B.write(pth, h))
    return hechos
