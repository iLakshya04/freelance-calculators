#!/usr/bin/env python3
"""Builds the static calculator site. Run: python3 build.py"""
import pathlib
ROOT = pathlib.Path(__file__).parent
G = "https://lakshy48.gumroad.com/l/"
NAV = [("index.html","Home"),("gst-calculator.html","GST"),("late-fee-calculator.html","Late fee"),("hourly-rate-calculator.html","Hourly rate"),("discount-calculator.html","Discount"),("margin-markup-calculator.html","Margin"),("emi-calculator.html","EMI"),("percentage-calculator.html","Percentage"),("invoice-due-date-calculator.html","Due date")]
CSS = """:root{color-scheme:light dark;--bg:#f4f6f5;--fg:#13201d;--mut:#586864;--card:#fff;--line:#dde5e2;--ac:#0a7a66;--soft:#e4f3ef;--panel:#0c3b33;--onpanel:#f1fbf8;--dim:#9fd3c6;--shadow:0 1px 2px #0c3b330f,0 8px 24px #0c3b3312}
@media(prefers-color-scheme:dark){:root{--bg:#0d1211;--fg:#e9efed;--mut:#9aaba6;--card:#161d1c;--line:#273230;--ac:#5fd6bd;--soft:#14302a;--panel:#123f36;--shadow:none}}
*{box-sizing:border-box}body{margin:0;font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--fg)}
a{color:var(--ac);text-underline-offset:3px}.wrap{max-width:960px;margin:auto;padding:0 20px}
header{background:var(--card);border-bottom:1px solid var(--line)}
.brand{display:flex;align-items:center;gap:10px;padding-top:14px;font-weight:700;font-size:1.05rem;color:var(--fg);text-decoration:none}
.brand b{display:grid;place-items:center;width:34px;height:34px;border-radius:10px;background:var(--ac);color:var(--card);font-size:1.15rem}
nav{display:flex;flex-wrap:wrap;gap:8px;padding:12px 0}
nav a{white-space:nowrap;padding:5px 13px;border-radius:99px;border:1px solid var(--line);color:var(--mut);text-decoration:none;font-size:.9rem}
nav a:hover{border-color:var(--ac);color:var(--ac)}nav a[aria-current]{background:var(--ac);border-color:var(--ac);color:var(--card);font-weight:600}
main.wrap{padding-top:36px;padding-bottom:48px}h1{font-size:clamp(1.8rem,5vw,2.7rem);line-height:1.12;letter-spacing:-.025em;margin:0 0 10px;max-width:18em}
.lead{font-size:1.1rem;color:var(--mut);margin:0 0 28px;max-width:38em}h2{font-size:1.25rem;letter-spacing:-.01em;margin:36px 0 10px}
.tool{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);background:var(--card);border:1px solid var(--line);border-radius:20px;box-shadow:var(--shadow);overflow:hidden}
.in{padding:24px}.res{background:var(--panel);color:var(--onpanel);padding:24px}
label{display:block;margin:0 0 14px;font-size:.88rem;font-weight:600;color:var(--mut)}
input,select{display:block;width:100%;margin-top:6px;padding:12px 14px;font:500 1.05rem system-ui,sans-serif;background:var(--bg);color:var(--fg);border:1px solid var(--mut);border-radius:12px}
input:focus,select:focus{outline:2px solid var(--ac);outline-offset:1px;border-color:transparent}
output{display:flex;flex-direction:column;font-variant-numeric:tabular-nums}
.row{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:4px 16px;padding:12px 0;border-top:1px solid #ffffff1f}
.row span{color:var(--dim);font-size:.92rem}.row strong{text-align:right;font-size:1.1rem;margin-left:auto;max-width:100%;overflow-wrap:anywhere}
.row.main{order:-1;flex-direction:column;flex-wrap:nowrap;gap:2px;border:0;padding:0 0 18px}.row.main strong{text-align:left;margin-left:0;font-size:clamp(1.9rem,6vw,2.7rem);line-height:1.15;letter-spacing:-.02em}
.note{margin:0;padding:12px 0;border-top:1px solid #ffffff1f}
article{max-width:42em}article li{margin-bottom:8px}.formula{background:var(--soft);border-radius:14px;padding:2px 18px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px}
.tile{display:block;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px;box-shadow:var(--shadow);text-decoration:none;color:var(--fg);transition:transform .15s,border-color .15s}
.tile:hover{transform:translateY(-3px);border-color:var(--ac)}.tile i{display:grid;place-items:center;width:46px;height:46px;border-radius:13px;background:var(--soft);color:var(--ac);font:700 1.25rem system-ui,sans-serif}
.tile strong{display:block;margin:14px 0 4px;font-size:1.08rem;line-height:1.3}.tile span{color:var(--mut);font-size:.92rem}
.promo{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;margin-top:36px;padding:22px 24px;border-radius:18px;background:var(--soft)}
.promo small{display:block;color:var(--mut)}.btn{background:var(--ac);color:var(--card);padding:11px 20px;border-radius:12px;text-decoration:none;font-weight:600}
footer{border-top:1px solid var(--line);color:var(--mut);font-size:.9rem;padding:22px 0}footer a{margin-right:16px}
@media(max-width:700px){.tool{grid-template-columns:minmax(0,1fr)}.in,.res{padding:20px}main.wrap{padding-top:24px}}"""
def field(i,label,val): return f'<label>{label}<input id="{i}" type="number" inputmode="decimal" min="0" step="any" value="{val}"></label>'
RENDER = r"""function run(){const o=document.getElementById("out");o.textContent="";calc().split("\n").forEach((line,i,all)=>{
const m=line.match(/^(.+?) = ([\d,.]+)$/)||line.match(/^(.*[^ ,]) (₹-?[\d,.]+|-?[\d,.]+%|\d+|\d{1,2} \w{3} \d{4} \(\w+\))$/);
const el=document.createElement(m&&(line.match(/₹/g)||[]).length<2?"div":"p");
if(el.tagName==="P"){el.className="note";el.textContent=line}else{el.className=i===(MAIN===-2?all.length-1:MAIN)?"row main":"row";
for(const [tag,text] of [["span",m[1].replace(/:$/,"")],["strong",m[2]]]){const c=document.createElement(tag);c.textContent=text;el.append(c," ")}}
o.append(el)})}"""
def tool(fields,js,main=0): return f'<div class="tool"><div class="in">{fields}</div><div class="res"><output id="out" aria-live="polite"></output></div></div>\n<script>\nconst v=id=>{{const n=parseFloat(document.getElementById(id).value);return Number.isFinite(n)&&n>0?n:0}},s=id=>document.getElementById(id).value,money=n=>"₹"+n.toLocaleString("en-IN",{{minimumFractionDigits:2,maximumFractionDigits:2}}),pct=n=>n.toLocaleString("en-IN",{{maximumFractionDigits:2}})+"%";\n{js}\nconst MAIN={main};\n{RENDER}\ndocument.querySelectorAll("input,select").forEach(e=>e.addEventListener("input",run));run();\n</script>'
def datefield(i,label,val): return f'<label>{label}<input id="{i}" type="date" value="{val}"></label>'
def article(formula,example,mistakes): return f'<article><h2>Formula</h2><div class="formula">{formula}</div><h2>Worked example</h2>{example}<h2>Common mistakes</h2><ul>'+"".join(f"<li>{m}</li>" for m in mistakes)+"</ul></article>"
def promo(slug,name,why): return f'<div class="promo"><div><strong>{why}</strong><small>{name}, our paid tool on Gumroad</small></div><a class="btn" href="{G}{slug}" rel="noopener">See it on Gumroad</a></div>'

PAGES = {}
ICON = dict(zip([h for h,_ in NAV[1:]],["₹","!","◷","%","⇅","▦","÷","▤"]))
CALCS=[("gst-calculator.html","GST calculator","Add or remove GST and split it into CGST + SGST or IGST."),
("late-fee-calculator.html","Late payment fee calculator","Simple interest on an overdue invoice."),
("hourly-rate-calculator.html","Freelance hourly rate calculator","Work back from the income you need to a rate per hour."),
("discount-calculator.html","Discount calculator","Final price after one or two discounts, and the true combined discount."),
("margin-markup-calculator.html","Margin and markup calculator","Profit, margin, markup and the price needed for a target margin."),
("emi-calculator.html","EMI calculator","Monthly instalment and total interest on a reducing-balance loan."),
("percentage-calculator.html","Percentage calculator","Percent of a number, one number as a percent of another, and percent change."),
("invoice-due-date-calculator.html","Invoice due date calculator","Due date from payment terms, and days overdue.")]
PAGES["index.html"]=("Free calculators for Indian freelancers and small shops","Free GST, late fee, hourly rate, discount, margin, EMI, percentage and invoice due date calculators. No sign-up.",
"<p class='lead'>Quick calculators for freelancers and small businesses. They run in your browser; the numbers you type are not sent anywhere.</p>\n"+
'<div class="grid">'+"".join(f'<a class="tile" href="{h}"><i aria-hidden="true">{ICON[h]}</i><strong>{n}</strong><span>{d}</span></a>' for h,n,d in CALCS)+'</div>'+
'<h2>How to use these</h2><p>Each page shows the formula it uses, a worked example you can repeat, and mistakes to watch for. Results are estimates, so check anything that affects tax, a loan or a contract against the official document or with a professional.</p>'+
'\n<h2>About this site</h2><p><a href="about.html">About</a> · <a href="privacy.html">Privacy policy</a> · <a href="contact.html">Contact</a></p>')

PAGES["gst-calculator.html"]=("GST calculator (CGST, SGST, IGST)","Add or remove GST from an amount and see the CGST, SGST or IGST split.",
tool(field("amt","Amount (₹)",1000)+field("rate","GST rate (%)",18)+'<label>Amount is<select id="mode"><option value="excl">before GST (add GST)</option><option value="incl">including GST (remove GST)</option></select></label><label>Supply<select id="place"><option value="intra">same state (CGST+SGST)</option><option value="inter">other state (IGST)</option></select></label>',
"""function calc(){const a=v("amt"),r=v("rate")/100,base=s("mode")==="incl"?a/(1+r):a,tax=base*r;
const split=s("place")==="intra"?`CGST ${money(tax/2)}\\nSGST ${money(tax/2)}`:`IGST ${money(tax)}`;
return `Taxable value ${money(base)}\\n${split}\\nTotal ${money(base+tax)}`}""",-2)+
article(
"<p>Adding GST: tax = taxable value × rate ÷ 100, and total = taxable value + tax.</p><p>Removing GST from an inclusive price: taxable value = price ÷ (1 + rate ÷ 100), and tax = price − taxable value.</p><p>A sale within one state is split equally into CGST and SGST (UTGST replaces SGST in some Union Territories). A sale to another state carries IGST. The legal test is the place of supply, which is not always the buyer's billing address.</p>",
"<p>You quote ₹1,000 before tax at 18% for a sale within your state. GST is ₹180, shown as CGST ₹90 and SGST ₹90, so the invoice total is ₹1,180.</p><p>Going the other way, ₹1,180 including 18% GST has a taxable value of ₹1,000. For a sale to another state the same ₹180 appears as IGST. The 18% here is only an illustration: check the current rate for your item on the official GST portal.</p>",
["Subtracting the rate from an inclusive price. 18% off ₹1,180 gives ₹967.60, which is wrong. Divide by 1.18 to get ₹1,000.",
"Charging the full rate as CGST and again as SGST. Each is half of the rate.",
"Rounding each half separately and expecting the paise to always add up. Odd amounts can differ by one paisa on screen.",
"Charging GST when you are not registered under GST."])+promo("dwiid","GST Invoice Tool for India","Need a full GST invoice?"))

PAGES["late-fee-calculator.html"]=("Late payment fee calculator","Enter the invoice amount, yearly interest rate and days overdue to get the late fee and total now payable.",
tool(field("amt","Invoice amount (₹)",25000)+field("rate","Interest per year (%)",18)+field("days","Days overdue",30),
"""function calc(){const a=v("amt"),fee=a*v("rate")/100*v("days")/365;return `Late fee ${money(fee)}\\nNow payable ${money(a+fee)}`}""",1)+
article(
"<p>Late fee = invoice amount × yearly rate ÷ 100 × days overdue ÷ 365. This is simple interest, with no compounding.</p><p>Days overdue are counted from the day after the due date. The <a href=\"invoice-due-date-calculator.html\">due date calculator</a> works that out for you.</p>",
"<p>An invoice of ₹25,000 is 30 days overdue and your terms say 18% a year. The late fee is 25,000 × 0.18 × 30 ÷ 365 = ₹369.86, so ₹25,369.86 is now payable.</p>",
["Entering a monthly rate in the yearly box. If your terms say 1.5% a month, decide how they convert to a year; 18% a year over 30 days gives ₹369.86, while a flat 1.5% for the month gives ₹375.",
"Counting days from the invoice date instead of the due date.",
"Charging a late fee that your contract or invoice terms never mentioned.",
"Treating this as a legal entitlement. Legal rules differ. Under the MSMED Act, 2006, a registered micro or small enterprise supplier (not a medium one, and not for retail or wholesale trade) can claim compound interest with monthly rests at three times the RBI bank rate on delayed payments, whatever the agreement says. This calculator does not apply that, so ask a professional for disputes."])+promo("tauckc","Freelance Contract &amp; Proposal Kit","Put your payment terms in writing."))

PAGES["hourly-rate-calculator.html"]=("Freelance hourly rate calculator","Turn your target income, costs and billable hours into an hourly rate.",
tool(field("income","Income you want per month, before tax (₹)",60000)+field("cost","Business costs per month (₹)",8000)+field("hours","Billable hours per week",25)+field("off","Weeks off per year",6),
"""function calc(){const w=Math.max(0,52-v("off")),h=v("hours")*w;if(!h)return "Enter billable hours and fewer than 52 weeks off.";
const rate=(v("income")+v("cost"))*12/h;return `Hourly rate ${money(rate)}\\nDay rate (6 billable hours) ${money(rate*6)}\\nBillable hours per year = ${h.toLocaleString("en-IN",{maximumFractionDigits:2})}`}""")+
article(
"<p>Billable hours per year = billable hours per week × (52 − weeks off). Hourly rate = (monthly income + monthly business costs) × 12 ÷ billable hours per year. The day rate shown assumes 6 billable hours.</p><p>Billable hours exclude sales, admin and learning time, so they are usually well below the hours you work.</p>",
"<p>You want ₹60,000 a month before tax, spend ₹8,000 a month on the business, bill 25 hours a week and take 6 weeks off. You need (60,000 + 8,000) × 12 = ₹8,16,000 a year from 25 × 46 = 1,150 billable hours. That is ₹709.57 an hour, or ₹4,257.39 for a 6-hour day.</p>",
["Assuming 40 billable hours for all 52 weeks. The same ₹8,16,000 over 2,080 hours suggests only ₹392.31 an hour, which falls short if you cannot bill that much.",
"Leaving out costs such as software, internet, equipment and insurance.",
"Forgetting that the income figure is before tax.",
"Counting public holidays and sick days as working weeks."])+promo("krlddv","Freelance Finance Tracker","Track what you actually earn."))

PAGES["discount-calculator.html"]=("Discount calculator","Find the price after one or two discounts and the true combined discount.",
tool(field("price","Marked price (₹)",2000)+field("d1","Discount (%)",20)+field("d2","Extra discount on the reduced price (%), 0 if none",10),
r"""function calc(){const p=v("price"),a=Math.min(100,v("d1")),b=Math.min(100,v("d2")),k=(1-a/100)*(1-b/100),final=p*k;
return `Final price ${money(final)}\nYou save ${money(p-final)}\nCombined discount ${pct((1-k)*100)}`}""")+
article("<p>Price after one discount = price × (1 − discount ÷ 100). With a second discount, apply the same step to the reduced price.</p><p>Combined discount = 1 − (1 − first ÷ 100) × (1 − second ÷ 100), written as a percentage. Discounts above 100% are treated as 100%.</p>",
"<p>A ₹2,000 item has 20% off and then a further 10% off. After the first discount it costs ₹1,600. Ten percent of ₹1,600 is ₹160, so the final price is ₹1,440. The buyer saves ₹560, a combined discount of 28%.</p>",
["Adding successive discounts. 20% then 10% is 28%, not 30%. A single 30% discount on ₹2,000 would give ₹1,400.",
"Assuming the same percentage undoes a discount. Going from ₹1,600 back to ₹2,000 needs a 25% increase, not 20%.",
"Discounting without checking cost. Use the <a href=\"margin-markup-calculator.html\">margin calculator</a> to see whether the reduced price still earns a profit.",
"Mixing prices before and after tax. Keep every figure on the same basis, and use the <a href=\"gst-calculator.html\">GST calculator</a> to convert."]))

PAGES["margin-markup-calculator.html"]=("Margin and markup calculator","See profit, margin and markup from cost and selling price, and the price needed for a target margin.",
tool(field("cost","Cost price (₹)",800)+field("price","Selling price (₹)",1000)+field("target","Target margin (%)",30),
r"""function calc(){const c=v("cost"),p=v("price"),t=v("target"),d=p-c;
return `${d<0?"Loss":"Profit"} ${money(Math.abs(d))}\n${p?`Margin (on selling price) ${pct(d/p*100)}`:"Margin: not defined, selling price is zero."}\n${c?`Markup (on cost) ${pct(d/c*100)}`:"Markup: not defined, cost is zero."}\n${t>=100?"Target margin must be below 100%.":!c?"Enter a cost to get a price for the target margin.":`Price for ${pct(t)} margin ${money(c/(1-t/100))}`}`}""",1)+
article("<p>Profit = selling price − cost. Margin = profit ÷ selling price × 100. Markup = profit ÷ cost × 100.</p><p>Price needed for a target margin = cost ÷ (1 − margin ÷ 100). A margin of 100% or more is impossible while the item costs you anything.</p>",
"<p>A shop buys an item for ₹800 and sells it for ₹1,000. Profit is ₹200. The margin is 200 ÷ 1,000 = 20%, while the markup is 200 ÷ 800 = 25%.</p><p>To earn a 30% margin on the same item, the price must be 800 ÷ 0.7 = ₹1,142.86.</p>",
["Using markup when you mean margin. Adding 30% to a ₹800 cost gives ₹1,040, and the margin on that is only 23.08%.",
"Leaving freight, packaging, payment fees and wastage out of the cost.",
"Comparing a cost that excludes GST with a selling price that includes it. Put both on the same basis first.",
"Reading this as net profit. Rent, wages and other overheads still come out of it."]))

PAGES["emi-calculator.html"]=("EMI calculator","Work out the monthly instalment and total interest on a reducing-balance loan.",
tool(field("p","Loan amount (₹)",100000)+field("rate","Interest per year (%)",12)+field("n","Tenure (months)",12),
r"""function calc(){const p=v("p"),r=v("rate")/1200,n=Math.floor(v("n"));if(!n)return "Enter a tenure of at least 1 month.";
const emi=r?p*r/-Math.expm1(-n*Math.log1p(r)):p/n,total=emi*n;
return `Monthly EMI ${money(emi)}\nTotal interest ${money(Math.max(0,total-p))}\nTotal repaid ${money(total)}\nFirst month: interest ${money(p*r)}, principal ${money(emi-p*r)}`}""")+
article("<p>EMI = P × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1), where P is the loan amount, r is the yearly rate ÷ 12 ÷ 100, and n is the number of months. At 0% interest the EMI is simply P ÷ n.</p><p>This is the reducing-balance method: each month, interest is charged only on the amount still owed. Part months are ignored.</p>",
"<p>Borrow ₹1,00,000 at 12% a year for 12 months. The monthly rate is 1%, and the EMI is ₹8,884.88. You repay ₹1,06,618.55 in total, of which ₹6,618.55 is interest.</p><p>In the first month ₹1,000.00 of the instalment is interest and ₹7,884.88 reduces the loan. The interest share falls every month after that.</p>",
["Confusing a flat rate with a reducing-balance rate. A flat 12% on ₹1,00,000 for one year is ₹12,000 of interest, or ₹9,333.33 a month, far more than the example above.",
"Comparing loans on EMI alone. A longer tenure lowers the EMI but usually raises the total interest.",
"Ignoring processing fees, insurance and taxes on charges, which this calculator does not include.",
"Expecting an exact match with a lender's schedule. Rounding, the first instalment date and rate changes on floating loans all alter the figures, so rely on the loan agreement."]))

PAGES["percentage-calculator.html"]=("Percentage calculator","Find a percent of a number, one number as a percent of another, and percentage change.",
tool(field("p","A: percent (%)",18)+field("n","A: of this number",2500)+field("part","B: this number",45)+field("whole","B: is what percent of",60)+field("old","C: percentage change from",800)+field("new","C: to",1000),
r"""function calc(){const neg=(...ids)=>ids.some(i=>parseFloat(s(i))<0),bad=": enter zero or positive numbers only.";
const w=v("whole"),o=v("old"),c=o?(v("new")-o)/o*100:0;
return `${neg("p","n")?"A"+bad:`A: ${pct(v("p"))} of ${v("n").toLocaleString("en-IN")} = ${(v("p")*v("n")/100).toLocaleString("en-IN",{maximumFractionDigits:2})}`}\n${neg("part","whole")?"B"+bad:w?`B: ${pct(v("part")/w*100)}`:"B: not defined, the second number is zero."}\n${neg("old","new")?"C"+bad:!o?"C: not defined, the starting value is zero.":s("new").trim()===""?"C: enter the new value.":`C: ${c>0?`increase of ${pct(c)}`:c<0?`decrease of ${pct(-c)}`:"no change"}`}`}""",-1)+
article("<p>A: X% of Y = X × Y ÷ 100.</p><p>B: part as a percentage of whole = part ÷ whole × 100.</p><p>C: percentage change = (new − old) ÷ old × 100. A positive result is an increase and a negative one a decrease. Boxes accept zero and positive numbers, and results are rounded to two decimals.</p>",
"<p>A: 18% of 2,500 = 450. B: 45 marks out of 60 is 75%. C: monthly sales rising from 800 units to 1,000 units is an increase of 25%.</p>",
["Using the new value as the base. A fall from 1,000 to 800 is a decrease of 20%, although the rise from 800 to 1,000 was 25%.",
"Confusing percent with percentage points. A rate moving from 10% to 12% rises by 2 percentage points, which is a 20% increase.",
"Averaging percentages taken from groups of different sizes. Add the parts and the wholes first, then divide.",
"Calculating a change from zero. There is no meaningful percentage in that case; report the actual amounts."]))

PAGES["invoice-due-date-calculator.html"]=("Invoice due date calculator","Get the payment due date from your invoice date and terms, and count days overdue.",
tool(datefield("inv","Invoice date","2026-11-15")+field("days","Payment term (days)",30)+'<label>Term starts from<select id="mode"><option value="inv">the invoice date</option><option value="eom">the end of the invoice month</option></select></label>'+datefield("on","Check overdue as of (payment date or today)",""),
r"""function parse(x){const m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(x);if(!m)return null;const d=new Date(0);d.setUTCFullYear(+m[1],m[2]-1,+m[3]);return d}
function show(d){return `${d.getUTCDate()} ${"Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ")[d.getUTCMonth()]} ${d.getUTCFullYear()} (${"Sunday Monday Tuesday Wednesday Thursday Friday Saturday".split(" ")[d.getUTCDay()]})`}
function calc(){const d=parse(s("inv")),n=Math.floor(v("days"));if(!d)return "Enter the invoice date.";if(n>3650)return "Enter a term of 3650 days or fewer.";
if(s("mode")==="eom")d.setUTCMonth(d.getUTCMonth()+1,0);d.setUTCDate(d.getUTCDate()+n);
const on=parse(s("on"));let status="";if(on){const late=Math.round((on-d)/864e5);status=late>0?`\nDays overdue ${late}`:late<0?`\nDays left ${-late}`:"\nDue on the checked date"}
return `Due date ${show(d)}${status}`}
{const t=new Date();document.getElementById("on").value=new Date(t-t.getTimezoneOffset()*6e4).toISOString().slice(0,10)}""")+
article("<p>Due date = invoice date + term in calendar days. The invoice date itself is not counted, so a 1-day term on an invoice dated the 1st falls due on the 2nd.</p><p>For end-of-month terms, move to the last day of the invoice month first and then add the days. Days overdue = checked date − due date. Weekends and holidays are counted and the date is not shifted.</p>",
"<p>An invoice dated 15 Nov 2026 on 30-day terms is due on 15 Dec 2026, a Tuesday. If it is still unpaid on 31 Dec 2026, it is 16 days overdue. On a ₹25,000 invoice at 18% a year, the <a href=\"late-fee-calculator.html\">late fee</a> for those 16 days is ₹197.26.</p><p>With the term starting at the end of the month instead, the same invoice is due on 30 Dec 2026.</p>",
["Treating 30 days as one month. An invoice dated 31 Jan 2027 on 30-day terms is due on 2 Mar 2027 because February is short.",
"Writing only \"Net 30\" without saying what the 30 days run from. State the due date on the invoice.",
"Assuming a due date on a Sunday or bank holiday moves automatically. Agree this in your terms.",
"Assuming any term you agree is enforceable. If the supplier is a registered micro or small enterprise (retail and wholesale traders are excluded from this), the MSMED Act, 2006 limits an agreed payment period to 45 days from acceptance of the goods or services, normally the day of delivery; with no written agreement, payment is due within 15 days of acceptance. This calculator does not apply those rules."])+promo("tauckc","Freelance Contract &amp; Proposal Kit","Put your payment terms in writing."))

PAGES["about.html"]=("About","About these calculators.","<p>A small set of free tools for freelancers, made by an independent developer in India. Some pages link to our own paid products. Results are estimates, not tax, legal or financial advice.</p><p>Every calculator page sets out its formula, a worked example and common mistakes, so you can check a result by hand. See the <a href='./'>full list of calculators</a>.</p>")
PAGES["privacy.html"]=("Privacy policy","How this site handles data.","""<p>The calculators run entirely in your browser. We do not collect or store what you type, and we have no accounts or forms.</p>
<p>The web host may keep standard server logs such as IP address and browser type.</p>
<p>If advertising is added, third-party vendors, including Google, may use cookies to serve ads based on your visits to this and other sites. You can opt out of personalised ads in <a href="https://adssettings.google.com">Google Ads Settings</a>.</p>
<p>Links to Gumroad lead to a separate service with its own privacy policy.</p>""")
PAGES["contact.html"]=("Contact","How to reach us.",'<p>Found a wrong result, or have a question? <a href="https://github.com/iLakshya04/freelance-calculators/issues">Open an issue on GitHub</a>. You need a free GitHub account, and issues are public, so leave out personal or business details.</p>')

BASE="https://ilakshya04.github.io/freelance-calculators/"
SITE="Freelance Calculators"
FAVICON="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='%230a7a66'/><text x='16' y='23' font-size='20' text-anchor='middle' fill='white'>%E2%82%B9</text></svg>"
# Browser tab, search and share-card titles. The visible <h1> keeps the shorter page title.
HEAD_TITLES={"index.html":PAGES["index.html"][0],
"gst-calculator.html":"GST calculator India: add or remove GST (CGST, SGST, IGST)",
"late-fee-calculator.html":"Late payment fee calculator for overdue invoices (₹)",
"hourly-rate-calculator.html":"Freelance hourly rate calculator for India (₹)",
"discount-calculator.html":"Discount calculator: final price after two discounts (₹)",
"margin-markup-calculator.html":"Margin and markup calculator with target price (₹)",
"emi-calculator.html":"EMI calculator: monthly instalment and total interest (₹)",
"percentage-calculator.html":"Percentage calculator: percent of a number and percent change",
"invoice-due-date-calculator.html":"Invoice due date calculator: payment terms and days overdue"}
def link(h): return "./" if h=="index.html" else h
for file,(title,desc,body) in PAGES.items():
    nav="".join(f'<a href="{link(h)}"'+(' aria-current="page"' if h==file else '')+f'>{n}</a>' for h,n in NAV)
    lead=f'<p class="lead">{desc}</p>\n' if file in ICON else ''
    head=HEAD_TITLES.get(file,f"{title} | {SITE}")
    url=BASE+("" if file=="index.html" else file)
    (ROOT/file).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{head}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}"><link rel="icon" href="{FAVICON}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{head}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><style>{CSS}</style></head>
<body><header><div class="wrap"><a class="brand" href="./"><b aria-hidden="true">₹</b>{SITE}</a><nav>{nav}</nav></div></header>
<main class="wrap"><h1>{title}</h1>
{lead}{body}</main><footer><div class="wrap"><a href="about.html">About</a><a href="privacy.html">Privacy</a><a href="contact.html">Contact</a></div></footer></body></html>
''',encoding="utf-8")
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{'' if f=='index.html' else f}</loc></url>\n" for f in PAGES)+'</urlset>\n',encoding="utf-8")
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n",encoding="utf-8")
print("built",len(PAGES),"pages, sitemap.xml and robots.txt")
