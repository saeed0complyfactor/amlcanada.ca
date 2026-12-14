"""Guides (articles) for site-v3, rendered by build_v3.guide_page.

Each guide answers one question people search for and points to one service.
Regulatory statements were checked on 11 October 2026 against the sources listed
with each guide. Re-check before updating, and change "updated" when you do.
"""
from content_v3 import (B_FEE, B_FW, B_REG, B_RPS, F_24, F_EFT, F_G4, F_LCTR, F_LVCTR, F_MSB, F_REG, F_REC_MSB,
                        F_STR, F_TRAVEL, F_UPD, MSB_ACTIVITIES, REPORTS_TABLE, RQ_MSB)

# Official sources used only by the guides (checked 11 October 2026).
L_PCMLTFA = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/FullText.html"
L_RPAA = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
L_RPAR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"
L_PCMLTFR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/FullText.html"
F_SANC = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/sanctions/sanctions-eng"
F_SANC_NOTICE = "https://fintrac-canafe.canada.ca/notices-avis/avs/2024-08-02-eng"
F_LPEP = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/Guide5/5-eng"
F_CHG = "https://fintrac-canafe.canada.ca/businesses-entreprises/changes-changements-eng"
F_AMP_NEW = "https://fintrac-canafe.canada.ca/pen/3-eng"
F_MSB_REGISTRY = "https://fintrac-canafe.canada.ca/msb-esm/reg-eng"
F_CAM = "https://fintrac-canafe.canada.ca/guidance-directives/exam-examen/cam/cams-eng"
F_EXAM = "https://fintrac-canafe.canada.ca/guidance-directives/exam-examen/05-2005/4-eng"
F_AMP = "https://fintrac-canafe.canada.ca/pen/2-eng"
F_AMP_LIST = "https://fintrac-canafe.canada.ca/pen/4-eng"
# Checked 16 October 2026.
F_F2R = "https://fintrac-canafe.canada.ca/reporting-declaration/info/f2r-eng"
F_API = "https://fintrac-canafe.canada.ca/reporting-declaration/info/api/api-eng"
F_DIR = "https://fintrac-canafe.canada.ca/obligations/directives-eng"
F_RBA = "https://fintrac-canafe.canada.ca/guidance-directives/compliance-conformite/rba/rba-eng"
B_FAQ = "https://www.bankofcanada.ca/2026/11/frequently-asked-questions-about-retail-payments-supervision/"
B_CRIT = "https://www.bankofcanada.ca/2026/12/criteria-for-registering-payment-service-providers/"
B_RPT = "https://www.bankofcanada.ca/2026/06/reminder-psp-reporting-obligations-under-rpaa/"
B_ACQ = "https://www.bankofcanada.ca/2024/08/acquisitions-of-control-and-prescribed-changes/"
B_SG = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/safeguarding-end-user-funds.pdf"
B_SG_GLANCE = "https://www.bankofcanada.ca/wp-content/uploads/2025/02/Safeguarding-of-end-user-funds-At-a-glance.pdf"
B_SG_FAQ = B_FAQ + "#safeguarding"
# Checked 23 November 2026 (RPAA how-to-apply rebuild).
B_REG_GUIDE = ("https://www.bankofcanada.ca/wp-content/uploads/2024/01/"
               "How-to-complete-a-registration-application-a-step-by-step-guide.pdf")
B_PSPC = "https://rps.bankofcanada.ca/"
B_REVIEW = "https://www.bankofcanada.ca/2025/01/reviews-and-appeals/"
FIN_STABLE = "https://www.canada.ca/en/department-finance/programs/financial-sector-policy/canadas-stablecoin-framework.html"
CSA_21_332 = ("https://www.osc.ca/en/securities-law/instruments-rules-policies/2/21-332/"
              "csa-staff-notice-21-332-crypto-asset-trading-platforms-pre-registration-undertakings-changes")
CSA_21_333 = ("https://www.osc.ca/en/securities-law/instruments-rules-policies/2/21-333/"
              "csa-staff-notice-21-333-crypto-asset-trading-platforms-terms-and-conditions-trading-value")
# Checked 22 October 2026.
BC_MSBA = "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/23019"
BC_BILL19 = "https://www.bclaws.gov.bc.ca/civix/document/id/bills/billsprevious/4th42nd:gov19-3"
BCFSA_SP = "https://bcbudget.gov.bc.ca/2026/sp/pdf/agency/bcfsa.pdf"
NP_11_204 = "https://www.osc.ca/en/securities-law/instruments-rules-policies/1/11-204/unofficial-consolidation-national-policy-11-204"

PUBLISHED = "2026-10-11"
GUIDES = {}

# ------------------------------------------------------------------ 1. how to register an MSB
GUIDES["how-to-register-msb-canada.html"] = dict(
    modified="2026-11-23",
    title="How to Apply to FINTRAC as an MSB: 6 Steps | AML Canada",
    desc="The FINTRAC MSB application, step by step: checking you need to apply, what to gather, criminal record checks, answering FINTRAC and staying registered.",
    crumb="MSB application steps",
    h1="How to apply to FINTRAC as an MSB: 6 steps",
    lede="A money services business must register with FINTRAC before it starts operating, and renew every two years. FINTRAC doesn't charge a fee, and it says the majority of complete applications are processed within three months.",
    label="Guide · MSB registration",
    also=["buy-or-register-msb-canada.html"],
    service="msb-registration.html",
    takeaways=["Register with FINTRAC before you start operating. FINTRAC doesn't charge a fee.",
               "Criminal record checks are needed for the CEO, president, directors and 20%+ owners.",
               "Answer FINTRAC's clarification requests within 30 days.",
               "Registration lasts two years. Report changes within 30 days."],
    sections=[
        ("need-to-register", "Step 1: Check whether you need to register", f"""          <p>In Canada, a money services business (MSB) is a business that provides certain money services. If you have a place of business in Canada and you provide any of these, you must register with FINTRAC, the Financial Transactions and Reports Analysis Centre of Canada, before you start:</p>
          {MSB_ACTIVITIES}
          <p>If you have no place of business in Canada but you direct and provide these services to people or entities in Canada, you're a foreign MSB, and you must register too. Our <a href="foreign-msb-registration-canada.html">foreign MSB guide</a> covers that case.</p>
          <p>Registering or being licensed with a province doesn't replace FINTRAC registration. Quebec has its own licence, issued by Revenu Québec, for businesses operating in Quebec that offer currency exchange, funds transfers, cheque cashing, traveller's cheques, money orders or bank drafts, or ATMs or crypto ATMs.</p>
          <p>If your business holds funds for users or transfers funds electronically for them, check the Retail Payment Activities Act as well. Many payment businesses need to register with the Bank of Canada as payment service providers, separately from FINTRAC. Our <a href="rpaa-registration-guide.html">RPAA guide</a> explains who is covered.</p>"""),
        ("gather", "Step 2: Gather what FINTRAC asks for", f"""          <p>FINTRAC's registration asks for:</p>
          <ul>
            <li>details of the business, including its <a href="incorporation-canada.html">incorporation</a>, ownership and senior management;</li>
            <li>bank account information;</li>
            <li>your compliance officer;</li>
            <li>how many employees you have, and every location you operate from;</li>
            <li>estimated annual transaction totals for each money service you offer;</li>
            <li>any agents or mandataries that provide services on your behalf;</li>
            <li>for a foreign MSB, a representative for service who lives in Canada;</li>
            <li>documents confirming the business exists and how it's owned and controlled;</li>
            <li>criminal record checks.</li>
          </ul>
          <p>If you use agents or mandataries, you must also check that they're eligible before you engage them, including reviewing their criminal record checks. This has applied since October 1, 2025. For agents engaged before that date, MSBs have until October 1, 2027, according to <a href="{F_MSB}" rel="noopener">FINTRAC</a>.</p>"""),
        ("criminal-record-checks", "Step 3: Order criminal record checks early", f"""          <p>FINTRAC needs criminal record checks for the chief executive officer, the president, the directors, and anyone who owns or controls 20% or more of the business, directly or indirectly. A sole proprietor provides one for themselves.</p>
          <p>Each check must come from a competent authority in the person's country of residence and be issued no more than six months before you apply. If a check isn't in English or French, it needs a translation attested by a certified translator, as <a href="{F_REG}" rel="noopener">FINTRAC's registration page</a> sets out. When owners and directors live in different countries, this is often the step that takes longest, so start it first.</p>"""),
        ("submit", "Step 4: Submit and answer FINTRAC's questions", f"""          <p>Once everything is gathered and checked, you submit your registration to FINTRAC. FINTRAC may send clarification requests before it decides. You have 30 days to answer each one, and if you don't, FINTRAC may deny the application (<a href="{L_PCMLTFA}" rel="noopener">PCMLTFA section 11.14</a>). Once you're registered, the same 30-day rule applies, and FINTRAC may revoke a registration if a request goes unanswered.</p>
          <p>Complete, consistent information is the best way to avoid back-and-forth. The transaction estimates, locations, ownership and documents should all tell the same story.</p>
          <p><a href="{F_REG}" rel="noopener">FINTRAC says</a> the majority of complete applications are processed within three months, and more complex ones can take longer. In our experience it has ranged from about a week to seven months, depending mostly on how complete the application is and on FINTRAC's workload. Our <a href="msb-registration.html">MSB registration service</a> covers preparing and submitting the application.</p>"""),
        ("program", "Step 5: Have your compliance program ready", """          <p>Registration allows you to operate. Your obligations under the law start at the same time. From the day you start, you need a compliance program with five elements: a compliance officer, written policies and procedures, a risk assessment, an ongoing training program, and an effectiveness review at least every two years. You also need to identify clients, keep records, generally for at least five years, and report to FINTRAC.</p>
          <p>It helps to build the program while the registration is in progress, so it's in place when you're registered. Our <a href="compliance-programs.html">compliance program documents</a> are written for this.</p>"""),
        ("stay-registered", "Step 6: Stay registered", f"""          <p>MSB registration is valid for two years and must be renewed before it expires. Between renewals, tell FINTRAC within 30 days when your registration information changes: a new address, new owners or directors, a new compliance officer, or a change in the services you offer. FINTRAC explains how on its <a href="{F_UPD}" rel="noopener">update and renewal page</a>.</p>"""),
    ],
    faqs=[("Does FINTRAC charge to register an MSB?", "No. FINTRAC doesn't charge a registration fee. Your costs are your own time, criminal record checks, any certified translations, and professional help if you use it."),
          ("Is there an MSB licence in Canada?", "At the federal level, Canada requires registration with FINTRAC under the Proceeds of Crime (Money Laundering) and Terrorist Financing Act. When people search for an MSB licence in Canada, they usually mean FINTRAC registration. Quebec is the exception: a business operating in Quebec that offers currency exchange, funds transfers, cheque cashing, traveller's cheques, money orders or bank drafts, or ATMs or crypto ATMs also needs a licence from Revenu Québec."),
          ("Can I register an MSB without a Canadian office?", "Yes, as a foreign MSB, if you direct and provide money services to people in Canada. You'll need a representative for service who lives in Canada."),
          ("Do I need a compliance program before registering?", "You need it in place to operate, and FINTRAC asks for your compliance officer when you register. It makes sense to build both together."),
          ("How long is MSB registration valid?", "Two years. Changes to your registration information must be reported within 30 days."),
          ("How long does FINTRAC take to approve an MSB registration?", "FINTRAC says the majority of complete applications are processed within three months. In our experience it has ranged from about a week to seven months.")],
    sources=[("FINTRAC, Register your MSB or FMSB", F_REG), ("Money services businesses", F_MSB), ("Update, renew or cancel your registration", F_UPD),
             ("Compliance program requirements", F_G4), ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA),
             ("Revenu Québec, Money-services business licence", RQ_MSB)],
    related=["msb-registration-cost-canada.html", "foreign-msb-registration-canada.html", "buying-an-msb-canada.html"],
)

# ------------------------------------------------------------------ 2. cost
GUIDES["msb-registration-cost-canada.html"] = dict(
    title="How Much Does MSB Registration Cost in Canada? | AML Canada",
    desc="What it costs to register a money services business in Canada: FINTRAC's fee (none), the other costs of registering, and what professional help costs.",
    crumb="MSB registration cost",
    h1="How much does MSB registration cost in Canada?",
    lede="FINTRAC doesn't charge a fee to register a money services business. The costs come from criminal record checks, translations, documents and the compliance program you need to operate.",
    label="Guide · Costs",
    service="pricing.html",
    takeaways=["FINTRAC registration itself is free.",
               "Budget for criminal record checks, certified translations and documents.",
               "You need a compliance program in place before you operate.",
               "Our fixed fees: US$3,500 registration; US$3,500 program documents."],
    sections=[
        ("fintrac-fee", "FINTRAC's fee: none", f"""          <p><a href="{F_REG}" rel="noopener">FINTRAC</a> doesn't charge a fee to register a money services business, or to renew. If anyone tells you there's a government fee for FINTRAC MSB registration, ask what it's for.</p>"""),
        ("other-costs", "The other costs of registering", f"""          <p>Criminal record checks are one of the main outside costs. FINTRAC needs one for the CEO, the president, each director and anyone owning or controlling 20% or more, and each must be issued within six months before you apply. Costs vary by country and by provider.</p>
          <p>Any check or document that isn't in English or French needs a translation attested by a certified translator. You'll also need corporate documents showing the business exists and how it's owned and controlled.</p>
          <p>If you don't have a Canadian company yet, there are government incorporation fees, currently CA$200 federally online or CA$300 in Ontario online. Where provincial licensing applies, there are fees for that too: Quebec licenses money-services businesses separately through <a href="{RQ_MSB}" rel="noopener">Revenu Québec</a>, which sets its own fees.</p>
          <p>Then there's time: gathering and checking everything, and answering FINTRAC's clarification requests within 30 days. Our <a href="how-to-register-msb-canada.html">step-by-step registration guide</a> shows where the time goes.</p>"""),
        ("operating-costs", "What it costs to operate once registered", """          <p>To operate, an MSB needs a compliance program: a compliance officer, policies and procedures, a risk assessment, training and an effectiveness review at least every two years. It also has to report to FINTRAC and keep records. These are ongoing costs, whether you staff them in-house or outsource them. Our <a href="compliance-programs.html">compliance program documents</a> cover the written part at a fixed fee.</p>"""),
        ("our-fees", "What professional help costs with us", """          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Service</th><th scope="col">Fee</th></tr></thead>
            <tbody>
              <tr><th scope="row"><a href="incorporation-canada.html">Canadian company incorporation</a></th><td>US$1,500, fixed (government fees separate)</td></tr>
              <tr><th scope="row"><a href="msb-registration.html">FINTRAC MSB registration</a></th><td>US$3,500, fixed</td></tr>
              <tr><th scope="row"><a href="compliance-programs.html">PCMLTFA compliance program (14 documents)</a></th><td>US$3,500, fixed</td></tr>
              <tr><th scope="row"><a href="outsourced-compliance-officer.html">Outsourced compliance officer</a></th><td>US$1,500 per month for 10 hours</td></tr>
              <tr><th scope="row"><a href="canadian-address.html">Canadian business address</a></th><td>US$200 per month</td></tr>
              <tr><th scope="row"><a href="msb-for-sale.html">Registered MSB for sale</a></th><td>From €28,000</td></tr>
            </tbody>
          </table></div>
          <p>All fees are on our <a href="pricing.html">pricing page</a>. Every engagement starts with a consultation and a written scope, so you know the fee before any work begins.</p>"""),
        ("buy-or-register", "Registering vs buying a registered MSB", """          <p>Some businesses buy a company that's already registered instead of registering a new one. It costs more up front. It still needs due diligence, updates to FINTRAC within 30 days of changes like new owners and directors, criminal record checks for the new people, and a compliance program that fits the new owners. Our <a href="buying-an-msb-canada.html">MSB due-diligence checklist</a> covers what to check.</p>"""),
    ],
    faqs=[("Is FINTRAC MSB registration free?", "Yes. FINTRAC doesn't charge to register or renew."),
          ("How much does it cost to set up an MSB in Canada?", "Registration is free, but budget for criminal record checks, certified translations, documents and a compliance program. Our fixed fees are US$3,500 for registration and US$3,500 for compliance program documents."),
          ("Does Quebec charge for an MSB licence?", "Yes. Quebec licenses money-services businesses separately through Revenu Québec, which sets its own fees.")],
    sources=[("FINTRAC, Register your MSB or FMSB", F_REG), ("Update, renew or cancel your registration", F_UPD), ("Compliance program requirements", F_G4),
             ("Revenu Québec, Money-services business licence", RQ_MSB)],
    related=["how-to-register-msb-canada.html", "buying-an-msb-canada.html", "outsourced-vs-in-house-compliance-officer.html"],
)

# ------------------------------------------------------------------ 3. foreign MSB
GUIDES["foreign-msb-registration-canada.html"] = dict(
    title="Foreign MSB Registration in Canada (FMSB) | AML Canada",
    desc="When a business outside Canada, including EU, UK and UAE payment firms, must register with FINTRAC as a foreign MSB, and when RPAA registration applies too.",
    crumb="Foreign MSB registration",
    modified="2026-10-18",
    checked="18 October 2026",
    also=["buy-or-register-msb-canada.html", "canadian-address.html", "rpaa-registration.html"],
    h1="Foreign MSB registration in Canada",
    lede="A business with no office in Canada may still have to register with FINTRAC. It does if it directs and provides money services to people or entities in Canada.",
    label="Guide · Foreign MSB",
    service="msb-registration.html",
    takeaways=["A licence from your home country doesn't cover serving people in Canada.",
               "Foreign MSBs that direct and provide services to Canada must register first.",
               "Marketing to Canadians, a .ca domain or Canadian listings can count.",
               "You need a representative for service who lives in Canada.",
               "Foreign payment service providers may need Bank of Canada RPAA registration too."],
    sections=[
        ("what-is", "What is a foreign MSB?", f"""          <p>A foreign money services business (FMSB) has no place of business in Canada but directs and provides money services to people or entities in Canada. The money services are the same ones that apply to Canadian MSBs:</p>
          {MSB_ACTIVITIES}
          <p>A foreign MSB must register with FINTRAC before it starts providing these services to Canada. A business with a place of business in Canada, such as a physical location, is a domestic MSB under <a href="{F_MSB}" rel="noopener">FINTRAC's definitions</a>, and registers as one. Our <a href="how-to-register-msb-canada.html">guide to registering an MSB</a> covers the steps for both.</p>"""),
        ("directing", "What counts as directing services at Canada", """          <p>FINTRAC looks at whether your business targets people in Canada. Examples it gives include marketing aimed at people in Canada, operating a .ca domain name, and being listed in a Canadian business directory. If your website, ads or partnerships are built to attract Canadian customers, assume you're in scope and get it confirmed.</p>"""),
        ("home-licence", "Licensed in the EU, UK or UAE? That doesn't cover Canada", """          <p>Payment and e-money firms licensed in Lithuania, Cyprus or elsewhere in the EU, firms authorized in the UK, and firms licensed in the UAE often look at Canada next. Their existing licence or registration doesn't carry over. Whether you must register with FINTRAC depends on what you do for people in Canada: if you direct and provide money services to people or entities in Canada, you register as a foreign MSB, whatever licences you hold elsewhere.</p>
          <p>Your home-country AML program is a useful starting point, but it won't map onto Canadian requirements on its own. FINTRAC's reporting types, thresholds, record-keeping rules and the <a href="how-to-register-msb-canada.html">registration process</a> are Canadian. Plan to adapt your policies and procedures, risk assessment and training to the PCMLTFA before you start serving Canadian clients.</p>"""),
        ("psp", "Payment service providers: RPAA registration too", f"""          <p>FINTRAC registration isn't the only federal regime. The Retail Payment Activities Act (RPAA), supervised by the Bank of Canada, covers payment service providers that perform payment functions for end users, such as holding funds, initiating or transmitting electronic funds transfers, or providing clearing and settlement. A PSP outside Canada is covered when it directs retail payment activities at people or entities in Canada and performs them for end users in Canada (RPAA s.5).</p>
          <p>A foreign payment firm can therefore need both: foreign MSB registration with FINTRAC and PSP registration with the Bank of Canada. Our <a href="rpaa-registration-guide.html">guide to the RPAA</a> explains who it applies to, and our <a href="rpaa-registration.html">RPAA registration service</a> covers the application. See the <a href="{B_RPS}" rel="noopener">Bank of Canada's retail payments supervision pages</a> for the source.</p>"""),
        ("route", "Register as a foreign MSB, or set up in Canada?", """          <p>The route follows where your business will operate:</p>
          <ul>
            <li><strong>No place of business in Canada.</strong> You serve Canadian clients from abroad and register with FINTRAC as a foreign MSB, with a representative for service in Canada.</li>
            <li><strong>A place of business in Canada.</strong> If you'll have a physical location in Canada, you're a domestic MSB under FINTRAC's definitions. Most firms in this position <a href="incorporation-canada.html">incorporate a Canadian company</a> and register it.</li>
            <li><strong>Acquiring a registered company.</strong> Some buyers take over a Canadian company that is already registered with FINTRAC. That is a corporate acquisition, and the target needs proper due diligence. See our <a href="buying-an-msb-canada.html">MSB due-diligence checklist</a>.</li>
          </ul>
          <p>Choosing the wrong route is expensive to unwind, so confirm it before you file. We can help in a <a href="contact.html">consultation</a>.</p>"""),
        ("representative", "Your representative for service in Canada", f"""          <p>A foreign MSB must name a representative for service who resides in Canada and is authorized to accept notices from FINTRAC on its behalf. The representative doesn't take over your obligations. The foreign business itself stays responsible for complying with Canada's anti-money laundering law.</p>
          <p>If the representative's name or address for service changes, you must tell FINTRAC within 30 days. If you don't, FINTRAC must deny the application or revoke the registration (<a href="{L_PCMLTFA}" rel="noopener">PCMLTFA subsection 11.13(2)</a>).</p>
          <p>The representative is a person. Having a Canadian business address is a separate matter from the representative requirement. Some foreign MSBs want one for banking, partners or customers. We offer a <a href="canadian-address.html">Canadian business address</a>, and you can ask us about the representative requirement in your consultation.</p>"""),
        ("obligations", "Obligations once registered", """          <p>Foreign MSBs carry substantially the same obligations as Canadian ones: a compliance program, client identification, record keeping, reporting to FINTRAC, the travel rule for funds and virtual currency transfers, and renewing their registration every two years, with changes reported within 30 days. Our <a href="fintrac-reporting-requirements.html">FINTRAC reporting guide</a> sets out which reports apply.</p>
          <p>Many foreign MSBs don't have an experienced compliance person in Canada. Some appoint an <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> who works with FINTRAC's requirements.</p>"""),
        ("checks", "Criminal record checks from abroad", """          <p>FINTRAC needs criminal record checks for the CEO, president, directors and anyone owning or controlling 20% or more, issued in each person's country of residence within six months before you apply. Checks that aren't in English or French need a translation attested by a certified translator. For international ownership, this is usually the longest step.</p>"""),
    ],
    faqs=[("Do foreign companies need to register with FINTRAC?", "Yes, if they direct and provide money services to people or entities in Canada. They register as foreign MSBs before they start."),
          ("Does an EU, UK or UAE licence let us serve Canadian clients?", "No. Registration with FINTRAC depends on what you do for people in Canada, not on licences held elsewhere. If you direct and provide money services to people in Canada, you register as a foreign MSB."),
          ("Do foreign payment companies also need Bank of Canada registration?", "Often, yes. A payment service provider outside Canada is covered by the RPAA when it directs retail payment activities at people or entities in Canada and performs them for end users in Canada. Many need both FINTRAC and Bank of Canada registration."),
          ("Does a foreign MSB need a Canadian address?", "FINTRAC requires a representative for service who resides in Canada. A Canadian business address is a separate thing that some foreign MSBs also want for banking, partners and customers."),
          ("What if our representative for service changes?", "Tell FINTRAC within 30 days. If the new name or address isn't provided in time, FINTRAC must deny the application or revoke the registration."),
          ("Can a foreign MSB outsource its compliance officer?", "Many do. The foreign business stays responsible for its obligations, but an experienced compliance officer in Canada can carry the day-to-day work.")],
    sources=[("FINTRAC, Money services businesses", F_MSB), ("Register your MSB or FMSB", F_REG), ("Travel rule", F_TRAVEL), ("Update, renew or cancel your registration", F_UPD),
             ("Bank of Canada, Retail payments supervision", B_RPS),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA)],
    related=["how-to-register-msb-canada.html", "rpaa-registration-guide.html", "buying-an-msb-canada.html"],
)

# ------------------------------------------------------------------ 4. reporting
GUIDES["fintrac-reporting-requirements.html"] = dict(
    title="FINTRAC Reporting for MSBs: STR, LCTR, EFTR, LVCTR | AML Canada",
    desc="Which reports a money services business must file with FINTRAC, when each applies, the $10,000 threshold, the 24-hour rule and the deadline for each report.",
    crumb="FINTRAC reporting",
    also=["compliance-programs.html", "training.html", "fintrac-reporting-software.html"],
    h1="FINTRAC reporting for MSBs: which report, and when",
    lede="Money services businesses report suspicious transactions, large cash, international transfers, large virtual currency receipts and listed person property to FINTRAC. Each report has its own trigger and deadline.",
    label="Guide · Reporting",
    service="outsourced-compliance-officer.html",
    takeaways=["STRs have no minimum amount and are due as soon as practicable.",
               "LCTR, EFTR and LVCTR apply at $10,000 or more.",
               "The 24-hour rule adds up transactions you know are linked.",
               "Threshold reports are due within 5 working days to 15 calendar days."],
    sections=[
        ("overview", "The reports at a glance", f"""          {REPORTS_TABLE}
          <p>Amounts are in Canadian dollars, or the equivalent in another currency or in virtual currency.</p>"""),
        ("str", "Suspicious transaction reports (STR)", f"""          <p>You must report a transaction, or an attempted one, when you have reasonable grounds to suspect it's related to money laundering, terrorist financing or, since August 19, 2024, a sanctions evasion offence (<a href="{L_PCMLTFA}" rel="noopener">PCMLTFA section 7</a>). A sanctions evasion offence means breaching a sanctions restriction under the United Nations Act, the Special Economic Measures Act or the Justice for Victims of Corrupt Foreign Officials Act. <a href="{F_SANC}" rel="noopener">FINTRAC's sanctions evasion guidance</a> explains how to flag these reports, and its <a href="{F_SANC_NOTICE}" rel="noopener">August 2024 notice</a> announced the change.</p>
          <p>There's no minimum amount. FINTRAC expects the report "as soon as practicable": somewhere between immediately and as soon as possible, with completing the STR taking priority over other tasks. For the full rules, see our <a href="how-to-file-str-fintrac.html">guide to filing an STR with FINTRAC</a>.</p>
          <p>Good STRs explain why: what you saw, the indicators, and how the facts fit together. A transaction can need both an STR and another report, for example a suspicious large cash deposit.</p>"""),
        ("lctr", "Large cash transaction reports (LCTR)", f"""          <p>When you receive $10,000 or more in cash, in one transaction or in several that the 24-hour rule adds together, you report it within 15 calendar days. See <a href="{F_LCTR}" rel="noopener">FINTRAC's LCTR guidance</a>. For the full rules, see our <a href="large-cash-transaction-report-canada.html">guide to the large cash transaction report</a>.</p>"""),
        ("eftr", "Electronic funds transfer reports (EFTR)", """          <p>International electronic funds transfers of $10,000 or more, sent or finally received, in one transfer or in several that the 24-hour rule adds together, are reported within 5 working days. For the full rules, see our <a href="fintrac-eft-reporting.html">guide to FINTRAC EFT reporting</a>. Higher-volume reporters send these reports through FINTRAC's API, which our <a href="fintrac-reporting-software.html">reporting software</a> submits to.</p>"""),
        ("lvctr", "Large virtual currency transaction reports (LVCTR)", """          <p>When you receive virtual currency worth $10,000 or more, in one transaction or in several that the 24-hour rule adds together, you report it within 5 working days after the day you receive it. A working day is Monday to Friday, excluding public holidays. For the full rules, see our <a href="large-virtual-currency-transaction-report.html">guide to the large virtual currency transaction report</a>.</p>"""),
        ("24-hour-rule", "The 24-hour rule", f"""          <p>The 24-hour rule stops threshold reporting being avoided by splitting transactions. For cash and virtual currency, when you know that two or more transactions of the same type, totalling $10,000 or more within a 24-hour window, were conducted by the same person or entity, on behalf of the same person or entity, or for the same beneficiary, you report them together. The individual transactions can be any amount. Electronic funds transfers and casino disbursements have their own aggregation rules.</p>
          <p>FINTRAC uses a static 24-hour window: you set fixed 24-hour periods, for example 9 a.m. one day to 8:59 a.m. the next. If a client gives you $6,000 in cash at 10 a.m. and another $5,000 at 3 p.m. in the same window, you file one LCTR for $11,000. Your systems need to add these up. <a href="{F_24}" rel="noopener">FINTRAC's 24-hour rule guidance</a> has more examples. For the full rules, see our <a href="fintrac-24-hour-rule.html">guide to the FINTRAC 24-hour rule</a>.</p>"""),
        ("listed-property", "Listed person or entity property reports", f"""          <p>If you know or believe property in your possession or control is owned or controlled by a listed person or entity, you must file a Listed Person or Entity Property Report with FINTRAC immediately, and you can't deal with that property. This report replaced the terrorist property report on March 2, 2025. Since October 1, 2025, it also covers persons and entities listed under the Special Economic Measures Act and the Justice for Victims of Corrupt Foreign Officials Act.</p>
          <p>Separately from the FINTRAC report, the law requires you to disclose the property without delay to the Commissioner of the RCMP and the Director of CSIS. See <a href="{F_LPEP}" rel="noopener">FINTRAC's listed person property guidance</a>.</p>"""),
        ("travel-rule", "The travel rule", """          <p>When MSBs send electronic funds or virtual currency transfers, the information about who requested the transfer and the beneficiary must travel with it: names, addresses and account or reference numbers. Received travel-rule information can't be stripped out. The travel rule doesn't involve filing a report. It supports your record keeping and reporting.</p>"""),
        ("getting-it-right", "Getting reporting right", """          <ul>
            <li>Know which reports apply to your services, and test that your systems flag them.</li>
            <li>Track deadlines from the right day, in working days or calendar days as the report requires.</li>
            <li>Document why you did or didn't file an STR.</li>
            <li>Keep the records behind every report, generally for at least five years.</li>
          </ul>
          <p>Your <a href="compliance-programs.html">policies and procedures</a> should set out how each of these is done, and staff who handle transactions need <a href="training.html">training</a> on them. An <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> can handle this reporting, and our <a href="fintrac-reporting-software.html">FINTRAC reporting software</a> applies the 24-hour rule, validates each report and submits it through FINTRAC's API.</p>"""),
    ],
    faqs=[("What is the FINTRAC reporting threshold?", "$10,000 for large cash, international electronic funds transfer and large virtual currency transaction reports, including linked transactions that add up to $10,000 within 24 hours. Suspicious transaction reports have no threshold."),
          ("How long do I have to file an EFTR?", "5 working days."),
          ("How long do I have to file an LCTR?", "15 calendar days after the day you receive the cash."),
          ("When is an STR due?", "As soon as practicable, which FINTRAC describes as between immediately and as soon as possible."),
          ("Do I report suspected sanctions evasion to FINTRAC?", "Yes. Since August 19, 2024, suspicious transaction reports also cover transactions you have reasonable grounds to suspect are related to a sanctions evasion offence.")],
    sources=[("FINTRAC, Reporting suspicious transactions", F_STR), ("Report suspected sanctions evasion", F_SANC), ("FINTRAC notice, August 2, 2024", F_SANC_NOTICE), ("Reporting large cash transactions", F_LCTR),
             ("Reporting electronic funds transfers", F_EFT), ("Reporting large virtual currency transactions", F_LVCTR), ("The 24-hour rule", F_24),
             ("Reporting listed person or entity property", F_LPEP), ("Travel rule", F_TRAVEL), ("Record keeping for MSBs", F_REC_MSB),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA)],
    related=["fintrac-eft-reporting.html", "large-cash-transaction-report-canada.html", "how-to-file-str-fintrac.html"],
)

# ------------------------------------------------------------------ 5. RPAA
GUIDES["rpaa-registration-guide.html"] = dict(
    modified="2026-12-05",
    checked="5 December 2026",
    title="RPAA Registration: How to Apply to the Bank of Canada | AML Canada",
    desc="How to apply for RPAA registration as a payment service provider: scope, PSP Connect, the application, the Bank's fee, its questions and the decision.",
    crumb="How to apply for RPAA registration",
    h1="How to apply for RPAA registration with the Bank of Canada",
    lede="Payment service providers covered by the Retail Payment Activities Act (RPAA) apply to the Bank of Canada online, through PSP Connect. Since 8 September 2025, a new applicant can't start retail payment activities until the Bank registers it.",
    label="Guide · RPAA",
    service="rpaa-registration.html",
    also=["rpaa-compliance-program.html"],
    takeaways=["Confirm the RPAA applies, then create a PSP Connect account and complete the Bank's application form.",
               "The Bank charges a one-time, non-refundable fee and evaluates an application only once it's paid.",
               "You have 30 days to answer each of the Bank's information requests, and a national security review can follow.",
               "Applicants from 8 September 2025 onward can't operate until they are registered."],
    sections=[
        ("apply", "How to apply for RPAA registration: 6 steps", f"""          <ol>
            <li><strong>Check that the RPAA applies.</strong> You must register if you perform one of the six payment functions as a service that isn't incidental to another service or business activity, in relation to an electronic funds transfer in a fiat currency or a prescribed unit, with a place of business in Canada or by directing services at, and performing them for, individuals or entities in Canada, and neither you nor the activity is excluded. The Bank's <a href="{B_CRIT}" rel="noopener">registration criteria</a> set out the test, and our guide on <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a> works through it with examples.</li>
            <li><strong>Create a PSP Connect account.</strong> You apply through <a href="{B_PSPC}" rel="noopener">PSP Connect</a>, the Bank's online portal. The Bank's <a href="{B_REG_GUIDE}" rel="noopener">step-by-step guide</a> says the email address you sign up with can be linked to only one application or entity, and the person who creates the account becomes the organization's administrator, who can add other representatives later. Our <a href="psp-connect-guide.html">PSP Connect guide</a> explains users and roles.</li>
            <li><strong>Prepare the application.</strong> Section 29 of the RPAA sets out what the application must contain. The Bank's form asks about your contact details, business structure and ownership, payment functions, transfers and currencies, where you operate, transaction values and volumes, end users, your risk management and incident response framework, personal and financial information, third-party service providers, agents and mandataries, affiliated entities, FINTRAC registration and any provincial registration. You can save the form and finish it later.</li>
            <li><strong>Pay the fee and submit.</strong> The Bank charges a one-time, non-refundable application fee and evaluates an application only once the fee is paid in full. It was $2,500 when registration opened in November 2024 and is indexed to inflation, so confirm the current amount on the Bank's <a href="{B_FEE}" rel="noopener">fee page</a> before you pay. The step-by-step guide lists Visa, Mastercard, Discover, UnionPay, Visa Debit and Mastercard Debit as accepted cards. After you submit, PSP Connect confirms receipt and shows the application under "Registration Details".</li>
            <li><strong>Answer the Bank's questions.</strong> Section 29(3) of the RPAA gives you 30 days to answer each request for additional information. Application information is shared with the Department of Finance and FINTRAC. The Minister of Finance can order a national security review, which the Bank's <a href="{B_FAQ}" rel="noopener">FAQ</a> says has a prescribed 180 days that the Minister can extend, and the Bank can't register you while it's open (section 37).</li>
            <li><strong>Receive the decision.</strong> Section 25 requires the Bank to register an applicant unless a refusal ground or a ministerial review applies, and to notify it in writing. Registered PSPs are listed on the Bank's public registry. If you're refused, a request for review is due within 30 days after you're notified (RPAR s. 31(1)); the Bank's <a href="{B_REVIEW}" rel="noopener">reviews and appeals policy</a> explains the process.</li>
          </ol>
          <p>The Bank also plans to charge registered PSPs annual assessment fees to recover the cost of supervision, but it hasn't started yet. Its FAQ says it will begin charging them in due course, once the cost recovery formula and regulations are finalized. Our <a href="rpaa-registration.html">RPAA registration service</a> prepares and submits the application with you.</p>"""),
        ("under-review", "Can you operate while your application is under review?", f"""          <p>It depends on when you applied. Section 23 of the RPAA says a PSP must be registered with the Bank before it performs any retail payment activities.</p>
          <ul>
            <li><strong>Applied on or after 8 September 2025.</strong> The Bank says these applicants may not start retail payment activities until it has registered them.</li>
            <li><strong>Applied before 8 September 2025.</strong> Section 108 of the RPAA lets a PSP that applied during the transition period keep operating until the Bank registers or refuses it. The Bank expects these applicants to meet the operational risk and safeguarding obligations already.</li>
          </ul>
          <p>Applicants still being processed appear on the Bank's list of applicants, with their date of application. Our guide on <a href="check-bank-of-canada-psp-registration.html">checking Bank of Canada PSP registration</a> explains the lists.</p>"""),
        ("what-is", "What the RPAA is", f"""          <p>The <a href="{L_RPAA}" rel="noopener">Retail Payment Activities Act</a> (RPAA) brought payment service providers (PSPs) under federal supervision for the first time. Payment processors, digital wallets and money transfer apps are typical examples. The Bank of Canada supervises them, with a focus on three things: managing operational risk, responding to incidents, and protecting the funds PSPs hold for their users.</p>
          <p>The Act defines a PSP as an individual or entity that performs payment functions as a service or business activity that isn't incidental to another service or business activity. A retail payment activity is a payment function performed in relation to an electronic funds transfer in Canadian or another currency.</p>"""),
        ("payment-functions", "The six payment functions", f"""          <p>The Act lists six payment functions. A PSP performs one or more of them for end users:</p>
          <ul>
            <li>keeping an account for one or more end users that's used for electronic funds transfers;</li>
            <li>holding funds for an end user until they're withdrawn or sent to someone else;</li>
            <li>starting an electronic funds transfer when an end user asks for it;</li>
            <li>authorizing an electronic funds transfer, or transmitting, receiving or facilitating the instruction for one;</li>
            <li>clearing or settlement services;</li>
            <li>transmitting or maintaining an end user's encrypted or tokenized payment instrument, or an end user's private key, whether or not the key is encrypted or tokenized.</li>
          </ul>
          <p>The sixth function came into force on 1 December 2026. The Bank's <a href="{B_CRIT}" rel="noopener">registration criteria</a>, updated on 2 December 2026, explain it, and our <a href="rpaa-digital-wallet-payment-function-in-force.html">post on the change</a> covers what it means for wallets and tokenization services.</p>"""),
        ("scope", "Who the Act covers", f"""          <p>The RPAA applies to retail payment activities performed by a PSP with a place of business in Canada. It also applies to a PSP outside Canada that directs retail payment activities at individuals or entities in Canada and performs them for end users in Canada (RPAA section 5).</p>
          <p>A new PSP must register with the Bank before it performs any retail payment activities, according to the <a href="{B_CRIT}" rel="noopener">Bank's registration criteria</a>. Registered PSPs are listed on the Bank's public registry.</p>"""),
        ("exclusions", "What's excluded", """          <p>Sections 6 to 10 of the Act set out exclusions. Some institutions are outside the RPAA, including banks, authorized foreign banks, provincially regulated credit unions and caisses populaires, insurance companies, federal trust and loan companies, and provincially regulated trust companies.</p>
          <p>Some activities are excluded too, including payments made with closed-loop instruments such as gift cards that can be used only with the issuing merchant or a group of merchants, cash withdrawals at ATMs, and certain securities and financial contract transactions. An agent of a registered PSP that is acting within its authority and is on the PSP's list of agents isn't separately covered.</p>"""),
        ("after", "Ongoing obligations", f"""          <p>Since September 8, 2025, PSPs must have a risk management and incident response framework, and those that hold end-user funds must <a href="rpaa-safeguarding-end-user-funds.html">safeguard them</a>, either in a trust account or in a segregated account with insurance or a guarantee.</p>
          <p>When a PSP becomes aware of an incident with a material impact, it must notify the Bank and the affected end users, PSPs or clearing houses without delay (RPAA section 18). The Bank's <a href="{B_RPT}" rel="noopener">reporting reminder</a> says the initial notice to the Bank is due no later than 48 hours after the PSP determines the incident is material. PSPs also give notice at least five business days before a significant change or new activity, and file an annual report by March 31. Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> covers these frameworks.</p>"""),
        ("fintrac", "RPAA and FINTRAC", """          <p>The two regimes sit side by side. The RPAA deals with operational risk and safeguarding under the Bank of Canada. FINTRAC deals with money laundering, terrorist financing and sanctions evasion under the PCMLTFA. A payment business that also remits or transmits funds usually needs to <a href="how-to-register-msb-canada.html">register with FINTRAC as an MSB</a> as well as with the Bank.</p>"""),
    ],
    faqs=[("Where do I apply for RPAA registration?", "Online, through PSP Connect, the Bank of Canada's portal for payment service providers at rps.bankofcanada.ca. You create an account, complete the application form, pay the fee and submit it there."),
          ("Can I operate while my RPAA application is under review?", "Only if you applied before 8 September 2025, under the transition rule in section 108 of the RPAA. The Bank says applicants from 8 September 2025 onward may not start retail payment activities until they are registered."),
          ("What does the RPAA application ask for?", "Section 29 of the RPAA lists it. The Bank's form covers your ownership and structure, payment functions, currencies, geography, values and volumes, end users, risk management and incident response framework, third-party service providers, agents, affiliates, FINTRAC registration and provincial registrations."),
          ("What if my RPAA application is refused?", "The Bank notifies you in writing. You can request a review within 30 days after you're notified, through PSP Connect, under section 31(1) of the Retail Payment Activities Regulations."),
          ("Is RPAA registration a licence?", "No. The Bank of Canada registers payment service providers and says it doesn't license or endorse them. See our guide on whether there is a payment service provider licence in Canada."),
          ("What does RPAA stand for?", "The Retail Payment Activities Act, the law under which the Bank of Canada supervises payment service providers."),
          ("How much is the Bank of Canada's RPAA fee?", "A one-time, non-refundable application fee. It was CA$2,500 when introduced in November 2024 and is adjusted for inflation each January, so we confirm the current amount before you apply. Annual assessment fees aren't charged yet."),
          ("Do foreign PSPs have to register under the RPAA?", "Yes, if they direct retail payment activities at individuals or entities in Canada and perform them for end users in Canada."),
          ("When does a PSP have to notify the Bank of an incident?", "Without delay, and no later than 48 hours after it determines that the incident has a material impact. Affected end users, PSPs and clearing houses must also be notified."),
          ("How long does RPAA registration take?", "In our experience, generally about 2 to 8 months, including the national security review.")],
    sources=[("Retail Payment Activities Act", L_RPAA), ("Retail Payment Activities Regulations", L_RPAR), ("Bank of Canada, Retail payments supervision", B_RPS),
             ("Supervisory framework", B_FW), ("Retail payments supervision FAQ", B_REG), ("Registration application fee", B_FEE),
             ("Criteria for registering PSPs", B_CRIT), ("PSP reporting obligations", B_RPT),
             ("How to complete a registration application: a step-by-step guide", B_REG_GUIDE), ("PSP Connect", B_PSPC),
             ("Reviews and appeals", B_REVIEW)],
    related=["who-must-register-psp-rpaa.html", "psp-connect-guide.html", "psp-licence-canada.html"],
)

# ------------------------------------------------------------------ 6. crypto
GUIDES["crypto-registration-canada.html"] = dict(
    title="Crypto Business Registration in Canada (FINTRAC) | AML Canada",
    desc="How crypto exchanges and virtual currency dealers register with FINTRAC as MSBs, and what follows: LVCTRs, the travel rule, record keeping and provincial rules.",
    crumb="Crypto registration",
    also=["compliance-programs.html"],
    h1="Registering a crypto business with FINTRAC",
    lede="Crypto exchanges and virtual currency dealers register with FINTRAC as money services businesses, whether they're based in Canada or serve Canadians from abroad.",
    label="Guide · Virtual currency",
    service="msb-registration.html",
    takeaways=["Dealing in virtual currency is a money service: register with FINTRAC first.",
               "Foreign crypto businesses serving Canada register as foreign MSBs.",
               "Report virtual currency receipts of $10,000+ within 5 working days.",
               "Trading platforms also deal with provincial securities regulators."],
    sections=[
        ("register", "Crypto businesses register as MSBs", """          <p>Dealing in virtual currency is one of the money services FINTRAC lists, so crypto exchanges and virtual currency dealers register with FINTRAC as money services businesses before they start. A crypto business outside Canada that directs and provides these services to people in Canada registers as a <a href="foreign-msb-registration-canada.html">foreign MSB</a>. The <a href="how-to-register-msb-canada.html">registration steps</a> are the same as for any MSB.</p>"""),
        ("lvctr", "Large virtual currency transaction reports", f"""          <p>When you receive virtual currency worth $10,000 or more, you file a large virtual currency transaction report (LVCTR) within 5 working days after the day you receive it. Under the 24-hour rule, this includes several receipts within a 24-hour window that total $10,000 or more, when you know they were made by or for the same person or entity, or for the same beneficiary. See <a href="{F_LVCTR}" rel="noopener">FINTRAC's LVCTR guidance</a>. Suspicious transaction reports apply too, with no minimum amount. Our <a href="fintrac-reporting-requirements.html">FINTRAC reporting guide</a> covers both.</p>"""),
        ("travel-rule", "The travel rule for virtual currency", """          <p>When you send a virtual currency transfer, you must include the requester's name, address and account or reference number, and the beneficiary's name, address and account or reference number. When you receive transfers, you must take reasonable measures to make sure that information is included. You can't strip received travel-rule information out of a transfer.</p>"""),
        ("records", "Record keeping", """          <p>For virtual currency transfers of $1,000 or more, MSBs keep detailed records, including the date, the type and amount of virtual currency, client and beneficiary details, transaction hashes, sending and receiving addresses, and the exchange rates used. Records are generally kept for at least five years.</p>"""),
        ("provincial", "Provincial rules", f"""          <p>FINTRAC registration is federal. Crypto trading platforms are also regulated by provincial securities regulators. A platform operating in Canada is expected to register with them or, while it seeks registration, file a pre-registration undertaking, under <a href="{CSA_21_332}" rel="noopener">CSA Staff Notice 21-332</a>. Platforms that let clients trade stablecoins, which securities regulators call value-referenced crypto assets, are expected to follow the terms in <a href="{CSA_21_333}" rel="noopener">CSA Staff Notice 21-333</a>.</p>
          <p>Quebec also licenses money-services businesses through Revenu Québec. British Columbia has passed its own Money Services Businesses Act, which isn't in force yet; see <a href="ontario-vs-bc-msb-registration.html">Ontario vs B.C. MSB registration</a>. We'll tell you when you need separate advice on these rules.</p>"""),
        ("changes", "Changes in 2025 and 2026", f"""          <p>Since October 1, 2025, regulations strengthening the MSB registration framework have been in force, including obligations when MSBs engage agents or mandataries.</p>
          <p>Bill C-12, which received Royal Assent on March 26, 2026, raised the maximum administrative monetary penalty for violations after that date to $4 million per violation for a person and $20 million for an entity. It also requires compliance agreements after penalties, adds compliance orders, and requires compliance programs to be reasonably designed, risk-based and effective. FINTRAC lists these on its <a href="{F_CHG}" rel="noopener">changes page</a>.</p>
          <p>The Budget 2025 Implementation Act, which also received Royal Assent on March 26, 2026, created the Stablecoin Act. It isn't in force yet. Under the <a href="{FIN_STABLE}" rel="noopener">federal stablecoin framework</a>, stablecoin issuers will register with the Bank of Canada, which will supervise them, and FINTRAC says they will also register with it as MSBs dealing in virtual currency.</p>"""),
        ("program", "Your compliance program", """          <p>A crypto MSB needs the same five-part compliance program as any MSB, written for crypto risks: wallet screening, blockchain analytics, travel rule handling and virtual currency reporting. Our <a href="compliance-programs.html">14-document program</a> includes a Travel Rule Policy and Procedure.</p>"""),
    ],
    faqs=[("Do crypto exchanges need to register in Canada?", "Yes. Dealing in virtual currency is a money service, so crypto exchanges and dealers register with FINTRAC as MSBs. Trading platforms also deal with provincial securities regulators."),
          ("What is an LVCTR?", "A large virtual currency transaction report, filed within 5 working days when you receive virtual currency worth $10,000 or more, including linked receipts that the 24-hour rule adds together."),
          ("Does the travel rule apply to crypto in Canada?", "Yes. MSBs must include requester and beneficiary information when they send virtual currency transfers, and take reasonable measures to check it's included when they receive them."),
          ("Is the Stablecoin Act in force?", "Not yet. It received Royal Assent on March 26, 2026, and will come into force once its regulations are made.")],
    sources=[("FINTRAC, Money services businesses", F_MSB), ("Reporting large virtual currency transactions", F_LVCTR), ("The 24-hour rule", F_24), ("Travel rule", F_TRAVEL),
             ("Record keeping for MSBs", F_REC_MSB), ("FINTRAC, Changes to legislation and regulations", F_CHG), ("Administrative monetary penalties: changes", F_AMP_NEW),
             ("Department of Finance, Canada's stablecoin framework", FIN_STABLE), ("CSA Staff Notice 21-332", CSA_21_332), ("CSA Staff Notice 21-333", CSA_21_333),
             ("Revenu Québec, Money-services business licence", RQ_MSB)],
    related=["fintrac-reporting-requirements.html", "foreign-msb-registration-canada.html", "how-to-register-msb-canada.html"],
)

# ------------------------------------------------------------------ 7. effectiveness review checklist
GUIDES["fintrac-effectiveness-review-checklist.html"] = dict(
    title="FINTRAC Two-Year Effectiveness Review Checklist | AML Canada",
    desc="A checklist for the two-year AML effectiveness review FINTRAC requires: what to test, who can do it, the 30-day report to a senior officer and common gaps.",
    crumb="Effectiveness review checklist",
    also=["compliance-programs.html"],
    h1="The two-year effectiveness review: a checklist",
    lede="FINTRAC requires every reporting entity to review its compliance program at least every two years. The review should test how the program works in practice as well as what's written down.",
    label="Guide · Effectiveness review",
    service="effectiveness-reviews.html",
    takeaways=["Review every part of your compliance program at least every two years.",
               "An internal or external auditor does it, or you, if you have no auditor.",
               "If you're an entity, report the findings to a senior officer within 30 days.",
               "Test whether procedures are followed, as well as whether documents exist."],
    sections=[
        ("requirement", "What FINTRAC requires", f"""          <p>Every business FINTRAC regulates must institute and document a plan to review the effectiveness of its compliance program, and carry out the review at least every two years. The plan must include all the elements of the program: policies and procedures, risk assessment and training. The requirements are in <a href="{F_G4}" rel="noopener">FINTRAC's compliance program guidance</a>.</p>
          <p>The review is done by an internal or external auditor or, if you don't have an auditor, by yourself. FINTRAC's best-practice advice is that whoever does it shouldn't be directly involved in the compliance program activities being reviewed, so the review stays impartial. Some businesses use an external <a href="effectiveness-reviews.html">FINTRAC effectiveness review</a> for that reason.</p>"""),
        ("first-review", "When your first review is due", f"""          <p>Neither section 156 of the <a href="{L_PCMLTFR}" rel="noopener">Regulations</a> nor FINTRAC's compliance program guidance sets a date for a business's first review. As of 23 November 2026, we also found no current FINTRAC policy interpretation on it. You may read that the two years run from when you start your regulated activity rather than from registration. We couldn't confirm that in a current FINTRAC source.</p>
          <p>What the rules do set:</p>
          <ul>
            <li>A documented plan for the review is one of the elements of the compliance program the Act requires you to establish and implement (s. 156(1)(f); PCMLTFA s. 9.6(1)).</li>
            <li>The review is carried out, and its results documented, every two years (s. 156(3)).</li>
            <li>FINTRAC's guidance says each review must start no later than 24 months from the start of the previous one, and the previous review must be finished before the next one starts.</li>
          </ul>
          <p>If you're unsure when your first review is due, FINTRAC's guidance gives an address for questions on requirements: guidelines-lignesdirectrices@fintrac-canafe.gc.ca. In our view, record the date you chose and why in your review plan.</p>"""),
        ("checklist", "The checklist", """          <h3>Policies and procedures</h3>
          <ul>
            <li>Are they written, current, and approved by a senior officer (if you're an entity)?</li>
            <li>Do they reflect the services you offer today, including anything launched since the last review?</li>
            <li>Do they cover identification, beneficial ownership, politically exposed persons, third-party determination, ongoing monitoring, record keeping, reporting, ministerial directives and the travel rule where it applies?</li>
          </ul>
          <h3>Risk assessment</h3>
          <ul>
            <li>Does it cover your clients and business relationships, products, services and delivery channels, geography, and new developments and technologies?</li>
            <li>Does it assess sanctions evasion risk alongside money laundering and terrorist financing risk?</li>
            <li>Does it take account of the risks the latest National Risk Assessment identifies for your sector?</li>
            <li>Has it been updated for new products, markets or agents?</li>
            <li>Do your controls follow from it, with enhanced measures for high risk?</li>
          </ul>
          <h3>Training</h3>
          <ul>
            <li>Is there a written, <a href="training.html">ongoing training program</a> and plan?</li>
            <li>Did the people who need training, including agents, receive it, and are there records?</li>
            <li>Does the content match your risks and your staff's roles?</li>
          </ul>
          <h3>The program in practice</h3>
          <ul>
            <li>Sample client files: was identity verified the way your procedures say?</li>
            <li>Sample transactions: were reportable transactions reported on time, including under the 24-hour rule?</li>
            <li>Review unusual-activity decisions: were STR decisions documented either way?</li>
            <li>Check that records can be produced, and are kept for the required period.</li>
            <li>Check that findings from the last review were fixed.</li>
          </ul>
          <h3>Evidence to keep</h3>
          <ul>
            <li>The documented review plan: its scope, the reasons for the areas of focus, the period reviewed, the evaluation methods and the sample sizes.</li>
            <li>The date of the review, the period it covered and who performed it.</li>
            <li>The results of the tests performed.</li>
            <li>The conclusions, including deficiencies, recommendations and action plans.</li>
            <li>If you're an entity, the written report to a senior officer, sent within 30 days of finishing.</li>
          </ul>
          <p>These follow what FINTRAC's guidance says the plan and the review should document. In our view, also keep the working material behind each result, such as which files were sampled and notes from staff interviews, so you can show how each test was done.</p>
          <p>If your policies or risk assessment need rewriting after the review, our <a href="compliance-programs.html">compliance program documents</a> can replace them.</p>"""),
        ("report", "Reporting the results", """          <p>If you're an entity, you must report in writing to a senior officer no later than 30 days after the review is completed. The report covers the findings of the review, the updates made to your policies and procedures during the reporting period, and the status of putting those updates in place. Keep the report. It's one of the first things an examiner may ask for, as our <a href="fintrac-examination-preparation.html">examination guide</a> explains.</p>"""),
        ("common-gaps", "Common gaps", """          <ul>
            <li>A review that checks documents exist but never tests whether they're followed.</li>
            <li>The same review copied from the previous cycle.</li>
            <li>A risk assessment that hasn't changed since launch, though the business has.</li>
            <li>No assessment of sanctions evasion risk.</li>
            <li>Findings from the last review still open.</li>
            <li>No written report to a senior officer, or one sent late.</li>
          </ul>"""),
    ],
    faqs=[("How often is an AML effectiveness review required?", "At least every two years."),
          ("Who can do the effectiveness review?", "An internal or external auditor, or yourself if you don't have an auditor. FINTRAC suggests it shouldn't be someone directly involved in the activities being reviewed."),
          ("What happens after the review?", "If you're an entity, report the findings in writing to a senior officer within 30 days, along with the updates made to policies and procedures and how far they've been put in place.")],
    sources=[("FINTRAC, Compliance program requirements", F_G4), ("Risk assessment guidance", F_RBA), ("The 24-hour rule", F_24), ("Report suspected sanctions evasion", F_SANC)],
    related=["fintrac-examination-preparation.html", "second-line-of-defence-aml-canada.html", "outsourced-vs-in-house-compliance-officer.html"],
)

# ------------------------------------------------------------------ 8. examination preparation
GUIDES["fintrac-examination-preparation.html"] = dict(
    title="Preparing for a FINTRAC Examination: What to Expect | AML Canada",
    desc="How FINTRAC examinations work, from the notification letter to the findings letter, what FINTRAC asks for, and how to prepare your program, records and team.",
    crumb="FINTRAC examination",
    h1="Preparing for a FINTRAC examination",
    lede="A FINTRAC examination usually starts with a call to your compliance officer and a letter asking for documents. Examinations can be done remotely or on site, and findings can lead to follow-up or a penalty.",
    label="Guide · Examination",
    service="effectiveness-reviews.html",
    takeaways=["The examination starts on the date FINTRAC notifies you.",
               "The notification letter requests your program documents and records.",
               "Reports filed after the notification date are treated as not reported.",
               "Penalties for violations after March 26, 2026 can be much higher."],
    sections=[
        ("how-it-works", "How a FINTRAC examination works", f"""          <p><a href="{F_CAM}" rel="noopener">FINTRAC's assessment manual</a> describes three phases: planning and scoping, examination and assessment, and drawing conclusions and closing out. Examinations can be done remotely (a desk examination) or at your place of business (an on-site examination).</p>
          <p>It usually starts with a call to your compliance officer, confirmed in a notification letter. The letter is FINTRAC's formal request for information: your compliance program documents and, where relevant, lists of transactions and records. FINTRAC treats the date it notifies you as the start of the examination.</p>"""),
        ("timing", "Why the notification date matters", f"""          <p>A reportable transaction that hasn't been reported by the start of the examination is treated as not reported, and can lead to a finding of failure to submit a report, according to <a href="{F_EXAM}" rel="noopener">FINTRAC's examination guidance</a>. Filing it after you've been notified doesn't change that. FINTRAC also says it won't generally accept certain documents or records once an examination has started.</p>
          <p>Fix late or missing reports before FINTRAC calls. A regular <a href="fintrac-effectiveness-review-checklist.html">effectiveness review</a> helps you find them.</p>"""),
        ("first-steps", "What to do first", """          <ol>
            <li>Read the letter carefully and note every deadline. Missing one is itself a risk.</li>
            <li>Gather your compliance program: policies and procedures, risk assessment, training program and records, and your last effectiveness review and its report to a senior officer.</li>
            <li>Pull the records requested, completely and in the format asked for.</li>
            <li>Brief the people involved, especially your compliance officer and anyone FINTRAC may interview.</li>
            <li>Be accurate. Don't create documents after the fact to fill gaps; explain what exists and what you're fixing.</li>
          </ol>"""),
        ("after", "After the examination", f"""          <p>FINTRAC may send a findings letter to your compliance officer, covering the findings discussed at the exit meeting and listing deficient records. The outcome can be no further action, follow-up, a recommended enforcement action, or a notice of violation with a penalty. If an action plan is requested, it's typically due within 30 calendar days.</p>
          <p>Administrative monetary penalties aren't automatic. FINTRAC considers the nature and extent of the problem, its root cause, mitigating and aggravating factors, and your compliance history. If you receive a notice of violation, you can make written representations within 30 days. When a penalty is imposed, FINTRAC must make public the name of the person or entity, the nature of the violation and the amount (<a href="{L_PCMLTFA}" rel="noopener">PCMLTFA section 73.22</a>). Past notices are on FINTRAC's <a href="{F_AMP_LIST}" rel="noopener">public list of penalties</a>.</p>"""),
        ("bill-c-12", "Changes under Bill C-12", f"""          <p>Bill C-12, the Strengthening Canada's Immigration System and Borders Act, received Royal Assent on March 26, 2026. For violations that happen after that date, the maximum penalty is $4 million per violation for a person and $20 million for an entity. A business that receives a penalty must also enter into a compliance agreement with FINTRAC. If it refuses or doesn't comply, FINTRAC's Director must make a compliance order, which is made public.</p>
          <p>The amendments also require compliance programs to be reasonably designed, risk-based and effective. Violations that happened entirely before March 26, 2026 stay under the earlier penalty policy. FINTRAC explains the transition on its <a href="{F_AMP_NEW}" rel="noopener">penalty changes page</a>.</p>"""),
        ("prepare", "Preparing before FINTRAC calls", """          <ul>
            <li>Keep your program current and approved by a senior officer.</li>
            <li>Make sure every reportable transaction has been reported, and late reports are dealt with.</li>
            <li>Keep training records and your last effectiveness review ready to send.</li>
            <li>Close the findings from your last review or examination.</li>
          </ul>
          <p>An <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> can help keep these up to date, and an <a href="effectiveness-reviews.html">AML audit (effectiveness review)</a> tests them before FINTRAC does.</p>"""),
    ],
    faqs=[("How much notice does FINTRAC give before an examination?", "FINTRAC's assessment manual says the notification letter usually arrives 30 to 45 days before the examination date, sometimes longer for larger businesses."),
          ("Can FINTRAC examinations be done remotely?", "Yes. Examinations can be desk examinations done remotely, or on-site at your place of business."),
          ("Does every deficiency lead to a penalty?", "No. FINTRAC says penalties aren't an automatic response. It considers the nature, extent and root cause of the problem and your compliance history."),
          ("What are the maximum FINTRAC penalties now?", "For violations after March 26, 2026, up to $4 million per violation for a person and $20 million for an entity, under amendments made by Bill C-12.")],
    sources=[("FINTRAC assessment manual", F_CAM), ("FINTRAC examinations: what to expect", F_EXAM), ("Administrative monetary penalties policy", F_AMP),
             ("Administrative monetary penalties: changes", F_AMP_NEW), ("Public notices of penalties", F_AMP_LIST), ("FINTRAC, Changes to legislation and regulations", F_CHG),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA)],
    related=["fintrac-effectiveness-review-checklist.html", "fintrac-reporting-requirements.html", "outsourced-vs-in-house-compliance-officer.html"],
)

# ------------------------------------------------------------------ 9. buying an MSB
GUIDES["buying-an-msb-canada.html"] = dict(
    modified="2026-10-25",
    checked="25 October 2026",
    title="MSB Due Diligence Checklist for Buyers in Canada | AML Canada",
    desc="Due diligence for buying a FINTRAC-registered MSB in Canada: registry checks, eligibility, deal structure, FINTRAC updates within 30 days and red flags.",
    crumb="MSB due diligence",
    h1="MSB due diligence: what to check before you buy",
    lede="Buying a company that's already registered with FINTRAC as a money services business needs the same care as any acquisition, plus checks specific to FINTRAC and, for payment businesses, the Bank of Canada.",
    label="Guide · Acquisition",
    also=["buy-or-register-msb-canada.html"],
    service="msb-for-sale.html",
    takeaways=["Check the registration on FINTRAC's public registry before you agree a price.",
               "New owners and managers must not be ineligible under the PCMLTFA.",
               "Tell FINTRAC about changes, like new owners and directors, within 30 days.",
               "A PSP registered under the RPAA must re-register before control changes."],
    sections=[
        ("why", "Why some businesses buy", """          <p>Some businesses acquire a Canadian company that's already registered with FINTRAC as a money services business, instead of <a href="how-to-register-msb-canada.html">registering a new one</a>. They start from an established entity with a registration history. It costs more up front, and the due diligence matters as much as the price.</p>
          <p>AML Canada sells registered MSBs. Our current companies are listed on <a href="msb-for-sale.html">Canadian MSB companies for sale</a>. The checks below apply whichever seller you buy from. If you own a registered MSB and want to sell it, see <a href="sell-your-msb.html">selling your MSB</a>.</p>"""),
        ("registry", "Check the public registry", f"""          <p>Start with <a href="{F_MSB_REGISTRY}" rel="noopener">FINTRAC's MSB registry</a>. Search by name or registration number and confirm the status is Registered. The other statuses are Revoked, Expired and Ceased. The listing also shows the services the business is registered for, its addresses, and its registration and expiry dates.</p>
          <p>Compare the listed services with what you plan to offer. Adding services later means updating the registration. Note the expiry date too: registration lasts two years and must be renewed before it expires. A Registered listing means the business met the legal requirements to register. FINTRAC says it isn't an endorsement.</p>"""),
        ("eligibility", "Check that the new owners are eligible", f"""          <p>Section 11.11 of the <a href="{L_PCMLTFA}" rel="noopener">PCMLTFA</a> makes some persons and entities ineligible to register. They include:</p>
          <ul>
            <li>persons and entities subject to sanctions under the United Nations Act, the Special Economic Measures Act or the Justice for Victims of Corrupt Foreign Officials Act, or listed under the Criminal Code;</li>
            <li>persons and entities convicted of money laundering, terrorist financing or PCMLTFA offences, or of certain other Criminal Code, drug, customs and tax offences;</li>
            <li>corporations whose director, CEO, president or 20%+ owner has been convicted on indictment of an offence under the PCMLTFA or its predecessor Act;</li>
            <li>since Bill C-12, persons and entities that still haven't paid a FINTRAC penalty, with interest, 30 days after all proceedings on the violation have ended.</li>
          </ul>
          <p>If a registered business becomes ineligible, its registration is revoked from that day. If a change of ownership makes the business ineligible, for example under the corporation rule above, the registration you're paying for ends. FINTRAC also needs criminal record checks for the CEO, the president, each director and anyone owning or controlling 20% or more, so plan for these for the incoming people, especially if they live outside Canada.</p>"""),
        ("structure", "Shares or assets", """          <p>As general information, FINTRAC registration belongs to the registered person or entity. In a share purchase, the company keeps its registration and reports the changes to FINTRAC. If you buy the business's assets into a new or different company, that company needs its own registration before it provides money services.</p>
          <p>A share purchase also brings the company's history with it: past transactions, records, any examination findings and any unpaid penalties. Ask your lawyer about warranties and indemnities that cover this.</p>"""),
        ("due-diligence", "What else to check before you buy", """          <ul>
            <li>Past FINTRAC examinations, findings letters and action plans, and any published penalties.</li>
            <li>The compliance program, the last two effectiveness reviews and their reports to a senior officer.</li>
            <li>Whether reports were filed on time, and whether records exist for the past five years.</li>
            <li>Corporate records: ownership history, directors, and that the company is in good standing.</li>
            <li>Bank accounts and payment partners, and whether they will continue after the change of control.</li>
          </ul>"""),
        ("red-flags", "Red flags", """          <ul>
            <li>A registry status other than Registered, or an expiry date that has already passed.</li>
            <li>A seller who won't share FINTRAC correspondence or examination results.</li>
            <li>Registered services or transaction estimates that don't match what the business has done.</li>
            <li>No compliance program, or one that was never put into practice.</li>
            <li>Owners or directors who may fall within the ineligibility rules.</li>
          </ul>"""),
        ("rpaa-quebec", "Bank of Canada and Quebec", f"""          <p>If the company is also registered with the Bank of Canada as a payment service provider, a planned acquisition of control triggers RPAA section 24. The PSP must submit a new application and be registered again before the acquisition closes. The new application gives the Minister of Finance the chance to carry out a national security review. The <a href="{B_ACQ}" rel="noopener">Bank's guidance on acquisitions</a> asks PSPs to allow time for both reviews before closing.</p>
          <p>In Quebec, money-services businesses also need a licence from <a href="{RQ_MSB}" rel="noopener">Revenu Québec</a>. Revenu Québec decides on a licence only after it receives security clearance reports from the Sûreté du Québec on the business and its associated persons, including directors, officers and anyone who directly or indirectly owns or controls it. New reports are required when a change is likely to affect the licence.</p>"""),
        ("after-purchase", "After the purchase", """          <p>A registered MSB must tell FINTRAC within 30 days when its registration information changes. A change of ownership usually means several changes at once: owners, directors, senior management, and often the compliance officer and address.</p>
          <p>The business still needs a compliance program that reflects its new owners, services and risks, a compliance officer with the authority to do the job, reporting to FINTRAC, record keeping, and renewal every two years. Our <a href="compliance-programs.html">compliance program documents</a> can be rewritten for the new owners. FINTRAC registration also doesn't guarantee banking or payment partners, which make their own decisions.</p>"""),
    ],
    faqs=[("Where can I buy a FINTRAC-registered MSB in Canada?", "AML Canada lists registered Canadian MSBs for sale on its <a href=\"msb-for-sale.html\">MSB for sale</a> page, with each company's FINTRAC dates, registered services and status. We also review the company with you and handle the FINTRAC change filings after closing."),
          ("Which companies sell ready-made Canadian MSBs?", "Consultancies, law firms and brokers sell them. Choose one that gives you the company's FINTRAC registration number before you pay a deposit, so you can check its status and services on FINTRAC's registry yourself."),
          ("How do I buy an existing MSB in Canada?", "You buy the shares of a company already registered with FINTRAC. Then you report the new owners, directors and compliance officer to FINTRAC within 30 days, and update the compliance program for your business."),
          ("Can a FINTRAC MSB registration be transferred to a new owner?", "Not on its own. The registration belongs to the company, so it continues when the company's shares are sold. The changes must then be reported to FINTRAC within 30 days."),
          ("Can you buy a FINTRAC-registered MSB?", "Yes. You can acquire a company that's already registered. Changes to its registration information, such as new owners and directors, must be reported to FINTRAC within 30 days."),
          ("Does the registration transfer if I buy the assets?", "As general information, registration belongs to the registered entity. In a share purchase the company keeps it. A new or different company that buys the assets needs its own registration."),
          ("How much does a ready-made Canadian MSB cost?", "AML Canada's registered MSBs start from €28,000. The price depends on the registered services, the company's history and whether it's also registered with the Bank of Canada. Registering a new MSB instead is our fixed fee of US$3,500."),
          ("Should I buy an existing MSB or register a new one?", "Buy if you need a registered company sooner; register if you want a company with only your history. Both routes carry the same obligations afterwards. Our <a href=\"buy-or-register-msb-canada.html\">buy or register</a> page compares them."),
          ("What due diligence should I do before buying a Canadian MSB?", "Check on FINTRAC's registry that the registration is active, covers your services and when it expires. Then review the corporate records, past compliance issues and FINTRAC correspondence, the new owners' eligibility, and whether the company is registered with the Bank of Canada."),
          ("What happens to an RPAA registration when I buy a Canadian MSB or PSP?", "Buying control of an RPAA-registered company is an acquisition of control, so the company must apply again and be re-registered by the Bank of Canada before the purchase closes."),
          ("Do new owners need criminal record checks?", "Yes. FINTRAC requires criminal record checks for the CEO, the president, each director and anyone owning or controlling 20% or more, so plan for them as part of the purchase.")],
    sources=[("FINTRAC, MSB registry", F_MSB_REGISTRY), ("Register your MSB or FMSB", F_REG), ("Update, renew or cancel your registration", F_UPD), ("Money services businesses", F_MSB),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA), ("Bank of Canada, Acquisitions of control", B_ACQ),
             ("Revenu Québec, Money-services business licence", RQ_MSB)],
    related=["how-to-register-msb-canada.html", "check-fintrac-msb-registration.html", "foreign-msb-registration-canada.html"],
)

# ------------------------------------------------------------------ 10. outsourced vs in-house
GUIDES["outsourced-vs-in-house-compliance-officer.html"] = dict(
    title="Outsourced vs In-House Compliance Officer (Canada) | AML Canada",
    desc="Should your MSB or fintech appoint an in-house AML compliance officer or outsource the role? What FINTRAC expects of the role, and how to choose.",
    crumb="Outsourced vs in-house",
    also=["training.html"],
    h1="Outsourced or in-house compliance officer?",
    lede="Every business FINTRAC regulates needs a compliance officer. You can appoint the owner or a manager, hire someone, or outsource the role, and FINTRAC's expectations are the same in each case.",
    label="Guide · Compliance officer",
    service="outsourced-compliance-officer.html",
    takeaways=["Every reporting entity must appoint a compliance officer.",
               "The officer needs authority and access to resources and decision-makers.",
               "Small businesses can appoint the owner or operator.",
               "Your business stays responsible, however the role is filled."],
    sections=[
        ("requirement", "What FINTRAC expects of a compliance officer", f"""          <p>Appointing a compliance officer is the first required element of a compliance program. The person must have the necessary authority and access to resources to implement an effective program, and FINTRAC's best practice is that they can communicate directly with the people who make decisions about the business.</p>
          <p>Who it should be depends on size. In a small business, it can be the owner or operator. For a larger business, <a href="{F_G4}" rel="noopener">FINTRAC's guidance</a> suggests someone from a senior level with direct access to senior management, and says that as a best practice the officer shouldn't be directly involved in receiving, transferring or paying funds.</p>"""),
        ("options", "Your three options", """          <h3>1. Appoint the owner or an existing manager</h3>
          <p>Common in small businesses. It works when that person has the time and the knowledge. The risk is that compliance competes with everything else they do.</p>
          <h3>2. Hire an in-house compliance officer</h3>
          <p>Suits larger or fast-growing businesses with steady volumes. You get full-time attention and someone who knows the business from the inside. The costs are a senior salary and the challenge of finding someone experienced with Canadian requirements.</p>
          <h3>3. Use an outsourced compliance officer</h3>
          <p>An experienced compliance professional carries the day-to-day work, or supports the person you appoint, for the hours you need. They aren't in the business every day, so they rely on the information and access you give them. However it's arranged, your business remains responsible for its obligations, and the arrangement should be set out in writing so it's clear who decides and signs off on what.</p>"""),
        ("compare", "Side by side", """          <div class="table-wrap"><table>
            <thead><tr><th scope="col"></th><th scope="col">In-house hire</th><th scope="col">Outsourced</th></tr></thead>
            <tbody>
              <tr><th scope="row">Cost</th><td>A full-time salary and benefits, whatever the workload</td><td>The hours you use; with us, US$1,500 per month for 10 hours</td></tr>
              <tr><th scope="row">Presence</th><td>In the business every day</td><td>Works to an agreed scope and schedule</td></tr>
              <tr><th scope="row">Knowledge of your business</th><td>Builds over time from the inside</td><td>Depends on what you share and how often</td></tr>
              <tr><th scope="row">Canadian AML experience</th><td>Depends on who you can hire</td><td>Usually works across several FINTRAC-regulated clients</td></tr>
              <tr><th scope="row">Scaling</th><td>Hire more people</td><td>Add hours as volumes grow</td></tr>
              <tr><th scope="row">Often suits</th><td>Larger businesses with steady volumes</td><td>Smaller, new or foreign businesses, or support for an internal officer</td></tr>
            </tbody>
          </table></div>"""),
        ("what-they-do", "What the work involves", """          <p>Whichever option you choose, the work is the same: second-line review of customer onboarding, advice on cases and products, <a href="fintrac-reporting-requirements.html">reporting to FINTRAC</a> on time, keeping policies and the risk assessment current, client risk ratings, <a href="training.html">training</a>, and preparing for the <a href="fintrac-effectiveness-review-checklist.html">effectiveness review</a> and any <a href="fintrac-examination-preparation.html">examination</a>.</p>"""),
        ("choose", "How to choose", """          <ul>
            <li>If no one in the business has AML experience, an outsourced officer can bring it in while you build your own knowledge.</li>
            <li>If you're based outside Canada, consider whether anyone on your team knows Canadian requirements well enough to run the program.</li>
            <li>If volumes are high and steady, an in-house hire, supported by outside reviews, may make sense.</li>
            <li>Some businesses start outsourced and move in-house as they grow.</li>
          </ul>
          <p>Our <a href="outsourced-compliance-officer.html">outsourced compliance officer service</a> sets out how the arrangement works with us.</p>"""),
    ],
    faqs=[("Does every MSB need a compliance officer?", "Yes. Appointing a compliance officer is a required part of every reporting entity's compliance program."),
          ("Can a small business owner be the compliance officer?", "Yes. FINTRAC's guidance says that in a small business the owner or operator can be the compliance officer."),
          ("How much does an outsourced compliance officer cost?", "With us, US$1,500 per month for 10 hours, scaled to your workload.")],
    sources=[("FINTRAC, Compliance program requirements", F_G4)],
    related=["msb-compliance-officer-requirements-canada.html", "fintrac-effectiveness-review-checklist.html", "choosing-outsourced-compliance-officer-canada.html"],
)

# ------------------------------------------------------------------ 11. first 90 days after registration
GUIDES["first-90-days-aml-compliance-canada.html"] = dict(
    title="First 90 Days of AML Compliance After MSB Registration | AML Canada",
    desc="What a newly registered MSB in Canada should do in its first 90 days: compliance program checks, FINTRAC reporting access, training, agents and deadlines.",
    crumb="First 90 days",
    h1="The first 90 days of AML compliance after FINTRAC registration",
    lede="Once a money services business in Canada is registered with FINTRAC, its obligations apply from the day it starts operating. This guide sets out a practical order for the first three months and the legal deadlines to put in your diary.",
    label="Guide · After registration",
    service="outsourced-compliance-officer.html",
    also=["compliance-programs.html", "training.html"],
    date="2026-10-16",
    takeaways=["Your compliance program must be in place from the day you operate.",
               "Request access to FINTRAC's reporting system before your first report is due.",
               "Train the people who deal with clients, and check agents before you engage them.",
               "Report changes to your registration to FINTRAC within 30 days."],
    sections=[
        ("day-one", "Day one: what applies straight away", f"""          <p>Registration lets a money services business (MSB) operate, and its obligations under the Proceeds of Crime (Money Laundering) and Terrorist Financing Act apply from the same day. <a href="{F_MSB}" rel="noopener">FINTRAC lists them</a>: a compliance program, verifying the identity of clients for certain activities and transactions, keeping records, reporting to FINTRAC, ministerial directives, and the travel rule for electronic funds and virtual currency transfers.</p>
          <p>Nothing in the law happens at 90 days. It's a planning window that gives you time to get the basics working and then test them. The legal deadlines that do apply are listed at the end of this guide. If you haven't registered yet, start with our guide on <a href="how-to-register-msb-canada.html">how to register an MSB</a>.</p>"""),
        ("week-one", "Week 1: confirm the compliance program matches the business", f"""          <p>Your compliance program has five parts, set out in <a href="{F_G4}" rel="noopener">FINTRAC's compliance program guidance</a> and explained in our <a href="fintrac-compliance-program-requirements.html">guide to the requirements</a>:</p>
          <ul>
            <li>a compliance officer responsible for implementing the program;</li>
            <li>written policies and procedures, kept up to date and, if your business is an entity such as a corporation, approved by a senior officer;</li>
            <li>a documented risk assessment;</li>
            <li>a written, ongoing compliance training program and plan;</li>
            <li>a plan for an effectiveness review at least every two years.</li>
          </ul>
          <p>Registration can take months, and products, payment partners or countries can change in that time. In the first week, check that each part describes the business you're running now. If the risk assessment covers services you don't offer, or misses ones you do, update it. FINTRAC requires you to assess the risks of new developments or technologies before you introduce them, so the same check applies to anything you add later.</p>
          <p>Check too that your compliance officer has the authority and the access to senior management to do the job. Our <a href="compliance-programs.html">compliance program documents</a> are written to be in place before you operate.</p>"""),
        ("reporting", "Weeks 1 and 2: get set up to report", f"""          <p>Some FINTRAC reports have short deadlines. Suspicious transaction reports are due as soon as practicable. Electronic funds transfer reports and large virtual currency transaction reports are due within 5 working days, and large cash transaction reports within 15 calendar days. Our <a href="fintrac-reporting-requirements.html">FINTRAC reporting guide</a> explains which reports apply to which services and how the 24-hour rule adds transactions together.</p>
          <p>To file through the <a href="{F_F2R}" rel="noopener">FINTRAC Web Reporting System</a>, you first ask FINTRAC for access by email at F2R@fintrac-canafe.gc.ca. Your reporting entity administrator then creates contacts and attests to their identity before they can complete or submit reports. Request access early, so it isn't the thing that holds up your first report. FINTRAC points businesses with high reporting volumes to its <a href="{F_API}" rel="noopener">API report submission</a> option instead.</p>
          <p>Then test that your systems flag each report you need: a transfer or cash amount at the threshold, linked transactions under the 24-hour rule, and the way staff escalate unusual activity to the compliance officer. An <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> can prepare and file these reports with you.</p>"""),
        ("first-month", "First month: train your people and check your agents", f"""          <p>If you have employees, agents, mandataries or other people authorized to act for you, FINTRAC requires a written, ongoing compliance training program and a documented plan for delivering it. Start with the people who have contact with clients, such as front-line staff and agents, and those who handle funds or virtual currency. Keep a record of who was trained, when and on what. Our <a href="training.html">FINTRAC AML training</a> is built to meet FINTRAC's training requirement.</p>
          <p>If you use agents or mandataries, <a href="{F_MSB}" rel="noopener">FINTRAC</a> requires you to verify that they're eligible before you engage them, and again within 30 days after the second anniversary of the most recent verification. You must not engage an agent who isn't eligible, and you must stop engaging one who becomes ineligible.</p>"""),
        ("months-two-three", "Months 2 and 3: test what you built", f"""          <p>Once clients and transactions are coming in, check that the program works in practice. An internal check at this stage lets you fix problems before they repeat in more files.</p>
          <ul>
            <li>Sample client files. Was identity verified the way your procedures say, and does each client have a recorded risk rating?</li>
            <li>Compare the transactions that met a reporting threshold with the reports you filed, and check the filing dates against the deadlines.</li>
            <li>Pull a sample of records as if FINTRAC had asked for them. FINTRAC's <a href="{F_REC_MSB}" rel="noopener">record keeping guidance</a> says records must be kept for at least five years and in a way that lets you provide them within 30 days of a request.</li>
            <li>Check that your procedures apply the <a href="{F_DIR}" rel="noopener">ministerial directives</a> in force, which require countermeasures for transactions with the jurisdictions they name. They currently cover Russia, Iran and North Korea (DPRK).</li>
            <li>Update your risk assessment before you launch a new product, delivery channel or market.</li>
          </ul>
          <p>Write down what you found and what you changed. That record shows how the program has been kept up to date, and it feeds into your first <a href="fintrac-effectiveness-review-checklist.html">two-year effectiveness review</a>.</p>"""),
        ("deadlines", "Deadlines to put in your diary", f"""          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Obligation</th><th scope="col">Deadline</th></tr></thead>
            <tbody>
              <tr><th scope="row">Changes to your registration information</th><td>Tell FINTRAC within 30 days</td></tr>
              <tr><th scope="row">Registration renewal</th><td>Before it expires (registration is valid for two years)</td></tr>
              <tr><th scope="row">Effectiveness review</th><td>At least every two years; for an entity, report the results in writing to a senior officer within 30 days of finishing</td></tr>
              <tr><th scope="row">Agent eligibility check</th><td>Again within 30 days after the second anniversary of the last check</td></tr>
              <tr><th scope="row">Records requested by FINTRAC</th><td>Provide them within 30 days of the request</td></tr>
              <tr><th scope="row">Stopping MSB services</th><td>Cancel your registration within 30 days</td></tr>
            </tbody>
          </table></div>
          <p>FINTRAC's <a href="{F_UPD}" rel="noopener">update and renewal page</a> says most complete applications are processed within three months of receipt, so start your renewal well before the expiry date.</p>"""),
    ],
    faqs=[("Is there a FINTRAC deadline 90 days after registration?", "No. Ninety days is a planning window. The deadlines that apply include 30 days to report changes to your registration, the deadline for each FINTRAC report, and renewing your registration before it expires after two years."),
          ("When do my FINTRAC obligations start?", "When you start operating as a money services business. Your compliance program, client identification, record keeping and reporting obligations all apply from that day."),
          ("How do I get access to file reports with FINTRAC?", "Email FINTRAC at F2R@fintrac-canafe.gc.ca to request access to the FINTRAC Web Reporting System. Your reporting entity administrator then sets up the people who will prepare and submit reports."),
          ("Who needs AML training in a new MSB?", "If you have employees, agents, mandataries or others authorized to act for you, you need a written, ongoing compliance training program and a documented plan. Start with the people who deal with clients or handle funds or virtual currency."),
          ("How long does an MSB keep records?", "At least five years. When the period starts depends on the type of record, and records must be kept so they can be provided to FINTRAC within 30 days of a request.")],
    sources=[("FINTRAC, Compliance program requirements", F_G4), ("Money services businesses", F_MSB), ("Update, renew or cancel your registration", F_UPD),
             ("FINTRAC Web Reporting System", F_F2R), ("FINTRAC API report submission", F_API), ("Ministerial directives", F_DIR),
             ("Record keeping for MSBs", F_REC_MSB), ("Reporting suspicious transactions", F_STR), ("Reporting electronic funds transfers", F_EFT),
             ("Reporting large virtual currency transactions", F_LVCTR), ("Reporting large cash transactions", F_LCTR)],
    related=["how-to-register-msb-canada.html", "fintrac-reporting-requirements.html", "fintrac-effectiveness-review-checklist.html"],
)


# ------------------------------------------------------------------ 12. compliance program requirements
GUIDES["fintrac-compliance-program-requirements.html"] = dict(
    checked="16 October 2026",
    title="FINTRAC Compliance Program Requirements Explained | AML Canada",
    desc="What a FINTRAC compliance program must include under the PCMLTFA: compliance officer, policies, risk assessment, training and the two-year review.",
    crumb="Compliance program requirements",
    h1="FINTRAC compliance program requirements",
    lede="Every business FINTRAC regulates must establish and implement a compliance program. It has five parts: a compliance officer, written policies and procedures, a risk assessment, an ongoing training program and plan, and a review of the program at least every two years.",
    label="Guide · Compliance programs",
    service="compliance-programs.html",
    also=["training.html", "effectiveness-reviews.html"],
    date="2026-10-16",
    takeaways=["All reporting entities need a compliance program, including MSBs and virtual currency dealers.",
               "Policies and procedures must be written, kept up to date and, for an entity, approved by a senior officer.",
               "Assess the risks of a new development or new technology before you introduce it.",
               "Test the program at least every two years. If your business is an entity, report the results in writing to a senior officer within 30 days."],
    sections=[
        ("what", "What a FINTRAC compliance program is", f"""          <p>A compliance program, sometimes called an AML/ATF program, is the set of people, documents and processes a reporting entity uses to meet its obligations under the Proceeds of Crime (Money Laundering) and Terrorist Financing Act (PCMLTFA). <a href="{F_G4}" rel="noopener">FINTRAC's compliance program guidance</a> says it forms the basis for meeting all of your reporting, record keeping, client identification and other know-your-client requirements. Every reporting entity must have one, whatever its size.</p>
          <p>FINTRAC's guidance cites subsection 9.6(1) of the PCMLTFA and section 156 of the <a href="{L_PCMLTFR}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations</a> as the legal basis.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Part</th><th scope="col">What the rules require</th></tr></thead>
            <tbody>
              <tr><th scope="row">Compliance officer</th><td>Appoint a person responsible for implementing the program</td></tr>
              <tr><th scope="row">Policies and procedures</th><td>Written, kept up to date and, for an entity, approved by a senior officer</td></tr>
              <tr><th scope="row">Risk assessment</th><td>Assess and document your money laundering, terrorist financing and sanctions evasion risks</td></tr>
              <tr><th scope="row">Training program and plan</th><td>If others act for you, a written, ongoing training program and a documented plan to deliver it</td></tr>
              <tr><th scope="row">Two-year effectiveness review</th><td>A documented plan, and a review that tests the program at least every two years</td></tr>
            </tbody>
          </table></div>"""),
        ("officer", "1. Appoint a compliance officer", f"""          <p>In a small business, the compliance officer can be the owner, the operator or a senior manager. For a larger business, FINTRAC's example is someone at a senior level with direct access to senior management and the board of directors. As a best practice, the compliance officer of a larger business shouldn't be directly involved in receiving, transferring or paying out funds.</p>
          <p>FINTRAC says the officer needs the authority and resources to implement the program, knowledge of how your business works, knowledge of the money laundering, terrorist financing and sanctions evasion risks in your sector, and an understanding of your sector's requirements under the PCMLTFA. They can delegate tasks, but they stay responsible for implementing the program, and your business stays responsible for meeting the requirements. Our guide to <a href="msb-compliance-officer-requirements-canada.html">FINTRAC compliance officer requirements</a> separates what the law requires from what FINTRAC expects.</p>
          <p>FINTRAC's guidance says the compliance officer can be you or another individual. If you're weighing an <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> against an internal appointment, our guide to <a href="outsourced-vs-in-house-compliance-officer.html">outsourced vs in-house compliance officers</a> compares the two options.</p>"""),
        ("policies", "2. Write policies and procedures", f"""          <p>Your policies and procedures must be written, kept up to date when the law or your own processes change, and approved by a senior officer if your business is an entity such as a corporation. Make them available to everyone authorized to act for you, including employees, agents and anyone else who deals with clients or transactions.</p>
          <p>FINTRAC expects them to cover, as they apply to you:</p>
          <ul>
            <li>the compliance program itself;</li>
            <li>know your client, including identity verification, politically exposed persons, heads of international organizations and their family members and close associates, beneficial ownership and third party determination;</li>
            <li>business relationships and ongoing monitoring;</li>
            <li>record keeping;</li>
            <li>transaction reporting;</li>
            <li>the travel rule for electronic funds and virtual currency transfers;</li>
            <li>ministerial directives.</li>
          </ul>
          <p>For each obligation, describe when it's triggered, what must be reported or recorded, the steps you take and the deadlines. Where the law asks for "reasonable measures", write down the steps you'll take. If an industry association gave you a generic set of policies, FINTRAC says you must tailor them to your business.</p>"""),
        ("risk", "3. Assess your risks", f"""          <p>You must assess and document your money laundering, terrorist financing and sanctions evasion risks in the course of your activities. FINTRAC lists the factors to consider:</p>
          <ul>
            <li>your clients, business relationships and any correspondent banking relationships, including their activity patterns and locations;</li>
            <li>your products, services and delivery channels;</li>
            <li>the places where you carry out your activities;</li>
            <li>new developments or technologies, assessed before you introduce them;</li>
            <li>if you are a financial entity, life insurance company or securities dealer, the risks from the activities of your affiliates;</li>
            <li>the risks for your sector in the latest National Risk Assessment of Money Laundering and Terrorist Financing in Canada;</li>
            <li>any other relevant factor, such as employee turnover.</li>
          </ul>
          <p>An MSB that plans to add virtual currency services, for example, must assess the risks of that new service before it launches.</p>
          <h3>Enhanced measures for high risk</h3>
          <p>Where you consider a risk high, you must take enhanced measures and set them out in written policies and procedures. They include extra steps to verify identity, updating client information and monitoring business relationships at a frequency that matches the risk. FINTRAC's examples include getting more information on the client, on their source of funds or source of wealth, or on the reasons for a transaction. FINTRAC's <a href="{F_RBA}" rel="noopener">risk assessment guidance</a> explains how to build the assessment.</p>"""),
        ("training", "4. Train the people who act for you", f"""          <p>If you have employees, agents, mandataries or others authorized to act for you, you need a written, ongoing compliance training program and a documented plan for delivering it. The training should cover your obligations under the PCMLTFA, background on money laundering and terrorist financing, how your business could be used for them, your own policies and procedures, and each person's role when something looks suspicious.</p>
          <p>The plan should say who gets trained, which topics and materials you use, how you deliver the training and how often. FINTRAC says recipients should include anyone who deals with clients, is involved in client transactions or handles cash, funds or virtual currency for you, and those who implement or oversee the program, such as the compliance officer, senior management, IT staff and internal auditors. Keep a record of each session, with the date, the attendees and the topics. A sole proprietor with no employees, agents or other authorized persons doesn't need a training program or plan. Our <a href="training.html">FINTRAC AML training</a> is built around these requirements.</p>"""),
        ("review", "5. Review the program every two years", f"""          <p>An effectiveness review tests whether your policies and procedures, risk assessment, and training program and plan work in practice. You must start each review no later than 24 months from the start of the previous one, and finish the previous review before you start the next. The review must be carried out, and its results documented, by an internal or external auditor, or by you if you have no auditor. Whoever does it should know your requirements under the PCMLTFA. As a best practice, the reviewer shouldn't be directly involved in your compliance program activities.</p>
          <p>You also need a documented plan for the review that covers every part of the program. It should set out the scope, the reasons for the areas you focus on, the period reviewed, your evaluation methods and sample sizes. The review itself should record when it was done, the period covered, who did it, the test results and the conclusions, including any deficiencies, recommendations and action plans. If your business is an entity, you must report the findings, any other updates to your policies and procedures and the status of those updates, in writing to a senior officer within 30 days of finishing the review. Our <a href="fintrac-effectiveness-review-checklist.html">effectiveness review checklist</a> sets out what to test, and an external <a href="effectiveness-reviews.html">AML audit (effectiveness review)</a> gives you an independent view.</p>"""),
        ("check", "A quick self-check", """          <p>These questions follow FINTRAC's guidance. If you answer no to any of them, that part of your program needs work.</p>
          <ul>
            <li>Has your compliance officer been appointed, and do they have the authority and resources to do the job?</li>
            <li>Are your policies and procedures written, kept up to date, approved by a senior officer if your business is an entity, and tailored to your business?</li>
            <li>Do they cover the travel rule and the ministerial directives in force?</li>
            <li>Does your risk assessment describe the products, channels and countries you deal with today?</li>
            <li>Can you show training records for everyone FINTRAC says should be trained, including senior management and the compliance officer?</li>
            <li>Do you know when your next effectiveness review must start?</li>
          </ul>
          <p>If you're about to register, our <a href="compliance-programs.html">compliance program documents</a> are written to be in place before you start operating. If you've just registered, see what to do in your <a href="first-90-days-aml-compliance-canada.html">first 90 days</a>.</p>"""),
    ],
    faqs=[("Who needs a FINTRAC compliance program?", "Every reporting entity under the PCMLTFA must establish and implement one, whatever its size. That includes money services businesses, foreign MSBs and virtual currency dealers."),
          ("Can I use a compliance program template?", "You can start from one, but FINTRAC says generic policies and procedures must be tailored to your business. The level of detail depends on your size, structure, complexity and exposure to money laundering, terrorist financing and sanctions evasion risks."),
          ("Who approves the compliance policies and procedures?", "If your business is an entity, such as a corporation, a senior officer must approve them. They must also be kept up to date when the law or your processes change."),
          ("Does a sole proprietor need a training program?", "No, if you have no employees, agents, mandataries or other people authorized to act for you. You still need the other parts of the program."),
          ("How often must the compliance program be reviewed?", "At least every two years. Each review must start no later than 24 months from the start of the previous one, and an entity must report the results in writing to a senior officer within 30 days of finishing.")],
    sources=[("FINTRAC, Compliance program requirements", F_G4), ("FINTRAC, Risk assessment guidance", F_RBA),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA), ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations", L_PCMLTFR), ("Ministerial directives", F_DIR),
             ("Travel rule guidance", F_TRAVEL)],
    related=["fintrac-risk-assessment-msb.html", "fintrac-effectiveness-review-checklist.html", "second-line-of-defence-aml-canada.html"],
)

# ------------------------------------------------------------------ 13. RPAA safeguarding
GUIDES["rpaa-safeguarding-end-user-funds.html"] = dict(
    checked="16 October 2026",
    title="RPAA Safeguarding of End-User Funds Explained | AML Canada",
    desc="How payment service providers safeguard end-user funds under the RPAA: trust accounts, insurance or guarantees, the written framework and reviews.",
    crumb="RPAA safeguarding",
    h1="RPAA safeguarding of end-user funds",
    lede="Since September 8, 2025, a payment service provider that holds funds for its users must safeguard them, either in trust in a trust account or in a segregated account backed by insurance or a guarantee. It also needs a written safeguarding framework and an independent review at least every three years.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    also=["rpaa-registration.html"],
    date="2026-10-16",
    takeaways=["Safeguarding applies only to end-user funds a PSP holds at rest.",
               "Place held funds in a safeguarding account on receipt. Unavoidable processing constraints allow until the next business day.",
               "Use a trust account, or a segregated account with insurance or a guarantee, or a mix of both.",
               "Keep a daily ledger, approve the framework every year and have it reviewed independently every three years."],
    sections=[
        ("who", "Who must safeguard end-user funds", f"""          <p>One of the payment functions in the Retail Payment Activities Act (RPAA) is holding funds on behalf of an end user until they're withdrawn by the end user or transferred to another person or entity. A payment service provider (PSP) that performs it must safeguard those funds. The <a href="{B_FW}" rel="noopener">Bank of Canada's supervisory framework</a> says the requirement came into force on September 8, 2025.</p>
          <p>It only covers funds that are held. The Bank's <a href="{B_SG_GLANCE}" rel="noopener">safeguarding summary</a> explains the difference:</p>
          <ul>
            <li>You hold funds when they sit at rest in an account you own, available for a later withdrawal or transfer, and you owe them to the end user.</li>
            <li>Funds are at rest while you have no instruction to transfer them immediately.</li>
            <li>You stop holding funds when you receive an instruction for immediate withdrawal or transfer, or when a future-dated transfer date arrives.</li>
            <li>Funds you receive together with an instruction to transfer them immediately aren't held.</li>
          </ul>
          <p>For example, if a user tops up a wallet with you and leaves the balance there for a later payment, you're holding those funds from the moment they reach your account. If a user sends funds with an instruction to pay a recipient straight away, those funds aren't held.</p>
          <p>The Bank's <a href="{B_SG}" rel="noopener">safeguarding guideline</a> adds some specific cases. Funds a merchant processor reserves specifically to cover chargebacks or fraud aren't held, and neither are your own funds advanced to a merchant before a card transaction settles. If you have a place of business in Canada, the requirement covers funds you hold for end users anywhere. If you don't, it covers only funds you hold for end users in Canada.</p>
          <p>There's one exception. A PSP that is itself a member of a provincial deposit insurance program doesn't need to safeguard end-user funds it holds as deposits insured under that program. It doesn't apply just because the credit union or other institution holding your account is a member. If you're not sure whether your business holds funds at all, our <a href="rpaa-registration-guide.html">guide to who the RPAA covers</a> explains registration.</p>"""),
        ("segregate", "Segregate funds in a safeguarding account", f"""          <p>The Bank gives safeguarding two objectives: end users should have reliable access to their funds without delay, and their funds should be protected against loss if the PSP becomes insolvent.</p>
          <p>You must keep end-user funds apart from all other funds, including your own, in an account that isn't used for any other purpose. The Bank calls it the safeguarding account. It must be provided by a Canadian financial institution of the kinds the RPAA lists, or by a foreign institution prudentially regulated to standards comparable to Canadian ones. The Bank also expects a written acknowledgement from the account provider that it has no interest in, recourse to or right against the funds for any sum owed to it.</p>
          <p>The Bank's <a href="{B_SG}" rel="noopener">guideline</a> expects funds to go into the safeguarding account on receipt. If processing constraints you can't avoid make that impossible, they must be in the account by the end of the next business day at the latest. In that case you must not use the funds for anything else, be able to explain the delay to the Bank, track the funds and tell end users when their funds might not be protected straight away. The Bank treats funds not safeguarded on receipt as a shortfall, so keep a record of them and report them in your annual report.</p>"""),
        ("means", "Trust account, insurance or guarantee", f"""          <p>Subsection 20(1) of the <a href="{L_RPAA}" rel="noopener">RPAA</a> sets out the ways to protect the funds. You can combine them, for example by holding part of the funds in trust and covering the rest with insurance, or by using more than one provider.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Aspect</th><th scope="col">In trust in a trust account</th><th scope="col">Segregated account with insurance or a guarantee</th></tr></thead>
            <tbody>
              <tr><th scope="row">How it protects funds</th><td>Funds are held in trust for end users</td><td>Coverage must equal or exceed the amount in the safeguarding account</td></tr>
              <tr><th scope="row">What the Bank expects</th><td>Legal advice that a valid express trust exists, and an agreement with the account provider saying the funds are held in trust</td><td>A provider prescribed by the regulations and not affiliated with you, with terms that keep the proceeds out of your estate, payable to end users as soon as feasible and in force after your insolvency</td></tr>
              <tr><th scope="row">Points to watch</th><td>Quebec arrangements follow the Civil Code; get advice before paying expenses out of the trust account</td><td>Monitor coverage so it never falls below the funds held; notify the Bank at least 30 days before a policy or guarantee is cancelled or ends</td></tr>
            </tbody>
          </table></div>"""),
        ("framework", "The written safeguarding framework", f"""          <p>A PSP that holds end-user funds must establish, implement and maintain a written framework. The Bank's <a href="{B_SG}" rel="noopener">safeguarding guideline</a> sets out what it must contain at a minimum:</p>
          <ul>
            <li>A ledger that records the funds you hold for each end user, with their name and contact details, and whether the funds are in the safeguarding account. It must be updated each day.</li>
            <li>Your approach to meeting withdrawal and transfer requests. Funds can be held in cash or in secure and liquid assets, meaning assets that can be turned into cash quickly with little or no loss of value. The Bank's list includes guaranteed investment certificates, government securities and promissory notes rated at least A-, and commercial paper and corporate bonds rated at least AA-. It excludes residential mortgage-backed securities and common shares.</li>
            <li>Procedures for returning funds to each end user if you become insolvent, written so that an insolvency professional could follow them using your records.</li>
            <li>An analysis of the legal and operational risks that could stop the framework working, and how you reduce them.</li>
            <li>A review at least once a year, after any change to how you safeguard funds, and after any change likely to have a material effect on it.</li>
          </ul>
          <p>Unless the PSP is an individual, the framework must name a senior officer responsible for overseeing safeguarding and for compliance with the requirements. The senior officer, and your board of directors if you have one, must approve the framework at least once a year. The senior officer also approves it after each material change.</p>"""),
        ("shortfalls", "Shortfalls and the three-year independent review", f"""          <p>Under the <a href="{L_RPAR}" rel="noopener">Retail Payment Activities Regulations</a>, you must take ongoing measures to find any shortfall, where the funds in trust or covered by insurance or a guarantee add up to less than the funds you hold. Fix a shortfall in a timely manner, investigate its root cause immediately and, as soon as feasible, take measures to stop it happening again. The Bank suggests checking for shortfalls daily as a best practice.</p>
          <p>At least once every three years, an independent review must check whether you comply with the safeguarding requirements. The reviewer can be inside or outside your business, but must be suitably skilled and must have had no role in setting up or running the framework or in finding shortfalls. Report the gaps it finds, and what you did about them, to your senior officer.</p>"""),
        ("indirect", "Using another PSP's account", """          <p>The Bank expects you to have a direct relationship with your safeguarding account provider. If you rely on another, unaffiliated PSP for access to an account at a financial institution, the Bank treats that as an indirect arrangement. It won't accept one as compliant unless you can show you've dealt with the trust law, Quebec Civil Code and insolvency problems it creates.</p>"""),
        ("reporting", "Where safeguarding shows up in your reporting", f"""          <p>Your annual report to the Bank includes information on your safeguarding practices if you hold end-user funds. It must also list each shortfall you found, with the amount, the root cause and the measures you took to prevent it recurring. A change expected to materially affect how you safeguard funds is a significant change, and you must notify the Bank at least five business days before you make it, according to its <a href="{B_FW}" rel="noopener">supervisory framework</a>. Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> sets up the safeguarding framework with your risk management and incident response frameworks, and PSPs that still need to register can start with our <a href="rpaa-registration.html">RPAA registration</a> service.</p>"""),
    ],
    faqs=[("Does every PSP have to safeguard funds under the RPAA?", "No. Only PSPs that hold end-user funds at rest, available for later withdrawal or transfer. Funds received with an instruction to transfer them immediately aren't held."),
          ("Can a PSP use both a trust account and insurance?", "Yes. The Bank says you can safeguard part of the funds in trust and protect the rest with insurance or a guarantee, and you can use more than one provider."),
          ("How quickly must funds go into the safeguarding account?", "On receipt. If processing constraints you can't avoid make that impossible, by the end of the next business day at the latest, and you must tell end users when that can happen."),
          ("How often is the safeguarding framework reviewed?", "You review it at least once a year and after any change to how you safeguard funds, and your senior officer, and your board if you have one, approve it at least once a year. An independent review of your compliance is also needed at least once every three years."),
          ("Is RPAA safeguarding the same as FINTRAC compliance?", "No. Safeguarding is a Bank of Canada requirement under the RPAA. FINTRAC is a separate regulator, and the Bank's registration application asks for any registrations for retail payment activities you hold with FINTRAC.")],
    sources=[("Bank of Canada, Supervisory framework", B_FW), ("Bank of Canada, Guideline on safeguarding end-user funds (December 2024)", B_SG),
             ("Bank of Canada, Safeguarding of end-user funds: At a glance", B_SG_GLANCE), ("Bank of Canada, FAQ on safeguarding end-user funds", B_SG_FAQ),
             ("Retail Payment Activities Act", L_RPAA), ("Retail Payment Activities Regulations", L_RPAR)],
    related=["rpaa-registration-guide.html", "fintrac-compliance-program-requirements.html", "how-to-register-msb-canada.html"],
)


# ------------------------------------------------------------------ 14-17. MSB registration, penalties, travel rule
# Official sources checked 21 October 2026. Justice Laws texts were read directly (Act and Regulations
# "current to 2026-09-30"). FINTRAC pages were read from their most recent public captures because
# fintrac-canafe.canada.ca refused connections that day. Uses constants defined above in guides_v3.py
# (F_REG, F_MSB, F_UPD, F_TRAVEL, F_DIR, F_AMP, F_AMP_NEW, F_AMP_LIST, F_MSB_REGISTRY, L_PCMLTFA, L_PCMLTFR,
# F_CHG, F_G4, F_REC_MSB, F_STR, F_EFT, F_LVCTR).
MS_REGR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-121/FullText.html"
MS_AMPR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-292/FullText.html"
MS_NOELIG = "https://fintrac-canafe.canada.ca/msb-esm/register-inscrire/no-eng"
MS_REVOKED = "https://fintrac-canafe.canada.ca/msb-esm/revoked-revoquee-eng"
MS_REVIEW = "https://fintrac-canafe.canada.ca/raa-rea/1-eng"
MS_PEN = "https://fintrac-canafe.canada.ca/pen/1-eng"
MS_DIR_RUS = "https://fintrac-canafe.canada.ca/obligations/dir-rus-eng"
MS_DIR_IRI = "https://fintrac-canafe.canada.ca/obligations/dir-iri-eng"
MS_DIR_DPRK = "https://fintrac-canafe.canada.ca/obligations/dir-dprk-eng"
MS_NEWS = "https://fintrac-canafe.canada.ca/new-neuf/1-eng"

# ------------------------------------------------------------------ 14. virtual office and MSB registration
GUIDES["virtual-office-msb-registration.html"] = dict(
    checked="21 October 2026",
    title="Can You Use a Virtual Office for MSB Registration? | AML Canada",
    desc="What FINTRAC asks about your place of business and addresses, how foreign MSBs use a representative for service, and what to check before listing an address.",
    crumb="Virtual office and MSB registration",
    h1="Can you use a virtual office for FINTRAC MSB registration?",
    lede="FINTRAC's published guidance doesn't say whether a virtual office is acceptable. It does say what counts as a place of business in Canada, what the registration asks about your addresses, and that FINTRAC can check the information you give it.",
    label="Guide · MSB",
    service="canadian-address.html",
    also=["msb-registration.html"],
    date="2026-10-21",
    takeaways=["FINTRAC's guidance doesn't address virtual offices, so no address type is pre-approved or ruled out.",
               "A physical location, Canadian incorporation, or staff, agents or branches in Canada make you a domestic MSB.",
               "Your place of business address is published on FINTRAC's public MSB registry.",
               "A foreign MSB needs a representative for service who resides in Canada. An address can't fill that role."],
    sections=[
        ("short-answer", "The short answer", f"""          <p>We checked FINTRAC's pages on registering, on who is a money services business (MSB), on updating a registration and on the public registry. None of them mentions virtual offices, mail-forwarding addresses or shared workspaces. FINTRAC doesn't publish a list of acceptable address types, and it doesn't certify addresses.</p>
          <p>So the useful question is narrower: does the address you give FINTRAC describe how your business really operates? The rest of this guide sets out what the law and <a href="{F_REG}" rel="noopener">FINTRAC's registration page</a> ask for, so you can answer that before you file. If you haven't started the application yet, our guide on <a href="how-to-register-msb-canada.html">how to register an MSB</a> covers the full process.</p>"""),
        ("place-of-business", "Your address decides which kind of MSB you are", f"""          <p>The Proceeds of Crime (Money Laundering) and Terrorist Financing Act draws one line. A business with a place of business in Canada that provides money services is an MSB under paragraph 5(h). A business without one, that directs money services at people in Canada and provides them to clients here, is a foreign MSB under paragraph 5(h.1).</p>
          <p><a href="{F_MSB}" rel="noopener">FINTRAC's MSB page</a> says you have a place of business in Canada if any of these apply:</p>
          <ul>
            <li>you are incorporated in Canada;</li>
            <li>you have a physical location in Canada; or</li>
            <li>you have employees, agents or branches in Canada.</li>
          </ul>
          <p>Two things follow. A company incorporated in Canada is a domestic MSB wherever its staff work. And a foreign business that sets up a physical location here stops being a foreign MSB. FINTRAC's guidance doesn't say whether a rented address with no staff on site counts as a physical location. If you're a foreign business, settle that point before you list a Canadian address anywhere. Our <a href="foreign-msb-registration-canada.html">foreign MSB guide</a> explains the foreign route in full.</p>"""),
        ("what-form-asks", "What the registration asks about addresses", f"""          <p>Schedule 1 to the <a href="{MS_REGR}" rel="noopener">Registration Regulations</a> lists the information an application must contain. The address-related items are:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Item</th><th scope="col">Public identifying information?</th></tr></thead>
            <tbody>
              <tr><th scope="row">Address of place of business</th><td>Yes</td></tr>
              <tr><th scope="row">Mailing address of the place of business, if different</th><td>No</td></tr>
              <tr><th scope="row">Telephone number and website</th><td>Yes</td></tr>
              <tr><th scope="row">Whether any money service is provided in a dwelling-house</th><td>No</td></tr>
              <tr><th scope="row">Address and telephone number of every agent, mandatary and branch</th><td>Yes</td></tr>
              <tr><th scope="row">For a foreign MSB, contact details of the representative for service in Canada</th><td>No</td></tr>
            </tbody>
          </table></div>
          <p>The Regulations make the information in Parts A and C of Schedule 1 public. That includes the place of business address, telephone number, website and the agent and branch details. <a href="{F_MSB_REGISTRY}" rel="noopener">FINTRAC's registry</a> shows a business address and website for each listing. FINTRAC's registration page also asks for "detailed information about every location". If you're a corporation, your certificate of incorporation or equivalent record must show the corporation's name, address and directors, so that address should match what you file.</p>"""),
        ("verify", "FINTRAC can check what you tell it", f"""          <p>Subsection 54.1(4) of the <a href="{L_PCMLTFA}" rel="noopener">Act</a> lets FINTRAC verify the information in any registration application. <a href="{F_UPD}" rel="noopener">FINTRAC says</a> it sends a clarification request when information is inconsistent or can't be adequately verified, usually by email to the contact person or the representative for service. You have 30 days to answer. If you don't, FINTRAC may deny the application, or revoke the registration if you're already registered.</p>
          <p>Consistency matters more than the type of address. Your incorporation records, bank account details, website, contact details and the address you list should tell the same story. Once you're registered, a change of address must be reported to FINTRAC within 30 days. Our guide to <a href="msb-registration-refused-revoked.html">denied, revoked and expired registrations</a> covers what happens when these steps are missed.</p>"""),
        ("fmsb", "Foreign MSBs: the representative for service", f"""          <p>A foreign MSB must name a representative for service. Under paragraph 11.12(1)(c.1) of the Act, that's a person who resides in Canada and is authorized to accept notices from FINTRAC on the business's behalf. FINTRAC needs their name, address for service and contact details.</p>
          <p>The representative is an individual, so a business address can't serve as one. The representative also doesn't take on your obligations. <a href="{F_REG}" rel="noopener">FINTRAC states</a> that the foreign MSB, and not its representative, is responsible for meeting the requirements of the Act.</p>
          <p>If the representative's name or address for service changes and you don't tell FINTRAC within 30 days, FINTRAC must deny your application or revoke your registration (subsection 11.13(2)). Here the Act gives FINTRAC no discretion.</p>"""),
        ("notices", "Make sure someone reads the mail", f"""          <p>The <a href="{MS_AMPR}" rel="noopener">Administrative Monetary Penalties Regulations</a> say how FINTRAC can serve documents such as a notice of violation. For an entity, that includes leaving the document at its head office or place of business with a person who appears to be in charge, or sending it by registered mail or courier to the head office or place of business. A document sent by registered mail or courier is deemed served on the tenth day after the date on the postal or courier receipt.</p>
          <p>Deadlines in the Act run from service. A notice of violation, for example, gives you 30 days to pay or make representations. If mail sent to your listed address isn't collected and read, those days can pass before anyone in the business knows. Whatever address you use, decide in writing who checks the mail and how quickly it reaches your compliance officer.</p>"""),
        ("checklist", "Before you list an address", """          <ul>
            <li>Confirm whether you're a domestic or foreign MSB, using FINTRAC's place of business criteria.</li>
            <li>Make sure the address matches your incorporation records, bank details and website.</li>
            <li>Remember the place of business address will be public on the registry.</li>
            <li>If services are provided from a home, say so: the form asks.</li>
            <li>For a foreign MSB, appoint a representative for service who resides in Canada, and diarize the 30-day rule for changes.</li>
            <li>Set up mail handling so FINTRAC notices reach your compliance officer quickly.</li>
          </ul>
          <p>We offer a <a href="canadian-address.html">Canadian business address</a> for US$200 per month. Before you use it, we check with you how it fits your FINTRAC registration, and the scope, including mail handling, is agreed in writing. Our <a href="msb-registration.html">MSB registration service</a> covers the application itself.</p>"""),
    ],
    faqs=[("Does FINTRAC accept a virtual office for MSB registration?", "FINTRAC's published guidance doesn't address virtual offices. It asks for the address of your place of business, can verify what you provide and sends clarification requests when information is inconsistent or can't be verified. The address should reflect how your business actually operates."),
          ("Is my MSB's address made public?", "Yes. The place of business address is part of the identifying information FINTRAC publishes on its MSB registry, along with agent and branch details."),
          ("Can a Canadian business address act as a foreign MSB's representative for service?", "No. The representative for service is a person who resides in Canada and is authorized to accept FINTRAC's notices. A business address is a separate thing."),
          ("Does a Canadian address turn a foreign MSB into a domestic MSB?", "FINTRAC says a physical location in Canada is a place of business, and a business with a place of business in Canada is a domestic MSB. FINTRAC doesn't say whether an address without staff counts, so get this confirmed before you list one."),
          ("Can I register an MSB that operates from home?", "The registration asks whether any money service is provided in a dwelling-house, so it's something you disclose. Your address must still match your other records.")],
    sources=[("FINTRAC, Register your MSB or FMSB", F_REG), ("FINTRAC, Money services businesses", F_MSB),
             ("FINTRAC, Answer clarification requests, update, renew or cancel your registration", F_UPD),
             ("FINTRAC, Money Services Business Registry", F_MSB_REGISTRY),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Registration Regulations", MS_REGR),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Administrative Monetary Penalties Regulations", MS_AMPR)],
    related=["foreign-msb-registration-canada.html", "how-to-register-msb-canada.html", "msb-registration-refused-revoked.html"],
)

# ------------------------------------------------------------------ 15. denied, revoked or expired registration
GUIDES["msb-registration-refused-revoked.html"] = dict(
    checked="21 October 2026",
    title="MSB Registration Denied, Revoked or Expired | AML Canada",
    desc="Why FINTRAC denies or revokes MSB registrations, what expiry means, how to ask for a review or appeal, the penalties for operating unregistered and reapplying.",
    crumb="Denied, revoked or expired",
    h1="MSB registration denied, revoked or expired: what happens and what to do",
    lede="FINTRAC can deny an MSB application or revoke a registration for a short list of reasons set out in the Act. A registration that isn't renewed expires. Each outcome has its own deadlines, and operating without a valid registration is an offence.",
    label="Guide · MSB",
    service="msb-registration.html",
    date="2026-10-21",
    takeaways=["Ineligibility revokes a registration automatically, from the day it arises.",
               "Unanswered 30-day clarification requests can lead to denial or revocation.",
               "You have 30 days to ask FINTRAC's Director to review a denial or revocation.",
               "Renew before expiry: a renewal submitted in time keeps you Registered while it's processed."],
    sections=[
        ("statuses", "The four statuses on FINTRAC's registry", f"""          <p><a href="{F_MSB_REGISTRY}" rel="noopener">FINTRAC's MSB registry</a> shows one of four statuses for every business:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Status</th><th scope="col">FINTRAC's meaning</th></tr></thead>
            <tbody>
              <tr><th scope="row">Registered</th><td>Currently registered with FINTRAC</td></tr>
              <tr><th scope="row">Revoked</th><td>No longer registered for not answering a clarification request, not providing assistance to FINTRAC, or being found ineligible</td></tr>
              <tr><th scope="row">Expired</th><td>Didn't renew its registration after two years</td></tr>
              <tr><th scope="row">Ceased</th><td>Told FINTRAC it no longer offers the services</td></tr>
            </tbody>
          </table></div>
          <p>FINTRAC updates the registry monthly, and a downloadable version is available. It also keeps a separate <a href="{MS_REVOKED}" rel="noopener">list of businesses with revoked registrations</a>. Search by name and registration number, and check the expiry date as well as the status.</p>"""),
        ("denied", "Why an application is denied", f"""          <p>The <a href="{L_PCMLTFA}" rel="noopener">Act</a> gives three grounds:</p>
          <ul>
            <li><strong>Ineligibility.</strong> FINTRAC must deny an applicant listed in subsection 11.11(1) (section 11.16).</li>
            <li><strong>Unanswered clarification requests.</strong> FINTRAC may deny an application if the applicant doesn't provide requested clarifications within 30 days (section 11.14).</li>
            <li><strong>A foreign MSB's representative for service.</strong> If the representative's name or address for service changes and FINTRAC isn't told within 30 days, FINTRAC must deny the application (subsection 11.13(2)).</li>
          </ul>
          <p>The ineligible group includes people and entities subject to certain sanctions, listed terrorist entities, and those convicted of money laundering, terrorist financing and a range of other offences, including human smuggling and trafficking offences under sections 117 and 118 of the Immigration and Refugee Protection Act. Since the Bill C-12 amendments of March 26, 2026, it also includes anyone who still hasn't paid a FINTRAC penalty, with interest, 30 days after all proceedings on the violation have ended. Under the <a href="{MS_REGR}" rel="noopener">Registration Regulations</a>, a corporation or other entity is also ineligible if its CEO, president, a director or a 20% owner falls into most of these groups. <a href="{MS_NOELIG}" rel="noopener">FINTRAC's eligibility page</a> lists the offences in plain language.</p>"""),
        ("revoked", "Why a registration is revoked", f"""          <ul>
            <li><strong>Ineligibility.</strong> If a registered business becomes ineligible, its registration is revoked as of the day that happens (subsection 11.11(2)). FINTRAC then sends written notice without delay. No decision by FINTRAC is needed for the revocation to take effect.</li>
            <li><strong>Clarification requests.</strong> A registered business must answer FINTRAC's clarification requests within 30 days, or FINTRAC may revoke (section 11.17).</li>
            <li><strong>Not assisting FINTRAC.</strong> FINTRAC may revoke if a business doesn't give an examiner reasonable assistance, or doesn't provide documents required by a notice served during an examination (section 11.171).</li>
            <li><strong>A foreign MSB's representative for service.</strong> The same 30-day rule as for applications applies, and revocation is mandatory.</li>
          </ul>
          <p>Every decision to deny or revoke must be in writing, with reasons (section 11.18).</p>"""),
        ("review", "Asking for a review, then appealing", f"""          <p>Within 30 days after you receive a denial or revocation, you can apply in writing to FINTRAC's Director for a review and include supporting information (section 11.3). The Director either confirms the decision or substitutes their own, and serves notice with reasons.</p>
          <p>If you disagree with the Director's decision, you can appeal to the Federal Court within 30 days after it's served, or within a longer period the Court allows. If the Director doesn't decide within 90 days after receiving your application for review, you can appeal within 30 days after that 90-day period ends (section 11.4).</p>
          <p><a href="{MS_REVIEW}" rel="noopener">FINTRAC's reviews and appeals page</a> says applications go to its Review and Appeals Unit by mail, or electronically after you email rev-app@fintrac-canafe.gc.ca for a secure link. If a lawyer applies for you, include a letter of authorization. This is general information, and a lawyer can advise on your own case.</p>"""),
        ("expired", "Expiry and renewal", f"""          <p>Registration must be renewed every two years (section 11.19). <a href="{F_UPD}" rel="noopener">FINTRAC says</a> it's your responsibility to renew on time, and that most complete applications are processed within three months.</p>
          <p>Timing matters because of how the registry treats renewals. If you submit a renewal before the expiry date, you stay Registered until FINTRAC processes it, even if the expiry date passes. If you don't submit one before the expiry date, your registration is treated as Expired.</p>
          <p>Virtual currency dealers and foreign MSBs have a specific deadline for their first renewal under section 6.1 of the Registration Regulations. For a corporation, it's the last day of the month of the first anniversary of incorporation that falls after the second anniversary of initial registration. Check the expiry date on your registry listing rather than counting from memory.</p>"""),
        ("changes", "Changes and stopping services", f"""          <p>Tell FINTRAC about any change to your registration information, or newly obtained information that should have been in the application, within 30 days of becoming aware of it (subsection 11.13(1)). If you stop offering the services you're registered for, notify FINTRAC within 30 days using its cessation form (section 11.2). FINTRAC says failing to do either may lead to penalties or criminal charges.</p>"""),
        ("unregistered", "Operating without a valid registration", f"""          <p>Section 77.4 of the Act makes it an offence for a business that must register to knowingly engage in an activity it isn't registered for. As the Act reads today, the maximum is a fine of $2,500,000, up to two years less a day in prison, or both, on summary conviction, and a fine of $5,000,000, up to five years in prison, or both, on indictment. Officers and directors who directed, authorized or took part in an offence can also be found guilty (section 78).</p>
          <p>The same failures can be handled as administrative violations instead. Under the <a href="{MS_AMPR}" rel="noopener">penalty regulations</a>, failing to register, to report changes, to answer clarification requests, to renew or to notify cessation are all serious violations. For violations on or after March 26, 2026, a serious violation can carry up to $4,000,000. FINTRAC can't pursue both a penalty and a prosecution for the same act. Our guide to <a href="fintrac-penalties-amps.html">FINTRAC penalties</a> explains the process.</p>
          <p>There are practical effects too. FINTRAC notes that financial entities must make sure the foreign MSBs they open accounts for are registered with FINTRAC.</p>"""),
        ("reapply", "Applying again", f"""          <p>The registration sections of the Act don't set a waiting period before a new application. Any ineligibility has to be resolved first, such as an unpaid penalty. The application asks whether you've applied before, so be open about the earlier outcome and what has changed.</p>
          <p>Fresh criminal record checks will be needed, issued no more than six months before you apply. Answer every clarification request well within 30 days. Our <a href="msb-registration.html">MSB registration service</a> prepares and submits applications, and our <a href="how-to-register-msb-canada.html">registration guide</a> sets out each step. Some businesses buy one of the <a href="msb-for-sale.html">MSBs for sale</a> instead, which brings its own <a href="buying-an-msb-canada.html">due-diligence checks</a>. If the address on file is part of the problem, see our guide on <a href="virtual-office-msb-registration.html">virtual offices and MSB registration</a>.</p>"""),
    ],
    faqs=[("What happens if my MSB registration expires?", "If you didn't submit a renewal before the expiry date, the registry shows the business as Expired and it isn't registered. Providing money services while unregistered can lead to a penalty or prosecution."),
          ("Can I keep operating while my renewal is processed?", "Yes, if you submitted the renewal before the expiry date. FINTRAC says the business stays Registered until the renewal is processed."),
          ("How do I challenge a FINTRAC revocation?", "Apply in writing to FINTRAC's Director for a review within 30 days of receiving the decision. If you disagree with the Director's decision, you can appeal to the Federal Court within 30 days after it's served."),
          ("Can a business with a revoked registration apply again?", "The Act doesn't set a waiting period, but the reason for revocation must be resolved first. An ineligible applicant must be refused."),
          ("How do I check if an MSB is registered?", "Search FINTRAC's Money Services Business Registry by name or registration number and check the status and expiry date. FINTRAC says registration isn't an endorsement or a licence.")],
    sources=[("FINTRAC, Answer clarification requests, update, renew or cancel your registration", F_UPD), ("FINTRAC, Money Services Business Registry", F_MSB_REGISTRY),
             ("FINTRAC, Money services businesses with revoked registration", MS_REVOKED), ("FINTRAC, Who is not eligible to register", MS_NOELIG),
             ("FINTRAC, Reviews and appeals", MS_REVIEW), ("FINTRAC, Register your MSB or FMSB", F_REG),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Registration Regulations", MS_REGR),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Administrative Monetary Penalties Regulations", MS_AMPR)],
    related=["how-to-register-msb-canada.html", "fintrac-penalties-amps.html", "msb-registration-renewal-canada.html"],
)

# ------------------------------------------------------------------ 16. FINTRAC administrative monetary penalties
GUIDES["fintrac-penalties-amps.html"] = dict(
    checked="21 October 2026",
    title="FINTRAC Penalties (AMPs): How They Work in 2026 | AML Canada",
    desc="FINTRAC administrative monetary penalties explained: the amounts in force since March 26, 2026, violation classes, notices, appeals and public naming.",
    crumb="FINTRAC penalties (AMPs)",
    h1="FINTRAC administrative monetary penalties (AMPs) explained",
    lede="FINTRAC can impose administrative monetary penalties for breaches of the anti-money laundering law. Amendments in force since March 26, 2026 raised the maximum amounts up to 40 times and added compliance agreements and compliance orders.",
    label="Guide · FINTRAC",
    service="outsourced-compliance-officer.html",
    also=["effectiveness-reviews.html"],
    date="2026-10-21",
    takeaways=["For violations on or after March 26, 2026, the cap is $4 million per violation for a person and $20 million for an entity.",
               "Each violation is classed as minor, serious or very serious, and the class sets the range.",
               "You have 30 days to pay or make representations, and paying means accepting the violation.",
               "Imposed penalties are made public, and a compliance agreement now follows every prescribed violation."],
    sections=[
        ("what", "What an AMP is", f"""          <p>An administrative monetary penalty (AMP) is a civil penalty for not complying with the Proceeds of Crime (Money Laundering) and Terrorist Financing Act and its regulations. FINTRAC has been able to impose them since December 30, 2008. Under the <a href="{L_PCMLTFA}" rel="noopener">Act</a>, penalties are meant to encourage compliance rather than to punish (section 73.11). A violation isn't an offence (section 73.23), and due diligence is a defence (section 73.24).</p>
          <p>FINTRAC can also refer non-compliance to law enforcement as a criminal offence. It can't do both for the same act or omission (section 73.12). <a href="{F_AMP}" rel="noopener">FINTRAC's policy</a> says that after an assessment it may take no further action, follow up, issue a penalty, or disclose information to law enforcement.</p>"""),
        ("amounts", "Penalty amounts in force today", f"""          <p>The Strengthening Canada's Immigration System and Borders Act (Bill C-12) received Royal Assent on March 26, 2026. It amended the Act and the <a href="{MS_AMPR}" rel="noopener">Administrative Monetary Penalties Regulations</a> the same day. The new framework applies to violations committed on or after that day. Violations committed before it stay under the former rules, according to the Act's transitional provisions and <a href="{F_AMP_NEW}" rel="noopener">FINTRAC's notice on the changes</a>.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Class</th><th scope="col">Range per violation before March 26, 2026</th><th scope="col">Range per violation from March 26, 2026</th></tr></thead>
            <tbody>
              <tr><th scope="row">Minor</th><td>$1 to $1,000</td><td>$1 to $40,000</td></tr>
              <tr><th scope="row">Serious</th><td>$1 to $100,000</td><td>$1 to $4,000,000</td></tr>
              <tr><th scope="row">Very serious</th><td>$1 to $100,000 (person); $1 to $500,000 (entity)</td><td>$1 to $20,000,000, with a $4,000,000 cap for a person</td></tr>
            </tbody>
          </table></div>
          <p>Section 73.1 of the Act now caps each prescribed violation at $4,000,000 for a person and $20,000,000 for an entity. The total for all violations on one notice is capped at the greater of $4,000,000 or 3% of a person's gross global income, or the greater of $20,000,000 or 3% of an entity's gross global revenue. For an entity in an affiliated group, the group's revenue is used.</p>
          <p>FINTRAC says it scopes each examination so the review period falls entirely under one framework.</p>"""),
        ("classes", "Minor, serious and very serious", f"""          <p>The schedule to the penalty regulations classifies each violation. Some examples:</p>
          <ul>
            <li><strong>Very serious:</strong> failing to report a suspicious transaction; failing to comply with a ministerial directive; failing to keep a compliance program that is reasonably designed, risk-based and effective; and the compliance program elements in section 156 of the Regulations, such as the compliance officer, policies, risk assessment, training and the two-year review.</li>
            <li><strong>Serious:</strong> MSB registration failures, including not registering, not reporting changes, not answering clarification requests, not renewing and not notifying cessation.</li>
            <li><strong>Minor:</strong> most record keeping, client identification and threshold reporting items, and the travel rule obligations.</li>
          </ul>
          <p>Bill C-12 moved certain compliance program violations from serious to very serious, as <a href="{F_CHG}" rel="noopener">FINTRAC's changes page</a> notes. <a href="{MS_PEN}" rel="noopener">FINTRAC publishes harm done guides</a> for seven groups of violations: compliance program, threshold reports (large cash, electronic funds transfer and casino disbursement), suspicious transaction reports, know your client, record keeping, MSB registration, and other compliance measures.</p>"""),
        ("calculation", "How the amount is set", f"""          <p>Section 73.11 of the Act lists the criteria: the non-punitive purpose, the harm done by the violation, and, new since March 26, 2026, the ability of the person or entity to pay. The regulations add the history of compliance. If FINTRAC asks for information on your ability to pay, your later representations can generally rely only on what you gave before its deadline (section 73.111).</p>
          <p>FINTRAC's published policy works in two steps. First, it assesses harm: how far the violation interferes with the Act's objectives or FINTRAC's mandate, including resulting harm such as unreported transactions caused by a gap in procedures. For a complete failure to meet a requirement, the base penalty is typically the maximum for that violation. Second, it adjusts for compliance history and the non-punitive purpose. FINTRAC says it's updating this policy, with an updated approach to calculating penalties under the new framework.</p>"""),
        ("process", "From notice of violation to final decision", """          <ol>
            <li><strong>Notice of violation.</strong> It names the violations, the proposed penalty and how it was calculated. FINTRAC must start proceedings within two years after it becomes aware of the subject matter.</li>
            <li><strong>Pay, or make representations.</strong> You have 30 days after service, or a longer period FINTRAC specifies. Paying means you're deemed to have committed the violation, and proceedings end.</li>
            <li><strong>No response.</strong> You're deemed to have committed the violation, and FINTRAC imposes the proposed penalty.</li>
            <li><strong>Director's decision.</strong> If you make written representations, the Director decides on a balance of probabilities and may impose the proposed penalty, a lesser one or none.</li>
            <li><strong>Federal Court.</strong> For a serious or very serious violation, or a compliance order violation, you can appeal within 30 days after the decision is served. If no decision comes within 90 days after your representations are complete, you can appeal within the following 30 days.</li>
          </ol>
          <p>Decisions on minor violations can't be appealed, unless a series of minor violations on one notice counts as serious. The current regulations set that threshold at $400,000 in total. Penalties not paid on time accrue interest and are a debt to the Crown.</p>"""),
        ("agreements", "Compliance agreements and compliance orders", """          <p>After proceedings on a prescribed violation end, FINTRAC must require a compliance agreement (section 73.16). It sets out the measures you'll take and a deadline. FINTRAC can extend the deadline by up to one year if you're making substantial progress. If you don't sign within six months, you're deemed to have refused.</p>
          <p>If you refuse, or miss the deadline, the Director must make a compliance order and make it public (section 73.17). The order requires you to publish the measures you're taking. Breaching it is a compliance order violation, capped at the greater of $5,000,000 or 3% of gross global income for a person, and the greater of $30,000,000 or 3% of gross global revenue for an entity.</p>"""),
        ("public", "Public naming", f"""          <p>When a violation is deemed committed, or the Director decides one was committed, FINTRAC must publish the name of the person or entity, the nature of the violation and the penalty amount, and it may include its reasons (section 73.22). Notices stay on <a href="{F_AMP_LIST}" rel="noopener">FINTRAC's public notice page</a> for five years. For an MSB, an unpaid penalty also has a registration effect: 30 days after proceedings end, it makes the business ineligible to register, as our guide to <a href="msb-registration-refused-revoked.html">revoked registrations</a> explains.</p>"""),
        ("reduce", "Lowering your risk", """          <p>Most violations trace back to gaps an internal check would find. Test your program with a regular <a href="fintrac-effectiveness-review-checklist.html">effectiveness review</a>, fix late or missing reports before FINTRAC calls, and prepare as our <a href="fintrac-examination-preparation.html">examination guide</a> describes. An <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> can keep reporting and records current, and an external <a href="effectiveness-reviews.html">AML audit (effectiveness review)</a> gives an independent view. Payment businesses should also check their <a href="fintrac-travel-rule-ministerial-directives.html">travel rule and directive procedures</a>, since breaching a directive is very serious.</p>"""),
    ],
    faqs=[("What is the maximum FINTRAC penalty now?", "For violations on or after March 26, 2026, up to $4 million per violation for a person and $20 million for an entity. The total on one notice can reach the greater of those amounts or 3% of gross global income or revenue."),
          ("Does paying a FINTRAC penalty mean admitting the violation?", "Yes. Under the Act, paying the penalty in a notice of violation means you're deemed to have committed the violation, and the proceedings end."),
          ("Can I appeal a FINTRAC penalty?", "First make written representations to FINTRAC's Director within 30 days of the notice. You can then appeal the Director's decision to the Federal Court within 30 days for serious, very serious and compliance order violations."),
          ("Will FINTRAC publish my business's name?", "Yes, when a violation is deemed committed or the Director decides one was committed. FINTRAC publishes the name, the nature of the violation and the penalty, and notices stay online for five years."),
          ("Does FINTRAC consider whether a business can afford the penalty?", "Since March 26, 2026, the Act lists ability to pay as one of the criteria for setting the amount, along with the harm done and the purpose of encouraging compliance."),
          ("What is a FINTRAC compliance agreement?", "It's an agreement FINTRAC must require after proceedings on a prescribed violation end (PCMLTFA section 73.16). It sets out the measures your business will take and a deadline for taking them. FINTRAC can extend the deadline by up to one year if you're making substantial progress. If you don't sign within six months, or any longer period FINTRAC allows, you're deemed to have refused, and the Director must then make a compliance order and make it public.")],
    sources=[("FINTRAC, Administrative monetary penalties: changes following legislative amendments", F_AMP_NEW), ("FINTRAC, Administrative monetary penalties policy", F_AMP),
             ("FINTRAC, Penalties for non-compliance", MS_PEN), ("FINTRAC, Public notice of administrative monetary penalties", F_AMP_LIST),
             ("FINTRAC, Reviews and appeals", MS_REVIEW), ("FINTRAC, Modernization and upcoming changes", F_CHG),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Administrative Monetary Penalties Regulations", MS_AMPR)],
    related=["fintrac-examination-preparation.html", "fintrac-effectiveness-review-checklist.html", "msb-registration-refused-revoked.html"],
)

# ------------------------------------------------------------------ 17. travel rule and ministerial directives
GUIDES["fintrac-travel-rule-ministerial-directives.html"] = dict(
    checked="21 October 2026",
    title="Travel Rule Canada and FINTRAC Ministerial Directives | AML Canada",
    desc="The travel rule in Canada for funds and virtual currency transfers, what to do when information is missing, and the Russia, Iran and North Korea directives.",
    crumb="Travel rule and directives",
    h1="The travel rule and ministerial directives: what Canadian MSBs must do",
    lede="Canada's travel rule requires money services businesses to send originator and beneficiary information with funds and virtual currency transfers, and to check it arrives with transfers they receive. Ministerial directives add stricter measures for transactions connected to Russia, Iran and North Korea.",
    label="Guide · FINTRAC",
    service="compliance-programs.html",
    also=["outsourced-compliance-officer.html"],
    date="2026-10-21",
    takeaways=["Include names, addresses and account or reference numbers with transfers you send.",
               "Take reasonable measures to get missing information, then follow written risk-based procedures.",
               "Three ministerial directives are in force: Russia, Iran and North Korea (DPRK).",
               "Directive transactions are high risk at any amount, and Iran-connected transactions must all be reported."],
    sections=[
        ("what", "What the travel rule is", f"""          <p>The travel rule is the requirement to make sure specific information goes with an electronic funds transfer (EFT) or a virtual currency transfer. It comes from section 9.5 of the <a href="{L_PCMLTFA}" rel="noopener">Act</a> and sections 124 and 124.1 of the <a href="{L_PCMLTFR}" rel="noopener">Regulations</a>. <a href="{F_TRAVEL}" rel="noopener">FINTRAC's guidance</a> applies it to financial entities, money services businesses (MSBs), foreign MSBs and casinos.</p>
          <p>Information you receive under the travel rule can't be removed from a transfer. The travel rule isn't a separate record keeping requirement, though following it helps you meet your record keeping and reporting obligations. The EFTs covered are international EFTs, and EFTs within Canada sent as SWIFT MT-103 messages or their equivalent.</p>"""),
        ("eft", "Electronic funds transfers", f"""          <p>The rule applies to the EFTs you must keep a record of. For an MSB, section 36 of the Regulations requires records when it initiates an EFT of $1,000 or more, sends an international EFT of $1,000 or more initiated by someone else, or is the final recipient of an international EFT of $1,000 or more. <a href="{F_REC_MSB}" rel="noopener">FINTRAC's record keeping guidance</a> has the detail.</p>
          <p>When you initiate an EFT, include:</p>
          <ul>
            <li>the name, address and account number or other reference number, if any, of the person or entity who requested the transfer;</li>
            <li>the beneficiary's name and address; and</li>
            <li>if applicable, the beneficiary's account number or other reference number.</li>
          </ul>
          <p>When you receive an EFT, as an intermediary or as the final recipient, take reasonable measures to make sure that information is included. If you pass an EFT on, include the information you received or obtained.</p>"""),
        ("vc", "Virtual currency transfers", """          <p>MSBs keep records when they transfer $1,000 or more in virtual currency at a client's request, or receive $1,000 or more in virtual currency for remittance to a beneficiary. For those transfers, you must send the name, address and account or other reference number, if any, of both the person who requested the transfer and the beneficiary. For transfers you receive, take reasonable measures to make sure the same information is included. Crypto businesses can read this with our guide to <a href="crypto-registration-canada.html">crypto registration with FINTRAC</a>.</p>"""),
        ("missing", "When the information is missing", f"""          <p>If a transfer arrives without the required information, you must take reasonable measures to obtain it. FINTRAC describes reasonable measures as steps taken to achieve an outcome even if they don't achieve it, such as asking the client, searching open sources, retrieving information you already hold, or consulting commercially available information.</p>
          <p>You also need written, risk-based policies and procedures for what happens when those measures fail. FINTRAC says they must cover when you allow, suspend or reject the transfer, and what follow-up measures you take. Write the steps down in your procedures and keep a record of what you did for each case. If the circumstances give you reasonable grounds to suspect money laundering, terrorist financing or sanctions evasion, the usual <a href="{F_STR}" rel="noopener">suspicious transaction reporting</a> duty applies as well.</p>
          <p>Under the penalty regulations, the travel rule obligations are minor violations. For violations on or after March 26, 2026, a minor violation can carry up to $40,000 each. Our <a href="fintrac-penalties-amps.html">guide to FINTRAC penalties</a> explains the classes.</p>"""),
        ("directives", "What a ministerial directive is", f"""          <p>Part 1.1 of the Act, in force since June 19, 2014, lets the Minister of Finance issue directives requiring reporting entities to apply countermeasures to transactions coming from or going to designated foreign jurisdictions or entities. <a href="{F_DIR}" rel="noopener">FINTRAC's directives page</a> says FINTRAC informs reporting entities when one is issued, that each directive stays in force until revoked, suspended or amended, and that directives are reviewed at least every three years. Every MSB and foreign MSB must comply (section 11.43).</p>"""),
        ("in-force", "The three directives in force", f"""          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Directive</th><th scope="col">In force since</th><th scope="col">Latest change</th></tr></thead>
            <tbody>
              <tr><th scope="row"><a href="{MS_DIR_RUS}" rel="noopener">Russia</a></th><td>February 24, 2024</td><td>FINTRAC guidance updated March 22, 2025</td></tr>
              <tr><th scope="row"><a href="{MS_DIR_IRI}" rel="noopener">Iran</a></th><td>July 25, 2020</td><td>Directive amended February 15, 2024 and November 15, 2025; guidance updated June 23, 2026</td></tr>
              <tr><th scope="row"><a href="{MS_DIR_DPRK}" rel="noopener">North Korea (DPRK)</a></th><td>December 9, 2017</td><td>FINTRAC guidance updated March 22, 2025</td></tr>
            </tbody>
          </table></div>
          <p>For any transaction originating from or bound for one of these countries, whatever the amount, each directive requires you to:</p>
          <ul>
            <li>treat it as high risk;</li>
            <li>verify the identity of any person or entity requesting or benefiting from it;</li>
            <li>apply customer due diligence with particular attention to sanctions evasion risk, including the source of funds or virtual currency, the purpose of the transaction, and the beneficial ownership or control of any entity involved; and</li>
            <li>keep a record of it, even below the usual record keeping thresholds.</li>
          </ul>
          <p>The Iran and North Korea directives also require policies and procedures to assess the sanctions evasion risk associated with that country. The Iran directive goes further: every Iran-connected transaction must be reported to FINTRAC. Below-threshold EFTs and virtual currency receipts go on the usual EFT or large virtual currency transaction report, marked "IR2020" in the ministerial directive field. Transfers within Canada go on a suspicious transaction report, also marked "IR2020", with the suspicion and action taken sections left blank.</p>"""),
        ("connection", "Deciding whether a transaction is connected", """          <p>FINTRAC's guidance gives examples of a connection: an origin or destination address in the country, transactions involving the country's government representatives, and use of the Russian ruble or Iranian rial. For Iran, it also lists funds from the sale of an asset in Iran and online transactions traced to an IP address geolocated in Iran. A transfer routed through a third country is caught when details such as the account or third-party information point back to the country.</p>
          <p>A client's passport or nationality alone isn't a connection, and neither is a past history of sending funds there, if nothing else about the transaction points to the country.</p>"""),
        ("program", "Building it into your program", f"""          <p>Your policies and procedures should cover the travel rule and the ministerial directives, as <a href="{F_G4}" rel="noopener">FINTRAC's compliance program guidance</a> expects. They should also say how you learn of new directives and how you decide a transaction is connected. Your risk assessment should record your exposure to these countries. Failing to comply with a directive is a very serious violation, and knowingly contravening one can also be prosecuted under section 74 of the Act. FINTRAC also publishes advisories on countries identified by the Financial Action Task Force. The most recent on its <a href="{MS_NEWS}" rel="noopener">news page</a> is dated July 15, 2026.</p>
          <p>Our <a href="compliance-programs.html">14-document compliance program</a> includes a Travel Rule Policy and Procedure, and our guide to <a href="fintrac-compliance-program-requirements.html">compliance program requirements</a> covers the rest. An <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> can handle directive reviews and reporting. If you're still registering, check our guide on <a href="virtual-office-msb-registration.html">addresses and MSB registration</a> and what to do if a registration is <a href="msb-registration-refused-revoked.html">denied or revoked</a>.</p>"""),
    ],
    faqs=[("What is the travel rule in Canada?", "It requires financial entities, MSBs, foreign MSBs and casinos to include the requester's and beneficiary's names, addresses and account or reference numbers with electronic funds and virtual currency transfers, and to take reasonable measures to check that information arrives with transfers they receive."),
          ("Does the travel rule apply to crypto in Canada?", "Yes. MSBs and foreign MSBs must include travel rule information with virtual currency transfers they're required to keep records of, generally $1,000 or more, and take reasonable measures for transfers they receive."),
          ("What should I do if a transfer arrives without originator information?", "Take reasonable measures to obtain it, such as asking the client. If that fails, follow your written risk-based procedures on whether to allow, suspend or reject the transfer, and record your follow-up."),
          ("Which countries do FINTRAC ministerial directives cover?", "Three directives are in force: Russia (since February 24, 2024), Iran (since July 25, 2020, amended in 2024 and 2025) and North Korea (since December 9, 2017)."),
          ("Do MSBs have to report every transaction connected to Iran?", "Yes. Under the Iran directive, every transaction originating from or bound for Iran must be reported to FINTRAC, whatever the amount, using the report types FINTRAC's guidance sets out.")],
    sources=[("FINTRAC, Travel rule for electronic funds and virtual currency transfers", F_TRAVEL), ("FINTRAC, Ministerial directives and transaction restrictions", F_DIR),
             ("FINTRAC, Guidance on the Ministerial Directive on Russia", MS_DIR_RUS), ("FINTRAC, Guidance on the Ministerial Directive on Iran", MS_DIR_IRI),
             ("FINTRAC, Guidance on the Ministerial Directive on the DPRK", MS_DIR_DPRK), ("FINTRAC, Record keeping for MSBs", F_REC_MSB),
             ("FINTRAC, Compliance program requirements", F_G4), ("FINTRAC news", MS_NEWS),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations", L_PCMLTFR),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Administrative Monetary Penalties Regulations", MS_AMPR)],
    related=["fintrac-reporting-requirements.html", "crypto-registration-canada.html", "fintrac-compliance-program-requirements.html"],
)



# ------------------------------------------------------------------ apostille guides
# Official sources used by the apostille guides (checked 21 October 2026).
AG_GAC = "https://international.canada.ca/en/global-affairs/services/document-authentication"
AG_GAC_REQ = "https://international.canada.ca/en/global-affairs/services/document-authentication/requirements"
AG_GAC_FAQ = "https://international.canada.ca/en/global-affairs/services/document-authentication/faq"
AG_GAC_GLOSS = "https://international.canada.ca/en/global-affairs/services/document-authentication/glossary"
AG_GAC_UPD = "https://international.canada.ca/en/global-affairs/services/document-authentication/updates"
AG_GAC_PORTAL = "https://apostille-gac.powerappsportals.com/en/search-document/"
AG_HCCH = "https://www.hcch.net/en/instruments/conventions/status-table/?cid=41"
AG_ON = "https://www.ontario.ca/page/authenticate-document-use-outside-canada"
AG_ON_NOTARY = "https://www.ontario.ca/page/information-notaries-public-ontario"
AG_ON_FEES = "https://www.ontario.ca/page/cost-time-required-to-register-change-search-for-business-name-corporation-not-for-profit"
AG_BC_FEES = "https://www2.gov.bc.ca/gov/content/governments/government-id/guide-to-the-authentication-of-documents/fees"
AG_BC_REG = "https://www2.gov.bc.ca/gov/content/governments/government-id/guide-to-the-authentication-of-documents/process/registries-online-docs"
AG_AB = "https://www.alberta.ca/document-authentication-other-jurisdictions-countries"
AG_SK = "https://www.saskatchewan.ca/government/notarized-documents-legislation-maps/authenticating-notarized-documents"
AG_QC_ABOUT = "https://www.quebec.ca/en/justice-and-civil-status/services/apostille/about"
AG_QC_APPLY = "https://www.quebec.ca/en/justice-and-civil-status/services/apostille/applying"
AG_F_MSB_REGISTRY = "https://fintrac-canafe.canada.ca/msb-esm/reg-eng"
AG_B_REGISTRY = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/psp-registry/"

GUIDES["apostille-canada-guide.html"] = dict(
    checked="21 October 2026",
    modified="2026-11-28",
    title="How to Get an Apostille in Canada (2026 Guide) | AML Canada",
    desc="How to get an apostille in Canada: which authority issues it in each province, when to notarize first, translations, and official fees and processing times.",
    crumb="Apostille in Canada",
    h1="How to get an apostille in Canada (2026 guide)",
    lede="Since January 11, 2024, Canadian public documents going to Apostille Convention countries get an apostille. Who issues it depends on where the document was issued or notarized: Global Affairs Canada, or one of five provinces.",
    label="Guide · Apostille",
    service="apostille-notarization-canada.html",
    date="2026-10-21",
    takeaways=["The Apostille Convention has applied in Canada since January 11, 2024.",
               "Alberta, British Columbia, Ontario, Quebec and Saskatchewan apostille their own documents. Global Affairs Canada handles federal documents and the rest of Canada.",
               "A document notarized in Alberta, Ontario or Saskatchewan goes to that province, wherever it was issued.",
               "Global Affairs Canada charges no fee. Provincial fees run from CA$16 to CA$66.50 per document."],
    sections=[
        ("what", "What an apostille does", f"""          <p>An apostille is a certificate that confirms the signature and seal of a public official on a document are genuine. Countries that belong to the Apostille Convention accept it without any further step, according to the <a href="{AG_GAC_GLOSS}" rel="noopener">Global Affairs Canada glossary</a>. Before the Convention, a Canadian document usually had to be authenticated in Canada and then legalized by the destination country's embassy or consulate. The apostille replaces that chain with a single certificate.</p>
          <p>Canada acceded to the Convention on May 12, 2023, and it entered into force for Canada on January 11, 2024, according to the <a href="{AG_HCCH}" rel="noopener">Hague Conference status table</a>. An apostille doesn't validate what a document says. It confirms where the document came from.</p>"""),
        ("step-1", "Step 1: Confirm what the destination needs", f"""          <p>Whether you need an apostille is decided by the law of the country where the document will be used. Canadian law doesn't require it. <a href="{AG_GAC_FAQ}" rel="noopener">Global Affairs Canada</a> and Ontario's Official Documents Services both tell applicants to check with the receiving institution or the destination country's embassy or consulate first. Neither office can advise on what a foreign authority wants.</p>
          <p>Ask how recent the document must be, whether a certified copy is acceptable and whether any translation also needs an apostille. Quebec advises applicants to make sure the issue date meets the requesting entity's requirements and to use recent documents where possible.</p>"""),
        ("step-2", "Step 2: Find the right authority", f"""          <p>Canada has six competent authorities: the federal government and five provinces. The <a href="{AG_GAC_REQ}" rel="noopener">Global Affairs Canada requirements</a> split the work like this:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Where the document comes from</th><th scope="col">Who issues the apostille</th></tr></thead>
            <tbody>
              <tr><th scope="row">Government of Canada (federal documents)</th><td>Global Affairs Canada</td></tr>
              <tr><th scope="row">Manitoba, New Brunswick, Newfoundland and Labrador, Northwest Territories, Nova Scotia, Nunavut, Prince Edward Island, Yukon</th><td>Global Affairs Canada, for documents issued or notarized there</td></tr>
              <tr><th scope="row">Alberta, Ontario, Saskatchewan</th><td>The province, for documents issued there and for any document notarized there</td></tr>
              <tr><th scope="row">British Columbia, Quebec</th><td>The province, for documents issued there; a notarized document qualifies only if the original was issued in the province</td></tr>
            </tbody>
          </table></div>
          <p>Global Affairs Canada's online <a href="{AG_GAC_PORTAL}" rel="noopener">eligibility tool</a> tells you where to send a given document. Quebec says it doesn't apostille documents issued by a federal authority, a territory or another province. Global Affairs Canada also notes that some countries accept only its authentication, so confirm the destination accepts a provincial apostille.</p>
          <p>By province, our guides cover <a href="apostille-ontario.html">apostilles in Ontario</a>, <a href="apostille-quebec.html">Quebec</a>, <a href="apostille-alberta.html">Alberta</a> and <a href="apostille-british-columbia.html">British Columbia</a>.</p>"""),
        ("step-3", "Step 3: Notarize the document if needed", f"""          <p>Government-issued originals with an original signature or seal can often be apostilled directly. Private documents, and many business records, must be notarized first. Plain photocopies can't be authenticated, but Global Affairs Canada may accept a copy certified by a notary. It also says commissioners for oaths generally aren't authorized to certify copies.</p>
          <p>When a notary signs a document for authentication, <a href="{AG_GAC_REQ}" rel="noopener">Global Affairs Canada</a> expects the notary to:</p>
          <ul>
            <li>have a valid certificate of appointment;</li>
            <li>sign by hand in ink;</li>
            <li>apply a stamp or seal showing their full name and the province or territory of appointment;</li>
            <li>state the type of notarial act and the date;</li>
            <li>show when their appointment expires, if it does.</li>
          </ul>
          <p>Provincial rules add to this. In Ontario the notary must be physically present, and the <a href="{AG_ON_NOTARY}" rel="noopener">Ministry of the Attorney General</a> says documents notarized remotely won't be authenticated or apostilled. Ontario also needs the notary's full signature and seal on the same page. Alberta asks for corporate records and powers of attorney to be notarized by an Alberta notary. Quebec requires an official certificate from a lawyer or notary for private documents, with a signature authentication from the Barreau du Québec or the Chambre des notaires du Québec.</p>"""),
        ("step-4", "Step 4: Arrange translations", f"""          <p>Global Affairs Canada needs a certified translation for any content not in English or French, sent with the original. The translator must belong to a recognized provincial translation association, or a Canadian notary who speaks both languages must attest the translation. Ontario adds that a document in another language must be issued in Canada, notarized by an Ontario notary and accompanied by a translation.</p>"""),
        ("step-5", "Step 5: Submit, pay and wait", f"""          <p>Global Affairs Canada takes requests through its online portal. You then mail or courier the documents, or drop them at its distribution centre in Ottawa, which offers no in-person service. Include a prepaid return envelope or label if you want tracking. Ontario accepts mail-in requests at its Toronto office and in-person requests in Toronto, Ottawa, Sault Ste. Marie, Windsor and Thunder Bay. Alberta and British Columbia take documents by mail or courier, and Quebec by mail.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Authority</th><th scope="col">Fee</th><th scope="col">Published processing time</th></tr></thead>
            <tbody>
              <tr><th scope="row"><a href="{AG_GAC}" rel="noopener">Global Affairs Canada</a></th><td>Free</td><td>Processing requests received 25 business days earlier, plus mailing time; no expedited service</td></tr>
              <tr><th scope="row"><a href="{AG_ON}" rel="noopener">Ontario</a></th><td>CA$16 per notarized document; CA$32 per Ontario government document</td><td>Mail-in within 15 business days; in person about 30 minutes if complete</td></tr>
              <tr><th scope="row"><a href="{AG_BC_FEES}" rel="noopener">British Columbia</a></th><td>CA$20 per document</td><td>2 to 4 weeks, not including mail time</td></tr>
              <tr><th scope="row"><a href="{AG_AB}" rel="noopener">Alberta</a></th><td>CA$25 per document</td><td>At least 7 to 10 business days</td></tr>
              <tr><th scope="row"><a href="{AG_SK}" rel="noopener">Saskatchewan</a></th><td>CA$50 per certificate, signatory or package</td><td>Typically 4 to 7 business days, not including mail time</td></tr>
              <tr><th scope="row"><a href="{AG_QC_APPLY}" rel="noopener">Quebec</a></th><td>CA$66.50 per document</td><td>Varies with volume; on October 9, 2026 Quebec was processing requests received October 8</td></tr>
            </tbody>
          </table></div>
          <p>These are the figures each authority published when we checked on October 21, 2026. Global Affairs Canada also says you don't need to hire a third party to submit a request, and that processing times are the same either way.</p>"""),
        ("after", "After you receive the apostille", f"""          <p>Apostilles from Global Affairs Canada don't expire. Before January 11, 2024, Global Affairs Canada authenticated documents with a red stamp, and a red-stamped document can't be used in a Convention country. You need a new request with a clean version of the document. Global Affairs Canada's <a href="{AG_GAC_UPD}" rel="noopener">verification tool</a> lets a recipient check apostilles it issued and those issued by Alberta, Saskatchewan and British Columbia. Ontario runs its own validity check.</p>"""),
        ("non-convention", "Countries outside the Convention", f"""          <p>For a country that hasn't joined the Convention, the document may need legalization at that country's embassy, high commission or consulate after it's authenticated in Canada. Ontario issues a certificate of authentication for those countries. Alberta and Quebec issue an apostille either way, and both say legalization may still be needed. Global Affairs Canada can forward authenticated documents to an embassy or high commission in Ottawa on request.</p>
          <p>If your documents are corporate records for a foreign bank or regulator, our guide to <a href="apostille-corporate-documents-canada.html">apostilling Canadian corporate documents</a> covers which ones need notarizing. Our <a href="apostille-notarization-canada.html">apostille and notarization service</a> coordinates the process for corporate documents, with notarization by a licensed Ontario partner notary.</p>"""),
    ],
    faqs=[("Who issues apostilles in Canada?", "Global Affairs Canada issues them for federal documents and for documents from Manitoba, New Brunswick, Newfoundland and Labrador, Nova Scotia, Prince Edward Island and the three territories. Alberta, British Columbia, Ontario, Quebec and Saskatchewan issue them for their own documents."),
          ("How much does an apostille cost in Canada?", "Global Affairs Canada charges no fee. Ontario charges CA$16 per notarized document and CA$32 per Ontario government document, British Columbia CA$20, Alberta CA$25, Saskatchewan CA$50 per certificate, signatory or package, and Quebec CA$66.50 per document."),
          ("How long does an apostille take?", "It depends on the authority. On October 21, 2026, Global Affairs Canada was processing requests received 25 business days earlier, plus mailing time. Ontario processes mail-in requests within 15 business days."),
          ("Can I get an apostille on a photocopy?", "Not on a plain photocopy. Global Affairs Canada may authenticate a copy certified by a notary, depending on the document."),
          ("Does ServiceOntario do apostilles?", "Some locations do. Official Documents Services takes in-person requests at ServiceOntario Toronto College Park and at ServiceOntario centres in Ottawa, Sault Ste. Marie, Windsor and Thunder Bay. Mail-in requests go only to ODS in Toronto."),
          ("Can a notary give an apostille in Canada?", "No. A notary performs a notarial act, such as witnessing a signature or certifying a true copy. The apostille is a certificate from a government competent authority, Global Affairs Canada or one of five provinces, confirming the signature and seal already on the document."),
          ("Does an apostille work in every country?", "Only in countries that belong to the Apostille Convention. Other countries may require legalization at their embassy or consulate after the document is authenticated in Canada.")],
    sources=[("Global Affairs Canada, Authentication of documents", AG_GAC), ("Requirements", AG_GAC_REQ), ("Frequently asked questions", AG_GAC_FAQ),
             ("Glossary", AG_GAC_GLOSS), ("Notices and updates", AG_GAC_UPD), ("Document eligibility tool", AG_GAC_PORTAL),
             ("HCCH, Apostille Convention status table", AG_HCCH),
             ("Ontario, Authenticate a document for use outside Canada", AG_ON), ("Ontario, Information for notaries public", AG_ON_NOTARY),
             ("British Columbia, Document authentication fee", AG_BC_FEES), ("Alberta, Documents for other jurisdictions or countries", AG_AB),
             ("Saskatchewan, Authenticating notarized documents", AG_SK), ("Quebec, About apostille", AG_QC_ABOUT),
             ("Quebec, Applying for an apostille", AG_QC_APPLY)],
    related=["apostille-ontario.html", "apostille-vs-notarization-canada.html", "apostille-corporate-documents-canada.html", "apostille-quebec.html", "apostille-alberta.html", "apostille-british-columbia.html"],
)


GUIDES["apostille-corporate-documents-canada.html"] = dict(
    checked="21 October 2026",
    modified="2026-11-23",
    title="How to Apostille Canadian Corporate Documents for Banks | AML Canada",
    desc="Apostilling Canadian corporate documents for foreign banks and regulators: certificates, certified copies, minute book extracts, resolutions and registrations.",
    crumb="Apostille for corporate documents",
    h1="Apostilling Canadian corporate documents for foreign banks and regulators",
    lede="Foreign banks, payment partners and regulators often want Canadian corporate documents with an apostille. Some government certificates can go straight to the authority. Most corporate records must be notarized first.",
    label="Guide · Apostille",
    service="apostille-notarization-canada.html",
    also=["incorporation-canada.html"],
    date="2026-10-21",
    takeaways=["Get the receiving party's document list in writing before ordering anything.",
               "Global Affairs Canada says business and corporate records must be notarized, apart from Corporations Canada certificates of incorporation with an original signature or seal.",
               "Ontario apostilles business registry documents issued since 1991 without notarization.",
               "A copy notarized in Ontario goes to Ontario's Official Documents Services, even if the original is a federal document."],
    sections=[
        ("start", "Start with the receiving party's list", f"""          <p>Each bank, payment partner and regulator sets its own requirements, and the destination country's law decides whether an apostille is needed at all. Global Affairs Canada and Ontario both say they can't advise on what a foreign authority wants. Ask the receiving party to confirm in writing:</p>
          <ul>
            <li>which documents it needs, by name;</li>
            <li>how recent each must be;</li>
            <li>whether it accepts certified or notarized copies;</li>
            <li>whether translations must be apostilled as well;</li>
            <li>whether the country is a member of the Apostille Convention.</li>
          </ul>
          <p>Our general guide to <a href="apostille-canada-guide.html">getting an apostille in Canada</a> covers the steps, authorities and fees for any document.</p>"""),
        ("federal", "Federal corporations: Corporations Canada documents", f"""          <p>Documents issued by the Government of Canada go to Global Affairs Canada. Its <a href="{AG_GAC_PORTAL}" rel="noopener">document eligibility tool</a> treats corporate documents differently by type:</p>
          <ul>
            <li><strong>Certificate of incorporation.</strong> A Corporations Canada certificate with an original signature or seal doesn't need notarizing. One without an original signature or seal must be notarized.</li>
            <li><strong>Certificates of compliance, existence and amendment, and articles of incorporation.</strong> The tool says business or corporate records must be notarized.</li>
          </ul>
          <p>Where notarization is needed, the notary's province decides the route. <a href="{AG_GAC_REQ}" rel="noopener">Global Affairs Canada</a> says a document notarized in Alberta, Ontario or Saskatchewan goes to that province, wherever it was issued. A federal certificate copied and notarized by an Ontario notary is apostilled by Ontario's Official Documents Services, at CA$16 per notarized document.</p>"""),
        ("ontario", "Ontario corporations: Ontario Business Registry documents", f"""          <p>Ontario's <a href="{AG_ON}" rel="noopener">Official Documents Services</a> accepts business registry documents issued since 1991 by the Business and Personal Property Branch or the Ontario Business Registry without notarization. Ontario charges CA$32 to authenticate an Ontario government official document.</p>
          <p>The <a href="{AG_ON_FEES}" rel="noopener">Ontario Business Registry</a> sells a certificate of status online for CA$26, available immediately, and copies of filed documents for CA$3 each. Ontario's guidance says it checks signatures and seals against its records and needs a hard copy; it won't authenticate electronic copies. Confirm with the eligibility portal that the version you order qualifies.</p>"""),
        ("other-provinces", "Companies registered in other provinces", f"""          <p>British Columbia apostilles original documents from B.C. Registries and Online Services, such as a Notice of Articles, incorporation certificate, certificate of good standing and certified true copy. <a href="{AG_BC_REG}" rel="noopener">British Columbia</a> requires notarization if the document has no Registrar's signature, or has no raised seal and you can't provide the online receipt. Alberta asks for corporate records to be notarized by an Alberta notary before it issues an apostille. Quebec apostilles documents issued in Quebec, including authentic acts such as notarized documents.</p>"""),
        ("internal", "Minute book extracts, registers and resolutions", f"""          <p>Your company's own records, such as register extracts, minute book pages and director or shareholder resolutions, are private documents. Global Affairs Canada's tool says business or corporate records, including corporate bylaws, must be notarized. Corporate powers of attorney fall under private legal documents, which must also be notarized.</p>
          <p>Under Ontario's Notaries Act, a notary can witness and attest the signing of a document and certify a true copy, according to the <a href="{AG_ON_NOTARY}" rel="noopener">Ministry of the Attorney General</a>. The notary must be physically present, as remote notarization isn't permitted, and Ontario won't apostille a remotely notarized document. Ontario also needs the notary's signature and seal on the same page, and a name and seal that match its records.</p>"""),
        ("registration", "Evidence of FINTRAC or Bank of Canada registration", f"""          <p>Payment partners often ask an MSB or payment service provider to prove it is registered. FINTRAC's <a href="{AG_F_MSB_REGISTRY}" rel="noopener">Money Services Business Registry</a> is public and shows each business's registration number, status and dates. FINTRAC says it doesn't issue licences or certificates of registration. The Bank of Canada keeps a public <a href="{AG_B_REGISTRY}" rel="noopener">registry of payment service providers</a> and says it doesn't endorse or license them.</p>
          <p>Global Affairs Canada's tool says documents from a Government of Canada department or agency that aren't on its list must be notarized. Ask the receiving party what evidence it will accept before anything is prepared. Our guides to <a href="how-to-register-msb-canada.html">registering an MSB</a> and <a href="foreign-msb-registration-canada.html">foreign MSB registration</a> explain the registration itself.</p>"""),
        ("translation", "Translations", f"""          <p>Some countries want documents translated into their language. Depending on the recipient, you may need an apostille on the original only, or on both the original and the translation, as <a href="{AG_QC_ABOUT}" rel="noopener">Quebec</a> explains. Ask the receiving party which one it needs. For documents going into the Canadian process, Global Affairs Canada needs a certified translation of any content that isn't in English or French.</p>"""),
        ("summary", "Quick reference: where each document goes", f"""          <p>This table covers federal and Ontario corporations, and assumes any notarization is done by an Ontario notary, as with our partner notary. Fees are the government fees published on October 21, 2026.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Document</th><th scope="col">Notarize first?</th><th scope="col">Apostille from</th></tr></thead>
            <tbody>
              <tr><th scope="row">Corporations Canada certificate of incorporation with an original signature or seal</th><td>No</td><td>Global Affairs Canada, free</td></tr>
              <tr><th scope="row">Other Corporations Canada documents, such as certificates of compliance, existence or amendment, and articles</th><td>Yes</td><td>Ontario, CA$16 per notarized document</td></tr>
              <tr><th scope="row">Ontario Business Registry documents issued since 1991, such as a certificate of status</th><td>No</td><td>Ontario, CA$32 per document</td></tr>
              <tr><th scope="row">Minute book extracts, registers, resolutions and bylaws</th><td>Yes</td><td>Ontario, CA$16 per notarized document</td></tr>
              <tr><th scope="row">Corporate power of attorney</th><td>Yes</td><td>Ontario, CA$16 per notarized document</td></tr>
            </tbody>
          </table></div>
          <p>Global Affairs Canada sends documents notarized in Alberta, Ontario or Saskatchewan to that province, which is why a notarized federal document lands with Ontario in this table. Always run the specific document through the <a href="{AG_GAC_PORTAL}" rel="noopener">eligibility tool</a> or the province's guidance, because the version you hold matters.</p>"""),
        ("rejections", "Common reasons documents come back", f"""          <p>The authorities list these reasons on their official pages:</p>
          <ul>
            <li>a plain photocopy, with no original signature or seal;</li>
            <li>an electronic copy (Ontario needs a hard copy, and Global Affairs Canada needs paper);</li>
            <li>a document commissioned by a commissioner for taking affidavits, which Ontario won't authenticate;</li>
            <li>a document notarized remotely, in Ontario;</li>
            <li>a notary's signature and seal on different pages, or a seal that doesn't match the authority's records;</li>
            <li>glued or laminated documents, which Global Affairs Canada can't authenticate;</li>
            <li>a document sent to the wrong competent authority;</li>
            <li>a missing fee or incomplete request form.</li>
          </ul>
          <p>Our <a href="apostille-notarization-canada.html">apostille and notarization service</a> checks each corporate document against these rules before it is notarized by our licensed Ontario partner notary and submitted. If you're still setting up, start with <a href="incorporation-canada.html">company incorporation</a>.</p>"""),
    ],
    faqs=[("Can a certificate of status be apostilled without notarization?", "In Ontario, yes. Ontario's Official Documents Services accepts business registry documents issued since 1991 without notarization. Global Affairs Canada says federal certificates of compliance and existence must be notarized."),
          ("Do minute book extracts and resolutions need notarizing?", "Yes. Global Affairs Canada says business or corporate records must be notarized before authentication."),
          ("Does FINTRAC issue a registration certificate?", "No. FINTRAC says it doesn't issue licences or certificates of registration. Registration details appear in its public Money Services Business Registry."),
          ("Where does a notarized copy of a federal certificate go?", "If an Ontario notary notarized it, to Ontario's Official Documents Services. Global Affairs Canada says documents notarized in Alberta, Ontario or Saskatchewan go to that province."),
          ("Can corporate documents be notarized remotely in Ontario?", "No. Ontario's Notaries Act doesn't permit remote notarization, and Ontario won't apostille documents notarized remotely.")],
    sources=[("Global Affairs Canada, Requirements", AG_GAC_REQ), ("Document eligibility tool", AG_GAC_PORTAL), ("Frequently asked questions", AG_GAC_FAQ),
             ("Ontario, Authenticate a document for use outside Canada", AG_ON), ("Ontario, Information for notaries public", AG_ON_NOTARY),
             ("Ontario Business Registry fees", AG_ON_FEES), ("British Columbia, Registries documents", AG_BC_REG),
             ("Alberta, Documents for other jurisdictions or countries", AG_AB), ("Quebec, About apostille", AG_QC_ABOUT),
             ("FINTRAC, Money Services Business Registry", AG_F_MSB_REGISTRY), ("Bank of Canada, Registry of PSPs", AG_B_REGISTRY)],
    related=["apostille-canada-guide.html", "certified-true-copy-canada.html", "apostille-ontario.html"],
)


# ------------------------------------------------------------------ RPAA guides set (checked 21 October 2026)
# Official sources used only by these four guides. Prefix RP_ avoids clashes with names above.
RP_ACT = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
RP_REGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"
RP_PCMLTFA = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/FullText.html"
RP_AMP = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-292/FullText.html"
RP_CRIT = "https://www.bankofcanada.ca/2026/12/criteria-for-registering-payment-service-providers/"
RP_FAQ = "https://www.bankofcanada.ca/2026/11/frequently-asked-questions-about-retail-payments-supervision/"
RP_FW = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/supervisory-framework/"
RP_FEE = "https://www.bankofcanada.ca/2024/10/registration-application-fee/"
RP_REFUSE = "https://www.bankofcanada.ca/2025/08/refusal-or-revocation-of-registration-under-the-rpaa/"
RP_REG_GUIDE = ("https://www.bankofcanada.ca/wp-content/uploads/2024/01/"
                "How-to-complete-a-registration-application-a-step-by-step-guide.pdf")
RP_MKT = "https://www.bankofcanada.ca/2025/12/supervisory-policy-for-online-marketplaces/"
RP_CS_GATEWAY = "https://www.bankofcanada.ca/2024/08/case-scenarios-about-e-commerce-web-building-tools-and-payment-gateways/"
RP_CS_REMIT = "https://www.bankofcanada.ca/2024/08/case-scenarios-about-remittance-service-providers/"
RP_CS_CRYPTO = "https://www.bankofcanada.ca/2024/10/case-scenarios-about-providers-of-services-backed-by-cryptocurrencies/"
RP_CS_MERCHANT = "https://www.bankofcanada.ca/2023/12/case-scenarios-about-merchants-and-the-incidental-payment-function/"
RP_CS_AGENTS = "https://www.bankofcanada.ca/2023/12/case-scenarios-about-agents-and-mandataries/"
RP_CS_GEO = "https://www.bankofcanada.ca/2023/12/case-scenarios-about-geographic-scope/"
RP_REMIND = "https://www.bankofcanada.ca/2026/06/reminder-psp-reporting-obligations-under-rpaa/"
RP_AR = "https://www.bankofcanada.ca/2024/10/annual-reporting/"
RP_AR_GUIDE = ("https://www.bankofcanada.ca/wp-content/uploads/2026/01/"
               "How-to-complete-an-annual-report-A-step-by-step-guide.pdf")
RP_CHG = "https://www.bankofcanada.ca/2026/06/reporting-changes-to-registration-information/"
RP_NOV = "https://www.bankofcanada.ca/2026/06/bank-canada-begin-publishing-notices-violation-payment-service-providers/"
RP_INC = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/Incident-notification.pdf"
RP_INC_GUIDE = "https://www.bankofcanada.ca/wp-content/uploads/2025/05/how-complete-incident-step-by-step-guide.pdf"


# ------------------------------------------------------------------ RPAA 1. who must register as a PSP
GUIDES["who-must-register-psp-rpaa.html"] = dict(
    modified="2026-12-05",
    checked="5 December 2026",
    title="Who Must Register as a PSP Under the RPAA? | AML Canada",
    desc="Who must register as a payment service provider under the RPAA: the Bank of Canada's four-part test, the incidental test, exclusions and examples.",
    crumb="Who must register as a PSP",
    h1="Who must register as a PSP under the RPAA?",
    lede="You must register with the Bank of Canada if you perform a payment function as a business in its own right, for electronic transfers in Canadian or foreign currency, with a link to Canada, and no exclusion applies. This guide shows how the Bank applies each part of that test to real business models.",
    label="Guide · RPAA",
    service="rpaa-registration.html",
    date="2026-10-21",
    takeaways=["Register if you perform a payment function as a distinct business, for fiat transfers, with a link to Canada, and no exclusion applies.",
               "You can be a PSP without holding funds. Storing a customer's details for future transfers can be enough.",
               "Payments are incidental only when they exist to support another business. Separate fees, user expectations and payment marketing point the other way.",
               "Agents of a registered PSP are covered by it. Third-party providers and agents of excluded banks are not."],
    sections=[
        ("test", "The four-part test", f"""          <p>The Bank of Canada's supervisory policy, <a href="{RP_CRIT}" rel="noopener">Criteria for registering payment service providers</a> (last updated December 2, 2026), sets out a four-part test. You must register if all four parts are true:</p>
          <ol>
            <li>You perform at least one of the six payment functions as a service or business activity that isn't incidental to another service or business activity. That makes you a payment service provider (PSP).</li>
            <li>The payment function relates to an electronic funds transfer (EFT) in Canadian dollars, a foreign currency or a unit that meets prescribed criteria. That makes it a retail payment activity. Cash isn't an EFT.</li>
            <li>You have a place of business in Canada, or you direct retail payment activities at people or entities in Canada and perform them for end users here.</li>
            <li>Neither you nor the activity is excluded.</li>
          </ol>
          <p>Registration must be in place before you perform any retail payment activities (<a href="{RP_ACT}" rel="noopener">RPAA</a> section 23). The Bank's <a href="{RP_FAQ}" rel="noopener">FAQ</a> says every PSP in scope must register for itself, regardless of size or revenue.</p>"""),
        ("functions", "How the Bank reads the six payment functions", f"""          <p>Section 2 of the Act lists the payment functions. The Bank's policy explains how it reads each one, and some reach further than businesses expect:</p>
          <ul>
            <li><strong>Providing or maintaining an account.</strong> Storing personal or financial information about an identifiable end user for future EFTs counts. You don't need to hold any funds. Collecting data for a single transaction usually doesn't count.</li>
            <li><strong>Holding funds.</strong> Funds are held when they're at rest, available for later withdrawal or transfer, and owed to the end user. Funds in transit aren't held. If you do hold funds, our <a href="rpaa-safeguarding-end-user-funds.html">safeguarding guide</a> explains what follows.</li>
            <li><strong>Initiating an EFT.</strong> You initiate a transfer when you create the first payment instruction by capturing and packaging the payer's or payee's data. This covers push and pull payments.</li>
            <li><strong>Authorizing or transmitting instructions.</strong> This includes enabling consent, confirming funds are available, and providing the platforms or interfaces that carry payment instructions.</li>
            <li><strong>Clearing or settlement.</strong> Clearing includes netting and calculating positions before settlement. Settlement includes posting debits and credits. Software used only for a merchant's accounting or reporting usually doesn't count.</li>
            <li><strong>Transmitting or maintaining a tokenized instrument or private key.</strong> This function came into force on 1 December 2026. You perform it if you send, receive, store or otherwise facilitate the use of an end user's payment credentials in an encrypted or tokenized format, or transmit or maintain an end user's private key. The Bank says it may address private keys in future guidance. Our <a href="rpaa-digital-wallet-payment-function-in-force.html">post on the change</a> has the Bank's assessment questions.</li>
          </ul>
          <p>An end user is the payer or payee, who may not be your direct customer when several PSPs are involved.</p>"""),
        ("incidental", "The incidental test", f"""          <p>A business that performs payment functions only to support another business isn't a PSP. The Act builds this into the PSP definition, and section 3 of the <a href="{RP_REGS}" rel="noopener">Retail Payment Activities Regulations</a> excludes an incidental retail payment activity unless the other business itself consists of performing a payment function.</p>
          <p>The Bank's policy says payment functions may be incidental if they exist only to support your non-payment services or improve the customer's experience of them. You're more likely to be a PSP if payments are a distinct business, especially when you facilitate payments between other buyers and sellers. The Bank weighs three indicators:</p>
          <ul>
            <li>revenue or commercial advantage, including indirect benefits such as data that could later be monetized;</li>
            <li>whether end users reasonably expect to receive a payment service;</li>
            <li>marketing and branding that promote payments.</li>
          </ul>
          <p>The Bank's <a href="{RP_CS_MERCHANT}" rel="noopener">merchant scenarios</a> show where the line falls. An online boot retailer that stores a customer's name and address to speed up checkout maintains an account, but the function is incidental and it doesn't register. If the same retailer lets unaffiliated merchants accept payments through its app for a fee on each transaction, payments become a business line of their own and the retailer must register. The Bank expects businesses to reassess as they change.</p>"""),
        ("models", "How the test applies to common business models", f"""          <p>The Bank's fictional case scenarios are illustrative and aren't legal advice, but they show how it reasons. A selection:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Business model</th><th scope="col">Bank's conclusion</th><th scope="col">Why</th></tr></thead>
            <tbody>
              <tr><th scope="row">Payment gateway that captures card data and relays it to a processor, for a fee per transaction</th><td>PSP</td><td>It initiates EFTs and transmits instructions. Handling funds isn't required (<a href="{RP_CS_GATEWAY}" rel="noopener">gateway scenarios</a>)</td></tr>
              <tr><th scope="row">Website builder whose checkout redirects to another provider's page</th><td>Not a PSP</td><td>No payment function. Adding its own paid gateway would make it a PSP</td></tr>
              <tr><th scope="row">Money transfer operator that sends funds abroad straight away</th><td>PSP</td><td>It stores customer data, initiates EFTs and transmits instructions (<a href="{RP_CS_REMIT}" rel="noopener">remittance scenarios</a>)</td></tr>
              <tr><th scope="row">Remittance firm that also offers a multi-currency wallet</th><td>PSP</td><td>It also holds funds, so the safeguarding rules apply</td></tr>
              <tr><th scope="row">Online marketplace that receives sale proceeds in an account it owns or controls</th><td>PSP</td><td>Even if another PSP handles part of the process. If funds never pass through its account, it generally isn't a PSP (<a href="{RP_MKT}" rel="noopener">marketplace policy</a>)</td></tr>
              <tr><th scope="row">Exchange dealing only in cryptocurrency</th><td>Not a PSP</td><td>No transfer in Canadian or foreign currency takes place (<a href="{RP_CS_CRYPTO}" rel="noopener">crypto scenarios</a>)</td></tr>
              <tr><th scope="row">Crypto exchange that also holds fiat for trading and is subject to securities law</th><td>Doesn't need to register</td><td>Payments are incidental to trading, and the securities exclusions apply</td></tr>
              <tr><th scope="row">Crypto-backed prepaid card that earns interchange fees</th><td>PSP</td><td>The card is a separate revenue stream</td></tr>
              <tr><th scope="row">Counter that exchanges currency for cash only</th><td>Not a PSP</td><td>No EFT is involved</td></tr>
            </tbody>
          </table></div>"""),
        ("foreign", "Place of business and foreign PSPs", f"""          <p>The Bank treats you as having a place of business in Canada if you have a physical location here, including a home office, are incorporated here, or have employees, agents or mandataries here.</p>
          <p>A PSP with no place of business in Canada is still covered if it performs retail payment activities for end users in Canada and directs those activities at Canada (RPAA section 5). To locate end users, the Bank looks at factors such as IP address, shipping or service address and whether the product is localized for Canada. Signs of directing activities at Canada include marketing aimed at Canadians, a .ca domain, offering Canadian dollars or Canadian support, and a target market largely in Canada.</p>
          <p>Marketing only to test demand doesn't trigger registration, but serving end users here does. In the Bank's <a href="{RP_CS_GEO}" rel="noopener">geographic scope scenarios</a>, a foreign payment app that reaches Canadian merchants through an agreement with a Canadian PSP must register, and a foreign app's Canadian subsidiary registers in its own right. A foreign applicant also names an agent or mandatary in Canada authorized to accept notices and orders for it (RPAA paragraph 29(1)(o)).</p>"""),
        ("exclusions", "Exclusions: the details that decide close cases", """          <p>Our <a href="rpaa-registration-guide.html">RPAA overview</a> lists the exclusions in sections 6 to 10 of the Act. These points from the Bank's policy settle most close cases:</p>
          <ul>
            <li><strong>Affiliates of excluded institutions.</strong> Banks, credit unions, insurers and other institutions listed in section 9 are outside the Act. Their affiliates must register unless OSFI or the provincial regulator supervises them on a consolidated basis.</li>
            <li><strong>Merchant instruments.</strong> Instruments usable only at the issuing merchant or within a specific group of merchants are excluded. Wide-use instruments may not be.</li>
            <li><strong>Securities transactions.</strong> Payments that give effect to securities transactions are excluded only when performed by an entity regulated, or exempted from regulation, under Canadian securities law. Its other payments may still be in scope.</li>
            <li><strong>Designated systems.</strong> Payment functions performed using a system designated under the Payment Clearing and Settlement Act are excluded (section 7). Functions you perform outside the system are not.</li>
            <li><strong>Internal transactions.</strong> Transfers between affiliated entities are excluded only when no other PSP is involved (section 8). Payments to unaffiliated customers don't qualify, even if they move through an internal ledger.</li>
          </ul>"""),
        ("agents", "Agents, mandataries and third-party providers", f"""          <p>Section 10 takes an agent or mandatary of a registered PSP outside the Act while it acts within its authority and appears on the list of agents the PSP gave the Bank. The PSP keeps that list up to date and is liable for violations committed by its employees, agents, mandataries and third-party service providers within the scope of their role (section 87).</p>
          <p>The Bank's <a href="{RP_CS_AGENTS}" rel="noopener">agent scenarios</a> draw three lines. A retailer that pays out cash only on behalf of a registered remittance company doesn't register. An agent that also offers payment services to its own customers must register for those services. An agent acting for a bank, which is excluded rather than registered, may have to register itself.</p>
          <p>Third-party service providers, which supply a PSP with a payment-related service under contract, aren't excluded. The PSP discloses them and stays responsible for them. Each affiliated PSP in a group also registers separately, even when its parent is registered.</p>"""),
        ("next", "Before you apply", f"""          <p>Run the four parts for each product line and keep a written record. The Bank's <a href="{RP_REFUSE}" rel="noopener">refusal policy</a> lists, among its grounds, that the RPAA doesn't apply to the applicant. Many businesses that register with the Bank also need FINTRAC registration. Our guide to <a href="rpaa-vs-fintrac-msb-registration.html">RPAA vs FINTRAC MSB registration</a> explains how the two fit together, and our <a href="rpaa-registration.html">RPAA registration service</a> starts with this scoping work before preparing the application.</p>"""),
    ],
    faqs=[("Do I need to register with the Bank of Canada if I don't hold customer funds?", "Possibly. Holding funds is only one of the six payment functions. A payment gateway that captures card data and relays it to a processor is a PSP in the Bank's own example, even though it never handles funds."),
          ("Do crypto exchanges need to register under the RPAA?", "It depends on the model. In the Bank's examples, an exchange dealing only in cryptocurrency doesn't register, and neither does one whose fiat functions are incidental to trading and covered by the securities exclusions. A crypto-backed prepaid card that earns interchange fees is a PSP."),
          ("Does an online marketplace need to register as a PSP?", "Under the Bank's December 2025 policy, a marketplace that receives sale proceeds in an account it owns or controls is a PSP, even if it uses another PSP for part of the process. A marketplace whose funds never pass through its own account generally isn't."),
          ("Do foreign payment companies have to register with the Bank of Canada?", "Yes, if they perform retail payment activities for end users in Canada and direct those activities at Canada. Marketing only to test demand doesn't trigger registration, but serving Canadian end users does."),
          ("Is there a minimum size or revenue for RPAA registration?", "No. The Bank's FAQ says every PSP in scope must register for itself, regardless of size and whether or not the business generates revenue.")],
    sources=[("Bank of Canada, Criteria for registering payment service providers", RP_CRIT), ("Bank of Canada, Supervisory policy for online marketplaces", RP_MKT),
             ("Case scenarios: e-commerce web building tools and payment gateways", RP_CS_GATEWAY), ("Case scenarios: remittance service providers", RP_CS_REMIT),
             ("Case scenarios: services backed by cryptocurrencies", RP_CS_CRYPTO), ("Case scenarios: merchants and the incidental payment function", RP_CS_MERCHANT),
             ("Case scenarios: agents and mandataries", RP_CS_AGENTS), ("Case scenarios: geographic scope", RP_CS_GEO),
             ("Refusal or revocation of registration under the RPAA", RP_REFUSE), ("Retail payments supervision FAQ", RP_FAQ),
             ("Retail Payment Activities Act", RP_ACT), ("Retail Payment Activities Regulations", RP_REGS)],
    related=["rpaa-registration-guide.html", "rpaa-vs-fintrac-msb-registration.html", "psp-licence-canada.html"],
)

# ------------------------------------------------------------------ RPAA 2. annual report
GUIDES["rpaa-annual-report.html"] = dict(
    checked="21 October 2026",
    title="RPAA Annual Report for PSPs: Deadline and Contents | AML Canada",
    desc="The RPAA annual report explained: the March 31 deadline, reporting period, what the Bank of Canada asks for, filing in PSP Connect and late-filing penalties.",
    crumb="RPAA annual report",
    h1="The RPAA annual report for payment service providers",
    lede="Every payment service provider that performs retail payment activities in a calendar year must file an annual report with the Bank of Canada by March 31 of the following year. It covers your risk management and incident response framework, safeguarding, activity metrics and financial results.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    date="2026-10-21",
    takeaways=["File the report in PSP Connect by March 31 for the previous calendar year.",
               "Financial metrics use your most recent financial year-end. Everything else uses the calendar year.",
               "The form asks for monthly figures on held funds and transfers, so collect them as the year goes.",
               "A late report costs $500 a day for up to 30 days, then $15,000 to $1,000,000."],
    sections=[
        ("who-when", "Who files, and when", f"""          <p>Section 21 of the <a href="{RP_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA) requires a payment service provider (PSP) that performs retail payment activities to submit an annual report to the Bank of Canada. Under section 18 of the <a href="{RP_REGS}" rel="noopener">Retail Payment Activities Regulations</a>, a PSP that performs retail payment activities in a calendar year must submit the report for that year no later than March 31 of the following year. The report for 2026 is due by March 31, 2027.</p>
          <p>The Bank's <a href="{RP_FAQ}" rel="noopener">FAQ</a> says the first annual report covered 2025. The Bank makes the form available in PSP Connect ahead of the deadline and, according to its <a href="{RP_AR_GUIDE}" rel="noopener">step-by-step guide</a>, notifies PSPs when it's ready to complete. If you aren't yet sure whether you're a PSP at all, start with <a href="who-must-register-psp-rpaa.html">who must register under the RPAA</a>.</p>"""),
        ("period", "The reporting period", f"""          <p>The reporting year is the calendar year (subsection 19(5) of the regulations). Financial metrics are the exception. The Bank's <a href="{RP_AR}" rel="noopener">annual reporting policy</a> says you give your most recent figures based on your financial year-end. The guide's example: if your year ends on June 30, you report financial metrics as at June 30, 2026 in the 2026 report, due by March 31, 2027.</p>
          <p>Financial metrics are reported in Canadian dollars. If your statements are in another currency, you calculate the Canadian dollar equivalent. You may report unaudited figures if the audit for the year won't be finished before the deadline, or if you don't prepare audited statements for any other purpose.</p>"""),
        ("contents", "What the report contains", f"""          <p>Section 19 of the regulations lists the information. In summary:</p>
          <ul>
            <li><strong>Risk management and incident response framework.</strong> Changes made during the year and plans for maintaining the framework; its objectives, reliability targets and indicators; your operational risks and their causes; how you classified assets and business processes; the controls in place; the resources and roles assigned; how approvals were obtained; training; the reviews, testing and independent reviews carried out; and a description of any incidents.</li>
            <li><strong>Safeguarding, if you hold end-user funds.</strong> Who provides your safeguarding account and who regulates them; any other PSP through which you use an account; any insurer or guarantor and the terms of cover; how you safeguard funds; your safeguarding framework; each shortfall found during the year with its root cause and the measures taken; and any independent review. Our <a href="rpaa-safeguarding-end-user-funds.html">safeguarding guide</a> covers these requirements.</li>
            <li><strong>Size and connections.</strong> The maximum value of end-user funds held at any time; for each month, the average end-of-day value of funds held and the number and value of transfers, broken down by currency and for end users in Canada; the number of end users; and the number of other PSPs you served. A PSP without a place of business in Canada reports the Canadian figures.</li>
            <li><strong>Other information.</strong> Significant changes made, activities started or stopped, changes in your use of third-party providers and agents, your record-keeping practices, and financial metrics including revenues, gross and operating profit or loss, assets, liabilities and equity.</li>
          </ul>
          <p>The current form starts by asking you to confirm or update your registration information. It then has six sections: operational risk and incident management, safeguarding, significant changes and incidents, ubiquity and interconnectedness, financial information, and record-keeping. In the incident section you count every incident in the year by type, including those that weren't material enough to report under section 18.</p>"""),
        ("filing", "How it's filed", f"""          <p>You file through PSP Connect, under Reporting, then Annual Reporting. You can save your progress and return later, and the Bank sends a confirmation of receipt once you submit. Its policy says the form may change from year to year, with instructions when the questions change, and the Bank may ask for more information after it reviews your answers. Section 61 of the Act prohibits giving the Bank false or misleading information, and that includes the annual report.</p>"""),
        ("late", "Late or missing reports", f"""          <p>Missing the deadline is a violation. For a violation of section 21, the regulations (section 48) set the penalty at $500 for each day it continues, for up to 30 days. After 30 days the range is $15,000 to $1,000,000. The Bank's <a href="{RP_REMIND}" rel="noopener">June 2026 reminder</a> says PSPs that don't meet reporting requirements may face enforcement action. On June 12, 2026, the Bank <a href="{RP_NOV}" rel="noopener">announced</a> it would start publishing notices of violation and noting them on the PSP's entry in its public registry.</p>"""),
        ("other-reports", "Other reports during the year", f"""          <p>The annual report sits alongside event-driven filings, all made through PSP Connect:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Report</th><th scope="col">When it's needed</th><th scope="col">Timing</th></tr></thead>
            <tbody>
              <tr><th scope="row">Incident notice</th><td>An incident with a material impact on an end user, another PSP or a designated clearing house (RPAA s.18)</td><td>Without delay, and no later than 48 hours after you determine it's material</td></tr>
              <tr><th scope="row">Significant change or new activity</th><td>A change that could reasonably be expected to have a material impact on operational risks or safeguarding, or a new retail payment activity (RPAA s.22)</td><td>At least five business days before</td></tr>
              <tr><th scope="row">Change to registration information</th><td>Changes such as your name, address, structure, agents or third-party providers (RPAA s.59)</td><td>Within 30 days after the change</td></tr>
              <tr><th scope="row">Change to prescribed information</th><td>Information used for the national security review, such as directors and major shareholders (RPAA s.60)</td><td>As soon as feasible, and some changes 30 or 60 days before they take effect</td></tr>
              <tr><th scope="row">Acquisition of control</th><td>Someone plans to acquire control of the PSP (RPAA s.24)</td><td>A new application, and registration under it, before the acquisition</td></tr>
            </tbody>
          </table></div>
          <p>One change can trigger more than one filing. The Bank's policy on <a href="{RP_CHG}" rel="noopener">reporting changes to registration information</a> gives the example of a PSP that starts holding end-user funds and engages a new third-party provider: it files a significant change notice and a change of registration information. Our guide to <a href="rpaa-incident-reporting.html">RPAA incident reporting</a> covers incident notices in detail.</p>"""),
        ("prepare", "Preparing through the year", f"""          <p>Most of the work is collecting information you already produce, in the form the Bank asks for. A few habits make March easier:</p>
          <ul>
            <li>Record held funds and transfer volumes and values each month, split by currency and between end users in Canada and elsewhere.</li>
            <li>Log every incident, material or not, with its type.</li>
            <li>Keep a shortfall log if you hold end-user funds, with the root cause and fix for each one.</li>
            <li>Date your framework approvals. The regulations require your senior officer and board, if you have one, to approve the risk management and incident response framework at least once a year (section 5).</li>
            <li>Keep the record of each review and test. The regulations also require records sufficient to show you comply (section 40).</li>
          </ul>
          <p>Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> includes a framework for the annual report and change notices, and outsourced compliance officer hours can cover preparing the report itself.</p>"""),
    ],
    faqs=[("When is the RPAA annual report due?", "By March 31 of the year after the reporting year. The report for 2026 is due by March 31, 2027."),
          ("What period does the RPAA annual report cover?", "The previous calendar year. Financial metrics are the exception: you report them as at your most recent financial year-end."),
          ("Do I have to file if I don't hold end-user funds?", "Yes, if you performed retail payment activities during the year. The safeguarding information applies only to PSPs that hold end-user funds."),
          ("What happens if a PSP files its annual report late?", "It's a violation. The penalty is $500 a day for up to 30 days, then $15,000 to $1,000,000, and the Bank has said it will publish notices of violation."),
          ("Do the financial figures have to be audited?", "No, not in every case. You may report unaudited figures if your audit won't be finished before the deadline or if you don't prepare audited statements for any other purpose.")],
    sources=[("Retail Payment Activities Act", RP_ACT), ("Retail Payment Activities Regulations", RP_REGS),
             ("Bank of Canada, Annual reporting (supervisory policy)", RP_AR), ("Bank of Canada, How to complete an annual report: A step-by-step guide", RP_AR_GUIDE),
             ("Bank of Canada, Reminder: PSP reporting obligations under the RPAA", RP_REMIND), ("Bank of Canada, Reporting changes to registration information", RP_CHG),
             ("Bank of Canada, Publishing notices of violation", RP_NOV), ("Retail payments supervision FAQ", RP_FAQ)],
    related=["rpaa-incident-reporting.html", "rpaa-safeguarding-end-user-funds.html", "rpaa-registration-guide.html"],
)

# ------------------------------------------------------------------ RPAA 3. RPAA vs FINTRAC MSB registration
GUIDES["rpaa-vs-fintrac-msb-registration.html"] = dict(
    checked="21 October 2026",
    title="RPAA vs FINTRAC MSB Registration: Do You Need Both? | AML Canada",
    desc="RPAA vs FINTRAC MSB registration compared: regulators, who must register, obligations and penalties, which business models need both, and the order to apply in.",
    crumb="RPAA vs FINTRAC",
    h1="RPAA vs FINTRAC MSB registration: do you need both?",
    lede="Payment service providers register with the Bank of Canada under the RPAA. Money services businesses register with FINTRAC under the PCMLTFA. Many payment businesses are both, and the two registrations are linked: the Bank shares your application with FINTRAC and can refuse it based on what FINTRAC reports.",
    label="Guide · RPAA",
    service="rpaa-registration.html",
    also=["msb-registration.html"],
    date="2026-10-21",
    takeaways=["The RPAA deals with operational risk and safeguarding. The PCMLTFA deals with money laundering and terrorist financing.",
               "A remittance business is usually both a PSP and an MSB. A crypto-only exchange or a cash currency counter can be an MSB without being a PSP.",
               "The Bank sends your application details to FINTRAC, and FINTRAC reports back within 30 days.",
               "If you're an MSB, put the FINTRAC registration in place first or alongside the Bank application."],
    sections=[
        ("two-regimes", "Two laws, two regulators", f"""          <p>The <a href="{RP_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA) gives the Bank of Canada the job of supervising payment service providers (PSPs) to check they comply with the Act. Its focus is operational risk, incident response and the safeguarding of end users' funds. The <a href="{RP_PCMLTFA}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Act</a> (PCMLTFA) is Canada's anti-money laundering law, and FINTRAC supervises the businesses it covers, including money services businesses (MSBs).</p>
          <p>The tests are different. You're a PSP because of the payment functions you perform. You're an MSB because of the money services you provide. One business can meet both tests, one test or neither. The Bank's own registration guide says applicants must register with FINTRAC if they are considered an MSB.</p>"""),
        ("compare", "Side-by-side comparison", f"""          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Aspect</th><th scope="col">RPAA (PSP)</th><th scope="col">FINTRAC (MSB)</th></tr></thead>
            <tbody>
              <tr><th scope="row">Regulator</th><td>Bank of Canada</td><td>FINTRAC</td></tr>
              <tr><th scope="row">Law</th><td>Retail Payment Activities Act and its regulations</td><td>PCMLTFA and its regulations</td></tr>
              <tr><th scope="row">Who</th><td>Businesses that perform payment functions for end users as a distinct business, for electronic transfers in Canadian or foreign currency, with a link to Canada. See <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a></td><td>Businesses providing foreign exchange dealing, remitting or transmitting funds, transporting currency or negotiable instruments, issuing or redeeming money orders and similar instruments, dealing in virtual currencies, acquirer services for private ATMs, or a prescribed service (PCMLTFA 5(h)), including foreign MSBs serving Canada (5(h.1))</td></tr>
              <tr><th scope="row">Timing</th><td>Registered before performing any retail payment activities (s.23)</td><td>Registration required (s.11.1), renewed every two years (s.11.19)</td></tr>
              <tr><th scope="row">Fees</th><td>One-time, non-refundable <a href="{RP_FEE}" rel="noopener">application fee</a>, $2,500 from November 1, 2024, indexed each January</td><td>See our <a href="msb-registration-cost-canada.html">MSB registration cost guide</a></td></tr>
              <tr><th scope="row">Main ongoing obligations</th><td>Risk management and incident response framework, incident notices, safeguarding if you hold funds, annual report, change notices</td><td>Compliance program (s.9.6), suspicious transaction reports (s.7) and the other <a href="fintrac-reporting-requirements.html">FINTRAC reports</a>, record keeping (s.6) and identity verification (s.6.1)</td></tr>
              <tr><th scope="row">Penalties</th><td>Up to $1,000,000 for a serious violation and $10,000,000 for a very serious one. Late reports and notices: $500 a day for up to 30 days, then $15,000 to $1,000,000</td><td>Up to $40,000 for a minor violation, $4,000,000 for a serious one and $20,000,000 for a very serious one, subject to caps in s.73.1 of the Act. Failing to register is a serious violation</td></tr>
            </tbody>
          </table></div>
          <p>The RPAA figures come from section 48 of the <a href="{RP_REGS}" rel="noopener">Retail Payment Activities Regulations</a>. The FINTRAC ranges come from section 5 of the <a href="{RP_AMP}" rel="noopener">PCMLTFA Administrative Monetary Penalties Regulations</a>, as amended in 2026. For an individual, the Act caps a single violation at $4,000,000.</p>"""),
        ("models", "Which business models need both", f"""          <p>The Bank's published case scenarios, read with the MSB services listed in the PCMLTFA, show how common models fall:</p>
          <ul>
            <li><strong>Money transfer and remittance apps.</strong> The Bank treats a money transfer operator as a PSP, and one that also offers a multi-currency wallet holds funds as well (<a href="{RP_CS_REMIT}" rel="noopener">remittance scenarios</a>). Remitting or transmitting funds is also an MSB service. Expect to need both.</li>
            <li><strong>Crypto-backed payment cards.</strong> The Bank's <a href="{RP_CS_CRYPTO}" rel="noopener">crypto scenarios</a> treat a crypto-backed prepaid card that earns interchange fees as a PSP. Dealing in virtual currencies is an MSB service. Expect to need both.</li>
            <li><strong>Crypto-only exchanges.</strong> The Bank says an exchange dealing only in cryptocurrency performs no retail payment activity. Dealing in virtual currencies still makes it an MSB. FINTRAC only. Our <a href="crypto-registration-canada.html">crypto registration guide</a> covers that side.</li>
            <li><strong>Cash currency exchange counters.</strong> The Bank's example of a business exchanging currency for cash isn't a PSP, because no electronic transfer is involved. Foreign exchange dealing is an MSB service. FINTRAC only.</li>
            <li><strong>Payment gateways and marketplaces.</strong> These can be PSPs without moving money in the way a remitter does. Whether they're also MSBs depends on what they do with funds, so check the FINTRAC side separately.</li>
          </ul>"""),
        ("sharing", "How the Bank and FINTRAC share information", f"""          <p>The link between the two registrations is written into both Acts:</p>
          <ul>
            <li>The Bank's application asks whether you're registered with FINTRAC (RPAA paragraph 29(1)(l)). Its <a href="{RP_REG_GUIDE}" rel="noopener">step-by-step guide</a> asks for your FINTRAC registration number and issue date.</li>
            <li>Once the Bank considers your application complete, it sends FINTRAC your name, address, structure, agents and description of activities (RPAA section 31).</li>
            <li>Within 30 days, FINTRAC must tell the Bank if, in the past five years, you were found guilty of certain PCMLTFA offences or served with a decision or penalty for a serious or very serious violation, or if you aren't registered under the PCMLTFA (PCMLTFA section 53.6).</li>
            <li>After registration, FINTRAC tells the Bank if it revokes your FINTRAC registration or penalizes you for a serious or very serious violation, and it may share other compliance information relevant to the Bank's role (sections 53.6 and 65.03).</li>
          </ul>
          <p>On the Bank's side, these are grounds to refuse or revoke. The RPAA lets the Bank refuse an applicant that has such a conviction or penalty, or that isn't registered in accordance with section 11.1 of the PCMLTFA (section 48). The same matters are grounds to revoke an existing registration (section 52). The Bank's <a href="{RP_FW}" rel="noopener">supervisory framework</a> states that it can refuse or revoke registration based on information provided by FINTRAC.</p>"""),
        ("order", "Order of operations", """          <p>For a business that needs both, a sensible sequence is:</p>
          <ol>
            <li><strong>Map your activities against both tests.</strong> List each product and the payment functions and money services it involves.</li>
            <li><strong>Put your FINTRAC registration in place first, or file both together.</strong> The Bank asks for your FINTRAC number, and FINTRAC reports to the Bank if you aren't registered.</li>
            <li><strong>Deal with any open FINTRAC issues.</strong> A serious or very serious violation in the past five years is a refusal ground under the RPAA.</li>
            <li><strong>Prepare the Bank application.</strong> Describe the same business in the same way in both, since the Bank passes your application details to FINTRAC.</li>
            <li><strong>Keep both registrations current.</strong> Report changes to each regulator on its own timeline, and renew with FINTRAC every two years.</li>
          </ol>
          <p>Our <a href="msb-registration.html">MSB registration</a> and <a href="rpaa-registration.html">RPAA registration</a> services can be run together, and our guide to <a href="how-to-register-msb-canada.html">registering an MSB with FINTRAC</a> covers the FINTRAC application step by step.</p>"""),
    ],
    faqs=[("What is the difference between a PSP and an MSB in Canada?", "A payment service provider performs payment functions and registers with the Bank of Canada under the RPAA. A money services business provides money services, such as remitting funds or dealing in virtual currencies, and registers with FINTRAC under the PCMLTFA. One business can be both."),
          ("Does RPAA registration replace FINTRAC registration?", "No. They're separate registrations under separate laws. The Bank asks for your FINTRAC registration details in its application."),
          ("Can the Bank of Canada refuse my application because of FINTRAC?", "Yes. The RPAA lets the Bank refuse an applicant that isn't registered under section 11.1 of the PCMLTFA, or that has certain PCMLTFA convictions or serious or very serious violations in the past five years."),
          ("Should I register with FINTRAC or the Bank of Canada first?", "If you're an MSB, have the FINTRAC registration in place first or file both together, because the Bank asks for your FINTRAC number and FINTRAC reports to the Bank if you aren't registered."),
          ("Does a crypto exchange need both registrations?", "Not always. In the Bank's example, an exchange dealing only in cryptocurrency isn't a PSP, but dealing in virtual currencies makes it an MSB. A crypto-backed payment card is a PSP in the Bank's example.")],
    sources=[("Retail Payment Activities Act", RP_ACT), ("Retail Payment Activities Regulations", RP_REGS),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", RP_PCMLTFA), ("PCMLTFA Administrative Monetary Penalties Regulations", RP_AMP),
             ("Bank of Canada, Supervisory framework", RP_FW), ("Bank of Canada, How to complete a registration application", RP_REG_GUIDE),
             ("Bank of Canada, Registration application fee", RP_FEE), ("Case scenarios: remittance service providers", RP_CS_REMIT),
             ("Case scenarios: services backed by cryptocurrencies", RP_CS_CRYPTO)],
    related=["who-must-register-psp-rpaa.html", "how-to-register-msb-canada.html", "fintrac-compliance-program-requirements.html"],
)

# ------------------------------------------------------------------ RPAA 4. incident reporting
GUIDES["rpaa-incident-reporting.html"] = dict(
    checked="21 October 2026",
    title="RPAA Incident Reporting: The 48-Hour Rule | AML Canada",
    desc="RPAA incident reporting explained: what counts as a material incident, the 48-hour deadline, initial, interim and final notices, and how to notify end users.",
    crumb="RPAA incident reporting",
    h1="RPAA incident reporting and the 48-hour rule",
    lede="When a payment service provider becomes aware of an incident with a material impact, it must notify the Bank of Canada and the affected end users, payment service providers and clearing houses without delay. The Bank expects the first notice no later than 48 hours after the provider decides the incident is material.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    date="2026-10-21",
    takeaways=["Only incidents with a material impact are reported, but every incident must be investigated and documented.",
               "The 48 hours run from when you determine an incident is material, not from when it started.",
               "File an initial notice and a final notice in PSP Connect, with interim notices as things develop.",
               "Notify affected end users directly. A social media post alone isn't enough."],
    sections=[
        ("law", "What the law requires", f"""          <p>Section 18 of the <a href="{RP_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA) says that if a payment service provider (PSP) becomes aware of an incident that has a material impact on an end user, another PSP or a designated clearing house, it must, without delay, notify that individual or entity and the Bank of Canada. The other PSP doesn't have to be one the RPAA applies to. Sections 11 and 12 of the <a href="{RP_REGS}" rel="noopener">Retail Payment Activities Regulations</a> set out the form and content of the notices. The Bank can also order a PSP to give follow-up notices (RPAA section 19).</p>
          <p>The Bank explains how it expects PSPs to comply in its <a href="{RP_INC}" rel="noopener">Incident notification guideline</a> (October 2024) and its <a href="{RP_INC_GUIDE}" rel="noopener">step-by-step guide</a> to the notice form (May 2025).</p>"""),
        ("incident", "What counts as an incident", """          <p>The Act defines an incident as an unplanned event, or series of related events, that results in, or could reasonably be expected to result in, the reduction, deterioration or breakdown of any retail payment activity the PSP performs. The Bank reads this to include any negative impact on the confidentiality, integrity or availability of your retail payment activities, or of the systems, data and information behind them.</p>
          <p>Incidents at your agents, mandataries and third-party service providers count, as do incidents they detect. If one of them has a material impact, you report it.</p>"""),
        ("material", "When an incident has a material impact", f"""          <p>Only material incidents are reportable under section 18. The guideline leaves the judgment to you, based on your business model, the services you offer and other relevant factors. It gives examples, which it says aren't exhaustive:</p>
          <ul>
            <li><strong>Lost funds.</strong> Any amount of an end user's held funds becomes unrecoverably lost or permanently unavailable, for example through theft or a system flaw at the PSP, or because the institution holding the funds fails. Losses caused by the end user's own actions, such as authorized fraud, are not included.</li>
            <li><strong>Outages.</strong> An outage that materially affects the availability of your retail payment activities, such as one caused by a technology failure, loss of a data centre, hosting or third party, or a cyber attack.</li>
            <li><strong>Insolvency.</strong> The PSP becomes subject to an insolvency event listed in the regulations.</li>
            <li><strong>Confidentiality breaches.</strong> Unauthorized access to or disclosure of confidential information that creates a real risk of significant harm, such as financial loss, identity theft, damage to reputation or bodily harm. This covers more than personal information. Weigh how sensitive the information is and how likely it is to be misused.</li>
            <li><strong>Integrity failures.</strong> A compromised ledger or transaction records, a payee receiving a different amount than the payer sent, funds routed to the wrong account, misdirected instructions, or errors in clearing or settlement.</li>
          </ul>
          <p>Incidents that aren't material don't need a section 18 notice. You still have to investigate, respond to and document every incident, and the Bank may ask about them. Your annual report also counts all incidents by type. See our guide to the <a href="rpaa-annual-report.html">RPAA annual report</a>.</p>"""),
        ("clock", "The 48-hour clock", f"""          <p>The guideline sets the deadline as without delay, but no later than 48 hours after the PSP determines the incident is material. The Bank's <a href="{RP_REMIND}" rel="noopener">June 2026 reminder</a> repeats it. If an incident starts out below the threshold and gets worse, the 48 hours run from the point you determine it has become material.</p>
          <p>The notice form asks separately when the incident started, when it was detected and when you became aware it was material. Record all three as they happen. Build your escalation process so that someone with authority makes the materiality decision promptly, since the duty is to notify without delay.</p>"""),
        ("bank", "Notifying the Bank: initial, interim and final notices", """          <p>Notices go to the Bank through PSP Connect, under Reporting, then Incident. The guideline describes three kinds:</p>
          <ul>
            <li><strong>Initial notice</strong>, within the 48 hours, for every material incident.</li>
            <li><strong>Interim notices</strong>, when there are significant developments or useful updates. You can file more than one.</li>
            <li><strong>Final notice</strong>, once the incident is resolved and the root cause is known.</li>
          </ul>
          <p>If the incident is resolved and you have everything, including the root cause, within the 48 hours, one notice can serve as both initial and final. If your systems are so degraded that you can't file online, the Bank accepts notices by phone in exceptional circumstances.</p>
          <p>Under section 11 of the regulations, the notice must give your name and a contact person, a description of the incident and its material impact, and the measures you've taken. The guideline expects dates and times for start, detection, the materiality decision and resolution; how the incident was detected; which retail payment activities were affected; the actual or estimated impact, such as the number of people affected; the impact on systems and data; and the root cause analysis.</p>"""),
        ("others", "Notifying end users, other PSPs and clearing houses", """          <p>Section 12 of the regulations requires you to notify each materially affected individual or entity using the most recent contact information they gave you. If you don't have contact details for everyone affected, you post the notice on your website. The guideline expects these notices within the same 48 hours.</p>
          <ul>
            <li>Email, text message or your app are suitable. A post on social media isn't, although you can use social media as well.</li>
            <li>The notice gives your name, a description of the incident with when it began, its impact on the person notified, and any steps they can take, such as changing a password.</li>
            <li>If an incident at PSP A affects PSP B, A notifies B and its own affected users, and B then notifies its users if the incident is material for them.</li>
            <li>If notifying users within 48 hours could increase the risk of harm or the incident, or isn't feasible, tell the Bank through the incident template. The Bank expects this to be rare.</li>
          </ul>"""),
        ("overlaps", "Privacy law and clearing house rules", """          <p>A breach that is reportable under privacy law is still reportable to the Bank under the RPAA. You can send affected people a single notice if it meets the requirements of every law that applies. Members of clearing and settlement systems may also have reporting duties under the system's rules. Meeting one set of obligations doesn't satisfy the other, and all material incidents still go to the Bank.</p>"""),
        ("after", "After the notice", f"""          <p>The Bank can order follow-up notices, setting who receives them, when, and what they say. It can also send an information request. Normally you have 15 days to answer, but for an ongoing incident that could have a significant adverse impact on end users, other PSPs or certain clearing houses, the regulations allow only 24 hours (section 43).</p>
          <p>The notices depend on your risk management and incident response framework, which must allocate roles for detecting, responding to and recovering from incidents. Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> includes an incident response framework with escalation steps, a materiality assessment and notice templates. If you hold end-user funds, read it with our <a href="rpaa-safeguarding-end-user-funds.html">safeguarding guide</a>, since lost or inaccessible funds are a material incident.</p>"""),
    ],
    faqs=[("How long does a PSP have to report an incident to the Bank of Canada?", "Without delay, and no later than 48 hours after it determines that the incident has a material impact on an end user, another PSP or a designated clearing house."),
          ("Do all incidents have to be reported under the RPAA?", "No. Only incidents with a material impact need a section 18 notice. Every incident must still be investigated, responded to and documented, and all incidents are counted in the annual report."),
          ("How do you submit an RPAA incident notice?", "Through PSP Connect, using the Bank's incident notice form. You file an initial notice, interim notices as needed, and a final notice once the incident is resolved and the root cause is known."),
          ("Does a PSP have to tell customers about an incident?", "Yes, if they're materially affected. Notify them directly using their latest contact details, or post a notice on your website if you don't have contact details for everyone."),
          ("Do incidents at a third-party provider count?", "Yes. Incidents that occur at or are detected by your agents, mandataries or third-party service providers are reportable if they have a material impact.")],
    sources=[("Retail Payment Activities Act", RP_ACT), ("Retail Payment Activities Regulations", RP_REGS),
             ("Bank of Canada, Incident notification guideline (October 2024)", RP_INC), ("Bank of Canada, How to complete an incident notice: A step-by-step guide", RP_INC_GUIDE),
             ("Bank of Canada, Reminder: PSP reporting obligations under the RPAA", RP_REMIND)],
    related=["rpaa-annual-report.html", "rpaa-safeguarding-end-user-funds.html", "rpaa-business-continuity-testing.html"],
)

# ------------------------------------------------------------------ Ontario vs B.C. for crypto MSBs
GUIDES["ontario-vs-bc-msb-registration.html"] = dict(
    checked="22 October 2026",
    title="Ontario vs B.C. MSB Registration for Crypto | AML Canada",
    desc="Ontario vs B.C. MSB registration for crypto startups: why both are FINTRAC-only today, what B.C.'s MSB Act will add, and how to choose.",
    crumb="Ontario vs B.C.",
    h1="Ontario vs B.C. MSB registration: which province suits a crypto startup?",
    lede="Today there's no MSB difference between the two provinces. A money services business in Ontario or British Columbia registers with FINTRAC and nobody else, because B.C.'s Money Services Businesses Act has been passed but isn't in force. That should change: B.C. plans to start provincial registration, and Ontario has no equivalent law.",
    label="Guide · Virtual currency",
    service="msb-registration.html",
    also=["compliance-programs.html"],
    date="2026-10-22",
    takeaways=["For AML purposes, Ontario and B.C. MSBs both register with FINTRAC only, for now.",
               "B.C.'s Money Services Businesses Act received Royal Assent in 2023 and is still not in force. BCFSA's plan targets 2027/28.",
               "The B.C. Act names foreign exchange and remittance. Virtual currency isn't named, so regulations will decide whether crypto-only businesses are covered.",
               "Securities rules for crypto trading platforms follow your clients, so your head office won't keep you out of another province's rules."],
    sections=[
        ("today", "What applies in each province today", f"""          <p>Founders often hear that B.C. already makes crypto businesses register twice, once with FINTRAC and once with the province. It doesn't. As of October 2026, <a href="{BC_MSBA}" rel="noopener">BC Laws</a> shows every operative section of the Money Services Businesses Act as not in force. A crypto MSB with its head office in Vancouver deals with the same AML regulator as one in Toronto.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Question</th><th scope="col">Ontario</th><th scope="col">British Columbia</th></tr></thead>
            <tbody>
              <tr><th scope="row">AML registration as an MSB</th><td>FINTRAC</td><td>FINTRAC</td></tr>
              <tr><th scope="row">Provincial MSB law</th><td>None</td><td>Money Services Businesses Act, SBC 2023, c. 19. Passed, not in force</td></tr>
              <tr><th scope="row">Who would run provincial registration</th><td>Not applicable</td><td>BC Financial Services Authority (BCFSA)</td></tr>
              <tr><th scope="row">Securities regulator for crypto trading platforms with clients in the province</th><td>Ontario Securities Commission (OSC)</td><td>British Columbia Securities Commission (BCSC)</td></tr>
              <tr><th scope="row">Expected change</th><td>None announced</td><td>BCFSA's service plan targets implementation in 2027/28, subject to government direction</td></tr>
            </tbody>
          </table></div>
          <p>BCFSA and the BCSC are different bodies. BCFSA would administer the new MSB registration. The BCSC is B.C.'s securities regulator and already oversees crypto trading platforms with B.C. clients. For the federal side, see our guide to <a href="crypto-registration-canada.html">crypto registration with FINTRAC</a>.</p>"""),
        ("bc-act", "What B.C.'s Money Services Businesses Act will do", f"""          <p>The Act received Royal Assent on May 11, 2023. Section 66 says it comes into force by regulation, and no regulation has done that yet. BCFSA's <a href="{BCFSA_SP}" rel="noopener">2026/27 to 2028/29 service plan</a> sets the targets, subject to government direction: finish implementation readiness, including registration, education and compliance components, in 2026/27, then implement the Act in 2027/28.</p>
          <p>Once it's in force, the <a href="{BC_BILL19}" rel="noopener">text of the Act</a> says:</p>
          <ul>
            <li><strong>Registration.</strong> A person must not carry on the business of providing money services unless registered or exempt (section 5). Banks, insurers and some other institutions are exempt (section 6).</li>
            <li><strong>What counts.</strong> "Money services" means foreign exchange dealing, remitting or transmitting funds by any means, issuing or redeeming money orders, traveller's cheques and similar instruments, and any service added by regulation (section 1).</li>
            <li><strong>Fitness.</strong> The superintendent can refuse an applicant found unfit, for example one that has been refused registration, or had a registration cancelled, under money services or securities legislation in B.C. or another jurisdiction.</li>
            <li><strong>Investigations.</strong> During an investigation, the superintendent can inspect and copy records at the business's premises and compel people to answer questions.</li>
            <li><strong>Penalties.</strong> Administrative penalties of up to $100,000 (section 34). Offences carry fines of up to $200,000, and an individual can also face up to 2 years in prison (section 42).</li>
          </ul>
          <p>Fees, capital rules, reporting forms and the full list of covered services will be set by regulations that haven't been published, so there are no B.C. capital or bond requirements to quote yet.</p>"""),
        ("crypto", "Will B.C. cover crypto businesses?", """          <p>Not on the face of the Act. Unlike the federal law, which lists dealing in virtual currencies as a money service, B.C.'s definition doesn't mention virtual currency. It can be added by regulation, so a crypto-only business won't know where it stands until the regulations appear.</p>
          <p>Many crypto businesses also do things the Act does name. If you convert client funds between Canadian dollars and other currencies, or send fiat payouts, you may be dealing in foreign exchange or remitting funds. Map each product against the B.C. definition as well as the federal one.</p>
          <p>A crypto firm's record with securities regulators could also affect a future B.C. application, because the fitness test looks at refusals and cancellations under securities legislation in any jurisdiction.</p>"""),
        ("securities", "Securities rules follow your clients", f"""          <p>For crypto trading platforms, picking a head office doesn't decide which securities rules apply. Under <a href="{CSA_21_332}" rel="noopener">CSA Staff Notice 21-332</a>, a platform operating in Canada is expected to register with the securities regulators, or file a pre-registration undertaking while it seeks registration. If your clients live in Ontario and B.C., both provinces' securities laws are relevant, wherever you're incorporated. Platforms that offer stablecoins are expected to follow <a href="{CSA_21_333}" rel="noopener">CSA Staff Notice 21-333</a>.</p>
          <p>Firms registering in several provinces don't file a separate application with each. <a href="{NP_11_204}" rel="noopener">National Policy 11-204</a> sets out a process where one principal regulator coordinates the registration. That's a practical reason to think about where your head office sits, but it doesn't take you outside any province's rules.</p>"""),
        ("choose", "How to choose", """          <p>Since the AML side is the same today, base the decision on the business. Go through these points:</p>
          <ol>
            <li><strong>Where are your clients?</strong> Securities rules, and possibly B.C.'s MSB Act, depend on where you do business, not only where you're incorporated.</li>
            <li><strong>Do you touch fiat?</strong> Foreign exchange and remittance are named in the B.C. Act. A B.C. business doing either should plan for BCFSA registration once the regime starts.</li>
            <li><strong>Are you crypto-only?</strong> Watch for B.C. regulations that could add virtual currency to the definition.</li>
            <li><strong>Where are your people, banks and investors?</strong> Talent, banking relationships and investor expectations usually matter more, since the regulatory gap is nil today.</li>
            <li><strong>Will you serve Quebec?</strong> Quebec already licenses money-services businesses through Revenu Québec, separately from FINTRAC.</li>
          </ol>
          <p>An Ontario base may avoid a second provincial registration later, which matters most for a business doing fiat FX or remittance, though how far the B.C. Act reaches businesses outside the province is still unknown. A B.C. base costs nothing extra today. Either way, the work that decides whether you get and keep a FINTRAC registration is the same: an accurate <a href="how-to-register-msb-canada.html">MSB application</a> and a <a href="fintrac-compliance-program-requirements.html">compliance program</a> written for crypto risks. If you're based abroad, our guide to <a href="foreign-msb-registration-canada.html">foreign MSB registration</a> covers that route.</p>"""),
    ],
    faqs=[("Do I need a BCFSA MSB licence in B.C. today?", "No. B.C.'s Money Services Businesses Act was passed in 2023 but isn't in force, so a B.C. money services business currently registers with FINTRAC only."),
          ("When will B.C.'s MSB registration start?", "No date has been set by regulation. BCFSA's 2026/27 to 2028/29 service plan targets implementation in 2027/28, subject to government direction."),
          ("Will B.C.'s MSB Act apply to crypto businesses?", "The Act doesn't name virtual currency. It covers foreign exchange dealing, remittance and money orders, plus services added by regulation, so crypto-only businesses depend on future regulations. Crypto firms that also handle fiat FX or remittance may be covered."),
          ("Is Ontario better than B.C. for a crypto startup?", "For MSB registration there's no difference today: both are FINTRAC-only. Ontario has no plan for provincial MSB registration, while B.C. does, so a business doing fiat FX or remittance avoids a possible second registration in Ontario."),
          ("If my company is in Ontario, can I ignore B.C. rules?", "Not for securities. Crypto trading platforms deal with the securities regulators where their clients are. How far B.C.'s MSB Act will reach outside the province will be clearer once it and its regulations are in force.")],
    sources=[("BC Laws, Money Services Businesses Act, SBC 2023, c. 19", BC_MSBA), ("Bill 19, Money Services Businesses Act, third reading text", BC_BILL19),
             ("BCFSA 2026/27 to 2028/29 Service Plan", BCFSA_SP), ("FINTRAC, Money services businesses", F_MSB),
             ("CSA Staff Notice 21-332", CSA_21_332), ("CSA Staff Notice 21-333", CSA_21_333),
             ("National Policy 11-204, Process for Registration in Multiple Jurisdictions", NP_11_204),
             ("Revenu Québec, Money-services business licence", RQ_MSB)],
    related=["crypto-registration-canada.html", "how-to-register-msb-canada.html", "foreign-msb-registration-canada.html"],
)


# ------------------------------------------------------------------ crypto custody
# Official sources checked 27 October 2026. Reuses CSA_21_332, CSA_21_333, FIN_STABLE, L_PCMLTFR, L_RPAA,
# RP_CS_CRYPTO and F_MSB, all defined or imported above in guides_v3.py.
CU_21_327 = ("https://www.osc.ca/en/securities-law/instruments-rules-policies/2/21-327/"
             "csa-staff-notice-21-327-guidance-application-securities-legislation-entities-facilitating-trading")
CU_21_327_PDF = "https://www.osc.ca/sites/default/files/pdfs/irps/csa_20200116_21-327_trading-crypto-assets.pdf"
CU_21_329 = "https://www.osc.ca/sites/default/files/2021-03/csa_20210329_21-329_compliance-regulatory-requirements.pdf"
CU_OSC_CRYPTO = "https://www.osc.ca/en/industry/registration-and-compliance/crypto-businesses"
CU_CSA_CIRO = ("https://www.osc.ca/en/news-events/news/"
               "csa-and-ciro-expect-crypto-trading-platforms-prioritize-applications-investment-dealer-registration")
CU_STABLE_ACT = "https://laws-lois.justice.gc.ca/eng/acts/S-15.9/FullText.html"
CU_RPAR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"

GUIDES["crypto-custody-canada.html"] = dict(
    checked="27 October 2026",
    title="Crypto Custody in Canada: Rules and Custody Models | AML Canada",
    desc="Who regulates crypto custody in Canada, what an acceptable third-party custodian is, and how the custody models compare on keys, regulators and registration.",
    crumb="Crypto custody",
    h1="Crypto custody in Canada: the rules and custody models compared",
    lede="Canada has no single crypto custody licence. A platform that holds client crypto is expected to register with securities regulators. Under CSA pre-registration undertakings, which broadly match the terms registered platforms work under, client crypto is held in trust, mostly with an acceptable third-party custodian. Exchanging or transferring crypto for clients means FINTRAC registration. The Bank of Canada comes in where fiat payments are involved and, once the Stablecoin Act is in force, for stablecoin issuers.",
    label="Guide · Crypto",
    service="msb-registration.html",
    also=["compliance-programs.html", "outsourced-compliance-officer.html"],
    date="2026-10-27",
    takeaways=["A platform that keeps client crypto instead of delivering it is under securities law and is expected to register as an investment dealer.",
               "Under CSA pre-registration undertakings and registered platforms' terms, client crypto is held in trust, mostly with an acceptable third-party custodian.",
               "Exchanging or transferring crypto for clients is an MSB service, so register with FINTRAC and apply the travel rule.",
               "Crypto-only custody is outside the RPAA. A spending card or other fiat payment feature can bring you in."],
    sections=[
        ("who", "Who regulates crypto custody in Canada", """          <p>The rules that apply turn on who controls the private keys, whether clients can take their crypto away without relying on you, and whether you also move fiat money. Four regimes can overlap:</p>
          <ul>
            <li>Provincial and territorial securities regulators, working together as the Canadian Securities Administrators (CSA), when a platform holds crypto for clients rather than delivering it to them.</li>
            <li>FINTRAC, when you exchange or transfer virtual currency for clients, which makes you a money services business (MSB).</li>
            <li>The Bank of Canada under the Retail Payment Activities Act (RPAA), when you also perform fiat payment functions that aren't incidental to your crypto business.</li>
            <li>The Bank of Canada again for stablecoin issuers, once the Stablecoin Act is in force.</li>
          </ul>
          <p>FINTRAC registration, reporting and record keeping for crypto businesses are covered in <a href="crypto-registration-canada.html">registering a crypto business with FINTRAC</a>.</p>"""),
        ("securities", "When holding client crypto becomes a securities matter", f"""          <p><a href="{CU_21_327}" rel="noopener">CSA Staff Notice 21-327</a>, published January 16, 2020, sets the test. A platform generally falls outside securities legislation only if the crypto asset isn't a security or derivative and the platform must deliver it immediately, and routinely does. CSA staff generally treat delivery as complete when the user gets ownership, possession and control, can deal with the asset without relying on the platform, and isn't left exposed to the platform's insolvency, fraud, performance or proficiency risk.</p>
          <p>If the platform keeps the crypto and moves it to a user-controlled wallet only on request, with the purchase recorded on its own books, securities legislation applies. The notice says "a mere book entry does not constitute delivery."</p>
          <p>A custodial platform is therefore expected to register. On August 6, 2024, the CSA and the Canadian Investment Regulatory Organization (CIRO) said they <a href="{CU_CSA_CIRO}" rel="noopener">expect crypto trading platforms</a> to register as investment dealers and become CIRO members. The CSA no longer accepts new pre-registration undertakings, the <a href="{CU_OSC_CRYPTO}" rel="noopener">Ontario Securities Commission</a> says, so a new platform applies directly to CIRO.</p>
          <p><a href="{CU_21_329}" rel="noopener">Joint CSA/IIROC Staff Notice 21-329</a> lists measures platforms with custody must take, including:</p>
          <ul>
            <li>segregating client assets and private keys from their own;</li>
            <li>keeping records that confirm client holdings at all times;</li>
            <li>having policies for cold storage and for creating and storing private keys;</li>
            <li>holding enough financial resources and insurance, or other risk mitigation;</li>
            <li>doing due diligence before retaining a custodian and monitoring it afterwards; and</li>
            <li>getting independent assurance over the custodian's controls, such as a SOC 2 report.</li>
          </ul>"""),
        ("acceptable", "What an acceptable third-party custodian is", f"""          <p><a href="{CSA_21_332}" rel="noopener">CSA Staff Notice 21-332</a>, published February 22, 2023, tightened the undertakings unregistered platforms gave while seeking registration. Client assets had to be held apart from the platform's own property and in trust for the client. Crypto went into a designated trust account, or an account designated for clients with an "Acceptable Third-party Custodian". The standard undertaking already committed platforms to keep at least 80% of the total value of client crypto with third-party custodians, and never to pledge, re-hypothecate or otherwise use it.</p>
          <p>The notice defines an acceptable third-party custodian as an entity that:</p>
          <ul>
            <li>is a Canadian custodian or Canadian financial institution, a custodian qualified under section 6.2 of National Instrument 81-102, a custodian that meets CIRO's definition of an acceptable securities location, or a foreign or other custodian the platform's regulators have approved in writing;</li>
            <li>is functionally independent of the platform, as National Instrument 31-103 uses that term;</li>
            <li>has audited financial statements from the last 12 months with an unqualified opinion, showing what it owes custody clients and the assets it holds against that; and</li>
            <li>has a SOC 2 Type 1 or Type 2 report from the last 12 months, or a comparable report its regulators accept.</li>
          </ul>
          <p>The platform also lets CSA staff get client account information straight from the custodian. Registered platforms have further custody terms in their own exemptive relief decisions. If you're looking at a Canadian trust company as custodian, check it against these definitions with your principal regulator before you sign.</p>"""),
        ("fintrac", "Private keys count as virtual currency under the PCMLTF Regulations", f"""          <p>The <a href="{L_PCMLTFR}" rel="noopener">PCMLTF Regulations</a> define virtual currency to include a private key that gives access to a digital representation of value. FINTRAC's <a href="{F_MSB}" rel="noopener">MSB page</a> says dealing in virtual currency covers exchange services, meaning funds for crypto, crypto for funds or one crypto for another, and transfer services, meaning moving virtual currency at a client's request or receiving it to remit to a beneficiary. A business doing either registers as an MSB, or as a <a href="foreign-msb-registration-canada.html">foreign MSB</a> if it serves Canada from abroad.</p>
          <p>FINTRAC doesn't list custody as a separate service, but a custodian that sends crypto out when a client asks is doing what FINTRAC describes as a transfer. When you have to keep a record of a virtual currency transfer, section 124.1 of the Regulations requires you to send the requester and beneficiary information with it and take reasonable measures to check that incoming transfers include it. Our <a href="fintrac-travel-rule-ministerial-directives.html">travel rule guide</a> has the details.</p>"""),
        ("rpaa", "The RPAA rarely reaches crypto-only custody", f"""          <p>The <a href="{L_RPAA}" rel="noopener">RPAA</a> covers payment functions for electronic funds transfers in the currency of Canada or another country, or in a unit that meets criteria prescribed by regulation. The <a href="{CU_RPAR}" rel="noopener">Retail Payment Activities Regulations</a>, current to September 30, 2026, prescribe no such unit. The Bank's <a href="{RP_CS_CRYPTO}" rel="noopener">crypto case scenarios</a> from October 2, 2024 show where the line falls:</p>
          <ul>
            <li>An exchange where users keep crypto in its wallets and trade crypto for crypto, with no fiat, isn't a payment service provider (PSP).</li>
            <li>An exchange that pools client fiat for trading is under securities legislation and its payment functions are incidental, so it doesn't register.</li>
            <li>A virtual currency exchange whose prepaid cards let users spend the value of their crypto is a PSP and must register, if it meets the other criteria.</li>
          </ul>
          <p>Crypto-only custody stays outside, but a spending card or fiat wallet can bring you in. The <a href="{FIN_STABLE}" rel="noopener">federal stablecoin framework</a> adds that the Bank will supervise PSPs performing payment functions in a fiat-backed stablecoin, once that stablecoin is prescribed in regulation. See <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a>.</p>"""),
        ("stablecoins", "Stablecoin reserves and qualified custodians", f"""          <p>The <a href="{CU_STABLE_ACT}" rel="noopener">Stablecoin Act</a> received Royal Assent on March 26, 2026 and isn't in force yet. Once it is, an issuer must place its reserve assets with one or more qualified custodians, meaning a financial institution or another person the regulations provide for. The Department of Finance says reserves will be cash or high-quality cash-like assets, segregated from the issuer's and the custodian's own assets, and expects the framework in force in 2027. Until then, <a href="{CSA_21_333}" rel="noopener">CSA Staff Notice 21-333</a> expects the reserve behind a stablecoin traded on a platform to sit with a qualified custodian, apart from the issuer's assets.</p>"""),
        ("models", "Crypto custody models compared", """          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Model</th><th scope="col">Who holds the keys</th><th scope="col">Main regulators</th><th scope="col">Registration triggered</th><th scope="col">Typical fit</th></tr></thead>
            <tbody>
              <tr><th scope="row">Self-custody wallet software</th><td>The user alone</td><td>FINTRAC, if you add exchange or transfer services</td><td>MSB registration only if you exchange or transfer crypto for clients</td><td>Wallet apps and tooling</td></tr>
              <tr><th scope="row">Broker with immediate delivery</th><td>The client, right after each trade</td><td>FINTRAC; securities regulators judge delivery under 21-327</td><td>MSB registration. Securities law generally doesn't apply if every 21-327 delivery condition is met and the asset isn't a security</td><td>On-ramps and brokers</td></tr>
              <tr><th scope="row">Platform using a third-party custodian</th><td>An acceptable third-party custodian, with the platform's own wallets for the rest</td><td>CSA, CIRO, FINTRAC</td><td>Investment dealer registration, CIRO membership and MSB registration</td><td>Exchanges and trading apps</td></tr>
              <tr><th scope="row">Partnering with a registered platform</th><td>The registered platform and its custodians</td><td>The partner's regulators; your own role is assessed separately</td><td>Depends on your role; ask the securities regulator, and register with FINTRAC if you exchange or transfer crypto</td><td>Fintechs adding crypto</td></tr>
              <tr><th scope="row">Custodian serving businesses</th><td>The custodian</td><td>FINTRAC; platform clients apply the 21-332 criteria</td><td>MSB registration if it transfers crypto at clients' request; audit and SOC 2 reports to serve platforms</td><td>Custody providers</td></tr>
              <tr><th scope="row">Crypto account with a spending card</th><td>The platform or its custodian</td><td>CSA, FINTRAC, Bank of Canada</td><td>Securities registration and MSB registration, plus PSP registration under the RPAA if it meets the Bank's other criteria</td><td>Crypto cards and payment features</td></tr>
              <tr><th scope="row">Stablecoin issuer</th><td>Qualified custodians hold the reserve</td><td>Bank of Canada once the Act is in force, FINTRAC, CSA for platform trading</td><td>Registration with the Bank once in force; MSB registration if it exchanges or transfers virtual currency for clients</td><td>Fiat-backed stablecoin issuers</td></tr>
            </tbody>
          </table></div>"""),
        ("structure", "Structuring custody lawfully", """          <p>Securities regulators judge custody by what a product does with client assets, so a product described as non-custodial is still treated as custodial if you keep the keys.</p>
          <ul>
            <li>To stay outside securities registration, deliver crypto to a wallet the client alone controls, immediately and every time, and keep no security interest in it.</li>
            <li>To hold client crypto, register, keep most of it with an acceptable third-party custodian, hold it in trust and apart from your own assets, and never lend or pledge it.</li>
            <li>To offer crypto without running custody, partner with a registered platform and get advice on whether your own role needs registration.</li>
            <li>Under any model, register with FINTRAC before you exchange or transfer crypto, and build travel rule and sanctions screening into the transfer flow.</li>
          </ul>
          <p>We handle <a href="msb-registration.html">FINTRAC MSB registration</a>, <a href="compliance-programs.html">compliance programs</a> for virtual currency and <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> support. Securities registration and trust questions need securities counsel, and we'll tell you when you reach that point. This guide isn't legal advice.</p>"""),
    ],
    faqs=[("Do I need to register to hold client crypto in Canada?", "Usually with more than one regulator. A platform that keeps client crypto instead of delivering it immediately is subject to securities law and is expected to register as an investment dealer and join CIRO. If you exchange or transfer crypto for clients, you also register with FINTRAC as an MSB."),
          ("What is an acceptable third-party custodian?", "Under CSA Staff Notice 21-332, it's a Canadian custodian or financial institution, another qualified custodian, or one your regulators approve in writing. It must be functionally independent of the platform and have audited financial statements and a SOC 2 Type 1 or Type 2 report from the last 12 months."),
          ("Does a non-custodial wallet need FINTRAC registration?", "It depends on what the business does. FINTRAC's MSB definition covers exchanging and transferring virtual currency for clients. If users control their own keys and you provide neither service, get a written analysis, or ask FINTRAC, before launch."),
          ("Does the RPAA apply to crypto custody?", "Not to crypto-only custody. The Bank of Canada's case scenarios say a crypto-for-crypto exchange that handles no fiat isn't a PSP, while a crypto exchange whose prepaid cards let users spend the value of their crypto is, if it meets the other criteria."),
          ("Is the Stablecoin Act in force?", "No. It received Royal Assent on March 26, 2026, and the Department of Finance expects the framework to come into force in 2027. Issuers will then have to hold reserve assets with qualified custodians.")],
    sources=[("CSA Staff Notice 21-327", CU_21_327_PDF), ("Joint CSA/IIROC Staff Notice 21-329", CU_21_329),
             ("CSA Staff Notice 21-332", CSA_21_332), ("CSA Staff Notice 21-333", CSA_21_333),
             ("OSC, Crypto businesses", CU_OSC_CRYPTO), ("CSA and CIRO, August 6, 2024 news release", CU_CSA_CIRO),
             ("FINTRAC, Money services businesses", F_MSB), ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations", L_PCMLTFR),
             ("Retail Payment Activities Act", L_RPAA), ("Retail Payment Activities Regulations", CU_RPAR),
             ("Bank of Canada, Case scenarios about providers of services backed by cryptocurrencies", RP_CS_CRYPTO),
             ("Stablecoin Act", CU_STABLE_ACT), ("Department of Finance, Canada's stablecoin framework", FIN_STABLE),],
    related=["crypto-registration-canada.html", "fintrac-travel-rule-ministerial-directives.html", "who-must-register-psp-rpaa.html"],
)


# ------------------------------------------------------------------ 28. FINTRAC revocation response plan (2026-10-27)
# Official sources read 27 October 2026: Justice Laws (PCMLTFA and Registration Regulations current to 2026-09-30,
# PCMLTFR, S.C. 2026, c. 3 and c. 4) and fintrac-canafe.canada.ca (pages answered directly that day).
# Reuses constants defined earlier in guides_v3.py: F_UPD, F_MSB_REGISTRY, L_PCMLTFA, L_PCMLTFR, MS_REGR,
# MS_REVOKED, MS_REVIEW, MS_NOELIG.
RV_C4 = "https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2026_4/FullText.html"
RV_C3 = "https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2026_3/FullText.html"
GUIDES["fintrac-revocation-response-plan.html"] = dict(
    checked="27 October 2026",
    title="FINTRAC Revoked Your MSB Registration? Response Plan | AML Canada",
    desc="FINTRAC revoked your MSB registration? What triggers it, the 30-day review and Federal Court deadlines, who to tell, and a checklist to stop it happening.",
    crumb="Revocation response plan",
    h1="FINTRAC revoked your MSB registration: a response plan",
    lede="A revoked registration means the business can't offer the money services it was registered for. You have 30 days from receiving the decision to ask FINTRAC's Director to review it. Stop the registered services straight away, because the Act doesn't pause a revocation while a review runs.",
    label="Guide · FINTRAC",
    service="msb-registration.html",
    also=["outsourced-compliance-officer.html"],
    date="2026-10-27",
    takeaways=["Becoming ineligible revokes a registration on the day it happens, before any notice arrives.",
               "Stop the registered services at every location. The Act doesn't pause a revocation during a review.",
               "Apply in writing to FINTRAC's Director within 30 days of receiving the decision.",
               "Prevention comes down to 30-day deadlines, two-year renewals, screening owners and directors, and cooperating with examinations."],
    sections=[
        ("answer", "The short answer", f"""          <p>FINTRAC registers money services businesses (MSBs). It doesn't license them, though many people call the registration an MSB licence. When FINTRAC revokes it, the business is no longer registered, and section 77.4 of the <a href="{L_PCMLTFA}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Act</a> makes it an offence to knowingly carry on an activity you aren't registered for.</p>
          <p>For registry statuses, denied applications and expiry, see our guide to <a href="msb-registration-refused-revoked.html">denied, revoked and expired registrations</a>. This is general information, not legal advice. Talk to a lawyer about your own case.</p>"""),
        ("triggers", "What triggers a revocation", f"""          <p>The Act gives FINTRAC four routes to revoke an MSB or foreign MSB registration:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Trigger</th><th scope="col">Section</th><th scope="col">FINTRAC's role</th></tr></thead>
            <tbody>
              <tr><th scope="row">The business becomes ineligible</th><td>11.11(2)</td><td>Revoked automatically as of the day the ineligibility arises. FINTRAC must send written notice once it becomes aware.</td></tr>
              <tr><th scope="row">A clarification request goes unanswered for 30 days</th><td>11.17</td><td>May revoke</td></tr>
              <tr><th scope="row">No reasonable assistance to an examiner, or documents demanded by an examination notice not provided</th><td>11.171</td><td>May revoke</td></tr>
              <tr><th scope="row">A foreign MSB doesn't report a change to its representative for service's name or address within 30 days</th><td>11.13(2)</td><td>Must revoke</td></tr>
            </tbody>
          </table></div>
          <p>Ineligibility covers people and entities under certain sanctions, listed terrorist entities and those convicted of listed offences. Under section 3 of the <a href="{MS_REGR}" rel="noopener">Registration Regulations</a>, a corporation is also ineligible if its CEO, president, a director or a 20% owner falls into most of those groups. <a href="{MS_NOELIG}" rel="noopener">FINTRAC's eligibility page</a> lists the offences.</p>
          <p>Two Acts that received Royal Assent on March 26, 2026 changed the list. Neither change waits for an order in council, so both took effect that day and appear in the consolidated Act. The <a href="{RV_C4}" rel="noopener">Strengthening Canada's Immigration System and Borders Act</a> (S.C. 2026, c. 4) rewrote the unpaid-penalty ground. A person or entity that still hasn't paid a FINTRAC penalty and interest 30 days after all proceedings on the violation have ended is ineligible, and so is anyone acting with them to evade payment. The <a href="{RV_C3}" rel="noopener">Budget 2025 Implementation Act, No. 1</a> (S.C. 2026, c. 3) reworded the sanctions ground to refer to prohibitions under Part 1 of the Special Economic Measures Act.</p>
          <p>Every decision to revoke must be in writing with reasons (section 11.18). FINTRAC says it usually sends clarification requests by email to the contact person or representative for service on file, so an unmonitored inbox can start the 30-day clock without anyone noticing. For a foreign MSB, a notice served on its representative for service counts as served on the business (section 72.1).</p>"""),
        ("timeline", "Your response timeline", f"""          <div class="table-wrap"><table>
            <thead><tr><th scope="col">When</th><th scope="col">What to do</th><th scope="col">Basis</th></tr></thead>
            <tbody>
              <tr><th scope="row">The day the notice arrives</th><td>Record the date you received it. Stop the registered services at every location, agent and branch.</td><td>s. 77.4; review deadline runs from receipt (s. 11.3)</td></tr>
              <tr><th scope="row">First 48 hours</th><td>Identify the ground, secure records, brief agents, banks and payment partners, and instruct a lawyer</td><td>Our recommendation, not a legal deadline</td></tr>
              <tr><th scope="row">Within 30 days of receipt</th><td>Apply in writing to FINTRAC's Director for a review, with supporting information</td><td>s. 11.3(1)</td></tr>
              <tr><th scope="row">After the Director decides</th><td>Read the notice of decision, its reasons and the notice of your right of appeal</td><td>s. 11.3(3)</td></tr>
              <tr><th scope="row">Within 30 days after that decision is served</th><td>Appeal to the Federal Court, or within a longer period the Court allows</td><td>s. 11.4(1)</td></tr>
              <tr><th scope="row">No decision 90 days after the Director received your application</th><td>You may appeal within 30 days after the 90 days end</td><td>s. 11.4(2)</td></tr>
              <tr><th scope="row">For at least five years</th><td>Keep the records the Regulations require</td><td>PCMLTFR s. 148</td></tr>
            </tbody>
          </table></div>
          <h3>The first 48 hours</h3>
          <p>The 48-hour window is our recommendation. The first deadline in the Act is the 30-day review. Treat the business as unregistered from the date in the notice. For an ineligibility revocation, that is the day the ineligibility arose, which may be earlier than the notice. Neither section 11.3 nor section 11.4 says that asking for a review or appealing restores or suspends the registration. If transactions are already in progress, ask your lawyer how to deal with them before you complete any.</p>
          <p>Your agents and branches don't register separately because they appear on your list (section 11.12(2)), so the revocation reaches every location that offers services under your registration. Tell them in writing to stop. Banks and payment partners can see the change on FINTRAC's public registry, so tell them directly and give them a contact for questions. A foreign MSB should know that banks and other listed financial entities can't open or maintain an account for a foreign MSB that isn't registered (section 9.31). Customers need a plain notice that services are paused and how to reach you about funds already in progress.</p>
          <p>If the business is also a payment service provider registered with the Bank of Canada, section 53.6 requires FINTRAC to tell the Bank about the revocation as soon as feasible, and about any review or appeal and its outcome.</p>
          <h3>Records you keep</h3>
          <p>Revocation doesn't end your record keeping. The <a href="{L_PCMLTFR}" rel="noopener">Regulations</a> require most records to be kept for at least five years (section 148), and the criminal record documents filed with an application or change notice must be kept for five years after they were submitted (Registration Regulations, section 6.03). Keep your full registration file, every clarification request and reply, and your examination correspondence. Your review request will rely on them.</p>"""),
        ("review", "What a strong review request contains", f"""          <p>The application goes to FINTRAC's Review and Appeals Unit by mail, or through a secure link you get by emailing rev-app@fintrac-canafe.gc.ca. Don't put sensitive information in that first email. <a href="{MS_REVIEW}" rel="noopener">FINTRAC's reviews page</a> says the request must be in writing with an explanation and any supporting information, and that a review officer first checks it was filed within 30 days. If a lawyer files it, include a letter of authorization.</p>
          <p>The Director can confirm the decision or substitute their own, and must consider any information they deem relevant. Answer the ground FINTRAC actually gave:</p>
          <ul>
            <li><strong>Unanswered clarification request.</strong> Give the complete answers now, and show when and where the request was sent if it reached an outdated contact.</li>
            <li><strong>Examination assistance or documents.</strong> Provide the documents the notice demanded, with a log of what you provided earlier and when.</li>
            <li><strong>Ineligibility.</strong> Show who holds each role and share, with criminal record documents issued by a competent authority. For an unpaid penalty, show payment with interest.</li>
            <li><strong>Representative for service.</strong> Provide the current name and address for service and the date of the change.</li>
          </ul>
          <p>Correct anything else in your registration information that is out of date, and say in the request what you corrected.</p>"""),
        ("registry", "Public registry status and reapplying", f"""          <p><a href="{F_MSB_REGISTRY}" rel="noopener">FINTRAC's registry</a> shows the business as Revoked, and the revocation date is part of the identifying information the Registration Regulations make public (section 2). FINTRAC also keeps a separate <a href="{MS_REVOKED}" rel="noopener">list of revoked registrations</a>. Its registry page says FINTRAC updates the registry "on a monthly basis". FINTRAC keeps the information submitted for registration for 10 years after a business stops being registered (section 54.1(6)).</p>
          <p>The Act sets no waiting period before a new application, but the cause has to be fixed first. The application asks whether you have applied before (Schedule 1, Part B, item 18 of the <a href="{MS_REGR}" rel="noopener">Registration Regulations</a>), and criminal record documents must be issued no more than six months before you submit (section 6.03(1)). Our <a href="how-to-register-msb-canada.html">registration guide</a> covers the full process.</p>"""),
        ("prevention", "Prevention checklist", f"""          <ul>
            <li>Renew every two years (section 11.19), before the expiry date. <a href="{F_UPD}" rel="noopener">FINTRAC says</a> a renewal submitted before expiry keeps you Registered while it's processed. Virtual currency dealers and foreign MSBs should check the first-renewal date set by section 6.1 of the Registration Regulations.</li>
            <li>Report changes within 30 days (section 11.13), including contact details and, for a foreign MSB, the representative for service.</li>
            <li>Answer clarification requests within 30 days, and put the contact address FINTRAC has on file on a shared inbox that someone checks daily.</li>
            <li>Give examiners reasonable assistance and meet the deadlines in any document notice (sections 62(2) and 63.1). Our <a href="fintrac-examination-preparation.html">examination guide</a> explains what to prepare.</li>
            <li>Check the CEO, president, directors and anyone holding 20% or more against the ineligibility list and sanctions before appointment and on a schedule. Our guide to <a href="fintrac-msb-change-of-ownership.html">changes of ownership</a> covers new owners.</li>
            <li>Pay or resolve any FINTRAC penalty. An unpaid penalty makes the business ineligible 30 days after proceedings end. See <a href="fintrac-penalties-amps.html">FINTRAC penalties</a>.</li>
          </ul>
          <p>An <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> can own these deadlines for you, and our <a href="msb-registration.html">MSB registration service</a> handles renewals, change notices and new applications.</p>"""),
    ],
    faqs=[("Can FINTRAC revoke my MSB licence?", "FINTRAC registers MSBs rather than licensing them, and it can revoke a registration. The grounds are ineligibility, an unanswered clarification request, failing to assist an examination or provide demanded documents, and, for a foreign MSB, not reporting a change to its representative for service within 30 days."),
          ("How long do I have to challenge a FINTRAC revocation?", "30 days after you receive the decision to apply in writing to FINTRAC's Director for a review. If you disagree with the Director's decision, you have 30 days after it's served to appeal to the Federal Court, or a longer period the Court allows."),
          ("Can I keep operating while FINTRAC reviews the revocation?", "The Act doesn't say a review or appeal restores or suspends the registration, and knowingly carrying on an activity you aren't registered for is an offence under section 77.4 of the Act. Plan on being unregistered and ask a lawyer about your situation."),
          ("Will customers and banks see that my registration was revoked?", "Yes. FINTRAC's public registry shows the Revoked status and the revocation date, and FINTRAC also publishes a list of businesses with revoked registrations. FINTRAC says it updates the registry monthly."),
          ("Does FINTRAC tell the Bank of Canada about a revocation?", "If the business is a payment service provider registered with the Bank of Canada, the Act requires FINTRAC to notify the Bank as soon as feasible, and to report any review or appeal and its outcome.")],
    sources=[("FINTRAC, Reviews and appeals", MS_REVIEW), ("FINTRAC, Money services businesses with revoked registration", MS_REVOKED),
             ("FINTRAC, Money Services Business Registry", F_MSB_REGISTRY),
             ("FINTRAC, Answer clarification requests, update, renew or cancel your registration", F_UPD),
             ("FINTRAC, Who is not eligible to register", MS_NOELIG),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Registration Regulations", MS_REGR),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations", L_PCMLTFR),
             ("Strengthening Canada's Immigration System and Borders Act, S.C. 2026, c. 4", RV_C4),
             ("Budget 2025 Implementation Act, No. 1, S.C. 2026, c. 3", RV_C3)],
    related=["msb-registration-refused-revoked.html", "fintrac-examination-preparation.html", "fintrac-msb-change-of-ownership.html"],
)


# ------------------------------------------------------------------ RPAA 5. compliance frameworks (hub)
# Official sources read 27 October 2026. Justice Laws texts: Act current to 2026-09-30 (last amended
# 2026-03-26); Regulations current to 2026-09-30 (last amended 2025-09-08). Bank of Canada pages and PDFs
# fetched the same day. Prefix FW_ avoids clashes with names above.
FW_ACT = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
FW_REGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"
FW_SUP = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/supervisory-framework/"
FW_FAQ = "https://www.bankofcanada.ca/2026/11/frequently-asked-questions-about-retail-payments-supervision/"
FW_ORIR = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/operational-risk-and-incident-response.pdf"
FW_ORIR_GLANCE = ("https://www.bankofcanada.ca/wp-content/uploads/2025/02/"
                  "Operational-risk-and-incident-response-At-a-glance.pdf")
FW_SIGCHG = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/Notice-of-significant-change-or-new-activity.pdf"
FW_INC = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/Incident-notification.pdf"

GUIDES["rpaa-compliance-frameworks.html"] = dict(
    checked="27 October 2026",
    title="RPAA Compliance Frameworks: What a PSP Needs | AML Canada",
    desc="The RPAA frameworks a payment service provider needs: risk management and incident response, safeguarding, third parties, governance, records and reports.",
    crumb="RPAA compliance frameworks",
    h1="The RPAA compliance frameworks a PSP needs",
    lede="Every payment service provider needs a written risk management and incident response framework, and one that holds end-user funds also needs a safeguarding-of-funds framework. Third parties, agents and the senior officer's role are built into those two documents. Record keeping rules cover both, and the annual report, change notices and incident notices draw on them.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    also=["rpaa-registration.html"],
    date="2026-10-27",
    takeaways=["Every PSP needs a written risk management and incident response framework under section 17 of the RPAA and section 5 of the regulations.",
               "A PSP that holds end-user funds also needs a safeguarding-of-funds framework under section 15 of the regulations.",
               "Both frameworks are approved by the senior officer and any board at least once a year, and by the senior officer after each material change.",
               "The framework can span several documents or adapt a parent company's, as long as it meets the RPAA, the regulations and the Bank's guideline."],
    sections=[
        ("answer", "The frameworks at a glance", f"""          <p>The <a href="{FW_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA) and the <a href="{FW_REGS}" rel="noopener">Retail Payment Activities Regulations</a> require two written frameworks. Every payment service provider (PSP) needs a risk management and incident response framework. A PSP that holds end-user funds also needs a safeguarding-of-funds framework. The Bank of Canada's <a href="{FW_SUP}" rel="noopener">supervisory framework</a> says both requirements came into force on September 8, 2025.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Framework or obligation</th><th scope="col">Required by</th><th scope="col">Applies to</th><th scope="col">Review cycle or retention</th><th scope="col">Approver</th></tr></thead>
            <tbody>
              <tr><th scope="row">Risk management and incident response framework</th><td>RPAA s.17(1); Regulations ss.5 to 9</td><td>Every PSP</td><td>At least yearly and before any material change</td><td>Senior officer yearly and after each material change; board, if any, yearly</td></tr>
              <tr><th scope="row">Independent review of that framework</th><td>Regulations s.10</td><td>PSPs with an internal or external auditor</td><td>At least every three years</td><td>Gaps reported to the senior officer</td></tr>
              <tr><th scope="row">Third-party service provider assessments</th><td>Regulations s.5(3)</td><td>PSPs receiving services related to a payment function</td><td>Yearly, and before signing, renewing, extending or substantially amending a contract</td><td>Part of the risk framework</td></tr>
              <tr><th scope="row">Agent and mandatary criteria</th><td>Regulations s.5(4)</td><td>PSPs that use agents or mandataries</td><td>Each agent assessed at least yearly</td><td>Part of the risk framework</td></tr>
              <tr><th scope="row">Safeguarding-of-funds framework</th><td>RPAA s.20(1); Regulations ss.15 to 17</td><td>PSPs that hold end-user funds</td><td>Yearly; after changing the means of safeguarding; after material changes to safeguarding accounts, insurers or guarantors. Independent review every three years</td><td>Senior officer yearly and after each material change; board, if any, yearly</td></tr>
              <tr><th scope="row">Records</th><td>Regulations ss.40 to 42</td><td>Every PSP</td><td>Kept until five years after they stop showing current compliance</td><td>Not specified</td></tr>
            </tbody>
          </table></div>"""),
        ("risk", "The risk management and incident response framework", f"""          <p>Section 17 of the Act requires this framework of every PSP, and the Bank can assess it and list corrective measures. Section 5 of the regulations says it must be in writing and must:</p>
          <ul>
            <li>set objectives for keeping your payment activities available and preserving their integrity and confidentiality, with measurable reliability targets and indicators;</li>
            <li>identify the human and financial resources needed, including skills and training;</li>
            <li>allocate roles for normal operations and for incidents, with someone to challenge and oversee each role;</li>
            <li>identify your assets and business processes and classify them by sensitivity and criticality;</li>
            <li>identify your operational risks and their causes in eleven named areas, including business continuity and resilience, cybersecurity, fraud and third parties;</li>
            <li>describe the controls for those risks and the continuous monitoring that detects incidents and lapses;</li>
            <li>set out an incident response and recovery plan, including manual workarounds if primary systems fail, root cause investigation and a record of each incident.</li>
          </ul>
          <p>All of it must be proportionate to the impact a breakdown would have on end users and other PSPs. The Bank's <a href="{FW_ORIR_GLANCE}" rel="noopener">At a glance summary</a> lists factors to tailor it to, such as your size, technology and risks. Sections 6 and 7 require you to keep it available to everyone with a role in it and to train them. Section 8 requires a review at least once a year and before any material change, with findings sent to the senior officer for approval. Section 9 requires a testing methodology that covers high-likelihood and high-impact risks, with a record of each test. If you have an internal or external auditor, section 10 adds an independent review at least every three years. Our <a href="rpaa-incident-reporting.html">incident reporting guide</a> covers the notices.</p>"""),
        ("third-parties", "Third-party service providers, agents and mandataries", f"""          <p>Under subsection 5(3) of the regulations, you assess each third-party service provider that supports a payment function at least once a year, and before you enter into, renew, extend or substantially amend its contract. The assessment covers how it protects your data, the security of its connections to your systems, how it tells you about changes and breaches, how you monitor it, and its own risk management. Record the dates, scope and findings, and allocate responsibilities, including for data.</p>
          <p>Subsection 5(4) requires criteria that agents and mandataries must meet, a ban on using any that don't, and a recorded assessment at least once a year. The Bank's <a href="{FW_ORIR}" rel="noopener">operational risk guideline</a> says an affiliate that provides payment-related services under a contract should be treated as a third-party service provider. Its <a href="{FW_FAQ}" rel="noopener">FAQ</a> adds that a bank can be one too. Section 87 of the Act makes you liable for violations committed by your third-party service providers, agents and mandataries within the scope of their role.</p>"""),
        ("safeguarding", "The safeguarding-of-funds framework", f"""          <p>Only PSPs that hold end-user funds need this framework. Under section 15 of the regulations it must aim for reliable access to funds without delay, and for paying end users as soon as feasible if you become insolvent. It includes a ledger showing each end user's funds at the end of each day, how an insolvency administrator would get access to your records and contact end users, the procedures for returning funds, and an analysis of legal and operational risks. Unless the PSP is an individual, it names a senior officer responsible for safeguarding. Section 17 requires an independent review at least every three years. Our <a href="rpaa-safeguarding-end-user-funds.html">safeguarding guide</a> covers trust accounts, insurance and guarantees.</p>"""),
        ("governance", "Governance: the senior officer and the board", f"""          <p>Unless the PSP is an individual, the risk framework must make a senior officer responsible for overseeing compliance with the framework and incident notice rules, and for overseeing material decisions on operational risks and incidents. The <a href="{FW_FAQ}" rel="noopener">Bank's FAQ</a> quotes the definition in section 1 of the regulations. A senior officer is:</p>
          <ul>
            <li>a board member who is also a full-time employee;</li>
            <li>the CEO, COO, CFO, president, chief risk officer or another officer the definition lists, or someone performing similar functions; or</li>
            <li>any other officer who reports directly to the board, CEO or COO.</li>
          </ul>
          <p>The senior officer doesn't have to be in Canada.</p>
          <p>The senior officer receives review findings for approval, the record of each test, the gaps found by an independent review and information about incidents. The senior officer and the board, if you have one, approve each framework at least once a year, and the senior officer approves it again after each material change. The Bank's guideline says every significant change should count as material.</p>"""),
        ("records", "Record keeping", f"""          <p>Section 40 of the regulations requires records sufficient to show that you comply with the Act and regulations, kept in a form the Bank can understand. You keep them until five years after the day they stop showing current compliance. Section 41 requires reasonable measures against loss, falsification and unauthorized access, and section 42 extends both rules to records held by your agents and third-party service providers, which must stay accessible to you.</p>"""),
        ("reporting", "Reports and notices tied to the frameworks", f"""          <p>Three filings rely on the frameworks:</p>
          <ul>
            <li>The <a href="rpaa-annual-report.html">annual report</a>, required by section 21 of the Act and due by March 31 for the previous calendar year (regulations section 18). It asks about your risk framework and, if you hold funds, your safeguarding.</li>
            <li>A significant change or new activity notice, at least five business days ahead (regulations section 20). A change is significant if it could reasonably be expected to have a material impact on operational risks or safeguarding. The notice lists the framework documents you changed and, if you have senior officers, confirms one approved the change. The Bank's <a href="{FW_SIGCHG}" rel="noopener">significant change guideline</a> gives examples such as switching from a trust account to insurance. Its paragraph 3.3 adds changes that may qualify depending on your circumstances, such as entering, amending or ending a third-party service provider agreement, or switching cloud providers.</li>
            <li>Incident notices. Section 18 of the Act requires you to notify the Bank and each materially affected end user, PSP or designated clearing house without delay. The Bank's <a href="{FW_INC}" rel="noopener">incident notification guideline</a> sets the outer limit at 48 hours after you determine the incident is material.</li>
          </ul>
          <p>Changes to your list of agents, or to third-party service providers that materially affect your operational risks or safeguarding, are also reported to the Bank within 30 days under section 59 of the Act and section 35 of the regulations.</p>"""),
        ("gaps", "Gaps to check", f"""          <p>The <a href="{FW_FAQ}" rel="noopener">Bank's FAQ</a> allows a framework spread over several documents, or an existing or parent-company framework that meets the requirements. Before the Bank asks for your policies in a desk or on-site assessment, check for these gaps:</p>
          <ul>
            <li>Objectives with no measurable reliability targets or indicators.</li>
            <li>Reviews held once a year but not before material changes.</li>
            <li>Tests with no record of methodology, results or follow-up.</li>
            <li>Third parties assessed only at onboarding, or affiliates and banks left off the list.</li>
            <li>No written criteria for agents, or no annual agent assessment.</li>
            <li>A senior officer who doesn't meet the definition, or approvals with no record.</li>
            <li>A safeguarding framework not reviewed after an account or insurer change.</li>
          </ul>
          <p>The schedule to the regulations classifies a breach of section 17(1) of the Act, read with section 5 of the regulations, as a very serious violation. Paragraph 48(1)(b) of the regulations sets the penalty for a very serious violation at up to $10,000,000. Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> (US$3,500) covers each framework on this page, plus the annual report and change notices. If you haven't registered yet, start with <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a> and our <a href="rpaa-registration.html">RPAA registration</a> service.</p>"""),
    ],
    faqs=[("Does every PSP need a risk management and incident response framework?", "Yes. Section 17 of the RPAA requires every payment service provider that performs retail payment activities to have one. Only the safeguarding-of-funds framework is limited to PSPs that hold end-user funds."),
          ("Does the framework have to be one document?", "No. The Bank's FAQ says it need not be a single document, provided it meets the guideline. The Bank doesn't plan to publish an example framework."),
          ("Can a PSP use its parent company's framework?", "Yes, if it meets the RPAA, the regulations and the Bank's guideline. If adopting it leaves gaps, the guideline says the PSP must change the framework or add supplementary arrangements."),
          ("Who approves the RPAA frameworks?", "The senior officer and the board of directors, if there is one, at least once a year. The senior officer also approves each framework after every material change."),
          ("Is an independent review of the risk framework always required?", "Only for PSPs that have an internal or external auditor, at least every three years. A PSP that holds end-user funds needs an independent review of safeguarding compliance at least every three years regardless.")],
    sources=[("Retail Payment Activities Act", FW_ACT), ("Retail Payment Activities Regulations", FW_REGS),
             ("Bank of Canada, Supervisory framework", FW_SUP), ("Bank of Canada, Operational risk and incident response guideline", FW_ORIR),
             ("Bank of Canada, Operational risk and incident response: At a glance", FW_ORIR_GLANCE),
             ("Bank of Canada, Notice of significant change or new activity guideline", FW_SIGCHG),
             ("Bank of Canada, Incident notification guideline", FW_INC),
             ("Bank of Canada, Retail payments supervision FAQ", FW_FAQ)],
    related=["rpaa-safeguarding-end-user-funds.html", "rpaa-incident-reporting.html", "rpaa-outsourcing-risk-management-psp.html"],
)


# Dated posts (Latest updates) render with the same template; newest first.
from posts_v3 import POSTS  # noqa: E402

for _k, _v in POSTS.items():
    _v.setdefault("kind", "update")
GUIDES = {**POSTS, **GUIDES}
# Newest first everywhere guides are listed; same-day guides keep newest-added first.
# ------------------------------------------------------------------ 25. MSB licence in Canada (2026-10-25)
F_PUBLIC_MSB = "https://fintrac-canafe.canada.ca/public/businesses-entreprises-eng"
GUIDES["msb-licence-canada.html"] = dict(
    modified="2026-10-25",
    checked="25 October 2026",
    title="Is There an MSB Licence in Canada? | AML Canada",
    desc="Is there an MSB licence in Canada? FINTRAC registers money services businesses but doesn't license them. What that means, and where licences do apply.",
    crumb="MSB licence vs registration",
    h1="Is there an MSB licence in Canada?",
    lede="People search for a Canadian \"MSB licence\". What FINTRAC actually gives a money services business is a registration, and the difference matters when you buy, bank or advertise one.",
    label="Guide · MSB registration",
    service="msb-registration.html",
    also=["buy-or-register-msb-canada.html"],
    takeaways=["FINTRAC registers MSBs. It doesn't issue licences or certificates.",
               "Registration is valid for two years and changes are reported within 30 days.",
               "Quebec licenses MSBs separately, and PSPs may also register with the Bank of Canada.",
               "Registration isn't an endorsement and doesn't come with banking."],
    sections=[
        ("answer", "The short answer", f"""          <p>Canada has no federal MSB licence. A money services business registers with FINTRAC before it starts operating, and FINTRAC lists it on its public <a href="{F_MSB_REGISTRY}" rel="noopener">MSB registry</a>. FINTRAC says registration \"does not indicate that FINTRAC endorses or licenses the business\" and only shows that the business has met the legal requirements to register. It also says it doesn't issue licences or certificates of registration.</p>
          <p>\"MSB licence\" is still the phrase most people use, including banks and payment partners. When they say it, they usually mean an active FINTRAC registration for the services the business offers.</p>"""),
        ("who", "Who has to register", f"""          <p>A business that offers any of these services to the public in Canada must register with FINTRAC before it begins, and a business abroad that directs and provides them to people in Canada registers as a <a href="foreign-msb-registration-canada.html">foreign MSB</a>:</p>
{MSB_ACTIVITIES}
          <p>FINTRAC says that even a business already registered or licensed as an MSB elsewhere must still register with FINTRAC. See <a href="{F_MSB}" rel="noopener">FINTRAC's MSB page</a>.</p>"""),
        ("means", "What a registration gives you, and what it doesn't", """          <div class="table-wrap"><table>
            <thead><tr><th scope="col">A FINTRAC registration</th><th scope="col">Means</th></tr></thead>
            <tbody>
              <tr><th scope="row">Is</th><td>Your legal permission to offer the registered money services, once FINTRAC has accepted your application, and a public listing on the MSB registry</td></tr>
              <tr><th scope="row">Lasts</th><td>Two years. You must renew before it expires</td></tr>
              <tr><th scope="row">Requires</th><td>Updates within 30 days when your registration information changes, and a compliance program, compliance officer, reporting and record keeping from the day you operate</td></tr>
              <tr><th scope="row">Isn't</th><td>A licence, a certificate or an endorsement by FINTRAC</td></tr>
              <tr><th scope="row">Doesn't include</th><td>A bank account or payment partners. They make their own decisions</td></tr>
            </tbody>
          </table></div>"""),
        ("licences", "Where licences and other registrations do apply", f"""          <ul>
            <li><strong>Quebec.</strong> Money-services businesses operating in Quebec also need a licence from <a href="{RQ_MSB}" rel="noopener">Revenu Québec</a>, on top of FINTRAC registration.</li>
            <li><strong>Payment service providers.</strong> A business that holds funds for users or transfers funds at their request may also have to register with the Bank of Canada under the <a href="{L_RPAA}" rel="noopener">Retail Payment Activities Act</a>. See <a href="rpaa-vs-fintrac-msb-registration.html">RPAA vs FINTRAC MSB registration</a>.</li>
            <li><strong>Crypto trading platforms.</strong> These also deal with provincial securities regulators. See <a href="crypto-registration-canada.html">crypto registration in Canada</a>.</li>
            <li><strong>British Columbia.</strong> B.C. has passed a Money Services Businesses Act that isn't in force yet. See <a href="ontario-vs-bc-msb-registration.html">Ontario vs B.C.</a></li>
          </ul>"""),
        ("get", "How to get registered", """          <p>You prepare the business information FINTRAC asks for, including the services, owners, directors and compliance officer, gather criminal record checks for the people FINTRAC names, and apply online. FINTRAC says most complete applications are processed within three months. In our experience it has taken from about a week to seven months. FINTRAC charges nothing to register. Our fee to prepare and submit it is a fixed US$3,500. The full steps are in <a href="how-to-register-msb-canada.html">how to register an MSB in Canada</a>.</p>
          <p>The other route is to buy a company that's already registered. See <a href="buy-or-register-msb-canada.html">buy or register an MSB</a> and the companies on <a href="msb-for-sale.html#available">MSB for sale</a>.</p>"""),
        ("advertising", "Describing your registration accurately", f"""          <p>Because registration isn't an endorsement, don't present it as one in your marketing or in what you tell clients and partners. Say that the business is registered with FINTRAC as a money services business and give the registration number, which anyone can check on the registry. FINTRAC also has a <a href="{F_PUBLIC_MSB}" rel="noopener">page for the public</a> on dealing with MSBs.</p>"""),
    ],
    faqs=[("Is there an MSB licence in Canada?", "Not federally. FINTRAC registers money services businesses and says it doesn't issue licences or certificates. Quebec separately licenses money-services businesses through Revenu Québec."),
          ("How long is a FINTRAC MSB registration valid?", "Two years. You must renew it before it expires, and report changes to your registration information within 30 days."),
          ("How much does an MSB licence cost in Canada?", "FINTRAC charges nothing to register. Our fixed fee to prepare and submit a registration is US$3,500. Registered companies for sale start from €28,000."),
          ("Does FINTRAC registration mean the business is approved?", "It means the business met the legal requirements to register. FINTRAC says registration doesn't mean it endorses or licenses the business."),
          ("Do I need a licence from the Bank of Canada too?", "If you hold funds for users or transfer funds at their request, you may need to register as a payment service provider under the RPAA. That's a registration, separate from FINTRAC's.")],
    sources=[("FINTRAC, Money Services Business Registry", F_MSB_REGISTRY), ("FINTRAC, Money services businesses", F_MSB), ("Register your MSB or FMSB", F_REG),
             ("Update, renew or cancel your registration", F_UPD), ("FINTRAC, Conducting transactions with an MSB", F_PUBLIC_MSB),
             ("Revenu Québec, Money-services business licence", RQ_MSB), ("Retail Payment Activities Act", L_RPAA)],
    related=["how-to-register-msb-canada.html", "rpaa-vs-fintrac-msb-registration.html", "psp-licence-canada.html"],
)

# ------------------------------------------------------------------ 26. Ready-made MSB company (2026-10-25)
GUIDES["ready-made-msb-company-canada.html"] = dict(
    modified="2026-10-25",
    checked="25 October 2026",
    title="MSB Seller Claims to Question Before a Deposit | AML Canada",
    desc="What should come with a FINTRAC-registered MSB company, what drives the price, and the seller claims to question before you pay a deposit.",
    crumb="MSB seller claims",
    h1="Buying a registered MSB company: what should come with it and which claims to question",
    lede="A ready-made MSB is a Canadian company that's already registered with FINTRAC, sold through a share purchase. Here's what should come with one, and which sales claims don't hold up.",
    label="Guide · Acquisition",
    service="msb-for-sale.html",
    also=["buy-or-register-msb-canada.html"],
    takeaways=["You buy the company's shares. The registration stays with the company.",
               "Ask for the legal name and MSB registration number before any deposit.",
               "Changes such as new owners and directors go to FINTRAC within 30 days.",
               "A registration doesn't come with a bank account."],
    sections=[
        ("what", "What \"ready-made\" means", """          <p>A ready-made MSB is a Canadian corporation, usually newly incorporated and with no trading history, that a seller has already registered with FINTRAC as a money services business. You acquire it by buying all its shares. The FINTRAC registration belongs to the registered business, so it stays with the company; it can't be moved to a company of yours.</p>
          <p>The appeal is starting from a company already on the FINTRAC registry instead of waiting for a new application. The trade-off is that you take on whatever comes with the company, so the checks come before the price.</p>"""),
        ("included", "What should come with it", """          <ul>
            <li>the certificate and articles of incorporation, the minute book and the share register;</li>
            <li>FINTRAC's registration approval and the company's listing on the public registry (new registrations can take up to a month to appear);</li>
            <li>the share purchase agreement and the share transfer documents;</li>
            <li>the change filings to FINTRAC after closing;</li>
            <li>any compliance documents, reviewed and rewritten for your business. A program written for nobody in particular won't fit yours.</li>
          </ul>"""),
        ("claims", "Claims to question", """          <div class="table-wrap"><table>
            <thead><tr><th scope="col">You may hear</th><th scope="col">What to know</th></tr></thead>
            <tbody>
              <tr><th scope="row">\"Licensed by FINTRAC\"</th><td>FINTRAC registers MSBs and says it doesn't issue licences or endorse businesses. See <a href="msb-licence-canada.html">MSB licence in Canada</a></td></tr>
              <tr><th scope="row">\"Start trading the same day\"</th><td>The new owners, directors and compliance officer are reported within 30 days, and the business needs a compliance program, a compliance officer and banking before it operates</td></tr>
              <tr><th scope="row">\"Bank account included\"</th><td>Registration doesn't guarantee banking. An existing account may not survive a change of control. Ask the bank, not the seller</td></tr>
              <tr><th scope="row">\"The licence transfers to your company\"</th><td>It doesn't. The registration stays with the company whose shares you buy</td></tr>
              <tr><th scope="row">\"PSP included\"</th><td>Bank of Canada registration under the RPAA is separate from FINTRAC registration. If the company has it, it must be re-registered before the purchase closes</td></tr>
            </tbody>
          </table></div>"""),
        ("price", "What drives the price", """          <p>The registered services, how long is left before the registration expires, whether the company has traded and how clean its records are, whether it's also registered with the Bank of Canada, and what's included after closing. Our registered companies start from €28,000. Registering a new MSB instead is our fixed US$3,500, with no FINTRAC fee. See <a href="buy-or-register-msb-canada.html">buy or register</a>.</p>"""),
        ("before-deposit", "Before you pay a deposit", f"""          <ol>
            <li>Get the legal name and MSB registration number, under an NDA if the seller asks.</li>
            <li>Check the status, services and expiry date on <a href="{F_MSB_REGISTRY}" rel="noopener">FINTRAC's registry</a>.</li>
            <li>Confirm that the new owners, directors, CEO and president can provide criminal record checks and aren't ineligible under PCMLTFA s.11.11.</li>
            <li>Ask whether the company is registered with the Bank of Canada, and plan any re-registration.</li>
            <li>Read the share purchase agreement for warranties about the company's history.</li>
          </ol>
          <p>The full list is in our <a href="buying-an-msb-canada.html">MSB due-diligence checklist</a>. The companies we have now are on <a href="msb-for-sale.html#available">ready-made MSBs for sale</a>.</p>"""),
    ],
    faqs=[("What is a ready-made MSB in Canada?", "A Canadian company already registered with FINTRAC as a money services business, sold by transferring its shares. The registration stays with the company."),
          ("How much does a ready-made MSB cost?", "Our registered companies start from €28,000. The price depends on the registered services, the time left on the registration, the company's history and any Bank of Canada registration."),
          ("Does a ready-made MSB come with a bank account?", "Not reliably. FINTRAC registration doesn't guarantee banking, and an existing account may not continue after a change of control."),
          ("Can I start operating right after the purchase?", "Only once you have a compliance program and compliance officer that fit the new owners, and banking in place. The changes are reported to FINTRAC within 30 days.")],
    sources=[("FINTRAC, Money Services Business Registry", F_MSB_REGISTRY), ("Register your MSB or FMSB", F_REG), ("Update, renew or cancel your registration", F_UPD),
             ("PCMLTFA", L_PCMLTFA), ("Bank of Canada, Acquisitions of control and prescribed changes", B_ACQ)],
    related=["buying-an-msb-canada.html", "msb-licence-canada.html", "fintrac-msb-change-of-ownership.html"],
)

# ------------------------------------------------------------------ 27. FINTRAC change of ownership (2026-10-25)
GUIDES["fintrac-msb-change-of-ownership.html"] = dict(
    modified="2026-10-25",
    checked="25 October 2026",
    title="FINTRAC MSB Change of Ownership: 30-Day Updates | AML Canada",
    desc="What to report to FINTRAC after an MSB changes owners, directors or compliance officer: the 30-day rule, the change form, eligibility and RPAA re-registration.",
    crumb="Change of ownership",
    h1="FINTRAC MSB change of ownership: what to report and when",
    lede="When a registered money services business changes hands, its registration stays with the company, but FINTRAC has to be told about the changes within 30 days.",
    label="Guide · MSB registration",
    service="msb-for-sale.html",
    also=["sell-your-msb.html", "msb-registration.html"],
    takeaways=["Report changes to your registration information within 30 days.",
               "Use FINTRAC's change form; FINTRAC may follow up with questions.",
               "New owners and managers must not be ineligible under s.11.11.",
               "A registered PSP is re-registered by the Bank of Canada before closing."],
    sections=[
        ("rule", "The 30-day rule", f"""          <p>A registered MSB must keep its registration information up to date. When it changes, FINTRAC must be told within 30 days, using its change form: \"Request to update registration information for a money services business or foreign money services business\". See <a href="{F_UPD}" rel="noopener">FINTRAC, Update, renew or cancel your registration</a>.</p>
          <p>A sale usually changes several things at once: the owners, the directors and senior officers, often the compliance officer, and sometimes the address, agents or services. Report them together if you can, and keep a record of what was sent and when.</p>"""),
        ("eligibility", "Eligibility of the new people", f"""          <p>Under section 11.11 of the <a href="{L_PCMLTFA}" rel="noopener">PCMLTFA</a>, some persons and entities can't be registered, for example a corporation whose director, CEO, president or 20%+ owner has been convicted of certain offences. If a change of ownership makes the business ineligible, its registration is revoked. FINTRAC asks for criminal record checks for the CEO, the president, each director and anyone owning or controlling 20% or more, with certified translations for any not in English or French. Start these for the incoming people before closing; checks from abroad take longest.</p>"""),
        ("questions", "If FINTRAC asks questions", """          <p>FINTRAC may send a clarification request about the changes. You have 30 days to respond. If a business doesn't answer, or doesn't report changes in time, its registration can be revoked or denied. For a foreign MSB, FINTRAC says registration will be revoked or denied if a change to the representative for service's name or address isn't reported within 30 days.</p>"""),
        ("rpaa", "If the company is also a registered PSP", f"""          <p>If the company is registered with the Bank of Canada under the Retail Payment Activities Act, a planned acquisition of control is different: the company must apply again and be registered before the acquisition closes (RPAA s.24). Allow time for this, because it can include a national security review. See the <a href="{B_ACQ}" rel="noopener">Bank of Canada's guidance</a>.</p>"""),
        ("order", "A workable order of events", """          <ol>
            <li>Before signing: due diligence, criminal record checks for the incoming people, and any Bank of Canada re-registration.</li>
            <li>Closing: share transfer, new directors and officers appointed, corporate registers updated.</li>
            <li>Within 30 days: FINTRAC change form covering owners, directors, officers, compliance officer and any other changed details.</li>
            <li>Straight after: compliance program, risk assessment and policies updated for the new owners, and staff training if people changed.</li>
            <li>Diary the registration renewal date. Registration must be renewed before it expires.</li>
          </ol>"""),
        ("help", "How we help", """          <p>We prepare and file the FINTRAC change filings for clients who buy one of our <a href="msb-for-sale.html#available">registered MSBs</a> or who <a href="sell-your-msb.html">sell an MSB</a> through us. We also rewrite the <a href="compliance-programs.html">compliance program</a> for the new owners and can act as the <a href="outsourced-compliance-officer.html">compliance officer</a>.</p>"""),
    ],
    faqs=[("How long do I have to tell FINTRAC about a change of ownership?", "30 days from the change, using FINTRAC's change form for MSB registration information."),
          ("Does the MSB need to register again after a share sale?", "No. The registration stays with the company. The changes are reported to FINTRAC within 30 days. A company that buys the business's assets instead needs its own registration."),
          ("What happens if we report late?", "FINTRAC says failing to keep registration information up to date can lead to administrative monetary penalties or other consequences, and registration can be revoked or denied."),
          ("What if the company is registered with the Bank of Canada?", "Then an acquisition of control needs re-registration by the Bank of Canada before closing, under RPAA section 24.")],
    sources=[("FINTRAC, Update, renew or cancel your registration", F_UPD), ("Register your MSB or FMSB", F_REG), ("FINTRAC, Money Services Business Registry", F_MSB_REGISTRY),
             ("PCMLTFA", L_PCMLTFA), ("Bank of Canada, Acquisitions of control and prescribed changes", B_ACQ)],
    related=["buying-an-msb-canada.html", "ready-made-msb-company-canada.html", "msb-registration-refused-revoked.html"],
)



# ------------------------------------------------------------------ Bank of Canada supervision update guides (checked 3 November 2026)

# ------------------------------------------------------------------ psp-connect-guide.html (2026-11-03)
# ------------------------------------------------------------------ RPAA: PSP Connect guide (checked 3 November 2026)
# Appended to guides_v3.py. Reuses RP_* and B_ACQ defined above; new sources use the PC2_ prefix.
PC2_PORTAL = "https://rps.bankofcanada.ca/"
PC2_USERS = "https://rps.bankofcanada.ca/PSPConnectAuthorizedUserAccess.pdf"
PC2_TOU = "https://rps.bankofcanada.ca/TermsofUseandDisclaimers.pdf"
PC2_SC_GUIDE = ("https://www.bankofcanada.ca/wp-content/uploads/2025/05/"
                "how-complete-notice-significant-change-new-activity-a-step-by-step-guide.pdf")
PC2_AMEND = "https://www.bankofcanada.ca/2024/10/amendments-to-registration-applications/"
PC2_REVIEW = "https://www.bankofcanada.ca/2025/01/reviews-and-appeals/"
PC2_INQ = "https://www.bankofcanada.ca/about/contact-information/general-inquiries/"

GUIDES["psp-connect-guide.html"] = dict(
    checked="3 November 2026",
    title="PSP Connect Guide: Users, Filings and Help | AML Canada",
    desc="PSP Connect guide for PSPs: who can access it, how to change the primary contact, what you file there and when, and when to call the Service Desk.",
    crumb="PSP Connect guide",
    h1="PSP Connect: a practical guide for payment service providers",
    lede="PSP Connect is the Bank of Canada's online portal where payment service providers register, file their RPAA reports and notices, and receive messages from supervisors. As of 3 November 2026, this guide explains who can use your account, how messages and the primary contact work, what you file there and by when, and where to go when the portal misbehaves.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    date="2026-11-03",
    takeaways=["The regulations require the application, annual report, incident notices, significant change notices and registration information changes to go through PSP Connect.",
               "Organization administrators add and remove users. Bank staff said a PSP can have more than one, and the primary contact is changed through the Service Desk.",
               "Every authorized user can see the account's messages, but automated messages still go to the primary contact, so keep that person current.",
               "Use the Service Desk for technical problems and your usual regulatory channel for policy questions, and check the sign-in banner first."],
    sections=[
        ("what", "What is PSP Connect used for?", f"""          <p>PSP Connect is the electronic system the Bank of Canada provides for payment service providers (PSPs) to apply for registration and meet their reporting duties under the <a href="{RP_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA). It sits at <a href="{PC2_PORTAL}" rel="noopener">rps.bankofcanada.ca</a>, and the Bank's <a href="{RP_FW}" rel="noopener">supervisory framework</a> describes it as the PSP's main channel for communicating with the Bank.</p>
          <p>The <a href="{RP_REGS}" rel="noopener">Retail Payment Activities Regulations</a> (RPAR) require these filings to go through the electronic system the Bank provides:</p>
          <ul>
            <li>the registration application (RPAR s. 24(1));</li>
            <li>incident notices to the Bank (RPAR s. 11(1));</li>
            <li>the annual report (RPAR s. 18(2));</li>
            <li>notices of significant change or new activity (RPAR s. 20(1)(b));</li>
            <li>notices of change in registration information (RPAR s. 35(b)).</li>
          </ul>
          <p>The Bank's <a href="{RP_REMIND}" rel="noopener">June 29, 2026 reminder</a> repeats that all reports and notifications go through the portal. If you haven't applied yet, our guide on <a href="rpaa-registration-guide.html">how to apply for RPAA registration</a> walks through the application in PSP Connect step by step.</p>"""),
        ("access", "Who can access a PSP Connect account?", f"""          <p>Any individual the PSP authorizes can use its account, including employees and third-party contractors, once they register and accept the terms of use. The person who creates the account is treated as the organization's administrator, according to the Bank's <a href="{RP_REG_GUIDE}" rel="noopener">registration step-by-step guide</a>, and other people are added from "User Profile" under "My account".</p>
          <p>The Bank's <a href="{PC2_USERS}" rel="noopener">authorized user access bulletin</a> (November 2024) sets out five roles:</p>
          <ul>
            <li><strong>Org admin.</strong> Can do everything in the account and can add a user in any role.</li>
            <li><strong>Registration.</strong> Submits the application, changes application or registration information, and requests a Governor's review of a refusal or revocation.</li>
            <li><strong>Risk.</strong> Submits annual reports, incident notices and significant change notices, and handles assessment communications.</li>
            <li><strong>Enforcement.</strong> Requests a Governor's review of a notice of violation or notice of default and reports progress under a compliance agreement.</li>
            <li><strong>Authorized payment.</strong> Submits payment details for an administrative monetary penalty and signs up for pre-authorized debit.</li>
          </ul>
          <p>Bank staff said at the Bank's 2 November 2026 supervision update that adding and removing users is handled by the PSP's own organization administrator, and that a PSP can have more than one. The <a href="{PC2_TOU}" rel="noopener">PSP Connect terms of use</a> require you to deactivate a user who is no longer authorized. They also make the PSP responsible for what its users do in the account.</p>"""),
        ("contact", "Who is the primary contact, and how do you change it?", f"""          <p>The primary contact is the person who receives the Bank's automated messages from PSP Connect. Bank staff said at the 2 November 2026 session that you change the primary contact by contacting the Service Desk, adding that "it's a quick change on our end."</p>
          <p>Email delivery also matters for enforcement notices. Section 51 of the RPAR lets the Bank serve a notice under Part 5 of the Act, such as a notice of violation, through its electronic system. It posts the notice there and emails the PSP's last known email address. The notice is deemed served on the day that email is delivered. Review requests are due within 30 days, so a mailbox nobody reads can eat into that window.</p>
          <p>Change the primary contact as soon as that person leaves or changes role, and add the sender named in the registration guide, rps-spd@em5388.rps-spd.bank-banque-canada.ca, to your approved senders. Incident notices have their own contact: the <a href="{RP_INC_GUIDE}" rel="noopener">incident notice guide</a> says each one names a primary contact picked from your PSP Connect contacts, and only an administrator can add new contact details.</p>"""),
        ("messages", "Who can see messages in the Message Centre?", f"""          <p>All authorized users on a PSP's account can see its portal messages, and any of them can reply through the Message Centre. The Bank's November 2024 bulletin already said every authorized user can view all information in the account, including communications from the Bank. At the 2 November 2026 session, Bank staff described broader access to portal messages as a recent change.</p>
          <p>Staff noted one exception: the portal's automated notifications reach the primary contact alone. During an assessment, staff said, follow-up questions may come as written messages in the Message Centre, and reminders about the annual report also arrive as portal messages.</p>
          <p>The bulletin says users act in the account without notifying the other users on it. Decide in writing who answers Bank messages and who covers when that person is away.</p>"""),
        ("filings", "What do you file in PSP Connect, and when is it due?", f"""          <p>In PSP Connect you file the registration application, registration information changes, significant change notices, incident notices, the annual report and prescribed review requests, and a billing section is on the way. As of 3 November 2026, the Bank's guides, policies and the regulations give each one its own menu path, deadline and user role:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Task</th><th scope="col">Where in PSP Connect</th><th scope="col">Deadline</th><th scope="col">Role</th></tr></thead>
            <tbody>
              <tr><th scope="row">Registration application</th><td>Registration application form; "Registration Details" after you submit</td><td>Registered before you perform retail payment activities (RPAA s. 23)</td><td>Registration</td></tr>
              <tr><th scope="row">Amend a pending application</th><td>Registration Application, then "Submit an amendment" (<a href="{PC2_AMEND}" rel="noopener">amendments policy</a>)</td><td>As changes occur; answer a Bank information request within 30 days</td><td>Registration</td></tr>
              <tr><th scope="row">Re-registration for an acquisition of control</th><td>The "re-register" option (<a href="{B_ACQ}" rel="noopener">acquisitions policy</a>)</td><td>New application under RPAA s. 24, and registered under it before the deal closes (Bank policy)</td><td>Registration</td></tr>
              <tr><th scope="row">Registration information change</th><td>Registration information change report; also shown at the start of the annual report</td><td>Within 30 days after the change (RPAR s. 35(a)); some prescribed changes 30 or 60 days before (<a href="{RP_CHG}" rel="noopener">Bank policy</a>)</td><td>Registration</td></tr>
              <tr><th scope="row">Significant change or new activity</th><td>Reporting, then Significant Change (<a href="{PC2_SC_GUIDE}" rel="noopener">step-by-step guide</a>)</td><td>At least five business days before (RPAR s. 20(1)(a))</td><td>Risk</td></tr>
              <tr><th scope="row">Incident notice</th><td>Reporting, then Incident; "View Details" for interim and final notices</td><td>Without delay, and no later than 48 hours after you determine it's material</td><td>Risk</td></tr>
              <tr><th scope="row">Annual report</th><td>Reporting, then Annual Reporting (<a href="{RP_AR_GUIDE}" rel="noopener">step-by-step guide</a>)</td><td>March 31 for the previous calendar year (RPAR s. 18(1)); the 2026 report is due March 31, 2027</td><td>Risk</td></tr>
              <tr><th scope="row">Prescribed review request</th><td>Review forms in PSP Connect (<a href="{PC2_REVIEW}" rel="noopener">reviews and appeals policy</a>)</td><td>Within 30 days after you are notified or served (RPAR s. 31(1) for a refusal, s. 33(1) for an intent to revoke)</td><td>Registration for refusal or revocation; Enforcement for a notice of violation or default</td></tr>
              <tr><th scope="row">Billing and invoices</th><td>A billing section is being added (session remark)</td><td>None yet. Justice Laws shows Part 6 of the RPAA, on assessment fees, as not in force</td><td>Not yet published</td></tr>
            </tbody>
          </table></div>
          <p>For billing, Bank staff said at the session that PSP Connect will show each PSP its invoice and payment status, that invoices will be due within 30 days, and that overdue notices will be sent through the portal every two weeks. None of that has been published by the Bank as of 3 November 2026. The details of each filing are in our guides to the <a href="rpaa-annual-report.html">RPAA annual report</a> and <a href="rpaa-incident-reporting.html">RPAA incident reporting</a>.</p>"""),
        ("help", "When should you contact the Service Desk instead of your supervisors?", f"""          <p>Contact the Service Desk when the portal itself isn't working, and use your usual regulatory channel when your question is about the rules. That is how Bank staff divided the two at the 2 November 2026 session. They said the Service Desk's details and business hours are on the PSP Connect sign-in page. Policy or guidance questions should keep going to your usual Bank contact.</p>
          <ul>
            <li><strong>Service Desk:</strong> sign-in or access problems, error messages, forms that won't submit or save, and changing the primary contact.</li>
            <li><strong>Your organization administrator:</strong> adding a user, removing one or changing someone's role.</li>
            <li><strong>Regulatory channels:</strong> whether a change is significant, what a guideline means, or how to answer a request for information.</li>
          </ul>
          <p>The Bank's <a href="{PC2_INQ}" rel="noopener">general inquiries page</a> has an online form for technical issues with PSP Connect, and the terms of use direct questions about the portal to rps-compliance@bank-banque-canada.ca. Every user can also write through "Contact us" inside the portal. If a portal problem threatens a deadline, keep the ticket number and screenshots, because the deadline in the regulations still applies.</p>"""),
        ("issues", "What known PSP Connect issues should you watch for?", """          <p>Bank staff said at the 2 November 2026 session that the bug blocking registration information change submissions is fixed, and that a fix for cloning previously submitted information is coming. For anything else, check the announcement banner, which appears when you sign in. It carries planned downtime, known issues and workarounds, and if something isn't working, "it's worth checking the announcement banner."</p>
          <p>Staff said the submission bug had affected some PSPs for a few months. The form now shows the specific changes you're making before you submit, instead of your whole registration record. Cloning, which copies in everything you submitted before, doesn't yet work for all PSPs.</p>
          <p>Staff added that the metrics screens for the next annual report are being reworked to cut manual entry, and that internal processes were streamlined after a support backlog earlier in 2026. As of 3 November 2026, none of these items appears in a published Bank notice. Until the cloning fix lands, check every pre-filled field against your own records before you submit a change.</p>"""),
        ("setup", "How should a PSP set up PSP Connect before the 2027 annual report?", """          <p>Fix access problems now, before the March 31, 2027 deadline:</p>
          <ul>
            <li>Name at least two organization administrators, so one absence doesn't lock you out of user changes.</li>
            <li>Give each person only the role they need, using the five roles in the Bank's bulletin.</li>
            <li>Confirm the primary contact is a current employee who reads Bank messages, and ask the Service Desk to change it if not.</li>
            <li>Make sure whoever will prepare the annual report has the Risk role well before the form opens.</li>
            <li>Add a step to your offboarding process to deactivate portal users on their last day.</li>
            <li>Put every deadline from the table above into one compliance calendar, with an owner for each.</li>
          </ul>
          <p>If you haven't registered yet, our <a href="rpaa-registration-guide.html">RPAA registration guide</a> covers the application itself. Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> includes a reporting calendar and change-notice procedures that map to these filings.</p>"""),
    ],
    faqs=[("How do I add a user to PSP Connect?", "An organization administrator adds the user from \"User Profile\" under \"My account\". The Bank's November 2024 access bulletin says an Org Admin can add an authorized user in any role, and the new user must register and accept the terms of use."),
          ("Can a PSP have more than one PSP Connect administrator?", "Yes. Bank staff said at the 2 November 2026 supervision update that a PSP can have more than one organization administrator."),
          ("How do I change the primary contact in PSP Connect?", "Contact the PSP Connect Service Desk. Bank staff said at the 2 November 2026 session that the Service Desk makes this change, and that automated messages from the portal go only to the primary contact until it's updated."),
          ("Who do I contact about a PSP Connect technical problem?", "The Service Desk, whose details and hours are on the PSP Connect sign-in page, according to Bank staff. Policy questions go through your usual regulatory channel instead."),
          ("Can a consultant file in PSP Connect for my company?", "A consultant can be an authorized user, but the account must be the PSP's own. The Bank's FAQ says PSPs create their own account and can list consultants in Delegate Profiles, and the terms of use make the PSP responsible for what its users do.")],
    sources=[("Bank of Canada, PSP Connect authorized user access (November 2024)", PC2_USERS), ("Bank of Canada, PSP Connect terms of use and disclaimers", PC2_TOU),
             ("Bank of Canada, How to complete a registration application: A step-by-step guide", RP_REG_GUIDE),
             ("Bank of Canada, How to complete an annual report: A step-by-step guide", RP_AR_GUIDE),
             ("Bank of Canada, How to complete an incident notice: A step-by-step guide", RP_INC_GUIDE),
             ("Bank of Canada, How to complete a notice of significant change or new activity: A step-by-step guide", PC2_SC_GUIDE),
             ("Bank of Canada, Amendments to registration applications", PC2_AMEND), ("Bank of Canada, Acquisitions of control and prescribed changes", B_ACQ),
             ("Bank of Canada, Reporting changes to registration information", RP_CHG), ("Bank of Canada, Reviews and appeals", PC2_REVIEW),
             ("Bank of Canada, Reminder: PSP reporting obligations under the RPAA", RP_REMIND), ("Bank of Canada, Supervisory framework", RP_FW),
             ("Bank of Canada, General inquiries", PC2_INQ), ("Retail payments supervision FAQ", RP_FAQ),
             ("Retail Payment Activities Act", RP_ACT), ("Retail Payment Activities Regulations", RP_REGS)],
    related=["rpaa-annual-report.html", "rpaa-incident-reporting.html", "rpaa-registration-guide.html"],
)


# ------------------------------------------------------------------ rpaa-safeguarding-legal-opinion-trust-account.html (2026-11-03)
# ------------------------------------------------------------------ RPAA trust account legal opinion (BoC session 2 Nov 2026)
# Official sources checked 3 November 2026: Bank of Canada FAQ (page dated August 14, 2026), safeguarding
# self-assessment tool (version October 2026), safeguarding guideline (December 2024), RPAA and RPAR on Justice Laws.
LO3_FAQ = "https://www.bankofcanada.ca/2026/11/frequently-asked-questions-about-retail-payments-supervision/"
LO3_SAT = "https://www.bankofcanada.ca/wp-content/uploads/2026/10/safeguarding-end-user-funds_self-assessment-tool.pdf"
LO3_SG = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/safeguarding-end-user-funds.pdf"
LO3_RPAA = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
LO3_RPAR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"

GUIDES["rpaa-safeguarding-legal-opinion-trust-account.html"] = dict(
    checked="3 November 2026",
    title="RPAA Trust Account Legal Opinion: What the Bank Asks | AML Canada",
    desc="The RPAA trust account legal opinion: when the Bank of Canada asks for it, what it must cover, and what a PSP should prepare before it briefs a lawyer.",
    crumb="Trust account legal opinion",
    h1="The RPAA trust account legal opinion: what the Bank of Canada asks for",
    lede="The RPAA trust account legal opinion is a written opinion the Bank of Canada asks for when it assesses a payment service provider (PSP) that holds end-user funds in trust. As of 3 November 2026, the Bank's FAQ and self-assessment tool say it must show a valid express trust under common law or the Civil Code of Québec, set out the risks to that trust, and deal with any interest, dividends or capital gains the PSP receives. A lawyer must prepare it, and this guide is not legal advice.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    date="2026-11-03",
    takeaways=["The Bank asks for a written legal opinion during its assessments of PSPs that safeguard end-user funds in trust.",
               "It covers the express trust's validity under common law or the Civil Code of Québec, the risks to it, and interest, dividends or capital gains the PSP receives.",
               "At the 2 November 2026 supervision update, Bank staff said the opinion should be written with the Bank as its intended reader.",
               "Keep each account's agreement and set-off acknowledgement with the trust documents. Only a lawyer can prepare the opinion."],
    sections=[
        ("when", "When does the Bank of Canada ask for the trust account legal opinion?", f"""          <p>The Bank asks for the opinion during its periodic assessments of whether a PSP meets the safeguarding requirements in the RPAA and the Retail Payment Activities Regulations (RPAR). Its <a href="{LO3_FAQ}" rel="noopener">retail payments supervision FAQ</a>, dated August 14, 2026, says that as part of the assessment process the Bank will request a written legal opinion from a PSP that safeguards funds in trust.</p>
          <p>The request is tied to the first safeguarding option in subsection 20(1) of the <a href="{LO3_RPAA}" rel="noopener">Retail Payment Activities Act</a>: holding end-user funds in trust in a trust account that is not used for any other purpose. If you aren't sure you hold end-user funds, start with <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a>.</p>
          <p>Statement B14 of the Bank's <a href="{LO3_SAT}" rel="noopener">safeguarding self-assessment tool</a> (version October 2026) says the PSP can provide the opinion on request. At its 2 November 2026 supervision update, Bank staff told trust-account PSPs to "make sure your documentation supports the arrangement" and to have the trust documents and opinion ready.</p>
          <p>Paragraph 2.21 of the Bank's <a href="{LO3_SG}" rel="noopener">safeguarding guideline</a> (December 2024) already expects a PSP to seek legal advice on the validity of its trust, and the safeguarding requirements have applied since September 8, 2025. The FAQ adds that the Bank will want that advice in writing.</p>"""),
        ("scope", "What must the legal opinion cover?", f"""          <p>As of 3 November 2026, the Bank's FAQ and self-assessment tool name three core points. The opinion shows that the arrangement amounts to a valid express trust, under common law or, for Quebec arrangements, the Civil Code of Québec. It also assesses the risks or challenges to that trust and how the PSP deals with them, and it covers interest, dividends or capital gains the PSP receives from trust assets.</p>
          <p>The tool and guideline add more for some models:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Point the opinion should address</th><th scope="col">Where the Bank says it</th><th scope="col">Who it applies to</th></tr></thead>
            <tbody>
              <tr><th scope="row">How the arrangement forms a valid express trust under common law or the Civil Code of Québec, as applicable</th><td>FAQ; tool statement B14; guideline paras. 2.20 and 2.21</td><td>Every PSP that holds end-user funds in trust</td></tr>
              <tr><th scope="row">Risks or challenges to the trust's validity, and how the PSP has addressed or will address them</th><td>FAQ; tool statement B14</td><td>Every PSP that holds end-user funds in trust</td></tr>
              <tr><th scope="row">Risks or challenges to the PSP's compliance with the RPAA safeguarding requirements</th><td>FAQ</td><td>Every PSP that holds end-user funds in trust</td></tr>
              <tr><th scope="row">The PSP's receipt of interest, dividends or capital gains earned on trust assets, and the legal basis for receiving them</th><td>Tool statement B14</td><td>PSPs that receive any such amounts</td></tr>
              <tr><th scope="row">Reliance on an unaffiliated PSP to reach a safeguarding account</th><td>Tool statement B14; guideline paras. 6.2 to 6.4</td><td>PSPs in an indirect arrangement</td></tr>
              <tr><th scope="row">Foreign courts, regulators or financial institutions in an insolvency and in returning funds, and foreign recognition of the trust</th><td>Tool statement B13; guideline paras. 2.24 and 2.25</td><td>PSPs with no place of business in Canada, or with end users or accounts in several countries</td></tr>
            </tbody>
          </table></div>
          <p>At the 2 November 2026 session, Bank staff added that the opinion should identify assumptions that may affect the trust's validity, as well as risks. The FAQ and tool themselves refer to risks and challenges. None of the three documents sets a template or format for the opinion (checked 3 November 2026).</p>"""),
        ("trust", "What does the Bank say a valid express trust needs?", f"""          <p>The Bank's safeguarding guideline lists characteristics it expects a PSP's trust to have, though paragraph 2.21 says it gives no legal advice on how to set one up. The opinion is where a lawyer confirms whether your documents meet them, so give counsel the Bank's own wording.</p>
          <ul>
            <li>Outside Quebec, paragraph 2.22 says the arrangement must satisfy the three certainties of trust: intention, subject matter and objects. The PSP must intend to create a trust, and end users should intend that their funds be held in trust. Footnote 3 asks the PSP to get legal advice on how best to show end users' intent, such as signed agreements or clear acknowledgements.</li>
            <li>In Quebec, paragraph 2.23 says the arrangement must qualify as a trust as defined in the Civil Code of Québec, formed by contract between a settlor and a trustee. The alternative is the simple administration regime, where the PSP holds and administers the funds as administrator of end users' property, appointed by them.</li>
            <li>Under paragraph 2.20, the PSP can be the trustee or use a third party.</li>
          </ul>
          <p>Our <a href="rpaa-safeguarding-end-user-funds.html">guide to safeguarding end-user funds</a> covers the other safeguarding options.</p>"""),
        ("purpose", "Should the opinion be written specifically for the Bank?", f"""          <p>Yes, according to Bank staff. At the 2 November 2026 supervision update they said the opinion should be "prepared for the express purpose of sharing with the bank". The published FAQ does not use those words (checked 3 November 2026), so treat this as a session remark.</p>
          <p>If your existing trust advice was written for another reader or purpose, ask your lawyer whether it covers each point in the table above and whether it can be given to the Bank. If it can't, commission an opinion written for the assessment.</p>
          <p>The FAQ says information obtained during an assessment is treated under section 62 of the RPAA. Subsection 62(1) makes it confidential, subject to the disclosures that subsections 62(2) and (3) allow.</p>"""),
        ("interest", "Can a PSP keep interest earned on a trust account?", f"""          <p>Possibly. The Bank's FAQ says a PSP holding funds in trust must make sure that keeping interest earned on end-user funds does not compromise or invalidate the trust. The Bank expects the PSP to confirm this with legal advisors who have appropriate expertise.</p>
          <p>Tool statement B14 asks the opinion to address any interest, dividends or capital gains the PSP receives from trust assets, and the legal basis for receiving them. Bank staff used the same example at the session.</p>
          <p>The guideline asks for legal input on three related uses of trust money:</p>
          <ul>
            <li>If you hold trust funds in secure and liquid assets other than cash, paragraph 3.21 requires legal due diligence showing the trust is not compromised. The market value of those assets must always equal or exceed the funds you must safeguard.</li>
            <li>If you intend to pay administrative expenses from the trust account, paragraph 2.28 recommends legal advice on what qualifies, and the trust arrangement should say how those expenses are shared among end users.</li>
            <li>As a best practice, paragraph 2.27 says to pay no other expenses from the trust account and to settle obligations to a financial institution or payment network from a separate account.</li>
          </ul>"""),
        ("fit", "How the opinion fits with RPAA s. 20, the RPAR and set-off evidence", f"""          <p>The opinion covers the trust itself under paragraph 20(1)(a) of the RPAA, and other documents evidence the rest of the arrangement. Under the schedule to the <a href="{LO3_RPAR}" rel="noopener">Retail Payment Activities Regulations</a>, a breach of subsection 20(1) of the Act is a very serious violation.</p>
          <ul>
            <li><strong>Set-off, account by account.</strong> Under RPAA subsection 20(3), whoever maintains a safeguarding account cannot assert set-off or compensation against its funds, and guideline paragraph 2.16 expects the account provider to acknowledge this in writing. At the 2 November 2026 session, Bank staff asked PSPs that use more than one safeguarding account to hold set-off evidence for every account.</li>
            <li><strong>The account agreement.</strong> Under paragraphs 2.29 and 2.30, you tell the account provider the funds are held in trust, and the agreement identifies them as held in trust for your end users.</li>
            <li><strong>The account provider.</strong> RPAR section 13 limits providers to listed Canadian institutions and comparably regulated foreign institutions.</li>
            <li><strong>The framework.</strong> RPAR subsection 15(3) requires your safeguarding framework to identify legal and operational risks, having regard to jurisdictions, account providers and the terms of your trust arrangements. The risks in the opinion feed that analysis.</li>
            <li><strong>Review and reporting.</strong> RPAR section 17 requires an independent review of compliance with subsection 20(1) at least once every three years, and paragraph 19(3)(a) asks your <a href="rpaa-annual-report.html">annual report</a> to describe the trust arrangement.</li>
          </ul>"""),
        ("prepare", "What should a PSP prepare before engaging counsel?", f"""          <p>Gather your trust documents, every account agreement and a plain description of how money moves through each trust account before you brief a lawyer. The trust statements in the self-assessment tool (B11 to B20) list most of the evidence the Bank expects:</p>
          <ul>
            <li>The trust instrument and related documents, such as a trust agreement or declaration, a service agreement with trust provisions, the form of end-user acknowledgement and any third-party trustee agreement (B11).</li>
            <li>For Quebec arrangements, the Civil Code trust agreement or the simple administration documents, with any French translations (B12).</li>
            <li>For each safeguarding account: the provider, its jurisdiction, the account agreement, the written set-off acknowledgement and the notice that the funds are held in trust.</li>
            <li>Where your end users are located (RPAR paragraph 15(3)(a)).</li>
            <li>What flows in and out of each account, including any expenses, fees or settlement payments.</li>
            <li>Who receives any interest, dividends or capital gains from trust assets, on what terms, and which assets other than cash you hold.</li>
            <li>Any unaffiliated PSP you rely on to reach an account.</li>
            <li>How end users show their intent that their funds be held in trust.</li>
            <li>Your ledger description, the legal and operational risk analysis in your framework, and your trust account controls, such as signing authority and periodic verification (guideline para. 3.35).</li>
          </ul>
          <p>Map each item to the tool's statements. The tool is voluntary, and the Bank states that filling it in is not, by itself, a demonstration of compliance. Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> builds the safeguarding framework that surrounds the opinion, which only a lawyer can prepare.</p>"""),
    ],
    faqs=[("Is a formal written legal opinion required for an RPAA trust account?", "Yes, if the PSP safeguards end-user funds in trust. The Bank's FAQ, dated August 14, 2026, says the Bank will request a written legal opinion as part of its assessment process."),
          ("Can a PSP keep the interest earned on a safeguarding trust account?", "Only if doing so does not compromise or invalidate the trust. The Bank's FAQ expects the PSP to confirm this with legal advisors, and its October 2026 self-assessment tool asks the legal opinion to address the legal basis for any interest, dividends or capital gains the PSP receives."),
          ("Does a PSP that uses insurance or a guarantee need a trust legal opinion?", "The Bank's published request applies to funds held in trust. A PSP relying on insurance or a guarantee must meet RPAR section 14 instead. Any PSP in an indirect arrangement must still get legal advice under guideline paragraph 6.4."),
          ("Will the Bank of Canada keep a PSP's legal opinion confidential?", "Yes, subject to limits. Subsection 62(1) of the RPAA makes information the Bank obtains under the Act confidential, apart from the disclosures that subsections 62(2) and (3) allow."),
          ("Who should prepare the RPAA trust account legal opinion?", "A lawyer. The Bank's FAQ expects advice from legal advisors with appropriate expertise, and its safeguarding guideline says it does not provide legal advice on how to set up a valid express trust.")],
    sources=[("Bank of Canada, Frequently asked questions about retail payments supervision", LO3_FAQ),
             ("Bank of Canada, Safeguarding end-user funds: Self-assessment tool (October 2026)", LO3_SAT),
             ("Bank of Canada, Guideline on safeguarding end-user funds (December 2024)", LO3_SG),
             ("Retail Payment Activities Act", LO3_RPAA), ("Retail Payment Activities Regulations", LO3_RPAR)],
    related=["rpaa-safeguarding-end-user-funds.html", "rpaa-annual-report.html", "who-must-register-psp-rpaa.html"],
)


# ------------------------------------------------------------------ rpaa-annual-report-section-4-metrics.html (2026-11-03)
# RPAA annual report, Section 4 metrics. Appends to guides_v3.py (exec after its definitions).
# Reuses RP_ACT, RP_REGS, RP_AR and RP_AR_GUIDE from guides_v3.py. New URLs checked 3 November 2026.
S44_METRICS = "https://www.bankofcanada.ca/2024/10/annual-reporting-of-retail-payment-activity-metrics/"
S44_FX = "https://www.bankofcanada.ca/rates/exchange/monthly-exchange-rates/"

GUIDES["rpaa-annual-report-section-4-metrics.html"] = dict(
    checked="3 November 2026",
    title="RPAA Annual Report Section 4: Metrics Explained | AML Canada",
    desc="What Section 4 of the RPAA annual report asks for: each ubiquity and interconnectedness metric, how to count EFTs, Canadian end users and a reconciliation list.",
    crumb="RPAA annual report Section 4",
    h1="How to complete Section 4 of the RPAA annual report",
    lede="Section 4 of the RPAA annual report collects your ubiquity and interconnectedness metrics: end-user funds held, the monthly number and value of electronic funds transfers, and how many end users and other PSPs you served. Each figure is split by currency and between all end users and end users in Canada. This guide covers each question, the Bank of Canada's counting rules and the checks to run before the March 31, 2027 deadline.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    date="2026-11-03",
    takeaways=["Count each completed transfer once, at its final value, before netting and excluding fees.",
               "Every all-end-user figure must be equal to or greater than the matching figure for end users in Canada.",
               "Put a number in every cell, using zero where nothing happened, and explain a zero year.",
               "Bank staff said the metrics feed supervisory priorities and, expected from 2027, assessment fees."],
    sections=[
        ("asks", "What does Section 4 of the RPAA annual report ask for?", f"""          <p>Section 4 asks for the information that paragraph 19(4)(a) of the <a href="{RP_REGS}" rel="noopener">Retail Payment Activities Regulations</a> (RPAR) calls ubiquity and interconnectedness. A payment service provider (PSP) with a place of business in Canada reports its peak end-user funds held, 12 months of held-funds and transfer data, its number of end users and the number of other PSPs it served.</p>
          <p>The Bank's <a href="{RP_AR_GUIDE}" rel="noopener">step-by-step guide to the annual report</a> (February 2026) sets out the questions. Question 4.1 asks which designated systems, such as Lynx, you join directly. Question 4.2 asks whether you have a place of business in Canada, which decides what follows:</p>
          <ul>
            <li><strong>4.3:</strong> peak end-user funds held during the year, in Canadian dollars.</li>
            <li><strong>4.4:</strong> monthly average end-of-day funds held, in Canadian dollars and by currency.</li>
            <li><strong>4.5 and 4.6:</strong> monthly number and value of electronic funds transfers (EFTs), in total and by currency.</li>
            <li><strong>4.7 and 4.8:</strong> end users served, and other PSPs served, with the number of those PSPs that have a place of business in Canada.</li>
            <li><strong>4.9:</strong> estimated share of EFT value by payment method, totalling 100%.</li>
          </ul>
          <p>The calculation rules sit in the Bank's policy <a href="{S44_METRICS}" rel="noopener">Annual reporting of retail payment activity metrics</a> (October 16, 2024). Numbering may change on the next form. Our <a href="rpaa-annual-report.html">RPAA annual report guide</a> covers the deadline and other sections.</p>"""),
        ("eft", "How do you count electronic funds transfers for the annual report?", f"""          <p>For the RPAA annual report, count each completed transaction between a payer and a payee in which you performed at least one payment function, once, at its final value and excluding fees. Section 2 of the <a href="{RP_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA) defines an EFT as a placement, transfer or withdrawal of funds by electronic means, initiated by or on behalf of an individual or entity.</p>
          <p>The metrics policy adds:</p>
          <ul>
            <li>A transaction counts once, however many functions, steps or instructions it involves, and even if you handle both sides.</li>
            <li>Transactions you perform for another PSP count too, so several PSPs in one chain each report the same transaction.</li>
            <li>A batch counts as its underlying transactions, and settlement netting reduces neither the number nor the value.</li>
            <li>Only completed transactions count, at the final amount where it differs from the authorized amount.</li>
            <li>Refunds and unclaimed transactions are included where relevant to your operations.</li>
          </ul>
          <p>In the policy's examples, eight card payments worth $1,000 that settle as a $50 net batch are 8 EFTs worth $1,000. A fuel purchase authorized at $100 that finalizes at $55 is 1 EFT worth $55.</p>
          <p>Leave out excluded activity, such as merchant gift cards, ATM cash withdrawals and transactions among affiliates. A designated-system transfer is excluded only if every function happens inside that system. Include transfers by agents named in your registration.</p>
          <p>Bank staff said at the 2 November 2026 supervision update that some PSPs misread the EFT definition, without saying how. Test your count against each rule above.</p>"""),
        ("end-users", "How do all end users and end users in Canada differ in Section 4?", """          <p>All end users means everyone you served, in Canada and elsewhere, so each all-end-user figure must be equal to or greater than the matching figure for end users in Canada. The Bank's February 2026 step-by-step guide states this rule for questions 4.3 to 4.9, because the all-end-user total already includes Canadian end users.</p>
          <p>The RPAA defines an end user as a payer or payee using a payment service. For question 4.7, the metrics policy says to count distinct end users served during the year, so a customer who pays 50 times counts once. Payers and payees both count. Estimates from account or merchant numbers are allowed. Report zero if you dealt only with other PSPs.</p>
          <p>Where you don't know an end user's location, the policy asks for a best-efforts estimate. Record the method and apply it to every metric.</p>
          <p>For question 4.8, count the other PSPs you performed retail payment activities for, including banks, credit unions and Payments Canada, which the RPAA doesn't cover. Leave out a PSP that only buys services from you for its own operations.</p>"""),
        ("monthly", "How do you report monthly held funds and currency breakdowns?", f"""          <p>The monthly average of held funds in Section 4 is the sum of each day's end-of-day balance of end-user funds divided by the number of days in that month. The Bank's metrics policy sets this method for question 4.4, reported in Canadian dollars and in each original currency, for all end users and for end users in Canada.</p>
          <p>The policy doesn't treat weekends or holidays separately, so every day needs a balance. Question 4.3 asks instead for the single highest value held at any moment in the year, which can't be lower than any monthly average. Both usually come from the ledger behind your <a href="rpaa-safeguarding-end-user-funds.html">safeguarding records</a>.</p>
          <p>If you don't hold funds, the step-by-step guide says to enter zeros for questions 4.3 and 4.4 and explain in the open-text field. Explain any metric that totals zero for the year the same way, and report only the months you operated.</p>
          <p>For currencies, report counts in total and per currency, and values in Canadian dollars combined, then each currency in its own units. Section 1.5 of the metrics policy lets you convert at the Bank's <a href="{S44_FX}" rel="noopener">monthly exchange rates</a> or at the rates you use in the normal course of business. Pick one source and document it.</p>"""),
        ("foreign", "What does a PSP without a place of business in Canada report?", """          <p>A PSP without a place of business in Canada answers questions 4.10 to 4.16, which ask only about activity for end users in Canada. Paragraph 19(4)(b) of the RPAR limits its metrics to ubiquity and interconnectedness in Canada, and it counts only other PSPs that have a place of business in Canada.</p>
          <p>The questions mirror 4.3 to 4.9, and the counting and currency rules are the same. The Bank treats a location here, including a home office, a Canadian incorporation, or staff or agents in Canada as a place of business, and those PSPs report all end users too. Our guide on <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a> explains that test. The main risk for a foreign PSP is putting worldwide totals in fields meant for Canada only.</p>"""),
        ("errors", "Which Section 4 errors did the Bank see in the first cycle?", """          <p>Bank staff said at the 2 November 2026 supervision update that Section 4 was where they saw particular data-quality problems in the first annual reports, which covered 2025. They named blank fields, all-end-user metrics lower than the Canadian figures, and misread guidance, including the EFT definition. As of 2 November 2026, the Bank was contacting those PSPs for clarification.</p>
          <p>Beyond those three, the table lists the mistakes the policy's counting rules guard against.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Metric</th><th scope="col">What counts</th><th scope="col">Common error</th><th scope="col">Check</th></tr></thead>
            <tbody>
              <tr><th scope="row">Peak funds held (4.3)</th><td>Highest total held at any time in the year</td><td>Year-end balance, or a blank when you hold no funds</td><td>At or above every monthly average. Zero, never blank</td></tr>
              <tr><th scope="row">Average funds held (4.4)</th><td>Daily closing balances divided by days in the month</td><td>Dividing by business days, or omitting foreign-currency balances</td><td>Divisor is calendar days. Currency rows convert to the total</td></tr>
              <tr><th scope="row">Number of EFTs (4.5)</th><td>Completed transactions, each counted once</td><td>Counting legs, instructions or batches</td><td>Trace samples through each flow</td></tr>
              <tr><th scope="row">Value of EFTs (4.6)</th><td>Final amounts before netting, excluding fees</td><td>Net settlement, authorized amounts or fees</td><td>Ties to gross processed volume less fees</td></tr>
              <tr><th scope="row">End users (4.7)</th><td>Distinct payers and payees in the year</td><td>Adding monthly active users</td><td>Deduplicated by unique ID. All at or above Canada</td></tr>
              <tr><th scope="row">Other PSPs (4.8)</th><td>PSPs you served, including banks</td><td>Omitting banks, or counting PSPs that are only customers</td><td>Ties to partner list. Canadian count at or below total</td></tr>
              <tr><th scope="row">Payment-method shares (4.9)</th><td>Estimated share of EFT value by method</td><td>Shares not totalling 100%</td><td>Each group totals 100%, assumptions stated</td></tr>
            </tbody>
          </table></div>"""),
        ("changes", "What changes for the March 2027 filing, and why do the metrics matter more?", """          <p>For the report due March 31, 2027, covering 2026, Bank staff said the form will add validation rules for incomplete or inconsistent entries, clearer questions, better numbering and skip logic, improved summaries and bulk entry of metrics by copy and paste, including from Excel. It will open in PSP Connect well ahead of the deadline.</p>
          <p>Validation can flag a Canadian figure above an all-end-user figure, but it can't see a transfer counted twice. Section 61 of the RPAA prohibits giving the Bank false or misleading information. Map your workbook to the new question numbers before you paste.</p>
          <p>Staff said annual reports help the Bank understand the sector and target follow-ups, and "the information supports decisions about where we focus our supervisory attention." They also said the report will be used to set annual assessment fees, expected from 2027, with interim bills in spring 2027 based on 2026 metrics. The fee regulations still await Finance and Treasury Board, staff couldn't name the billing metrics, and they said timelines may change. As of 3 November 2026, treat Section 4 as data that may drive a bill.</p>"""),
        ("reconcile", "How do you reconcile Section 4 before you submit?", """          <p>Reconcile Section 4 by tying each figure to a source system, testing how the figures relate and recording every method and estimate. This checklist follows the Bank's metrics policy and step-by-step guide:</p>
          <ol>
            <li><strong>Place of business.</strong> Check your answer to question 4.2.</li>
            <li><strong>Scope.</strong> List each payment flow, remove excluded and affiliate activity, and add listed agents.</li>
            <li><strong>No blanks.</strong> Put a number in every cell and explain any metric that totals zero for the year.</li>
            <li><strong>Superset test.</strong> For every month, confirm all end users is at or above Canada, and total PSPs at or above Canadian PSPs.</li>
            <li><strong>Held funds.</strong> Confirm the daily series covers every calendar day and no monthly average exceeds the peak.</li>
            <li><strong>Transfers.</strong> Trace a sample from each flow, including refunds, and confirm each completed transaction appears once, at its final amount before netting.</li>
            <li><strong>Currencies.</strong> Confirm currency rows convert to the Canadian dollar totals at one documented rate source.</li>
            <li><strong>End users.</strong> Deduplicate across the year and record how you located users of unknown country.</li>
            <li><strong>Trends.</strong> Investigate sharp monthly jumps or drops.</li>
            <li><strong>Records.</strong> Keep the workbook, queries and sign-off. Under RPAR section 40, your records must be enough to show compliance.</li>
          </ol>
          <p>Have someone who didn't prepare the figures run the checks. A documented method also speeds up your reply if the Bank follows up.</p>"""),
    ],
    faqs=[("What are ubiquity and interconnectedness metrics in the RPAA annual report?", "They are the Section 4 figures on end-user funds held, monthly transfers, end users and other PSPs served, required by paragraph 19(4) of the Retail Payment Activities Regulations."),
          ("How do I count EFTs for the Bank of Canada annual report?", "Count each completed transaction in which you performed a payment function once, at its final value, excluding fees. Netting doesn't reduce the number or value."),
          ("Can my all end users figure be lower than my Canadian end users figure?", "No. The all-end-user figure includes end users in Canada, so it must be equal or greater. Bank staff said the reverse was a common error in the first annual reports."),
          ("What exchange rate should I use for the RPAA annual report?", "The Bank of Canada's monthly exchange rates or your normal business rates. Use one source and record it."),
          ("Do I complete Section 4 if I don't hold end-user funds?", "Yes. Enter zeros for the funds-held questions and explain in the open-text field. You still report transfers, end users and other PSPs served.")],
    sources=[("Retail Payment Activities Act", RP_ACT), ("Retail Payment Activities Regulations", RP_REGS),
             ("Bank of Canada, Annual reporting of retail payment activity metrics", S44_METRICS),
             ("Bank of Canada, Annual reporting (supervisory policy)", RP_AR),
             ("Bank of Canada, How to complete an annual report: A step-by-step guide (February 2026)", RP_AR_GUIDE),
             ("Bank of Canada, Monthly exchange rates", S44_FX)],
    related=["rpaa-annual-report.html", "rpaa-safeguarding-end-user-funds.html", "who-must-register-psp-rpaa.html"],
)


# ------------------------------------------------------------------ check-bank-of-canada-psp-registration.html (2026-11-03)
# ------------------------------------------------------------------ RPAA: checking Bank of Canada PSP registration (checked 3 November 2026)
# Official sources used only by this guide. Prefix CR5_ avoids clashes with names above.
CR5_ACT = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
CR5_REGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"
CR5_REGISTRY = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/psp-registry/"
CR5_APPLICANTS = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/list-of-applicants/"
CR5_REFUSED = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/refused-or-revoked-registrations/"
CR5_ENF = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/enforcement-decisions/"
CR5_REVIEWS = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/enforcement-decisions/prescribed-review-decisions/"
CR5_NOTICE = "https://www.bankofcanada.ca/2024/06/issuing-public-notice-of-decisions/"
CR5_NOV = "https://www.bankofcanada.ca/2026/06/bank-canada-begin-publishing-notices-violation-payment-service-providers/"
CR5_REFUSE_POL = "https://www.bankofcanada.ca/2025/08/refusal-or-revocation-of-registration-under-the-rpaa/"
CR5_FAQ = "https://www.bankofcanada.ca/2026/11/frequently-asked-questions-about-retail-payments-supervision/"
CR5_RPS = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/"
CR5_INQ = "https://www.bankofcanada.ca/about/contact-information/general-inquiries/"
CR5_MSB_REGISTRY = "https://fintrac-canafe.canada.ca/msb-esm/reg-eng"

GUIDES["check-bank-of-canada-psp-registration.html"] = dict(
    checked="3 November 2026",
    title="How to Check Bank of Canada PSP Registration | AML Canada",
    desc="How to check Bank of Canada PSP registration: the registry, the list of applicants and In Review, refused or revoked entries, NOVs and a due diligence table.",
    crumb="Check PSP registration",
    h1="How to check Bank of Canada PSP registration",
    lede="To check Bank of Canada PSP registration, search the company's legal or trade name in the Bank's Registry of payment service providers, then check its list of applicants, refused or revoked list and enforcement decisions. As of 3 November 2026, the registry listed 1,789 PSPs. A listing confirms registration only, because the Bank does not license or endorse PSPs.",
    label="Guide · RPAA",
    service="rpaa-registration.html",
    date="2026-11-03",
    takeaways=["Search the Registry of PSPs by legal and trade name, then open the entry to check payment functions, the registration date and violations.",
               "\"In Review\" means the business has applied and has no decision yet. Applicants from 8 September 2025 onward can't operate until they are registered.",
               "Some refusals and revocations are technical, such as a business that is out of scope or has stopped operating. Read the authority and reason on each entry.",
               "Registration is not a licence or a compliance finding. Report a suspected unregistered PSP through the Bank's general inquiries form, and expect no updates."],
    sections=[
        ("registry", "How do I check if a payment company is registered with the Bank of Canada?", f"""          <p>Search the company's legal name or main trade name in the Bank of Canada's <a href="{CR5_REGISTRY}" rel="noopener">Registry of payment service providers</a>, then open its entry. Section 26 of the <a href="{CR5_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA) requires the Bank to keep this registry and publish each registered PSP's name, address and prescribed information. As of 3 November 2026, it listed 1,789 registered PSPs.</p>
          <p>The search table shows legal name, main trade name, head office country and a violations flag. Section 23 of the <a href="{CR5_REGS}" rel="noopener">Retail Payment Activities Regulations</a> adds the trade names, registration date, addresses, phone, email, website, payment functions performed and the names of all agents and mandataries.</p>
          <p>Contact and PSP details can change, so the Bank asks users to check back periodically. Its <a href="{CR5_FAQ}" rel="noopener">retail payments supervision FAQ</a>, dated 17 November 2026, says a registration does not expire and the registry stays public indefinitely, although the Bank can revoke a registration.</p>"""),
        ("applicants", "What does \"In Review\" mean on the list of applicants?", f"""          <p>"In Review" is the status the Bank's registry data gives a business that has applied to register and has no decision yet. As of 3 November 2026, all 419 entries on the Bank's <a href="{CR5_APPLICANTS}" rel="noopener">list of applicants</a> had that status. An applicant is not a registered PSP.</p>
          <p>The list shows legal name, main trade name, head office country and date of application. The date decides what the applicant may do:</p>
          <ul>
            <li><strong>Applied before 8 September 2025.</strong> Section 108 of the RPAA lets a PSP that applied during the transition period keep operating until the Bank registers or refuses it. The Bank expects these applicants to meet the operational risk and safeguarding obligations already.</li>
            <li><strong>Applied on or after 8 September 2025.</strong> The Bank says these applicants may not start retail payment activities until it has registered them.</li>
          </ul>
          <p>The Bank warns that the list may leave out some businesses in discussion with it. At its 2 November 2026 supervision update, Bank staff said they could not give a review timeline. After the Bank's own review, the Department of Finance coordinates a national security review. They said both lists are updated very frequently.</p>"""),
        ("refused", "What does the refused or revoked registrations list show?", f"""          <p>The Bank's <a href="{CR5_REFUSED}" rel="noopener">refused or revoked registrations list</a> names applicants the Bank refused to register and PSPs whose registration it revoked, with reasons. Section 27(1) of the RPAA requires the Bank to keep and publish it. As of 3 November 2026, it held 57 refusals and 15 revocations.</p>
          <p>The table shows legal name, main trade name, head office country, status (Refused or Revoked) and violations. Each entry gives the decision date, the legal authority relied on and a written reason, with a summary of facts and analysis where available.</p>
          <p>Read the authority line before you judge the business. Some refusals rest on the RPAA not applying, for example because the applicant is excluded from the Act. Some revocations cite section 52(e), which covers a PSP that has stopped performing retail payment activities. Grounds such as false or misleading information, a PCMLTFA conviction or penalty, or a directive from the Minister of Finance after a national security review (RPAA sections 40 and 48) are more serious.</p>
          <p>Under section 27(2), a name goes on the list only after the review period has passed or a review has confirmed the decision. The Bank's <a href="{CR5_REFUSE_POL}" rel="noopener">refusal and revocation policy</a> lets a business apply again at any time, though it may be refused if the earlier reasons still apply.</p>"""),
        ("enforcement", "Where does the Bank publish notices of violation?", f"""          <p>The Bank publishes notices of violation (NOVs) on its <a href="{CR5_ENF}" rel="noopener">enforcement decisions</a> page and flags them on the PSP's registry entry. Section 93 of the RPAA requires it to make public the nature of the violation, the PSP's name and any penalty once the violation is established. The Bank says these decisions stay online for five years.</p>
          <p>Its <a href="{CR5_NOTICE}" rel="noopener">public notice policy</a> (17 June 2024) limits publication to NOVs issued against a PSP and adds a notice of default if a PSP breaks a compliance agreement. The <a href="{CR5_NOV}" rel="noopener">12 June 2026 announcement</a> says an NOV appears once the period for representations has ended. Full enforcement review decisions sit on the <a href="{CR5_REVIEWS}" rel="noopener">prescribed review decisions</a> page.</p>
          <p>As of 3 November 2026, the page held 13 NOVs. Each was for breaching RPAA section 23, which bars a PSP from performing retail payment activities before it is registered, and each penalty was $0. The page also carries temporary orders, which the Governor can make under section 94(4). Bank staff said at the 2 November 2026 session that warning letters are not published, and that NOVs with monetary penalties will be published once issued.</p>"""),
        ("limits", "Is Bank of Canada registration a licence or a compliance certificate?", f"""          <p>Bank of Canada registration is neither a licence nor a compliance certificate. The registry page states that the Bank does not endorse or license registered PSPs, and its FAQ says the Bank does not give PSPs a licence. A listing shows the business is in scope of the RPAA, paid the required fees and cleared a national security screening coordinated by the Department of Finance.</p>
          <p>At the 2 November 2026 session, Bank staff described an activities-based registration regime: "It's not a licensing regime." They said a PSP does not have to prove compliance to get registered. Supervision and enforcement come afterwards. The lists don't tell you:</p>
          <ul>
            <li>whether the PSP's risk management or safeguarding works in practice;</li>
            <li>whether it has had a warning letter, since those stay private;</li>
            <li>whether it is under assessment or investigation;</li>
            <li>whether it is registered with FINTRAC or a province;</li>
            <li>which of its products each listed payment function covers.</li>
          </ul>"""),
        ("checklist", "PSP due diligence checklist: what to check, where and what it means", f"""          <p>Check the Bank's four pages and FINTRAC's registry for the exact legal entity named in your contract. Keep a dated screenshot or PDF of every result, because the Bank updates its lists often and entries change.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">What to check</th><th scope="col">Where</th><th scope="col">What it means</th></tr></thead>
            <tbody>
              <tr><th scope="row">Legal name listed as registered</th><td><a href="{CR5_REGISTRY}" rel="noopener">Registry of PSPs</a></td><td>In scope, fees paid, national security screening cleared. Not a licence</td></tr>
              <tr><th scope="row">Trade name matches the brand</th><td>Registry entry</td><td>A missing brand may belong to another entity. Ask which one holds the registration</td></tr>
              <tr><th scope="row">Payment functions match the service</th><td>Registry entry</td><td>A provider that keeps your balance should list holding of funds</td></tr>
              <tr><th scope="row">Registration date</th><td>Registry entry</td><td>If it served Canadians well before this date, look for a section 23 NOV</td></tr>
              <tr><th scope="row">Violations flag</th><td>Registry table and entry</td><td>"Yes" links to the published decision, with the violation and penalty</td></tr>
              <tr><th scope="row">Agent named on the PSP's entry</th><td>Registry entry (RPAR s. 23(h))</td><td>If an agent's name is missing, ask the PSP to confirm in writing</td></tr>
              <tr><th scope="row">"In Review" and application date</th><td><a href="{CR5_APPLICANTS}" rel="noopener">List of applicants</a></td><td>No decision yet. Applied on or after 8 September 2025 means it may not operate yet</td></tr>
              <tr><th scope="row">Refused or Revoked, with authority and reason</th><td><a href="{CR5_REFUSED}" rel="noopener">Refused or revoked list</a></td><td>From out of scope or ceased operations to false information or national security</td></tr>
              <tr><th scope="row">NOVs and review decisions</th><td><a href="{CR5_ENF}" rel="noopener">Enforcement decisions</a></td><td>The violation, penalty and any review outcome. Warning letters never appear</td></tr>
              <tr><th scope="row">MSB registration and expiry</th><td><a href="{CR5_MSB_REGISTRY}" rel="noopener">FINTRAC MSB registry</a></td><td>A separate anti-money laundering registration</td></tr>
              <tr><th scope="row">No result anywhere</th><td>All of the above</td><td>Excluded, out of scope, an agent or unregistered. Ask for its written scoping analysis</td></tr>
            </tbody>
          </table></div>
          <p>How each group uses the table:</p>
          <ul>
            <li><strong>Merchants</strong> choosing a processor should confirm the contracting entity is registered and lists holding of funds if it keeps balances before payout.</li>
            <li><strong>Banks and credit unions</strong> are excluded by section 9 of the Act, so they won't appear themselves. They can screen PSP clients at onboarding, record the status and application date, and repeat the check at each periodic review.</li>
            <li><strong>Partners</strong> such as sponsor PSPs, agents and investors should check agent listings, refusals and NOVs before signing. If a partner says it falls outside the Act, test that against our guide on <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a>.</li>
            <li><strong>End users</strong> can search the registry before sending money through an app or leaving a balance in one.</li>
          </ul>"""),
        ("fintrac", "How is the Bank's PSP registry different from FINTRAC's MSB registry?", f"""          <p>The Bank's registry records RPAA registration for supervision of operational risk, incidents and safeguarding. FINTRAC's <a href="{CR5_MSB_REGISTRY}" rel="noopener">money services business registry</a> records registration under the PCMLTFA, Canada's anti-money laundering law. A business may need both, one or neither, as our comparison of <a href="rpaa-vs-fintrac-msb-registration.html">RPAA and FINTRAC MSB registration</a> explains.</p>
          <p>FINTRAC puts Registered, Revoked, Ceased and Expired businesses in one search, with a registration number, services offered, expiry date and a foreign MSB indicator. MSB registration has to be renewed every two years, while the Bank's FAQ says RPAA registration does not expire. FINTRAC's page, modified 11 October 2026, says it updates the registry monthly. Both regulators state that registration is not an endorsement or a licence. A FINTRAC status of Revoked is covered in our guide to <a href="msb-registration-refused-revoked.html">refused and revoked MSB registrations</a>.</p>"""),
        ("report", "What should PSPs do if they see competitors in their vertical not registered as a PSP at the Bank?", f"""          <p>Tell the Bank what you have seen by using its online <a href="{CR5_INQ}" rel="noopener">general inquiries form</a> and picking retail payments supervision as the topic. Bank staff gave this answer to an audience question at the 2 November 2026 session, and said the Bank reviews each submission and decides whether further action is warranted.</p>
          <p>Run the checklist first. The competitor may be on the list of applicants, act as a listed agent of a registered PSP, or be excluded or out of scope. If it still looks unregistered, give its legal and trade names, website, the payment service it offers and any sign that it serves Canadian end users, with dates.</p>
          <p>You won't hear back. Bank staff said "the bank wouldn't be able to provide any updates on its supervisory activities" to the person reporting. Operating without registration breaches RPAA section 23, a very serious violation with a penalty of up to $10,000,000 under section 48 of the regulations.</p>"""),
    ],
    faqs=[("What happens if PSPs that should be registered don't register?", "They breach section 23 of the RPAA, a very serious violation with a penalty of up to $10,000,000. As of 3 November 2026, the Bank had published 13 notices of violation for this breach, each with a $0 penalty. Bank staff said on 2 November 2026 that the Bank has been investigating entities operating without registration."),
          ("Can a company on the Bank of Canada list of applicants process payments?", "It depends on the application date. A PSP that applied before 8 September 2025 may continue until the Bank registers or refuses it (RPAA section 108). One that applied on or after that date may not operate until the Bank registers it."),
          ("Why is a payment company not on any Bank of Canada list?", "Banks, credit unions and other institutions in section 9 of the RPAA are excluded, and some businesses are out of scope or act as agents of a registered PSP. A missing name can also mean the business is operating unregistered, so ask for its written scoping analysis."),
          ("How often is the Bank of Canada PSP registry updated?", "The Bank says it updates the registry and its lists regularly, and Bank staff said on 2 November 2026 that updates are very frequent. FINTRAC updates its MSB registry monthly. Save a dated copy of each search."),
          ("Does the Bank of Canada handle complaints about a payment company?", "The Bank of Canada does not handle complaints of that kind. Individual disputes, fee complaints and privacy complaints fall outside its retail payments mandate, so contact the PSP and then a provincial or federal consumer protection agency. Information about a business that may be operating unregistered can go to the Bank through its general inquiries form.")],
    sources=[("Bank of Canada, Registry of payment service providers", CR5_REGISTRY), ("Bank of Canada, List of applicants", CR5_APPLICANTS),
             ("Bank of Canada, Refused or revoked registrations", CR5_REFUSED), ("Bank of Canada, Enforcement decisions", CR5_ENF),
             ("Bank of Canada, Prescribed review decisions", CR5_REVIEWS), ("Bank of Canada, Issuing public notice of decisions", CR5_NOTICE),
             ("Bank of Canada, Publishing notices of violation (12 June 2026)", CR5_NOV), ("Bank of Canada, Refusal or revocation of registration under the RPAA", CR5_REFUSE_POL),
             ("Retail payments supervision FAQ", CR5_FAQ), ("Bank of Canada, Retail payments", CR5_RPS), ("Bank of Canada, General inquiries", CR5_INQ),
             ("FINTRAC, Money services business registry", CR5_MSB_REGISTRY),
             ("Retail Payment Activities Act", CR5_ACT), ("Retail Payment Activities Regulations", CR5_REGS)],
    related=["who-must-register-psp-rpaa.html", "rpaa-vs-fintrac-msb-registration.html", "rpaa-registration-guide.html"],
)


# ------------------------------------------------------------------ psp-insolvency-end-user-funds-canada.html (2026-11-03)
# ------------------------------------------------------------------ RPAA. PSP insolvency and end-user funds
# Checked 3 November 2026. RPAA and RPAR read on Justice Laws ("current to 2026-10-19").
# Reuses constants defined earlier in guides_v3.py: RP_ACT, RP_REGS, B_SG, B_SG_FAQ, RP_INC, RP_NOV.
IN6_SAT = "https://www.bankofcanada.ca/wp-content/uploads/2026/10/safeguarding-end-user-funds_self-assessment-tool.pdf"
IN6_REGISTRY = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/psp-registry/"
IN6_REFUSED = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/refused-or-revoked-registrations/"

GUIDES["psp-insolvency-end-user-funds-canada.html"] = dict(
    checked="3 November 2026",
    title="PSP Insolvency: What Happens to End-User Funds? | AML Canada",
    desc="What happens to end-user funds if a PSP becomes insolvent in Canada: RPAA s. 20, the RPAR s. 14(3) event, the ledger, shortfalls and a readiness checklist.",
    crumb="PSP insolvency and end-user funds",
    h1="PSP insolvency: what happens to end-user funds in Canada",
    lede="In a PSP insolvency in Canada, the end-user funds a payment service provider holds are meant to be paid to end users as soon as feasible, because section 20 of the RPAA requires those funds to be held in trust or covered by insurance or a guarantee. Whether that works depends on the provider's ledger, its shortfall checks and its written procedures for returning funds.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    date="2026-11-03",
    takeaways=["RPAA s. 20 and RPAR s. 15 aim to pay end-user funds back as soon as feasible after an RPAR s. 14(3) insolvency event.",
               "Deposit insurance at the PSP's bank does not pay out when the PSP itself becomes insolvent.",
               "The ledger and a final reconciliation show who is owed what, and every shortfall must be found, investigated and fixed.",
               "End users can check the Bank's registry, the provider's safeguarding terms and their own contact details."],
    sections=[
        ("protection", "How does RPAA safeguarding protect funds in a PSP insolvency?", f"""          <p>RPAA safeguarding is meant to keep end-user funds protected and payable to end users if their payment service provider (PSP) becomes insolvent. The means come from section 20(1) of the <a href="{RP_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA). The insolvency rules sit in sections 13 to 17 of the <a href="{RP_REGS}" rel="noopener">Retail Payment Activities Regulations</a> (RPAR).</p>
          <p>As of 3 November 2026, a PSP holds the funds in trust in a trust account (s. 20(1)(a)), or in an account covered by insurance or a guarantee worth at least the balance (s. 20(1)(c)). Either account must not be used for any other purpose. The Bank of Canada's <a href="{B_SG}" rel="noopener">safeguarding guideline</a> (December 2024) says no other method is prescribed under s. 20(1)(b). Section 20(3) stops the account provider from asserting set-off or compensation against the funds.</p>
          <p>RPAR s. 15(1) gives the safeguarding framework two purposes: reliable access without delay, and payment to end users as soon as feasible after an insolvency event. Both objectives came up again when Bank staff spoke at the Bank's supervision update on 2 November 2026. Our <a href="rpaa-safeguarding-end-user-funds.html">RPAA safeguarding guide</a> covers the day-to-day rules.</p>"""),
        ("event", "What counts as an insolvency event under RPAR s. 14(3)?", f"""          <p>Under RPAR s. 14(3), an insolvency event occurs when a PSP brings an insolvency proceeding against itself, consents to one, or reaches 30 days after another person brings one, unless that proceeding is discontinued or dismissed within those 30 days. RPAR s. 14(4) covers any bankruptcy, insolvency, liquidation, dissolution or winding-up process, under the law of any jurisdiction.</p>
          <p>The same event is used in four places:</p>
          <ul>
            <li>insurance or guarantee proceeds become payable for end users as soon as feasible (RPAR s. 14(2)(b));</li>
            <li>the framework must aim to pay end users as soon as feasible after it (RPAR s. 15(1)(b));</li>
            <li>the PSP must find any instance where funds would not have been payable had it occurred (RPAR s. 16(1));</li>
            <li>the Bank's <a href="{RP_INC}" rel="noopener">incident notification guideline</a> (paragraph 3.1.3) lists it as an example of a material incident.</li>
          </ul>
          <p>Guideline paragraph 3.26 says a PSP subject to such an event must notify the Bank under RPAA s. 18. Under the Bank's incident guideline, the PSP has 48 hours at most from its materiality decision to file. See our guide to <a href="rpaa-incident-reporting.html">RPAA incident reporting</a>.</p>"""),
        ("compare", "Trust account or insured account: what differs in an insolvency?", f"""          <p>A trust account and an insured or guaranteed account are both accepted under RPAA s. 20(1), and both need a segregated safeguarding account. They protect end users through different legal routes. Deposit insurance alone does not meet the Act.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Point</th><th scope="col">Trust account</th><th scope="col">Insurance or guarantee</th><th scope="col">Deposit insurance (CDIC or provincial)</th></tr></thead>
            <tbody>
              <tr><th scope="row">What protects end users</th><td>A valid express trust under Canadian law or the Civil Code of Québec (guideline 2.20 to 2.23)</td><td>Proceeds outside the PSP's estate that survive its insolvency and any restructuring (RPAR s. 14(2))</td><td>Protects the PSP as accountholder if its bank fails</td></tr>
              <tr><th scope="row">What starts repayment</th><td>The PSP's return-of-funds procedures</td><td>An RPAR s. 14(3) event</td><td>Not paid out when the PSP itself fails (<a href="{B_SG_FAQ}" rel="noopener">Bank FAQ</a>)</td></tr>
              <tr><th scope="row">Evidence the Bank asks for</th><td>A written legal opinion on the trust (Bank FAQ)</td><td>Terms meeting RPAR s. 14(2), from an unaffiliated, prudentially regulated provider</td><td>Not accepted as safeguarding</td></tr>
              <tr><th scope="row">Risks the Bank names</th><td>Keeping interest may compromise the trust; foreign jurisdictions may not respect it</td><td>Cover not honoured; termination clauses</td><td>Funds held only at a member institution fail s. 20(1)</td></tr>
            </tbody>
          </table></div>
          <p>The Bank lets a PSP combine the two accepted means (guideline 2.2). Under RPAA s. 20(2), a PSP that itself takes provincially insured deposits does not safeguard funds held as those deposits. That exception does not cover a PSP that only banks at a member institution (guideline 7.5).</p>
          <p>Neither the Act nor the guideline says how a court or trustee would treat a particular arrangement in a bankruptcy. The Bank expects PSPs to get legal advice on trust validity and on complex cross-border cases (guideline 2.21 to 2.25). Ask a Canadian insolvency lawyer about your own structure.</p>"""),
        ("ledger", "Why is the ledger the record of who is owed what?", f"""          <p>The ledger shows how much a PSP owes each end user. The Bank expects an insolvency trustee to be able to use it to work out what to return to each person (guideline 3.28.1). Under RPAR s. 15(2)(b), the ledger records every end user whose funds are held, how to contact them, and what the PSP holds for them at the close of each day.</p>
          <p>The guideline adds that the ledger should:</p>
          <ul>
            <li>separate funds in the safeguarding account from funds not yet placed there, and show when funds are in trust (paragraph 3.7);</li>
            <li>be updated every day, with real-time updates as best practice (paragraph 3.9);</li>
            <li>hold current contact details so funds can be returned accurately (paragraphs 3.11 and 3.12);</li>
            <li>record funds in transit, which the PSP has an instruction to send but has not sent (paragraph 3.28.1).</li>
          </ul>
          <p>At the 2 November 2026 session, Bank staff described the ledger as "more than just a record keeping tool." They said the Bank expects PSPs to trace funds to the specific safeguarding account that holds them.</p>"""),
        ("shortfalls", "What happens to a shortfall if the PSP fails?", f"""          <p>A shortfall is money that should be safeguarded but is not. RPAR s. 16(1), headed "Evaluation of insolvency protection", requires a PSP to find, as soon as feasible, any instance where end-user funds would not have been payable to end users had an insolvency event occurred.</p>
          <p>Guideline paragraphs 4.2 to 4.8 make this a quantitative test. Compare funds safeguarded, or insurance cover, with funds held. Check daily as best practice and fix gaps in a timely manner. Investigate the root cause immediately (RPAR s. 16(2)) and report each shortfall in the annual report (RPAR s. 19(3)(c)). Funds not placed on receipt because of processing constraints count as shortfalls.</p>
          <p>Bank staff said at the session that shortfalls can start in settlement and processing, in reconciliation or ledger errors, in failed systems or third parties, and in unauthorized transactions or returned payments.</p>
          <p>On insolvency, the procedures should give a final reconciliation of funds held, funds safeguarded and any shortfall, with the trustee's options to address it (paragraph 3.30). The procedures should also tell end users whose funds were not safeguarded how they can advance claims (paragraph 3.29). The guideline does not say how those claims rank against other creditors, so get legal advice.</p>"""),
        ("procedures", "What must procedures to return funds contain?", f"""          <p>Under RPAR s. 15(2)(c), the framework must explain how a trustee or insurer can reach all relevant records, contact end users as soon as feasible, and fix ledger errors and shortfalls. It must also set out the steps to return funds and the role of agents and third-party service providers.</p>
          <p>Guideline paragraph 3.29 expects the procedures to say how the insurer will learn of the event and who contacts end users. They should also set out the instructions end users get, the payout methods they can choose, and how a trustee can reach funds at a financial institution. Paragraph 3.31 adds how agents are told to stop taking funds.</p>
          <p>The <a href="{B_SG_FAQ}" rel="noopener">Bank's FAQ</a> says its role does not include administering claims or notifying insurers after an insolvency event. Bank staff said at the 2 November 2026 update that procedures should set out concrete steps and be "clear, comprehensive, and executable." Our guide to <a href="rpaa-compliance-frameworks.html">RPAA compliance frameworks</a> shows where they sit.</p>"""),
        ("checklist", "What should an insolvency readiness checklist for PSPs cover?", f"""          <p>An insolvency readiness checklist should cover the trigger event, trustee access to records, the ledger, notices to insurers and end users, the final reconciliation, agents, shortfalls, legal risk and governance. Each row gives the source and the matching statement ID in the Bank's <a href="{IN6_SAT}" rel="noopener">safeguarding self-assessment tool</a> (October 2026). The Bank says the tool is voluntary and completing it does not demonstrate compliance.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Check</th><th scope="col">What to have ready</th><th scope="col">Source (tool ID)</th></tr></thead>
            <tbody>
              <tr><th scope="row">Event watch</th><td>A named person who decides when an s. 14(3) event has occurred and files the incident notice within 48 hours</td><td>RPAR s. 14(3); guideline 3.26 (C15)</td></tr>
              <tr><th scope="row">Records access</th><td>Trustee access to the ledger, end-user and trust agreements, account agreements and any policy, including third-party records</td><td>RPAR s. 15(2)(c); guideline 3.28 (C16)</td></tr>
              <tr><th scope="row">Ledger</th><td>Daily balance per end user, split into safeguarded, not yet placed and in transit</td><td>RPAR s. 15(2)(b); guideline 3.5 to 3.9 (C5 to C7)</td></tr>
              <tr><th scope="row">Contact data</th><td>A routine that asks end users to confirm their details</td><td>Guideline 3.11, 3.12 (C9)</td></tr>
              <tr><th scope="row">Insurer notice</th><td>The insurer's claim contact and the steps to notify it</td><td>Guideline 3.29 (C17)</td></tr>
              <tr><th scope="row">End-user notices</th><td>Drafts with claim instructions, payout methods and wording for unsafeguarded funds</td><td>Guideline 3.29 (C17)</td></tr>
              <tr><th scope="row">Final reconciliation</th><td>A named owner and a method splitting funds held, in transit, safeguarded and short</td><td>Guideline 3.30 (C18)</td></tr>
              <tr><th scope="row">Agents and third parties</th><td>Stop instructions, the records they hold and their payout role</td><td>Guideline 3.31 (C19)</td></tr>
              <tr><th scope="row">Shortfall method</th><td>Daily checks, root-cause notes, fixes and the annual report entry</td><td>RPAR s. 16; guideline 4.1 to 4.8 (D1, D3 to D5)</td></tr>
              <tr><th scope="row">Legal risk</th><td>A current trust opinion or reviewed insurance terms, including termination and foreign-law risk</td><td>RPAR s. 15(3); guideline 3.32 to 3.34</td></tr>
              <tr><th scope="row">Governance</th><td>Annual review and approval, and an independent review at least every three years</td><td>RPAR ss. 15(5), 15(6), 17 (C23 to C25, E1)</td></tr>
            </tbody>
          </table></div>
          <p>We also suggest a desk walk-through: ask someone outside the safeguarding team to return funds on paper using only your records. The Bank has not prescribed a test format. Guideline 3.3 says the framework should suit the people who will use it.</p>"""),
        ("end-users", "What can end users check about a provider holding their money?", f"""          <p>If you keep a balance with a payment app or other PSP, check that it is registered with the Bank of Canada, that its terms say how your money is safeguarded, and that it has your current contact details.</p>
          <ul>
            <li>Search the <a href="{IN6_REGISTRY}" rel="noopener">Bank's registry of payment service providers</a>. As of 3 November 2026, it shows each PSP's payment functions, including whether it holds funds. The Bank also lists <a href="{IN6_REFUSED}" rel="noopener">refused or revoked registrations</a> and <a href="{RP_NOV}" rel="noopener">notes published violations</a> on registry entries.</li>
            <li>Read registration for what it is. The Bank's FAQ says it does not give PSPs a licence. Bank staff also said at the 2 November 2026 session that a registered PSP did not have to demonstrate compliance before it was registered.</li>
            <li>Read the terms. A PSP should tell you which of your funds are safeguarded (guideline 1.4.1) and when funds may not be protected straight away on receipt (paragraph 2.7.3).</li>
            <li>Don't rely on deposit insurance. CDIC or provincial cover at the PSP's bank does not pay out when the PSP itself fails.</li>
            <li>Keep your email and phone number current, since that is how a trustee would reach you. Save statements showing your balance.</li>
          </ul>
          <p>If a provider fails, read its notices and follow the trustee's instructions. The Bank does not administer claims, and a lawyer can advise on your position. PSPs can have these procedures built into their safeguarding framework through our <a href="rpaa-compliance-program.html">RPAA compliance program</a>.</p>"""),
    ],
    faqs=[("What happens to my money if a payment app goes bankrupt in Canada?", "If the app is a PSP holding your funds, RPAA s. 20 requires them to be held in trust or covered by insurance or a guarantee, and its procedures must aim to return them as soon as feasible. For any amount that was not safeguarded, the procedures should tell you how to make a claim."),
          ("Is money in a payment app covered by CDIC?", "Not against the app's own failure. The Bank of Canada's FAQ says deposit insurance protects the PSP as accountholder if its bank fails, and is not paid out when the PSP itself becomes insolvent."),
          ("Does the Bank of Canada pay customers back if a PSP becomes insolvent?", "No. The Bank's FAQ says its role does not include administering claims or notifying insurers. The PSP's safeguarding framework must explain how a trustee or insurer will return funds."),
          ("What is an insolvency event under the RPAR?", "Under RPAR s. 14(3), it is a PSP bringing an insolvency proceeding against itself, consenting to one, or 30 days passing after someone else brings one that is not discontinued or dismissed."),
          ("How often must a PSP review its insolvency procedures?", "At least once a year as part of the safeguarding framework review under RPAR s. 15(6), and after changes to its safeguarding means, accounts or insurance. An independent review is also needed at least every three years under s. 17.")],
    sources=[("Retail Payment Activities Act, s. 20", RP_ACT), ("Retail Payment Activities Regulations, ss. 13 to 17", RP_REGS),
             ("Bank of Canada, Safeguarding end-user funds guideline (December 2024)", B_SG), ("Bank of Canada, FAQ on safeguarding end-user funds", B_SG_FAQ),
             ("Bank of Canada, Safeguarding end-user funds: Self-assessment tool (October 2026)", IN6_SAT), ("Bank of Canada, Incident notification guideline (October 2024)", RP_INC),
             ("Bank of Canada, Registry of payment service providers", IN6_REGISTRY), ("Bank of Canada, Refused or revoked registrations", IN6_REFUSED),
             ("Bank of Canada, Publishing notices of violation", RP_NOV)],
    related=["rpaa-safeguarding-end-user-funds.html", "rpaa-incident-reporting.html", "rpaa-compliance-frameworks.html"],
)


# ------------------------------------------------------------------ real-time-rail-rpaa-digital-wallets.html (2026-11-03)
# Snippet for guides_v3.py: Real-Time Rail access and the RPAA digital wallet amendment.
# Run with exec() after guides_v3.py's own definitions (GUIDES must exist). Sources checked 3 November 2026.

RT7_RPAA = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
RT7_RPAR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"
RT7_CPA = "https://laws-lois.justice.gc.ca/eng/acts/C-21/FullText.html"
RT7_FES_ACT = "https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2024_15/FullText.html"
RT7_BIA_ACT = "https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2026_3/FullText.html"
RT7_C15 = "https://www.parl.ca/legisinfo/en/bill/45-1/c-15"
RT7_C59 = "https://www.parl.ca/legisinfo/en/bill/44-1/c-59"
RT7_LOP_C15 = "https://lop.parl.ca/sites/default/files/researchpublications/legislativesummaries/pdf/45-1/45-1-c15-e.pdf"
RT7_BUDGET_CH1 = "https://budget.canada.ca/2025/report-rapport/chap1-en.html"
RT7_PC_MEMBER = "https://www.payments.ca/connect/membership"
RT7_PC_PSP = "https://www.payments.ca/connect/membership/payment-service-provider-participation"
RT7_PC_LAUNCH = "https://www.payments.ca/systems-services/payment-systems/real-time-rail-payment-system/testing-and-launch"
RT7_PC_FAQ = "https://www.payments.ca/systems-services/payment-systems/real-time-rail-payment-system/frequently-asked-questions"
RT7_PC_CPA_NEWS = "https://www.payments.ca/expanded-access-critical-payment-infrastructure-will-drive-competition-and-growth-canada"
RT7_PC_22 = "https://www.payments.ca/payments-canada-welcomes-six-new-members-expanded-membership-eligibility-reaches-one-year-milestone"
RT7_PC_BYLAW = "https://www.payments.ca/critical-milestone-achieved-law-and-rules-approved-canadas-real-time-rail"
RT7_GAZ_BYLAW10 = "https://gazette.gc.ca/rp-pr/p2/2026/2026-07-01/html/sor-dors133-eng.html"
RT7_PC_Q3 = "https://www.payments.ca/canadas-real-time-rail-quarterly-update-jude-pinto-2026-q3"
RT7_BOC_SA = "https://www.bankofcanada.ca/core-functions/financial-system/bank-canadas-settlement-account-policies-for-payments-canada-payment-systems/"
RT7_BOC_CRIT = "https://www.bankofcanada.ca/2026/12/criteria-for-registering-payment-service-providers/"
RT7_OIC1165 = "https://orders-in-council.canada.ca/attachment.php?attach=49376&lang=en&pc-number=2026-1165"

GUIDES["real-time-rail-rpaa-digital-wallets.html"] = dict(
    checked="3 November 2026",
    title="PSP Real-Time Rail Access and RPAA Digital Wallets | AML Canada",
    desc="Can PSPs join the Real-Time Rail, and is the RPAA digital wallet amendment in force? Sources, status and what PSPs should do now.",
    crumb="Real-Time Rail and digital wallets",
    h1="Real-Time Rail access for PSPs and the RPAA digital wallet amendment",
    lede="Real-Time Rail access is now open to payment service providers (PSPs) registered under the RPAA, through Payments Canada membership, and Payments Canada targets the system's launch for Q4 2026. Separately, Bill C-15 added a payment function for tokenized payment instruments and private keys, which came into force on 1 December 2026.",
    label="Guide · RPAA",
    service="rpaa-registration.html",
    date="2026-11-03",
    modified="2026-12-05",
    takeaways=["Since September 2025, the Canadian Payments Act lets RPAA-registered PSPs apply to become members of Payments Canada.",
               "RTR participation needs RPAA registration, Payments Canada membership and a settlement route, in that order.",
               "Payments Canada targets an RTR launch in Q4 2026, with onboarding phases running to Q3 2027.",
               "The new tokenized-instrument and private-key payment function has been in force since 1 December 2026, and the Bank's criteria now explain it."],
    sections=[
        ("at-a-glance", "Which two changes affect PSPs, and where do they stand?", f"""          <p>The first change lets registered PSPs connect to Canada's national payment systems, including the Real-Time Rail (RTR). The second widens the RPAA's list of payment functions to cover wallet-style services. Both are now in force. The Real-Time Rail details are as of 3 November 2026, and the wallet rows were updated on 5 December 2026.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Change</th><th scope="col">Source</th><th scope="col">Status</th><th scope="col">What PSPs should do now</th></tr></thead>
            <tbody>
              <tr><th scope="row">RPAA-registered PSPs can become Payments Canada members</th><td><a href="{RT7_CPA}" rel="noopener">Canadian Payments Act</a> paragraph 4(2)(i), added by S.C. 2024, c. 15, s. 220</td><td>In force since September 25, 2025. Payments Canada reported 22 new members in the first year</td><td>Confirm your RPAA registration is current, then contact Payments Canada about membership</td></tr>
              <tr><th scope="row">PSP participation in the RTR</th><td>Payments Canada's <a href="{RT7_PC_PSP}" rel="noopener">PSP participation page</a> and the RTR By-law and Rules</td><td>By-law and Rules in force since August 24, 2026. Launch targeted for Q4 2026</td><td>Choose a participation model and a connection method</td></tr>
              <tr><th scope="row">Bank of Canada settlement accounts for RTR participants</th><td>Bank of Canada <a href="{RT7_BOC_SA}" rel="noopener">settlement account policies</a>, last updated July 31, 2026</td><td>Open to members, or entities eligible for membership, that meet Payments Canada's requirements</td><td>Decide between your own settlement account and a settlement agent</td></tr>
              <tr><th scope="row">New payment function for tokenized payment instruments and private keys</th><td>Bill C-15, S.C. 2026, c. 3, s. 604</td><td>Royal Assent March 26, 2026. In force since December 1, 2026 under <a href="{RT7_OIC1165}" rel="noopener">P.C. 2026-1165</a></td><td>List any feature that stores or transmits tokens or keys for end users</td></tr>
              <tr><th scope="row">Incident notices to prescribed recipients for prescribed units</th><td>S.C. 2026, c. 3, s. 605</td><td>Not in force. P.C. 2026-1165 didn't bring it into force, and it depends on future regulations</td><td>Note it in your incident response plan's change log</td></tr>
              <tr><th scope="row">Bank of Canada guidance on the wallet amendment</th><td>Bank of Canada <a href="{RT7_BOC_CRIT}" rel="noopener">registration criteria</a></td><td>Updated December 2, 2026 to explain the new function. Private keys may be addressed in future guidance</td><td>Reassess your scoping against the updated criteria</td></tr>
            </tbody>
          </table></div>"""),
        ("membership", "Can non-bank PSPs join Payments Canada?", f"""          <p>Yes. Paragraph 4(2)(i) of the <a href="{RT7_CPA}" rel="noopener">Canadian Payments Act</a> has entitled a payment service provider, as defined in the RPAA, that performs retail payment activities to Payments Canada membership since September 25, 2025, if it meets the requirements in the regulations and by-laws.</p>
          <p>The paragraph was added by section 220 of the <a href="{RT7_FES_ACT}" rel="noopener">Fall Economic Statement Implementation Act, 2023</a> (S.C. 2024, c. 15), which was <a href="{RT7_C59}" rel="noopener">Bill C-59</a> and received Royal Assent on June 20, 2024. An order in council set the start date (section 230), and the Justice Laws consolidation shows the paragraph from September 25, 2025. Payments Canada <a href="{RT7_PC_CPA_NEWS}" rel="noopener">announced on September 29, 2025</a> that the changes had been implemented.</p>
          <p>Payments Canada's <a href="{RT7_PC_MEMBER}" rel="noopener">membership page</a> says membership alone doesn't guarantee access to its payment systems. On October 1, 2026, Payments Canada <a href="{RT7_PC_22}" rel="noopener">said</a> 22 new members had joined in the first year of expanded eligibility, including PSPs and credit union locals. Bank staff said at the Bank's 2 November 2026 supervision update that Payments Canada had begun welcoming a first wave of non-bank PSPs as participants and was still assessing and onboarding more.</p>"""),
        ("participation", "What does a PSP need to participate in the Real-Time Rail?", f"""          <p>Payments Canada's <a href="{RT7_PC_PSP}" rel="noopener">eligibility checklist</a> lists four conditions. A PSP must be registered with the Bank of Canada under the RPAA, meet the PSP criteria, be a member of Payments Canada, and have a Bank of Canada settlement account or an agreement with a settlement agent. RPAA registration is the prerequisite for the whole path, so a business still waiting on the Bank's decision should plan around that wait.</p>
          <p>Payments Canada describes the path in four stages:</p>
          <ol>
            <li><strong>Prerequisite.</strong> RPAA registration.</li>
            <li><strong>Membership.</strong> An application, a review by Payments Canada and approval by the Board, which typically meets in March, May, September and December.</li>
            <li><strong>RTR participation.</strong> A separate participant application. Payments Canada gives two to three weeks from submission for conditional approval by its President, subject to onboarding and testing.</li>
            <li><strong>Go-live readiness.</strong> Onboarding, testing and certification in the test environment, an attestation for final approval, then production testing and rollout.</li>
          </ol>
          <p>A PSP can connect directly to exchange, clear and settle payments, or offer an RTR product through a participant. A direct participant can also sell connectivity to others. Payments Canada's <a href="{RT7_PC_FAQ}" rel="noopener">RTR FAQ</a> adds that each RTR participant must belong to an external complaints body and be registered with FINTRAC. Our guide to <a href="rpaa-vs-fintrac-msb-registration.html">RPAA vs FINTRAC MSB registration</a> explains the FINTRAC side.</p>
          <p>For direct settlement, the Bank of Canada's <a href="{RT7_BOC_SA}" rel="noopener">settlement account policies</a> (last updated July 31, 2026) require an applicant to be a member of Payments Canada, or eligible to become one, and to meet Payments Canada's operational, technical and security requirements. The applicant then emails the Bank for a form.</p>"""),
        ("launch", "When does the Real-Time Rail launch?", f"""          <p>Payments Canada's <a href="{RT7_PC_LAUNCH}" rel="noopener">testing and launch page</a>, checked 3 November 2026, targets a Q4 2026 launch with the first participants connecting directly to the RTR Exchange. Its target timeline then runs through 2027:</p>
          <ul>
            <li><strong>Q1 2027:</strong> the first participants migrating Interac e-Transfer clearing and settlement.</li>
            <li><strong>Q2 2027:</strong> more e-Transfer migration participants.</li>
            <li><strong>Q3 2027:</strong> all participants in the initial launch phases at full transaction volumes.</li>
          </ul>
          <p>Canadian Payments Association By-law No. 10, the RTR By-law, was registered as <a href="{RT7_GAZ_BYLAW10}" rel="noopener">SOR/2026-133</a> on June 18, 2026, and Payments Canada <a href="{RT7_PC_BYLAW}" rel="noopener">said</a> the By-law and the RTR Rules took effect on August 24, 2026. Bank staff said at the 2 November session that the RTR is "expected to launch soon with a phase rollout continuing through 2027." Payments Canada hadn't announced the launch as of 3 November 2026.</p>
          <p>In its <a href="{RT7_PC_Q3}" rel="noopener">July 2026 quarterly update</a>, Payments Canada said there is no forced deadline for new participants to join. Each one goes live when it's ready, in the launch sequence.</p>"""),
        ("wallet-amendment", "What is the RPAA digital wallet amendment?", f"""          <p>Section 604 of the <a href="{RT7_BIA_ACT}" rel="noopener">Budget 2025 Implementation Act, No. 1</a> (S.C. 2026, c. 3) adds a sixth payment function to section 2 of the <a href="{RT7_RPAA}" rel="noopener">RPAA</a>: "the transmission or maintenance of an end user's encrypted or tokenized payment instrument or an end user's private key, whether or not the private key is encrypted or tokenized." The Act was <a href="{RT7_C15}" rel="noopener">Bill C-15</a> in the 45th Parliament and received Royal Assent on March 26, 2026.</p>
          <p>The amendment itself doesn't use the words "digital wallet." The Library of Parliament's <a href="{RT7_LOP_C15}" rel="noopener">legislative summary of Bill C-15</a> (January 19, 2026) reads it as aimed at digital wallet providers and notes that this could include stablecoins. Bank staff at the 2 November 2026 update described it the same way. They said the fall 2025 budget clarified the scope of digital wallets, which have been "separated out into a distinct payment function."</p>
          <p>The change sits in Division 45 of the Act, which enacts the Stablecoin Act. <a href="{RT7_BUDGET_CH1}" rel="noopener">Budget 2025</a> said related RPAA amendments would let the government regulate PSPs that perform payment functions using prescribed stablecoins. Section 605 makes a second RPAA change: it adds any prescribed individual or entity to those a PSP must notify of a material incident under subsection 18(1), for incidents involving a unit that meets prescribed criteria.</p>"""),
        ("in-force", "Is the RPAA digital wallet amendment in force?", f"""          <p>Yes. Section 606 of S.C. 2026, c. 3 says sections 601 to 605 come into force on a day or days fixed by order of the Governor in Council. Order in Council <a href="{RT7_OIC1165}" rel="noopener">P.C. 2026-1165</a> brought section 604 into force on December 1, 2026, so the RPAA now lists six payment functions. Section 605 isn't in force. Our <a href="rpaa-digital-wallet-payment-function-in-force.html">post on the change</a> sets out the orders.</p>
          <p>The Bank of Canada updated its <a href="{RT7_BOC_CRIT}" rel="noopener">registration criteria</a> on December 2, 2026 to explain the new function. They split it into two elements: an end user's encrypted or tokenized payment instrument, and an end user's private key. You transmit or maintain a tokenized or encrypted payment instrument if you send, receive, store or otherwise facilitate the use of payment credentials and related payment information in an encrypted or tokenized format. The Bank says it may address private keys in future guidance.</p>"""),
        ("who-affected", "Which wallet businesses could the new payment function reach?", f"""          <p>Any business that stores or passes on an end user's tokenized card, encrypted credential or private key should test its model against paragraph (f). Many wallet providers were already PSPs, because the Bank treats storing an end user's details for future transfers as providing or maintaining an account. The updated criteria add that a business maintaining an end user's tokenized or encrypted payment instruments likely also maintains an account, and one transmitting them likely also transmits payment instructions. Our guide to <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a> covers all six functions and the four-part test.</p>
          <p>Two limits still apply after the change. A payment function only makes an activity a retail payment activity when it relates to an electronic funds transfer in Canadian dollars, a foreign currency or a unit that meets prescribed criteria. And a business whose payment functions are incidental to another business still isn't a PSP. Record your analysis against the Bank's assessment questions for the new function, and revisit it if the Bank publishes guidance on private keys.</p>"""),
        ("next", "What should PSPs do now?", f"""          <p>Map your wallet features, plan any RPAA notices, choose an RTR route, confirm the RTR prerequisites and update your framework. None of these steps has to wait for the RTR launch:</p>
          <ul>
            <li><strong>Map wallet features.</strong> List each feature that transmits or maintains a token, encrypted credential or private key for an end user, and each payment function that covers it, including the new one.</li>
            <li><strong>Plan any filings.</strong> Before you perform a new retail payment activity, or make a change that could materially affect operational risk or safeguarding, RPAA section 22 requires notice to the Bank. Under section 20 of the <a href="{RT7_RPAR}" rel="noopener">Retail Payment Activities Regulations</a>, the notice must reach the Bank at least five business days ahead.</li>
            <li><strong>Pick an RTR route.</strong> Decide whether to connect directly, through a third-party provider or through a participant, and whether to settle through your own Bank of Canada account or a settlement agent.</li>
            <li><strong>Check the RTR prerequisites.</strong> Confirm your RPAA registration, FINTRAC registration and external complaints body membership before you apply.</li>
            <li><strong>Update your framework.</strong> A 24/7 rail changes your availability targets, fraud monitoring and incident response, and any new connectivity provider is a third party you must assess. Our guide to <a href="rpaa-compliance-frameworks.html">RPAA compliance frameworks</a> covers those requirements.</li>
          </ul>
          <p>If you aren't registered yet, RTR access starts with the RPAA application. Our <a href="rpaa-registration.html">RPAA registration service</a> scopes your payment functions, including wallet features, before preparing it.</p>"""),
    ],
    faqs=[("Can PSPs join the Real-Time Rail?", "Yes, a non-bank PSP can if it's registered with the Bank of Canada under the RPAA. It must then become a Payments Canada member, apply separately for RTR participation and arrange settlement through its own Bank of Canada account or a settlement agent."),
          ("When is the Real-Time Rail launching?", "Payments Canada's testing and launch page, checked 3 November 2026, targets a Q4 2026 launch. Participants then join in phases, with all initial-phase participants at full volumes targeted for Q3 2027."),
          ("Is the RPAA digital wallet amendment in force?", "Yes. Order in Council P.C. 2026-1165 brought section 604 of the Budget 2025 Implementation Act, No. 1 (S.C. 2026, c. 3) into force on December 1, 2026."),
          ("Do digital wallet providers need to register under the RPAA?", "Many already do, because storing an end user's details for future transfers counts as maintaining an account. Since December 1, 2026, the new payment function also expressly covers transmitting or maintaining tokenized payment instruments and private keys.")],
    sources=[("Canadian Payments Act", RT7_CPA), ("Fall Economic Statement Implementation Act, 2023, S.C. 2024, c. 15", RT7_FES_ACT),
             ("LEGISinfo, Bill C-59 (44th Parliament, 1st Session)", RT7_C59), ("Budget 2025 Implementation Act, No. 1, S.C. 2026, c. 3", RT7_BIA_ACT),
             ("LEGISinfo, Bill C-15 (45th Parliament, 1st Session)", RT7_C15), ("Library of Parliament, Legislative Summary of Bill C-15", RT7_LOP_C15),
             ("Budget 2025, Chapter 1", RT7_BUDGET_CH1), ("Retail Payment Activities Act", RT7_RPAA), ("Retail Payment Activities Regulations", RT7_RPAR),
             ("Payments Canada, Membership", RT7_PC_MEMBER), ("Payments Canada, Payment service provider participation", RT7_PC_PSP),
             ("Payments Canada, RTR testing and launch", RT7_PC_LAUNCH), ("Payments Canada, RTR frequently asked questions", RT7_PC_FAQ),
             ("Payments Canada, Canadian Payments Act changes implemented (September 29, 2025)", RT7_PC_CPA_NEWS),
             ("Payments Canada, Six new members (October 1, 2026)", RT7_PC_22), ("Payments Canada, RTR By-law and Rules approved (June 30, 2026)", RT7_PC_BYLAW),
             ("Canada Gazette, Part II, SOR/2026-133 (By-law No. 10, RTR)", RT7_GAZ_BYLAW10),
             ("Payments Canada, RTR quarterly update 2026 Q3 (July 9, 2026)", RT7_PC_Q3),
             ("Bank of Canada, Settlement account policies for Payments Canada payment systems", RT7_BOC_SA),
             ("Bank of Canada, Criteria for registering payment service providers", RT7_BOC_CRIT), ("Order in Council P.C. 2026-1165", RT7_OIC1165)],
    related=["who-must-register-psp-rpaa.html", "rpaa-compliance-frameworks.html", "rpaa-vs-fintrac-msb-registration.html"],
)


# --- keyword-cluster run 2026-11-11: msb-compliance-officer-requirements-canada ---
# Sources checked 11 November 2026. F_G4, F_CAM and L_PCMLTFA come from guides_v3.py / content_v3.py.
SR1_S156 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-156.html"
SR1_S96 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-9.6.html"
SR1_S1113 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-11.13.html"
SR1_REGREGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-121/FullText.html"

GUIDES["msb-compliance-officer-requirements-canada.html"] = dict(
    checked="11 November 2026",
    modified="2026-12-05",
    title="FINTRAC Compliance Officer Requirements, With MSB Specifics | AML Canada",
    desc="FINTRAC compliance officer requirements: who can be the AML compliance officer, what the law requires versus what FINTRAC expects, MSB specifics and outsourcing.",
    crumb="FINTRAC compliance officer requirements",
    h1="FINTRAC compliance officer requirements, with MSB specifics",
    lede="The core FINTRAC compliance officer requirement is short: every business FINTRAC regulates must appoint a person responsible for implementing its compliance program. Most of what people call requirements, such as seniority, independence and knowledge, comes from FINTRAC's guidance, and this guide marks which is which, using money services businesses (MSBs) as the example.",
    label="Guide · Compliance officer",
    service="outsourced-compliance-officer.html",
    date="2026-11-11",
    takeaways=["The law requires you to appoint a person responsible for implementing your compliance program. FINTRAC's guidance sets out the authority and knowledge that person needs.",
               "An owner or operator of a small business can be the compliance officer, and a sole proprietor can appoint themselves.",
               "The officer's name and contact details go in your MSB registration, so a change must be reported to FINTRAC within 30 days.",
               "Delegating or outsourcing the work doesn't move responsibility. The officer stays responsible for implementing the program, and your business stays responsible for meeting the requirements."],
    sections=[
        ("requirements", "What are FINTRAC's compliance officer requirements?", f"""          <p>Every money services business and foreign money services business, like every other business FINTRAC regulates, must appoint a person who is responsible for implementing its compliance program. That is the legal requirement, in paragraph 156(1)(a) of the <a href="{SR1_S156}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations</a>. FINTRAC's guidance then describes what the person needs to do the job.</p>
          <p>The role goes by several names. Job ads and providers call the same person the AML officer, AML compliance officer, money laundering reporting officer (MLRO) or chief anti-money laundering officer (CAMLO). FINTRAC's term is compliance officer, and the requirements in this guide apply whatever title you give the role.</p>
          <p>The duty to have a compliance program comes from subsection 9.6(1) of the <a href="{SR1_S96}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Act</a> (PCMLTFA), which applies to every person or entity referred to in section 5 of the Act. MSBs and foreign MSBs are both in section 5. Appointing a compliance officer is the first of the program's elements; the others are covered in our guide to <a href="fintrac-compliance-program-requirements.html">FINTRAC compliance program requirements</a>.</p>
          <p>FINTRAC says that appointing someone isn't enough on its own. In its <a href="{F_G4}" rel="noopener">compliance program guidance</a>, the appointed officer is responsible for implementing every element of the program.</p>"""),
        ("required-expected", "Required by law, expected by FINTRAC, or best practice", f"""          <p>As of 11 November 2026, the rules on compliance officers fall into three groups: what the Act and regulations require, what FINTRAC's guidance says the officer needs and its examiners check, and what FINTRAC calls best practice. This table sorts each point and names the source.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Point</th><th scope="col">Status</th><th scope="col">Source</th></tr></thead>
            <tbody>
              <tr><th scope="row">Appoint a person responsible for implementing the program</th><td>Required by law</td><td>PCMLTFR s. 156(1)(a)</td></tr>
              <tr><th scope="row">A person (such as a sole proprietor) may take that responsibility themselves</th><td>Permitted by law</td><td>PCMLTFR s. 156(1)(a)</td></tr>
              <tr><th scope="row">Give the officer's name, address, phone number and email in the MSB registration application</th><td>Required by law</td><td>Registration Regulations, Schedule 1, Part B, item 11</td></tr>
              <tr><th scope="row">Tell FINTRAC about a change to that information within 30 days</th><td>Required by law</td><td>PCMLTFA s. 11.13(1)</td></tr>
              <tr><th scope="row">Authority and access to resources to run the program and make changes</th><td>FINTRAC guidance; assessed in examinations</td><td>FINTRAC compliance program guidance, section 2</td></tr>
              <tr><th scope="row">Knowledge of your business, your sector's risks and your PCMLTFA requirements</th><td>FINTRAC guidance; assessed in examinations</td><td>FINTRAC compliance program guidance, section 2</td></tr>
              <tr><th scope="row">Independent oversight and direct communication with senior management or the board</th><td>Best practice</td><td>FINTRAC compliance program guidance, section 2</td></tr>
              <tr><th scope="row">In a larger business, not directly involved in receiving, transferring or paying funds</th><td>Best practice</td><td>FINTRAC compliance program guidance, section 2</td></tr>
              <tr><th scope="row">A named certification, degree, years of experience, or Canadian residency</th><td>Not stated</td><td>Not in PCMLTFR s. 156 or FINTRAC's compliance program guidance</td></tr>
            </tbody>
          </table></div>
          <p>The registration item matters in practice. Because the officer's details are part of your application under the <a href="{SR1_REGREGS}" rel="noopener">Registration Regulations</a>, replacing your compliance officer is a change you report to FINTRAC within 30 days of becoming aware of it, under <a href="{SR1_S1113}" rel="noopener">PCMLTFA subsection 11.13(1)</a>.</p>"""),
        ("who", "Who can be an AML compliance officer?", """          <p>FINTRAC says the compliance officer can be you or another individual, depending on the size of your business. In a small business, it can be a senior manager, the owner or the operator. In a large business, FINTRAC's example is someone at a senior level with direct access to senior management and the board of directors.</p>
          <p>FINTRAC's glossary defines the compliance officer as the individual, with the necessary authority, that you appoint to be responsible for implementing your compliance program. Keep that role separate in your mind from the senior officer. For an entity, a senior officer approves your written policies and procedures and receives the effectiveness review results.</p>"""),
        ("own", "Can I act as my own compliance officer for my MSB?", """          <p>Yes, in most small MSBs. FINTRAC's guidance says the owner or operator of a small business can be the compliance officer, and a sole proprietor can appoint themselves. The regulation itself lets a person take responsibility for implementing the program instead of appointing someone else.</p>
          <p>Two points from FINTRAC's guidance limit how far this goes as you grow:</p>
          <ul>
            <li><strong>Handling funds.</strong> As a best practice, the compliance officer of a larger business shouldn't be directly involved in the receipt, transfer or payment of funds. An owner who also processes transactions fits a small business better than a larger one.</li>
            <li><strong>The two-year review.</strong> The effectiveness review must be done by an internal or external auditor, or by you if you have no auditor (PCMLTFR s. 156(3)). As a best practice, FINTRAC says the reviewer shouldn't be someone directly involved in your compliance program activities, so an owner who is also the compliance officer is better off with someone else reviewing the program.</li>
          </ul>
          <p>Being your own compliance officer also means doing the work. FINTRAC's examiners judge the officer by whether the program is actually put into practice.</p>"""),
        ("qualifications", "What qualifications do you need to be a compliance officer?", """          <p>Neither section 156 of the regulations nor FINTRAC's compliance program guidance names a certification, degree or minimum years of experience. FINTRAC describes what the officer needs instead. Its guidance says a compliance officer needs to:</p>
          <ul>
            <li>have the necessary authority and access to resources to implement an effective compliance program and make any desired changes;</li>
            <li>know your business's functions and structure;</li>
            <li>know your sector's money laundering, terrorist activity financing and sanctions evasion risks and vulnerabilities, and the related trends and typologies;</li>
            <li>understand your sector's requirements under the PCMLTFA and its regulations.</li>
          </ul>
          <p>FINTRAC's compliance assessment manual says examiners may look at the officer's background and experience, and at the training you have given them, to check that knowledge. FINTRAC's guidance also lists the compliance officer among the people your training plan should cover. An AML credential is one way to show that knowledge; section 156 doesn't require one.</p>"""),
        ("outsourced", "Can a compliance officer be outsourced?", f"""          <p>The regulation requires you to appoint "a person" responsible for implementing the program, and FINTRAC's guidance says the officer can be you or another individual. Neither text says the officer must be your employee, and FINTRAC's guidance doesn't address outsourcing directly. Its examples are a senior manager, the owner or operator of a small business, or a senior person with direct access to senior management and the board, and it says a sole proprietor may appoint themselves or "choose to appoint someone else". FINTRAC's expectations of the role are the same whoever fills it.</p>
          <p>Two rules in FINTRAC's guidance shape any outsourced arrangement:</p>
          <ul>
            <li>The compliance officer may delegate certain duties to other employees, but remains responsible for implementing the compliance program.</li>
            <li>Whoever is appointed, it is the reporting entity's responsibility to meet its compliance program requirements.</li>
          </ul>
          <p>FINTRAC's assessment manual says examiners may confirm that the compliance officer has direct access to senior management or the board, and timely access to information from all business lines. An external officer has these only if you grant them. In our view, the appointment letter or agreement should grant both, and say who signs off on reports, policy changes and client decisions. Our guide to <a href="outsourced-vs-in-house-compliance-officer.html">outsourced vs in-house compliance officers</a> compares the two options in more detail.</p>"""),
        ("foreign", "Does a foreign MSB's compliance officer have to live in Canada?", f"""          <p>We found no residency rule for compliance officers. Section 156 of the regulations and FINTRAC's compliance program guidance don't require the compliance officer to live in Canada or to be a Canadian citizen. The person a foreign MSB must have in Canada is a different role: someone who resides in Canada and is authorized to accept notices from FINTRAC on the business's behalf.</p>
          <p>That second person appears separately in Schedule 1 of the <a href="{SR1_REGREGS}" rel="noopener">Registration Regulations</a> (Part B, item 8.1), in the same part as the compliance officer's contact details (item 11). Our guide to <a href="foreign-msb-registration-canada.html">foreign MSB registration</a> covers the representative for service in more detail.</p>
          <p>Where the officer lives doesn't change what FINTRAC expects. They still need to understand Canadian requirements under the PCMLTFA, and they need the authority and access described above.</p>"""),
        ("exam", "What FINTRAC checks about your compliance officer", f"""          <p>In an examination, FINTRAC verifies four things about the compliance officer: appointment (selection), authority, knowledge and duties. Its <a href="{F_CAM}" rel="noopener">compliance assessment manual</a> says the focus is whether the officer is fulfilling their duties to implement a sound compliance program, judged by whether the areas examined are put into practice.</p>
          <p>Based on the manual, keep these on file:</p>
          <ul>
            <li>a document showing you formally appointed the compliance officer;</li>
            <li>their job description and documents describing their authority;</li>
            <li>an organizational chart showing their line to senior management or the board;</li>
            <li>policies and procedures that give the officer enough guidance to meet the legal requirements;</li>
            <li>a record of their background, experience and the AML training you have given them.</li>
          </ul>
          <p>In our view, if your officer is outsourced, also keep the agreement setting out their access and sign-off authority.</p>
          <p>If you've just registered, our guide to the <a href="first-90-days-aml-compliance-canada.html">first 90 days of AML compliance</a> sets out what to put in place first.</p>"""),
    ],
    faqs=[("Can a compliance officer be outsourced?", "The regulation requires you to appoint a person responsible for implementing your compliance program, and FINTRAC's guidance doesn't say that person must be an employee. The officer can delegate duties but stays responsible, and your MSB stays responsible for meeting its requirements."),
          ("What qualifications do you need to be a compliance officer?", "FINTRAC's guidance names no certification, degree or minimum experience. It says the officer needs the authority and resources to run the program, knowledge of your business and its money laundering, terrorist financing and sanctions evasion risks, and an understanding of your PCMLTFA requirements."),
          ("Can I act as my own compliance officer for my MSB?", "Yes, if your business is small. FINTRAC's guidance says the owner or operator of a small business can be the compliance officer, and a sole proprietor can appoint themselves. In a larger business, FINTRAC's best practice is an officer who isn't directly involved in receiving, transferring or paying funds."),
          ("Do I have to tell FINTRAC if my compliance officer changes?", "Yes. The compliance officer's name, address, phone number and email are part of an MSB's registration information, and PCMLTFA subsection 11.13(1) requires you to report a change within 30 days after you become aware of it."),
          ("Does an MSB compliance officer have to live in Canada?", "Section 156 of the regulations and FINTRAC's compliance program guidance set no residency requirement for the compliance officer. A foreign MSB must separately name a person who resides in Canada and is authorized to accept notices from FINTRAC.")],
    sources=[("FINTRAC, Compliance program requirements", F_G4), ("FINTRAC, Compliance assessment manual", F_CAM),
             ("PCMLTFR, section 156", SR1_S156), ("PCMLTFA, section 9.6", SR1_S96), ("PCMLTFA, section 11.13", SR1_S1113),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Registration Regulations", SR1_REGREGS)],
    related=["outsourced-vs-in-house-compliance-officer.html", "fintrac-compliance-program-requirements.html", "outsourced-compliance-officer-how-it-works.html"],
)

# --- keyword-cluster run 2026-11-11: msb-registration-renewal-canada ---
# MSB registration renewal guide. Sources checked 11 November 2026.
SR2_UPD = "https://fintrac-canafe.canada.ca/msb-esm/register-inscrire/respond-eng"
SR2_REGISTRY = "https://fintrac-canafe.canada.ca/msb-esm/reg-eng"
SR2_HARM = "https://fintrac-canafe.canada.ca/pen/guides/msb-eng"
SR2_ACT = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/FullText.html"
SR2_REGR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-121/FullText.html"
SR2_AMPR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-292/FullText.html"

GUIDES["msb-registration-renewal-canada.html"] = dict(
    checked="11 November 2026",
    title="FINTRAC MSB Registration Renewal: Steps and Dates | AML Canada",
    desc="How FINTRAC MSB registration renewal works: the two-year rule, first-renewal dates, what to update before filing, 30-day change deadlines and what expiry means.",
    crumb="Registration renewal",
    h1="FINTRAC MSB registration renewal: how and when to renew",
    lede="FINTRAC MSB registration renewal is due every two years under section 11.19 of the Proceeds of Crime (Money Laundering) and Terrorist Financing Act, and FINTRAC says you must renew before the expiry date. A renewal filed in time keeps you Registered while FINTRAC processes it. This guide covers the dates, the information to refresh and the 30-day deadlines that run alongside renewal.",
    label="Guide · MSB registration",
    service="msb-registration.html",
    date="2026-11-11",
    takeaways=["Registration lasts two years, and the renewal must reach FINTRAC before the expiry date.",
               "Virtual currency dealers and foreign MSBs have a set date for their first renewal under section 6.1 of the Registration Regulations.",
               "A renewal carries the same Schedule 1 information as an application, so refresh owners, accounts, agents and volumes first.",
               "Changes still go to FINTRAC within 30 days, whether or not a renewal is due."],
    sections=[
        ("how", "How do I renew my FINTRAC registration?", f"""          <p>You renew by completing FINTRAC's renewal form, \"Request to renew the registration of a money services business or foreign money services business\", before your registration expires. <a href="{SR2_UPD}" rel="noopener">FINTRAC's renewal page</a> says registration is valid for two years and that it's your responsibility to renew on time.</p>
          <p>The legal steps are short:</p>
          <ol>
            <li><strong>File the renewal.</strong> Section 11.19 of the Act requires a registered business to renew \"in the prescribed form and manner every two years\". Under section 4 of the <a href="{SR2_REGR}" rel="noopener">Registration Regulations</a>, you submit electronically if you have the technical capability, or by telephone if you don't.</li>
            <li><strong>Give the full Schedule 1 information.</strong> Section 5 of the Regulations says a renewal application must contain the information in Schedule 1, the same schedule used for a first application. Section 6.01 adds that you must report all known information that falls within each item.</li>
            <li><strong>Answer any clarification request.</strong> FINTRAC says it will send one if it needs more information. A registered business has 30 days after the request to respond (Act, s. 11.17(1)).</li>
          </ol>
          <p>As of 11 November 2026, FINTRAC says the majority of complete applications are processed within three months of receiving a complete package, and complex ones can take longer.</p>"""),
        ("when", "When is FINTRAC MSB registration renewal due?", f"""          <p>For most MSBs, renewal is due two years after registration. Section 11.19 of the Act sets the two-year cycle, and <a href="{SR2_REGISTRY}" rel="noopener">FINTRAC's registry</a> describes an Expired business as one that \"did not renew its registration after 2 years\".</p>
          <p>Two groups have a fixed deadline for their <strong>first</strong> renewal under section 6.1 of the Registration Regulations: virtual currency dealers (paragraph 5(h)(iv) of the Act) and foreign money services businesses (paragraph 5(h.1)). They must renew no later than:</p>
          <ul>
            <li><strong>A person:</strong> the last day of the month of their first birthday that occurs after the second anniversary of initial registration.</li>
            <li><strong>A corporation:</strong> the last day of the month of the first anniversary of its incorporation that occurs after the second anniversary of initial registration.</li>
            <li><strong>Another entity:</strong> the day after the second anniversary of initial registration.</li>
          </ul>
          <p>Your expiry date is public. Section 2 of the Regulations makes the date a registration expires part of the identifying information shown on the registry. Look up your own listing and put that date in your compliance calendar.</p>"""),
        ("checklist", "What to check and update before you renew", f"""          <p>Because a renewal must carry the full Schedule 1 information, review each item against how the business runs today. A renewal that repeats the old application can leave the registry inaccurate. These are the main Schedule 1 items to confirm:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Check</th><th scope="col">Schedule 1 item</th><th scope="col">What to confirm</th></tr></thead>
            <tbody>
              <tr><th scope="row">Identity and services</th><td>Part A, items 1, 5 to 9</td><td>Legal and operating name, place of business, phone, website, every service you're renewing for, and your existing registration number</td></tr>
              <tr><th scope="row">People and owners</th><td>Part B, item 7 or 8</td><td>CEO, president, each director and everyone owning or controlling 20% or more, with contact details, date of birth and country of birth and residence</td></tr>
              <tr><th scope="row">Representative for service</th><td>Part B, item 8.1</td><td>For a foreign MSB, the phone number and email of the person in Canada authorized to accept FINTRAC notices</td></tr>
              <tr><th scope="row">Bank accounts</th><td>Part B, item 9</td><td>Every financial entity, in Canada or abroad, where you hold an account used for MSB services</td></tr>
              <tr><th scope="row">Other MSBs you use</th><td>Part B, item 10</td><td>Name, address and FINTRAC registration number of each MSB or foreign MSB you use to conduct transactions</td></tr>
              <tr><th scope="row">Compliance officer</th><td>Part B, item 11</td><td>The person responsible for your compliance program, with current contact details</td></tr>
              <tr><th scope="row">Size of the business</th><td>Part B, items 14 and 15</td><td>Number of staff and the approximate annual value of your services, both stated at the time of renewal</td></tr>
              <tr><th scope="row">Agents and branches</th><td>Part C</td><td>Every agent, mandatary and branch, the services each provides, and the date of your next agent review</td></tr>
            </tbody>
          </table></div>
          <p>Check eligibility too. Under section 11.11 of the Act and section 3 of the Regulations, a corporation isn't eligible if its CEO, president, a director or a 20% owner falls into certain groups, such as people convicted of listed offences. FINTRAC's <a href="{SR2_HARM}" rel="noopener">harm done guide for registration violations</a> says registration information that is incomplete, outdated or unclear diminishes the effectiveness of its compliance activities.</p>"""),
        ("deadlines", "Renewal deadlines and the 30-day rules", f"""          <p>Renewal is one of several registration deadlines, and the others keep running between renewals. Each comes from the Act or the Regulations:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Event</th><th scope="col">Deadline</th><th scope="col">Source</th></tr></thead>
            <tbody>
              <tr><th scope="row">Routine renewal</th><td>Every two years, before the expiry date</td><td>Act s. 11.19; FINTRAC</td></tr>
              <tr><th scope="row">First renewal, virtual currency dealer or foreign MSB</th><td>The date set by the person, corporation or entity rule</td><td>Regulations s. 6.1</td></tr>
              <tr><th scope="row">Change to registration information, or newly obtained information</th><td>Within 30 days after you become aware of it</td><td>Act s. 11.13(1)</td></tr>
              <tr><th scope="row">Foreign MSB's representative for service changes name or address</th><td>Within 30 days, or FINTRAC must deny or revoke</td><td>Act s. 11.13(2)</td></tr>
              <tr><th scope="row">Clarification request from FINTRAC</th><td>Within 30 days after the request is made</td><td>Act s. 11.17(1)</td></tr>
              <tr><th scope="row">You stop a registered activity</th><td>Within 30 days after you cease it</td><td>Act s. 11.2</td></tr>
            </tbody>
          </table></div>
          <p>For planning, work back from the expiry date. If FINTRAC's three-month processing estimate applies to your file, starting the review several months ahead leaves time to gather owner details and answer questions. A renewal doesn't replace a change notice. If a director changes six weeks before your renewal is due, the 30-day rule in section 11.13(1) still applies. Our guide to <a href="fintrac-msb-change-of-ownership.html">reporting a change of ownership</a> covers that process.</p>"""),
        ("processing", "Can you keep operating while the renewal is processed?", f"""          <p>Yes, if you submitted the renewal before the expiry date. FINTRAC's registry says a business that has submitted a renewal application but has passed its expiry date \"remains registered with FINTRAC until its renewal is processed\" and shows as Registered.</p>
          <p>Watch for email during this period. FINTRAC says clarification requests usually go by email to the contact person or representative for service on file, and delays in responding can increase processing times. If a registered business doesn't answer within 30 days, FINTRAC may revoke the registration (Act, s. 11.17(2)).</p>"""),
        ("expired", "What happens if my MSB registration expires?", f"""          <p>If no renewal reached FINTRAC before the expiry date, the registry says the business \"is deemed to have an expired registration\" and its status becomes Expired. The business is then no longer registered, and section 11.1 of the Act requires every MSB and foreign MSB to be registered with FINTRAC.</p>
          <p>FINTRAC's harm done guide says that when there's a significant delay in renewing, it \"may consider that the MSB is operating as an unregistered MSB\". The consequences can be administrative or criminal:</p>
          <ul>
            <li><strong>Penalty.</strong> Failing to renew under section 11.19 is a serious violation in the schedule to the <a href="{SR2_AMPR}" rel="noopener">Administrative Monetary Penalties Regulations</a>. As of 11 November 2026, section 5(b) of those Regulations sets the range for a serious violation at $1 to $4,000,000.</li>
            <li><strong>Offence.</strong> Under section 77.4 of the Act, a business that must register and knowingly engages in an activity it isn't registered for commits an offence. The maximum is a $2,500,000 fine, two years less a day in prison, or both, on summary conviction, and a $5,000,000 fine, five years in prison, or both, on indictment.</li>
          </ul>
          <p>FINTRAC's renewal page lists the same risk: failure to renew may result in administrative monetary penalties or criminal charges. Our <a href="fintrac-penalties-amps.html">FINTRAC penalties guide</a> explains how penalties are set. Denials, revocations and reapplying are covered in our guide to <a href="msb-registration-refused-revoked.html">denied, revoked and expired registrations</a>.</p>"""),
        ("cease", "If you don't plan to renew", f"""          <p>If the business no longer offers money services, notify FINTRAC instead of letting the registration lapse. Section 11.2 of the Act requires a registered business that ceases an activity to notify FINTRAC within 30 days after it stops. FINTRAC uses a cessation form for this, and the notice carries the proposed effective date of cessation (Regulations, Schedule 2).</p>
          <p>The registry then shows the business as Ceased, which FINTRAC defines as a business that notified it that it no longer offers the services. If you plan to start again later, our guide on <a href="how-to-register-msb-canada.html">how to register an MSB</a> sets out the full application.</p>"""),
    ],
    faqs=[("How do I renew my FINTRAC registration?", "Complete FINTRAC's renewal form before your registration expires, with the full information in Schedule 1 of the Registration Regulations. Answer any clarification request within 30 days. FINTRAC says most complete applications are processed within three months."),
          ("What happens if my MSB registration expires?", "If you didn't submit a renewal before the expiry date, FINTRAC's registry treats the registration as expired. Failing to renew is a serious violation under the penalty regulations, and knowingly providing money services while unregistered can be prosecuted under section 77.4 of the Act."),
          ("How often do I renew MSB registration with FINTRAC?", "Every two years, under section 11.19 of the Act. Virtual currency dealers and foreign MSBs follow the date rules in section 6.1 of the Registration Regulations for their first renewal."),
          ("Do I still report changes if my renewal is coming up?", "Yes. Section 11.13(1) of the Act requires you to report changes to your registration information within 30 days after you become aware of them, separately from renewal."),
          ("Is MSB renewal a licence renewal?", "No. People often search for an MSB licence, but FINTRAC says registration doesn't mean it endorses or licenses a business, and it doesn't issue licences or certificates of registration. What you renew is your registration.")],
    sources=[("FINTRAC, Answer clarification requests, update, renew or cancel your registration", SR2_UPD),
             ("FINTRAC, Money Services Business Registry", SR2_REGISTRY),
             ("FINTRAC, Guide on harm done assessment for money services businesses registration violations", SR2_HARM),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", SR2_ACT),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Registration Regulations", SR2_REGR),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Administrative Monetary Penalties Regulations", SR2_AMPR)],
    related=["msb-registration-refused-revoked.html", "fintrac-msb-change-of-ownership.html", "how-to-register-msb-canada.html"],
)

# --- keyword-cluster run 2026-11-11: check-fintrac-msb-registration ---
# ------------------------------------------------------------------ check-fintrac-msb-registration.html (2026-11-08)
# ------------------------------------------------------------------ MSB: checking FINTRAC MSB registration (checked 11 November 2026)
# Official sources used only by this guide. Prefix SR3_ avoids clashes with names above.
# PCMLTFA and SOR/2007-121 read on Justice Laws ("current to 2026-10-19").
SR3_REGISTRY = "https://fintrac-canafe.canada.ca/msb-esm/reg-eng"
SR3_REVOKED = "https://fintrac-canafe.canada.ca/msb-esm/revoked-revoquee-eng"
SR3_PUBLIC = "https://fintrac-canafe.canada.ca/public/businesses-entreprises-eng"
SR3_OPEN = "https://fintrac-canafe.canada.ca/transp/open-ouvert-eng"
SR3_ACT = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/FullText.html"
SR3_REGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-121/FullText.html"

GUIDES["check-fintrac-msb-registration.html"] = dict(
    checked="11 November 2026",
    title="How to Check FINTRAC MSB Registration | AML Canada",
    desc="How to check FINTRAC MSB registration: search the registry by name or number, read each field and status, download the full list, and what a listing proves.",
    crumb="Check MSB registration",
    h1="How to check FINTRAC MSB registration",
    lede="To check FINTRAC MSB registration, search the business's legal name, operating name or registration number in FINTRAC's Money Services Business Registry and confirm the status reads Registered. Then match the name, number, website and services on the entry to the business you are dealing with. A listing confirms registration only, because FINTRAC does not license or endorse money services businesses.",
    label="Guide · MSB registration",
    service="msb-registration.html",
    date="2026-11-11",
    takeaways=["Search FINTRAC's registry by name or number, then check that the name, number and status match the business in front of you.",
               "Only Registered means registered today. A past expiry date with Registered status means a renewal was filed on time and is still being processed.",
               "The whole registry downloads as XLS or CSV, and FINTRAC keeps a separate list of revoked registrations.",
               "Registration is not a licence, an endorsement or a compliance finding, and FINTRAC can't tell you more than the registry shows."],
    sections=[
        ("how-to-check", "How do I check FINTRAC MSB registration?", f"""          <p>Open FINTRAC's <a href="{SR3_REGISTRY}" rel="noopener">Money Services Business Registry</a> and search the business's legal name, operating name or registration number. FINTRAC says all fields are searchable. Then confirm that the name, the registration number and the status on the entry match what the business told you, which is the check FINTRAC itself recommends.</p>
          <p>The registry is the public record of MSB registration. Section 54.1(1) of the <a href="{SR3_ACT}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Act</a> (PCMLTFA) makes FINTRAC responsible for keeping a registry of the information businesses submit when they register. Section 54.1(3) requires FINTRAC to make the identifying part of it public. Under section 11.15, a business is registered once FINTRAC adds it to that registry.</p>
          <p>FINTRAC says it can't give any further information on a business beyond what the registry shows. As of 11 November 2026, its registry page (modified 4 November 2026) says the registry is updated monthly.</p>"""),
        ("fields", "What does the FINTRAC MSB registry show?", f"""          <p>The registry's search results show 14 fields for each business. Section 2 of the <a href="{SR3_REGS}" rel="noopener">PCMLTFA Registration Regulations</a> defines the public "identifying information" as the details in Parts A and C of Schedule 1, plus the dates a registration is revoked or expires and the date a business ceases an activity. The fields are:</p>
          <ul>
            <li>organization names, legal and operating;</li>
            <li>business address and website;</li>
            <li>services offered;</li>
            <li>MSB registration status and MSB registration number;</li>
            <li>initial registration date, expiry date, cessation date and revocation date;</li>
            <li>jurisdiction of incorporation, incorporation number and incorporation date;</li>
            <li>foreign MSB indicator.</li>
          </ul>
          <p>The foreign MSB indicator separates the two kinds of registrant in section 5 of the Act. An MSB under paragraph 5(h) has a place of business in Canada. A foreign MSB under paragraph 5(h.1) has no place of business in Canada but directs its services at people in Canada and provides them to clients in Canada.</p>"""),
        ("statuses", "What do Registered, Expired, Ceased and Revoked mean?", f"""          <p>Every business in the registry carries one of four statuses, and FINTRAC defines each one on its registry page. Only Registered means the business is registered today:</p>
          <ul>
            <li><strong>Registered.</strong> The business is currently registered with FINTRAC.</li>
            <li><strong>Expired.</strong> The business did not renew its registration after two years. Section 11.19 of the Act requires renewal every two years.</li>
            <li><strong>Ceased.</strong> The business told FINTRAC it no longer offers the services. Section 11.2 requires that notice within 30 days of stopping an activity.</li>
            <li><strong>Revoked.</strong> The business is no longer registered because it didn't answer a clarification request, didn't provide assistance to FINTRAC or was found ineligible.</li>
          </ul>
          <p>Read the expiry date with the status. FINTRAC says a business that submitted its renewal before the expiry date stays Registered until the renewal is processed, even after that date passes. A business that did not submit one in time is treated as Expired. Our guide to <a href="msb-registration-refused-revoked.html">denied, revoked and expired registrations</a> explains what each outcome means for the business itself.</p>"""),
        ("number", "How can I check an MSB registration number in Canada?", f"""          <p>Search the number in FINTRAC's registry and check that it returns the same legal or operating name the business uses with you. FINTRAC's registry page and its <a href="{SR3_PUBLIC}" rel="noopener">guidance on conducting transactions with an MSB</a> both say to verify the name, number and status of a business together.</p>
          <p>A number on its own proves little, because anyone can quote a number copied from a registered business. Compare the website and business address on the entry with the contact details you were given.</p>
          <p>FINTRAC sends a business notice of its registration (section 11.15), but it says it does not issue licences or certificates of registration. Rely on the registry entry, and treat any "certificate" or "licence" a business shows you as its own document.</p>"""),
        ("list", "Can you provide me with a list of MSBs registered with FINTRAC?", f"""          <p>Yes. FINTRAC publishes the registry as a download on its registry page, in XLS (1.1 MB) and CSV (2.6 MB) versions as of 11 November 2026. Check the status column of each row before you treat it as a current registration.</p>
          <p>FINTRAC also lists the money services businesses registry among its datasets on the <a href="{SR3_OPEN}" rel="noopener">Open Government portal</a>. Its separate <a href="{SR3_REVOKED}" rel="noopener">list of businesses with revoked registration</a> uses the same fields except Website, and FINTRAC points users back to the main registry for the most recent status.</p>
          <p>The revoked list page sets out when FINTRAC can deny or revoke a registration. The grounds are a business that isn't eligible, doesn't answer a clarification request within 30 days, doesn't respond in time to demands for information, doesn't tell FINTRAC about updates to its name or address, or fails to provide assistance. A business can ask for a review within 30 days of a denial or revocation.</p>"""),
        ("table", "What a registry entry tells a bank, partner or buyer, and what it doesn't prove", f"""          <p>A registry entry confirms a legal fact about registration and little else. FINTRAC says registration "indicates only that the business has satisfied the legal requirements to register." Read each field for what it can carry:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Field or status</th><th scope="col">What it tells you</th><th scope="col">What it doesn't prove</th></tr></thead>
            <tbody>
              <tr><th scope="row">Status: Registered</th><td>The business met the legal requirements to register and is registered now</td><td>That FINTRAC endorses or licenses it, or that its compliance program works</td></tr>
              <tr><th scope="row">Legal and operating names</th><td>Which legal entity holds the registration and the trade names it gave FINTRAC</td><td>That a brand missing from the entry belongs to this entity. Ask which entity signs your contract</td></tr>
              <tr><th scope="row">Registration number</th><td>A reference to check against the name and status</td><td>That the person quoting it acts for that business</td></tr>
              <tr><th scope="row">Services offered</th><td>The services the business registered for</td><td>That a service missing from the list is covered, or how much business it does</td></tr>
              <tr><th scope="row">Business address and website</th><td>The place of business and URL the business gave FINTRAC (Schedule 1, Part A)</td><td>That FINTRAC checked them. The Act says FINTRAC may verify registry information (s. 54.1(4)), and the entry doesn't say whether it did</td></tr>
              <tr><th scope="row">Initial registration date</th><td>When the registration began</td><td>That the business was registered for any earlier period in which it operated</td></tr>
              <tr><th scope="row">Expiry date</th><td>When the current two-year period ends. A past date with Registered status means a renewal is pending</td><td>That the pending renewal will be approved</td></tr>
              <tr><th scope="row">Cessation or revocation date</th><td>When the business stopped or lost its registration</td><td>Why. The registry fields carry no reason for a revocation</td></tr>
              <tr><th scope="row">Incorporation jurisdiction, number and date</th><td>Which corporate record to match the entry against</td><td>That the corporation is in good standing. Check the corporate registry</td></tr>
              <tr><th scope="row">Foreign MSB indicator</th><td>Whether the business has a place of business in Canada (s. 5(h)) or not (s. 5(h.1))</td><td>Anything about Bank of Canada PSP or provincial status</td></tr>
              <tr><th scope="row">No entry found</th><td>Nothing yet. Try other names and the number</td><td>That the business is unregistered. See the next section</td></tr>
            </tbody>
          </table></div>
          <p>How each group uses the table:</p>
          <ul>
            <li><strong>Banks and credit unions.</strong> Section 9.31 of the Act bars banks, credit unions, caisses populaires, trust and loan companies and other prescribed entities from opening or keeping an account for a foreign MSB, or having a correspondent banking relationship with one, unless it is registered with FINTRAC. Save the entry at onboarding and again at each review.</li>
            <li><strong>Partners and payment providers.</strong> Match the listed services to the flows you will run with the MSB, and compare the expiry date with your contract term.</li>
            <li><strong>Buyers.</strong> Our <a href="buying-an-msb-canada.html">MSB due-diligence checklist</a> covers the rest, from examination history to the eligibility of new owners.</li>
            <li><strong>Consumers.</strong> FINTRAC says it can't assess an MSB's business practices or help customers recover funds, so treat the registry as the start of your research.</li>
          </ul>"""),
        ("not-found", "What if a business isn't in the FINTRAC registry?", f"""          <p>A business missing from the registry may be listed under another name, may not be required to register as an MSB, or may be operating without registration. Search its legal name, operating names and registration number before you draw a conclusion.</p>
          <p>Section 11.1 of the Act requires registration from MSBs, foreign MSBs, government departments and agents under paragraph 5(l) that issue or sell money orders to, or redeem them from, the public, and any other prescribed section 5 entity, except as the regulations provide otherwise. Banks and credit unions are reporting entities under paragraphs 5(a) and (b). A payment company may instead, or also, be registered with the Bank of Canada under the Retail Payment Activities Act, which keeps its own registry. Our guide to <a href="check-bank-of-canada-psp-registration.html">checking Bank of Canada PSP registration</a> covers that search.</p>
          <p>If the business still looks unregistered, FINTRAC's consumer guidance says you may submit voluntary information to FINTRAC anonymously. FINTRAC says operating an unregistered MSB is a violation and an offence under the Act. Section 77.4 makes it an offence for a business that must register to knowingly carry on an activity it isn't registered for.</p>"""),
    ],
    faqs=[("Is FINTRAC MSB registration a licence?", "No. FINTRAC says registration does not mean it endorses or licenses the business, and it does not issue licences or certificates of registration. People search for an \"MSB licence\", but what section 11.1 of the PCMLTFA requires is registration with FINTRAC."),
          ("How often is the FINTRAC MSB registry updated?", "FINTRAC's registry page, modified 4 November 2026, says the registry is updated monthly. A very recent change may not show yet, so save a dated copy of each search and repeat it before you sign or pay."),
          ("Can FINTRAC tell me more about an MSB than the registry shows?", "No. FINTRAC says it can't provide any further information on a business beyond what the registry makes public. It also says it can't freeze funds, help recover funds or assist consumers in disputes with an MSB."),
          ("Why does a registered MSB show an expiry date that has passed?", "FINTRAC says a business that submitted its renewal before the expiry date stays Registered until the renewal is processed. A business that missed the date has the status Expired instead."),
          ("Does the FINTRAC registry show Bank of Canada PSP registration?", "No. None of the registry's 14 fields covers RPAA registration. Search the Bank of Canada's PSP registry separately, as our <a href=\"check-bank-of-canada-psp-registration.html\">PSP registration guide</a> explains.")],
    sources=[("FINTRAC, Money Services Business Registry", SR3_REGISTRY), ("FINTRAC, Money services businesses with revoked registration", SR3_REVOKED),
             ("FINTRAC, Conducting transactions with a money services business", SR3_PUBLIC), ("FINTRAC, Data on the Open Government portal", SR3_OPEN),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", SR3_ACT),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Registration Regulations", SR3_REGS)],
    related=["buying-an-msb-canada.html", "msb-registration-refused-revoked.html", "check-bank-of-canada-psp-registration.html"],
)

# --- keyword-cluster run 2026-11-11: fintrac-risk-assessment-msb ---
# fintrac-risk-assessment-msb: exec() after guides_v3.py definitions (GUIDES, F_G4, F_RBA, F_CAM, F_DIR exist).
# Official sources checked 11 November 2026.
SR4_A96 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-9.6.html"
SR4_A5 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-5.html"
SR4_R156 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-156.html"
SR4_R157 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-157.html"
SR4_NRA = "https://www.canada.ca/en/department-finance/programs/financial-sector-policy/nira-neri/2025.html"
SR4_NRA_RPT = "https://www.canada.ca/en/department-finance/programs/financial-sector-policy/nira-neri/2025/report.html"

GUIDES["fintrac-risk-assessment-msb.html"] = dict(
    checked="11 November 2026",
    title="FINTRAC Risk Assessment for MSBs: How to Do It | AML Canada",
    desc="What a FINTRAC risk assessment for MSBs must cover under PCMLTFR s. 156, with a factor-by-factor table, FINTRAC's six steps and what examiners check.",
    crumb="Risk assessment for MSBs",
    h1="FINTRAC risk assessment for MSBs: the rules and a worked example",
    lede="A FINTRAC risk assessment for MSBs is the written assessment of how your clients, services, delivery channels and locations could expose you to money laundering or terrorist financing. Section 156 of the Regulations lists the factors, and FINTRAC's guidance describes a method. Below, each factor is matched to its legal source and to the evidence an examiner may ask to see.",
    label="Guide · Compliance programs",
    service="compliance-programs.html",
    date="2026-11-11",
    takeaways=["PCMLTFR s. 156(1)(c) requires every MSB to assess and document its risks across clients, products and channels, geography and other relevant factors.",
               "Under s. 156(2), assess a new product, service or technology before you launch it.",
               "High risk triggers written enhanced measures under PCMLTFA s. 9.6(3) and PCMLTFR s. 157.",
               "FINTRAC also expects you to consider sanctions evasion risk and the latest National Risk Assessment."],
    sections=[
        ("requirements", "What are the requirements for risk assessment under FINTRAC?", f"""          <p>Every MSB and foreign MSB must assess and document its money laundering and terrorist financing risks as part of its compliance program. Where it finds the risk high, it must take special measures. The duty comes from section 9.6 of the PCMLTFA and section 156 of the Regulations. FINTRAC's guidance adds detail and doesn't prescribe a method.</p>
          <p>As of 11 November 2026, the legal requirements are:</p>
          <ul>
            <li><strong><a href="{SR4_A96}" rel="noopener">PCMLTFA s. 9.6(1.1)</a>.</strong> Your compliance program must be "reasonably designed, risk-based and effective". S.C. 2026, c. 4, s. 79 added this subsection, in force since 26 March 2026.</li>
            <li><strong>PCMLTFA s. 9.6(2).</strong> The program must include policies and procedures to assess the risk of a money laundering offence or a terrorist activity financing offence.</li>
            <li><strong><a href="{SR4_R156}" rel="noopener">PCMLTFR s. 156(1)(c)</a>.</strong> You must assess and document that risk, considering your clients and business relationships, your products, services and delivery channels, the geographic location of your activities and any other relevant factor.</li>
            <li><strong>PCMLTFR s. 156(2).</strong> You must assess and document the risk of a new development or new technology before you introduce it.</li>
            <li><strong>PCMLTFA s. 9.6(3) and <a href="{SR4_R157}" rel="noopener">PCMLTFR s. 157</a>.</strong> Where the risk is high, you need written policies and procedures for enhanced measures to verify identity, keep client information up to date and monitor business relationships, at a frequency that matches the risk.</li>
          </ul>
          <p><a href="{F_G4}" rel="noopener">FINTRAC's compliance program guidance</a> also asks you to assess sanctions evasion risk and to consider your sector's risks in the latest National Risk Assessment. Those two points are FINTRAC expectations. For the other parts of the program, see <a href="fintrac-compliance-program-requirements.html">FINTRAC compliance program requirements</a>.</p>"""),
        ("factors", "Which risk factors apply to a money services business?", f"""          <p>Five of the six factors in section 156 of the Regulations apply to an MSB: clients and business relationships; products, services and delivery channels; geography; new developments and technologies; and any other relevant factor. The affiliate factor in paragraph 156(1)(c)(iv) covers only entities in paragraphs 5(a) to (g) of the Act, such as banks and securities dealers. MSBs fall under <a href="{SR4_A5}" rel="noopener">paragraph 5(h)</a>, and foreign MSBs under 5(h.1).</p>
          <p>FINTRAC says the law doesn't prohibit high-risk activities or business relationships. If you have them, you must document them, put controls in place and apply the prescribed special measures. FINTRAC also says you are accountable for the activities of your agents.</p>"""),
        ("table", "FINTRAC risk assessment for MSBs: a worked factor table", f"""          <p>Each factor below has a source in the Regulations or the Act, and some of the detail comes only from FINTRAC guidance. The examples are from FINTRAC's <a href="{F_RBA}" rel="noopener">risk assessment guidance</a>, which applies to all reporting entities, and its <a href="{F_G4}" rel="noopener">compliance program guidance</a>, and the evidence column is from its <a href="{F_CAM}" rel="noopener">assessment manual</a> and that guidance.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Factor</th><th scope="col">Source and status</th><th scope="col">Examples from FINTRAC guidance</th><th scope="col">Evidence examiners may review</th></tr></thead>
            <tbody>
              <tr><th scope="row">Clients and business relationships</th><td>PCMLTFR s. 156(1)(c)(i). Law</td><td>Unknown source of funds; unusual speed, volume or frequency of transactions</td><td>Client ratings with a written rationale, one by one or in logical groups; client records that match those ratings</td></tr>
              <tr><th scope="row">Products, services and delivery channels</th><td>PCMLTFR s. 156(1)(c)(ii). Law</td><td>Electronic funds transfers, products offered through agents, mobile apps, virtual currency, non-face-to-face and online onboarding</td><td>A rating and rationale for each service and channel; written controls for each high-risk one</td></tr>
              <tr><th scope="row">Geography</th><td>PCMLTFR s. 156(1)(c)(iii). Law</td><td>Locations near a border crossing or in a high-crime area; transfers with a country under sanctions, which FINTRAC says you should treat as high risk</td><td>Ratings for your locations and the countries you deal with; records linked to high-risk jurisdictions</td></tr>
              <tr><th scope="row">New developments and technologies</th><td>PCMLTFR s. 156(2). Law, before launch</td><td>E-wallets, prepaid cards, mobile payments, a new onboarding or monitoring tool, an acquisition</td><td>An assessment documented before the change, and the process you follow</td></tr>
              <tr><th scope="row">Affiliates</th><td>PCMLTFR s. 156(1)(c)(iv). Law for entities in PCMLTFA s. 5(a) to (g) only</td><td>Doesn't apply to MSBs or foreign MSBs</td><td>Not applicable</td></tr>
              <tr><th scope="row">Any other relevant factor</th><td>PCMLTFR s. 156(1)(c)(v). Law; FINTRAC's examples are guidance</td><td>Employee turnover, third-party service providers, sanctions, ministerial directives, the National Risk Assessment</td><td>That your assessment considers any ministerial directive that applies to you; how you use public information</td></tr>
              <tr><th scope="row">High-risk results</th><td>PCMLTFA s. 9.6(3) and PCMLTFR s. 157. Law</td><td>Enhanced identity checks, more frequent client updates and monitoring, questions on source of funds or wealth</td><td>High-risk client files that show special measures; controls that match your ratings</td></tr>
            </tbody>
          </table></div>
          <p>FINTRAC says a table of ratings like this is not in itself a risk assessment. If you use a checklist, you must be able to provide a documented analysis that draws conclusions on your vulnerabilities and the threats you face.</p>"""),
        ("how", "How to do an AML risk assessment", """          <p>FINTRAC suggests a six-step cycle that you can adapt to your business: identify inherent risks, set your risk tolerance, create controls, evaluate the risk that remains, implement the approach and review it. The steps are FINTRAC guidance, while the documentation and special measures inside them are required by law.</p>
          <ol>
            <li><strong>Identify inherent risks.</strong> Inherent risk is the risk before controls. Rate each factor and write down why. FINTRAC says the law doesn't require a low, medium and high scale, but you must set a scale that suits your size and type. A very small business may only need low and high.</li>
            <li><strong>Set your risk tolerance.</strong> Decide which regulatory, reputational, legal or financial risks you will accept. FINTRAC expects senior management to approve it, where you have senior management. A high tolerance doesn't remove your obligations.</li>
            <li><strong>Create controls.</strong> Mitigate every high-risk element and put the written mitigation strategies in your policies and procedures.</li>
            <li><strong>Evaluate residual risk.</strong> If the risk left after controls exceeds your tolerance, return to step 3.</li>
            <li><strong>Implement.</strong> Apply the approach as documented, including monitoring frequencies and special measures.</li>
            <li><strong>Review.</strong> Test it in your two-year effectiveness review, and update it when your business model changes.</li>
          </ol>"""),
        ("business-wide", "Business-wide and client risk assessments", """          <p>FINTRAC's model splits the work into a business-based assessment of the whole business and a relationship-based assessment of your clients, and you can do both at once. The business-wide risk assessment covers every factor except clients and relationships. The client assessment looks at the services each client uses, their geography and their patterns of activity.</p>
          <p>You can rate clients individually or in logical groups. FINTRAC says one high-risk indicator doesn't necessarily make a client high risk, apart from three indicators it names. If you have no business relationships, you don't need a client worksheet for low and medium risk clients, but FINTRAC says to include high-risk ones, such as clients named in a suspicious transaction report you sent.</p>"""),
        ("nra", "What the 2025 National Risk Assessment says about MSBs", f"""          <p>The Department of Finance published the <a href="{SR4_NRA}" rel="noopener">2025 Assessment of Money Laundering and Terrorist Financing Risks in Canada</a>, also called the National Risk Assessment, in August 2025. It rates the inherent vulnerability of the money services business sector as medium to very high, alongside crypto assets, corporations, express trusts and domestic systemically important banks in its very high group.</p>
          <ul>
            <li>The <a href="{SR4_NRA_RPT}" rel="noopener">report</a> names retail multi-service MSBs and MSBs using informal value transfer systems, such as hawalas, as the most vulnerable types.</li>
            <li>It rates crypto assets as very high, and payment service providers and crowdfunding platforms as high.</li>
            <li>It says newer MSB sub-sectors, including virtual currency dealers, may not yet have the strong understanding of obligations expected of core MSB services regulated since 2008.</li>
          </ul>
          <p>The report doesn't assess risks specific to individual organizations or regions. Use it to check that your assessment covers the risks it names for your sub-sector.</p>"""),
        ("examiners", "What FINTRAC examiners look for", f"""          <p>FINTRAC's assessment manual says examiners check that you have a documented risk assessment covering each applicable element and reflecting the type, nature, size and complexity of your business. They focus on whether you rated every aspect of your business, gave reasons and applied special measures to high-risk areas. They may:</p>
          <ul>
            <li>test a sample of client and transaction records against your ratings and your policies and procedures;</li>
            <li>check that your controls, policies, training and two-year review address your higher-risk areas;</li>
            <li>check that you assessed new developments and technologies before introducing them;</li>
            <li>interview the people responsible for your risk assessment;</li>
            <li>verify that your assessment considers any <a href="{F_DIR}" rel="noopener">ministerial directive</a> covering a jurisdiction or entity you deal with.</li>
          </ul>
          <p>If you rate something lower than FINTRAC would, its guidance says you must be able to give a reasonable rationale. Our <a href="fintrac-examination-preparation.html">examination preparation guide</a> covers the wider process.</p>"""),
        ("update", "When should an MSB update its risk assessment?", """          <p>The law requires you to assess and document the risk before you launch a new development or technology, under section 156(2) of the Regulations. FINTRAC's guidance also says to reassess regularly and to document the risks of each change, such as a new product, service, technology or location.</p>
          <p>FINTRAC counts systems used in your own AML controls as new technologies, such as a transaction monitoring system or a client onboarding or identification tool. It lists acquisitions, business model changes and restructuring as new developments.</p>
          <p>Your two-year effectiveness review must test the risk assessment along with your policies and training. Our <a href="fintrac-effectiveness-review-checklist.html">effectiveness review checklist</a> lists the questions to ask.</p>"""),
    ],
    faqs=[("Does FINTRAC require a specific risk assessment template?", "No. FINTRAC says it doesn't prescribe how a risk assessment should be conducted, and its example worksheets are optional. The assessment must be documented, and FINTRAC expects it to reflect your business and include all the prescribed elements."),
          ("Is a business-wide risk assessment a legal requirement?", "Yes. PCMLTFR s. 156(1)(c) requires you to assess and document risk across your clients, products, services, delivery channels, geography and other relevant factors. The terms business-based and relationship-based come from FINTRAC's guidance."),
          ("Do MSBs have to assess sanctions evasion risk?", "FINTRAC's compliance program guidance asks you to assess sanctions evasion risk alongside money laundering and terrorist financing. As of 11 November 2026, PCMLTFA s. 9.6(2) refers only to money laundering and terrorist activity financing offences."),
          ("How often should an MSB update its risk assessment?", "Before any new development or technology (a legal requirement) and whenever your risks change (a FINTRAC expectation). Your effectiveness review must also test it at least every two years."),
          ("Can a consultant prepare our risk assessment?", "Yes. FINTRAC says that if a service provider performs your risk assessment, you remain ultimately responsible for meeting the obligation.")],
    sources=[("FINTRAC, Risk assessment guidance", F_RBA), ("FINTRAC, Compliance program requirements", F_G4),
             ("FINTRAC assessment manual", F_CAM), ("PCMLTFA, section 9.6", SR4_A96), ("PCMLTFA, section 5", SR4_A5),
             ("PCMLTFR, section 156", SR4_R156), ("PCMLTFR, section 157", SR4_R157), ("FINTRAC, Ministerial directives", F_DIR),
             ("Department of Finance, 2025 National Risk Assessment: overview", SR4_NRA),
             ("Department of Finance, 2025 National Risk Assessment: report", SR4_NRA_RPT)],
    related=["fintrac-compliance-program-requirements.html", "fintrac-effectiveness-review-checklist.html", "msb-onboarding-file-review-checklist.html"],
)

# --- keyword-cluster run 2026-11-11: psp-licence-canada ---
# ------------------------------------------------------------------ psp-licence-canada.html (2026-11-08)
# Official sources for this guide (checked 11 November 2026).
SR5_ACT = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
SR5_FAQ = "https://www.bankofcanada.ca/2026/11/frequently-asked-questions-about-retail-payments-supervision/"
SR5_CRIT = "https://www.bankofcanada.ca/2026/12/criteria-for-registering-payment-service-providers/"
SR5_FEE = "https://www.bankofcanada.ca/2024/10/registration-application-fee/"
SR5_REGISTRY = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/psp-registry/"
SR5_F_MSB = "https://fintrac-canafe.canada.ca/msb-esm/msb-eng"
SR5_RQ = "https://www.revenuquebec.ca/en/businesses/sector-specific-measures/money-services-businesses-msbs/money-services-business-licence-application/"
SR5_CPA = "https://laws-lois.justice.gc.ca/eng/acts/C-21/FullText.html"
SR5_PC_PSP = "https://www.payments.ca/connect/membership/payment-service-provider-participation"

GUIDES["psp-licence-canada.html"] = dict(
    modified="2026-12-05",
    checked="5 December 2026",
    title="Payment Service Provider Licence in Canada? | AML Canada",
    desc="Is there a payment service provider licence in Canada? The Bank of Canada registers PSPs under the RPAA. What applies, who issues it and what else you may need.",
    crumb="PSP licence vs registration",
    h1="Is there a payment service provider licence in Canada?",
    lede="There is no payment service provider licence in Canada. A PSP covered by the Retail Payment Activities Act registers with the Bank of Canada, which lists it on a public registry and says it does not license or endorse PSPs. Depending on your business, FINTRAC registration, a Quebec licence or Payments Canada membership may also apply.",
    label="Guide · RPAA",
    service="rpaa-registration.html",
    date="2026-11-11",
    takeaways=["Canada has no PSP licence. In-scope PSPs register with the Bank of Canada under the RPAA before they perform any retail payment activities.",
               "Foreign PSPs that direct payment services at people in Canada and serve end users here must register too, and name an agent in Canada for notices.",
               "A PSP that also remits or transmits funds usually needs FINTRAC MSB registration, and a funds transfer business in Quebec needs a Revenu Québec licence.",
               "A Bank of Canada registration doesn't expire, but it can be revoked, and a change of control needs a new application first."],
    sections=[
        ("answer", "Is there a PSP licence in Canada?", f"""          <p>No. The Bank of Canada's <a href="{SR5_FAQ}" rel="noopener">retail payments supervision FAQ</a> (17 November 2026) answers the question \"Do I need a licence to operate in Canada?\" by saying PSPs must register with the Bank, which keeps a public registry \"but does not provide PSPs with a licence\". The <a href="{SR5_REGISTRY}" rel="noopener">registry page</a> adds that the Bank \"does not endorse or license registered PSPs\".</p>
          <p>Many people still search for a \"PSP licence\". In practice they usually mean a Bank of Canada registration under the <a href="{SR5_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA). It works the same way as the <a href="msb-licence-canada.html">so-called MSB licence</a>, which is a FINTRAC registration.</p>
          <p>Registered PSPs have met the legal requirements to register, paid the required fees and cleared a national security screening coordinated by the Department of Finance, according to the registry page. They are then subject to the Bank's risk supervision and enforcement.</p>"""),
        ("who", "Who needs to register as a PSP with the Bank of Canada?", f"""          <p>You must register if all four parts of the Bank's test apply. The test is set out in its supervisory policy <a href="{SR5_CRIT}" rel="noopener">Criteria for registering payment service providers</a> (last updated 2 December 2026):</p>
          <ol>
            <li>You perform one or more of the six payment functions as a service that isn't incidental to another business activity.</li>
            <li>The function relates to an electronic funds transfer in a fiat currency or a prescribed unit.</li>
            <li>You have a place of business in Canada, or you both direct services at, and perform services for, individuals or entities in Canada.</li>
            <li>Neither you nor the activity is excluded.</li>
          </ol>
          <p>The six payment functions in section 2 of the RPAA are providing or maintaining an account, holding funds, initiating a transfer at an end user's request, authorizing or transmitting transfer instructions, providing clearing or settlement services, and transmitting or maintaining an end user's encrypted or tokenized payment instrument or private key. The sixth came into force on 1 December 2026. Section 9 excludes banks, authorized foreign banks, provincially regulated credit unions and caisses populaires, insurance companies and trust and loan companies, among others.</p>
          <p>Section 23 of the RPAA says a PSP \"must be registered with the Bank before it performs any retail payment activities\". The Bank's FAQ says anyone applying after 8 September 2025 must receive a registration decision before operating. Our guide on <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a> works through the test with examples.</p>"""),
        ("permissions", "Which registrations, licences and memberships can apply to a PSP?", f"""          <p>Four different registrations, licences or memberships can come up when people ask about a \"PSP licence\". They are issued by different bodies under different laws, and one business can need more than one. Only the first is required for every in-scope PSP.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Permission</th><th scope="col">Who issues it</th><th scope="col">Law</th><th scope="col">What it covers</th><th scope="col">When it applies</th></tr></thead>
            <tbody>
              <tr><th scope="row">PSP registration</th><td>Bank of Canada</td><td>RPAA, Part 3 (registration) and Part 2 (operational risk and safeguarding)</td><td>Registration required before performing retail payment activities (s. 23), a listing on the public registry, and supervision of operational risk, incidents and safeguarding</td><td>Every PSP that meets the four-part test, in Canada or abroad</td></tr>
              <tr><th scope="row">MSB or foreign MSB registration</th><td>FINTRAC</td><td>Proceeds of Crime (Money Laundering) and Terrorist Financing Act</td><td>Anti-money laundering and anti-terrorist financing obligations for money services such as remitting or transmitting funds, foreign exchange dealing and dealing in virtual currency</td><td>When you offer a money services business service, whether or not you are also a PSP</td></tr>
              <tr><th scope="row">Money-services business licence</th><td>Revenu Québec</td><td>Quebec Money-Services Businesses Act</td><td>Operating a money-services business in Quebec, including funds transfer, currency exchange and cheque cashing</td><td>When you operate one of those services in Quebec, on top of FINTRAC registration</td></tr>
              <tr><th scope="row">Payments Canada membership and Real-Time Rail participation</th><td>Payments Canada</td><td>Canadian Payments Act, s. 4(2)(i)</td><td>Membership of Payments Canada, and participation in the Real-Time Rail for members that also hold a Bank of Canada settlement account or have a settlement agent</td><td>Optional. Payments Canada lists Bank of Canada registration as the prerequisite for Real-Time Rail participation</td></tr>
            </tbody>
          </table></div>
          <p>Section 29(1)(n) of the RPAA also asks every applicant to declare whether it has applied for or holds registration under a provincial Act respecting retail payment activities, so check the provinces you operate in as well.</p>"""),
        ("foreign", "Do foreign payment companies need a Canadian PSP registration?", f"""          <p>Yes, if they serve the Canadian market. Section 5 of the RPAA applies the Act to a PSP without a place of business in Canada that directs retail payment activities at individuals or entities in Canada and performs them for end users in Canada. Section 29(1)(o) requires such an applicant to name an agent or mandatary in Canada authorized to accept notices and orders under the Act.</p>
          <p>Working with a registered partner doesn't remove the duty. The Bank's FAQ says a foreign PSP doing business with a registered PSP is still \"responsible for registering with the Bank\". The exception in section 10 is narrow: it covers an agent or mandatary of a registered PSP acting within its authority and included on that PSP's list of agents.</p>"""),
        ("fintrac", "Does a PSP also need FINTRAC MSB registration?", f"""          <p>Often, yes. FINTRAC's <a href="{SR5_F_MSB}" rel="noopener">money services businesses page</a> treats remitting or transmitting funds as an MSB service, and says that invoice payment services and payment services for goods and services are engaged in remitting or transmitting funds or dealing in virtual currency. A payment business that does this needs FINTRAC registration before it starts operating in Canada.</p>
          <p>The two registrations are linked. Section 29(1)(l) of the RPAA asks applicants to declare whether they are registered with FINTRAC, and section 31 requires the Bank to send FINTRAC the applicant's details once the application is complete. FINTRAC charges no registration fee, and it says that a provincial MSB registration or licence doesn't replace FINTRAC registration. See <a href="rpaa-vs-fintrac-msb-registration.html">RPAA vs FINTRAC MSB registration</a> for which business models need both.</p>"""),
        ("process", "How does Bank of Canada PSP registration work?", f"""          <p>You apply online through PSP Connect, the Bank's web application for PSPs, and pay a one-time, non-refundable fee. Section 29(1) of the RPAA lists what the application must contain, including your names, address, structure, owners and directors, agents, a description of your retail payment activities, your risk management and incident response framework, how you safeguard end-user funds, and your material third-party service providers.</p>
          <ul>
            <li><strong>Fee.</strong> The Bank's <a href="{SR5_FEE}" rel="noopener">registration application fee</a> page set the fee at $2,500 as of 1 November 2024, indexed to the September CPI each year, with the new amount announced every 1 December. Its FAQ (17 November 2026) still describes a flat $2,500 fee. As of 11 November 2026, confirm the current amount on the Bank's site before you pay. The Bank evaluates an application only after the fee is paid in full.</li>
            <li><strong>Questions from the Bank.</strong> Section 29(3) gives you 30 days to answer the Bank's requests for additional information.</li>
            <li><strong>National security review.</strong> The Minister of Finance can review an application for national security reasons. The Bank's FAQ says the regulations prescribe 180 days for that review, which the Minister can extend, and section 37 bars the Bank from registering you while it is open.</li>
            <li><strong>Decision.</strong> Section 25 requires the Bank to register an applicant unless a refusal ground or a ministerial review applies, and to notify the applicant in writing.</li>
            <li><strong>Registry.</strong> Section 26 requires the Bank to publish each registered PSP's name, address and other prescribed information. The FAQ lists trade names, registration date, contact details, payment functions and agents.</li>
          </ul>
          <p>The Bank's FAQ says a registration does not expire, but it can be revoked, for example if you stop performing retail payment activities or commit a violation. Under section 24, a registered PSP must file a new application before a planned acquisition of control or a prescribed change, and be registered on that basis.</p>"""),
        ("unregistered", "What happens if you operate without registering?", f"""          <p>The Bank's FAQ says failure to register is \"a very serious violation\" that may lead to a notice of violation and \"a substantial administrative monetary penalty\". Paragraph 101(1)(k) of the RPAA allows the regulations to set penalties of up to $10,000,000 for a violation. Section 93 requires the Bank to make public the nature of a violation, the name of the PSP and the amount of any penalty.</p>"""),
        ("describe", "How should you describe your registration?", f"""          <p>Say that the business is registered with the Bank of Canada as a payment service provider under the Retail Payment Activities Act, and point readers to its entry on the Bank's registry. Avoid \"licensed by the Bank of Canada\" or \"approved by the Bank of Canada\", since the Bank says it does not license or endorse registered PSPs. Our guide on <a href="check-bank-of-canada-psp-registration.html">checking Bank of Canada PSP registration</a> shows how.</p>"""),
    ],
    faqs=[("Do I need a licence to process payments in Canada?", "No licence exists for this. If your business performs payment functions that bring it within the Retail Payment Activities Act, you must register with the Bank of Canada before you perform any retail payment activities. The Bank says it does not provide PSPs with a licence."),
          ("How much does Bank of Canada PSP registration cost?", "The Bank charges a one-time, non-refundable application fee. Its FAQ dated 17 November 2026 gives a flat $2,500 for all applicants, and its fee page says the amount is indexed to inflation each January. Confirm the current figure on the Bank's site before you apply."),
          ("Does a Bank of Canada PSP registration expire?", "No. The Bank's FAQ says registration does not expire, but the Bank can revoke it. A registered PSP must also submit a new application before a planned acquisition of control or a prescribed change."),
          ("Is FINTRAC MSB registration the same as PSP registration?", "No. They are separate registrations under separate laws. FINTRAC registers money services businesses under the PCMLTFA, and the Bank of Canada registers PSPs under the RPAA. Many payment businesses need both, and the Bank's application asks whether you are registered with FINTRAC."),
          ("Can a foreign PSP register without an office in Canada?", "Yes. The RPAA covers foreign PSPs that direct retail payment activities at people in Canada and perform them for end users here. An applicant without a place of business in Canada must name an agent or mandatary in Canada to accept notices and orders.")],
    sources=[("Retail Payment Activities Act", SR5_ACT), ("Bank of Canada, Frequently asked questions about retail payments supervision", SR5_FAQ),
             ("Bank of Canada, Criteria for registering payment service providers", SR5_CRIT), ("Bank of Canada, Registration application fee", SR5_FEE),
             ("Bank of Canada, Registry of payment service providers", SR5_REGISTRY), ("FINTRAC, Money services businesses", SR5_F_MSB),
             ("Revenu Québec, Money-services business licence application", SR5_RQ), ("Canadian Payments Act", SR5_CPA),
             ("Payments Canada, Payment service providers and the Real-Time Rail", SR5_PC_PSP)],
    related=["who-must-register-psp-rpaa.html", "rpaa-vs-fintrac-msb-registration.html", "msb-licence-canada.html"],
)

# --- keyword-cluster run 2026-11-11: fintrac-training-requirements ---
# fintrac-training-requirements: exec() after guides_v3.py definitions (GUIDES, F_G4, F_CAM exist).
# Official sources checked 11 November 2026.
SR6_R156 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-156.html"
SR6_A96 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-9.6.html"
SR6_AMPR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-292/FullText.html"

GUIDES["fintrac-training-requirements.html"] = dict(
    checked="11 November 2026",
    title="FINTRAC Training Requirements and Training Plans | AML Canada",
    desc="FINTRAC training requirements under PCMLTFR s. 156: who to train, what to cover, how often, and a training plan checklist matched to what examiners check.",
    crumb="Training requirements",
    h1="FINTRAC training requirements: the program, the plan and the records",
    lede="FINTRAC training requirements come from section 156 of the Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations. If anyone works or acts for you, you need a written, ongoing compliance training program and a documented plan for delivering it. Neither the Regulations nor FINTRAC fix how often you train, so your plan sets the frequency and your records should show you kept to it.",
    label="Guide · Training",
    service="training.html",
    date="2026-11-11",
    takeaways=["PCMLTFR s. 156(1)(d) and (e) require a written, ongoing training program and a documented plan to deliver it if anyone acts for you.",
               "No training frequency is fixed in law. FINTRAC's guidance says your plan should state one, using regular intervals, trigger events or both.",
               "Train client-facing staff, agents, anyone who handles funds or virtual currency, and the people who run the program, including the compliance officer.",
               "Under the penalty regulations, failing the training requirement is a very serious violation."],
    sections=[
        ("legal-requirement", "Is AML training a legal requirement in Canada?", f"""          <p>Yes, for any reporting entity with employees, agents, mandataries or other people authorized to act for it. Section 9.6(1) of the PCMLTFA requires a compliance program, and paragraphs 156(1)(d) and (e) of the Regulations make a written, ongoing training program and a documented plan for delivering it part of that program.</p>
          <p>As of 11 November 2026, <a href="{SR6_R156}" rel="noopener">section 156 of the Regulations</a> requires you to:</p>
          <ul>
            <li><strong>s. 156(1)(d):</strong> develop and maintain a written, ongoing compliance training program for your employees, agents or mandataries and other persons authorized to act on your behalf;</li>
            <li><strong>s. 156(1)(e):</strong> institute and document a plan for that ongoing training program, and deliver the training.</li>
          </ul>
          <p>The duty sits with the business. <a href="{F_G4}" rel="noopener">FINTRAC's compliance program guidance</a> lists training as one of the elements every reporting entity must implement, with a compliance officer, written policies and procedures, a risk assessment and a two-year effectiveness review. Our guide to <a href="fintrac-compliance-program-requirements.html">FINTRAC compliance program requirements</a> covers the other elements.</p>
          <p>FINTRAC says a sole proprietor with no employees, agents or other individuals authorized to act for them doesn't need a training program or a training plan for themselves.</p>"""),
        ("who", "Who do FINTRAC training requirements cover?", f"""          <p>Your training plan should name who gets trained. FINTRAC's guidance says recipients should include anyone who has contact with clients, is involved in client transactions, handles cash, funds or virtual currency for you in any way, or is responsible for implementing or overseeing the compliance program.</p>
          <ul>
            <li>front-line staff and agents who deal with clients;</li>
            <li>staff involved in client transaction activities;</li>
            <li>anyone who handles cash, funds or virtual currency for you;</li>
            <li>the compliance officer, senior management, information technology staff and internal auditors.</li>
          </ul>
          <p>FINTRAC's glossary defines a mandatary as a person who acts for another person or entity under a mandate or agreement. If someone acts for you under a contract, check whether they belong in the plan.</p>
          <p>The compliance officer needs training too. <a href="{F_CAM}" rel="noopener">FINTRAC's assessment manual</a> says examiners look at the officer's background and experience, and at the training you have given them. They check that the officer knows your business's functions and structure and your sector's money laundering and terrorist financing risks.</p>
          <p>Who can hold the role, and what FINTRAC expects of them, is covered in our guide to <a href="msb-compliance-officer-requirements-canada.html">FINTRAC compliance officer requirements</a>.</p>"""),
        ("topics", "What should FINTRAC compliance training cover?", f"""          <p>FINTRAC says your training program should explain five things to the people who act for you. Those are your obligations under the Act and Regulations, background on money laundering and terrorist financing, how your business could be vulnerable, your own policies and procedures, and each person's role in detecting and deterring suspicious activity.</p>
          <ol>
            <li><strong>Your requirements</strong> under the PCMLTFA and its Regulations.</li>
            <li><strong>Background</strong>, such as the definitions and methods of money laundering and terrorist activity financing.</li>
            <li><strong>Vulnerabilities</strong>: how your business could be used, with indicators and examples.</li>
            <li><strong>Your policies and procedures</strong>, including reporting, record keeping and know your client.</li>
            <li><strong>Roles and responsibilities</strong> in detecting and deterring money laundering and terrorist financing, and when dealing with potentially suspicious activities or transactions.</li>
          </ol>
          <p>The program and plan should fit your size, structure and complexity and your exposure to money laundering, terrorist financing and sanctions evasion risk. A large business may give general training to some people and specialized training to others according to their roles. FINTRAC says the plan should explain that choice.</p>
          <p>The assessment manual says examiners pay close attention to the training you provide on detecting suspicious transactions.</p>"""),
        ("frequency", "How often is AML training required in Canada?", f"""          <p>Canadian law sets no fixed interval. Paragraph 156(1)(d) of the Regulations requires an "ongoing" training program, and neither the Regulations nor FINTRAC's compliance program guidance names a set period. FINTRAC asks you to choose a frequency, write it in your training plan and deliver training on that basis.</p>
          <p>FINTRAC's guidance describes three ways to set it:</p>
          <ul>
            <li><strong>Regular intervals.</strong> FINTRAC's examples are monthly, semi-annually and annually.</li>
            <li><strong>Trigger events.</strong> FINTRAC's examples are before a new employee deals with clients and after a procedure is changed.</li>
            <li><strong>A combination</strong> of regular intervals and events.</li>
          </ul>
          <p>Base the choice on your risks and how your business runs. One of FINTRAC's own event examples is training a new employee before they deal with clients. If a new product or a change in the law leads you to rewrite a procedure, the people who follow that procedure should be trained on the new version.</p>
          <p>The two-year effectiveness review is a separate duty. Under s. 156(1)(f) and (3), a review must test the program, including the training program and plan, every two years. It checks your training and doesn't count as training.</p>"""),
        ("plan-checklist", "What goes in a FINTRAC training plan? A checklist", f"""          <p>A FINTRAC training plan documents how you will implement and deliver your ongoing training program. FINTRAC says it should cover recipients, topics and materials, delivery methods and frequency, and the program should keep a record of training delivered. The table separates what the Regulations require from what FINTRAC's guidance and assessment manual add.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Plan item</th><th scope="col">Regulations (s. 156)</th><th scope="col">FINTRAC guidance expects</th><th scope="col">What examiners look at</th></tr></thead>
            <tbody>
              <tr><th scope="row">Who is trained</th><td>Employees, agents or mandataries and other persons authorized to act for you</td><td>Named recipients: client-facing staff and agents, transaction staff, anyone handling cash, funds or virtual currency, the compliance officer, senior management, IT staff and internal auditors</td><td>Who receives training; interviews with employees and agents</td></tr>
              <tr><th scope="row">What topics</th><td>A written program (topics not listed)</td><td>The five topics above, and the sources of your training materials</td><td>Whether material is tailored to your business and adequate for each person's responsibilities</td></tr>
              <tr><th scope="row">When</th><td>"Ongoing"</td><td>A stated frequency: regular intervals, trigger events or both</td><td>When and how often training takes place</td></tr>
              <tr><th scope="row">How delivered</th><td>Deliver the training</td><td>Methods such as self-directed or e-learning, information sessions, face-to-face meetings, classroom, conferences and on-the-job training; in-house or external instructors who know the Act and Regulations</td><td>How training is delivered and whether the program is put into practice</td></tr>
              <tr><th scope="row">How recorded</th><td>Program in writing; plan documented</td><td>A record of training delivered, such as the date, the attendees and the topics covered</td><td>How you have implemented the program</td></tr>
              <tr><th scope="row">Fit to your business</th><td>Not stated</td><td>Tailored to size, structure, complexity and risk exposure; general or specialized training by role</td><td>Whether the program takes into account the size, type, nature and complexity of your business</td></tr>
              <tr><th scope="row">Policies and procedures</th><td>Written and kept up to date (s. 156(1)(b))</td><td>Policies cover the compliance program, including training</td><td>Whether policies give enough guidance to develop, implement and maintain an ongoing training program</td></tr>
            </tbody>
          </table></div>
          <p>The first column is the law. The other two show how FINTRAC reads and tests it, so build your plan against all three.</p>"""),
        ("msb", "FINTRAC AML training for MSBs and their agents", f"""          <p>Money services businesses meet the same training requirement as every other reporting entity, and it reaches their agents. FINTRAC's recipient list names front-line staff or agents with client contact and anyone who handles cash, funds or virtual currency for you. Every agent and every person who moves funds or virtual currency belongs in an MSB's plan.</p>
          <p>Points worth checking in an MSB training plan:</p>
          <ul>
            <li>Agents are named as recipients, and you keep training records for agent staff as well as your own.</li>
            <li>Training covers the reports you file and how staff escalate a possible suspicious transaction, since examiners focus on suspicious transaction detection.</li>
            <li>Training follows your written policies, which FINTRAC expects to cover the travel rule for electronic funds and virtual currency transfers and ministerial directives.</li>
          </ul>
          <p>FINTRAC's assessment manual says examiners may interview employees and agents. They confirm that people understand the requirements for their positions, follow your policies and procedures, understand how your business could be vulnerable and have received adequate ongoing training.</p>
          <p>For training built around your products, customers and risks, see our <a href="training.html">FINTRAC AML training</a>.</p>"""),
        ("examination", "How does FINTRAC examine your training program?", f"""          <p>During an examination, FINTRAC looks at who receives training, what topics are covered, when and how often training takes place, how you have implemented the program and how it is delivered, according to its assessment manual. It also checks that the program is adequate for your business and put into practice.</p>
          <p>To do that, the manual says FINTRAC may:</p>
          <ul>
            <li>review your policies and procedures for guidance on running an ongoing training program;</li>
            <li>review your training plan for the steps you take to develop, maintain and deliver training;</li>
            <li>review your training material to confirm it suits your business and each person's responsibilities;</li>
            <li>interview employees and agents.</li>
          </ul>
          <p>Section 9.6(1.1) of the <a href="{SR6_A96}" rel="noopener">PCMLTFA</a>, added by S.C. 2026, c. 4, s. 79, requires your program to be reasonably designed, risk-based and effective. Under the <a href="{SR6_AMPR}" rel="noopener">penalty regulations</a>, schedule Part 2, item 199, contravening s. 156(1)(d) and (e) is a very serious violation. Section 5(c) of those regulations sets the range for a very serious violation at $1 to $20,000,000, subject to subsections 73.1(2) and (3) of the Act. Our guide to <a href="fintrac-penalties-amps.html">FINTRAC penalties</a> explains how amounts are set.</p>
          <p>Your own effectiveness review covers the same ground first. FINTRAC's examples of review methods include interviews with those handling transactions to evaluate their knowledge of your policies and procedures. See <a href="fintrac-examination-preparation.html">preparing for a FINTRAC examination</a> for the documents to have ready.</p>"""),
    ],
    faqs=[("Is it a FINTRAC requirement that you complete AML/CTF training?", "The requirement is placed on the business. A reporting entity with employees, agents or other authorized persons must keep a written, ongoing training program and deliver it under a documented plan (PCMLTFR s. 156(1)(d) and (e)). The people FINTRAC says should be trained, including the compliance officer and senior management, take part through that program."),
          ("Does FINTRAC approve or certify AML training courses?", "Section 156 and FINTRAC's compliance program guidance don't name an approved course or certification. FINTRAC says instructors should know the Act and Regulations, and that if you use an external provider you may need to decide whether its services and content suit your business."),
          ("Can FINTRAC training be done online?", "Yes. FINTRAC lists self-directed learning, including online courses and e-learning materials, among the delivery methods. You can use one method or several, depending on your size and how many people need training."),
          ("What should a training record include?", "FINTRAC's examples are the date the training took place, a list of the attendees and the topics covered. Records help you schedule the next sessions and show that you deliver training on an ongoing basis.")],
    sources=[("FINTRAC, Compliance program requirements (section 6, Training program and plan requirements)", F_G4),
             ("FINTRAC assessment manual", F_CAM),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations, s. 156", SR6_R156),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act, s. 9.6", SR6_A96),
             ("Administrative Monetary Penalties Regulations (SOR/2007-292)", SR6_AMPR)],
    related=["fintrac-compliance-program-requirements.html", "fintrac-examination-preparation.html", "fintrac-effectiveness-review-checklist.html"],
)

# --- keyword-cluster run 2026-11-11: incorporate-in-canada-non-resident ---
# Guide: incorporate-in-canada-non-resident.html (seo-run, 11 November 2026)
# Official sources, all checked 11 November 2026.
SR7_CBCA = "https://laws-lois.justice.gc.ca/eng/acts/C-44/FullText.html"
SR7_CBCA_105 = "https://laws-lois.justice.gc.ca/eng/acts/C-44/section-105.html"
SR7_CBCA_114 = "https://laws-lois.justice.gc.ca/eng/acts/C-44/section-114.html"
SR7_OBCA = "https://www.ontario.ca/laws/statute/90b16"
SR7_BCBCA_P2 = "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/02057_02"
SR7_BCBCA_P5 = "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/02057_06"
SR7_ABCA = "https://kings-printer.alberta.ca/documents/Acts/B09.pdf"
SR7_ICA = "https://laws-lois.justice.gc.ca/eng/acts/I-21.8/FullText.html"
SR7_F_MSB = "https://fintrac-canafe.canada.ca/msb-esm/msb-eng"
SR7_CC_DIR = "https://ised-isde.canada.ca/site/corporations-canada/en/business-corporations/directors-and-officers"
SR7_CC_NEXT = "https://ised-isde.canada.ca/site/corporations-canada/en/business-corporations/next-steps-following-incorporation-your-business"
SR7_CC_PROV = "https://ised-isde.canada.ca/site/corporations-canada/en/register-federal-corporation-province-or-territory"
SR7_CRA_RES = ("https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/"
               "businesses-international-non-resident-taxes/residency-a-corporation.html")
SR7_CRA_NR = ("https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/business-registration/"
              "business-number-program-account/how-register/non-resident.html")
SR7_CRA_BN = ("https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/business-registration/"
              "business-number-program-account/need-bn.html")

GUIDES["incorporate-in-canada-non-resident.html"] = dict(
    checked="11 November 2026",
    title="Incorporate in Canada as a Non-Resident: 2026 Guide | AML Canada",
    desc="Can a non-resident incorporate in Canada? Director residency rules for federal, Ontario, BC and Alberta companies, with the statute section for each.",
    crumb="Incorporate as a non-resident",
    h1="How to incorporate in Canada as a non-resident",
    lede="You can incorporate in Canada as a non-resident, and you don't need to live in Canada or hold Canadian citizenship to own the company. The jurisdictions differ on who can sit on the board: a federal corporation needs resident Canadian directors, and Ontario, British Columbia and Alberta have no director residency rule.",
    label="Guide · Incorporation",
    service="incorporation-canada.html",
    date="2026-11-11",
    takeaways=["A federal (CBCA) corporation needs at least 25% resident Canadian directors, and at least one if it has fewer than four (s. 105(3)).",
               "Ontario, British Columbia and Alberta have no resident director rule. Ontario and Alberta repealed theirs; BC's qualifications have none.",
               "Every jurisdiction needs a registered office in Canada, and Alberta also needs an agent for service who is a resident Albertan.",
               "A company incorporated in Canada after 26 April 1965 is deemed resident in Canada for income tax (ITA s. 250(4)), unless a tax treaty makes it resident elsewhere."],
    sections=[
        ("can", "Can a non-resident incorporate a company in Canada?", f"""          <p>Yes. As of 11 November 2026, a person with no ties to Canada can incorporate a company federally or in a province. The rule that differs between jurisdictions is director residency. The <a href="{SR7_CBCA_105}" rel="noopener">Canada Business Corporations Act, s. 105(3)</a> requires resident Canadian directors on a federal board. Ontario, British Columbia and Alberta have no such rule.</p>
          <p>For a foreign owner, that makes the jurisdiction the first decision. If every director you plan to appoint lives outside Canada, a federal corporation needs at least one more director who is a resident Canadian. A provincial corporation in Ontario, BC or Alberta doesn't.</p>
          <p>Corporations Canada says a federal corporation must have at least one director, and that one individual can be the sole shareholder, director and officer. It also says any individual can be an officer.</p>"""),
        ("table", "Director residency rules by jurisdiction", f"""          <p>As of 11 November 2026, the federal statute is the only one of these four that requires resident Canadian directors: at least 25% of the board, and at least one director if there are fewer than four. Ontario, British Columbia and Alberta have none. Other provinces aren't shown because we haven't checked their current statute text.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Jurisdiction and statute</th><th scope="col">Resident director rule</th><th scope="col">Other local requirement</th><th scope="col">Text current to</th></tr></thead>
            <tbody>
              <tr><th scope="row">Federal: <a href="{SR7_CBCA}" rel="noopener">Canada Business Corporations Act</a>, R.S.C. 1985, c. C-44</th><td>At least 25% of directors must be resident Canadians, and at least one if there are fewer than four directors (s. 105(3)). A majority in certain sectors (s. 105(3.1))</td><td>Registered office in the province named in the articles (s. 19(1))</td><td>19 October 2026</td></tr>
              <tr><th scope="row">Ontario: <a href="{SR7_OBCA}" rel="noopener">Business Corporations Act</a>, R.S.O. 1990, c. B.16</th><td>None. Subsection 118(3) was repealed by 2020, c. 34, Sched. 1, s. 5, in force 5 July 2021</td><td>Registered office in Ontario (s. 14(1))</td><td>e-Laws currency date 5 November 2026</td></tr>
              <tr><th scope="row">British Columbia: <a href="{SR7_BCBCA_P5}" rel="noopener">Business Corporations Act</a>, S.B.C. 2002, c. 57</th><td>None. Section 124 sets out who is qualified to be a director and doesn't include residency</td><td>Registered office and records office in BC (s. 34(1))</td><td>3 November 2026</td></tr>
              <tr><th scope="row">Alberta: <a href="{SR7_ABCA}" rel="noopener">Business Corporations Act</a>, R.S.A. 2000, c. B-9</th><td>None. Subsection 105(3) was repealed by 2020 c25 s1</td><td>Registered office in Alberta (s. 20(1)) and an agent for service who is a resident Albertan (s. 20.1(1))</td><td>2 September 2026</td></tr>
            </tbody>
          </table></div>
          <p>All four statutes allow a private company to have a single director: CBCA s. 102(2), Ontario s. 115(2), BC s. 120 and Alberta s. 101(2). Each sets a higher minimum for public, offering or distributing companies.</p>"""),
        ("federal", "Non-resident director rules for a federal corporation", f"""          <p>Under CBCA s. 105(3), at least 25% of the directors of a federal corporation must be resident Canadians, and a board of fewer than four needs at least one. Corporations Canada repeats the rule in its <a href="{SR7_CC_DIR}" rel="noopener">guidance on directors</a>. We found no amendment to this subsection in the Act's list of amendments not in force.</p>
          <p>Section 2 of the CBCA defines a resident Canadian as an individual who is:</p>
          <ul>
            <li>a Canadian citizen ordinarily resident in Canada;</li>
            <li>a Canadian citizen not ordinarily resident in Canada who is a member of a prescribed class of persons; or</li>
            <li>a permanent resident ordinarily resident in Canada, except one who has been ordinarily resident in Canada for more than one year after first becoming eligible to apply for citizenship.</li>
          </ul>
          <p>The rule applies at board meetings too. Under <a href="{SR7_CBCA_114}" rel="noopener">CBCA s. 114(3)</a>, directors can't transact business at a meeting unless the required share of resident Canadians is present. Section 114(4) allows an exception when an absent resident Canadian director approves the business in writing or by phone or other communication, and the required number would have been present with that director.</p>
          <p>Corporations in sectors with Canadian ownership restrictions need a majority of resident Canadian directors (s. 105(3.1)). Corporations Canada gives airlines, telecommunications, book retailing and film or video distribution as examples.</p>"""),
        ("provinces", "Ontario, BC and Alberta: no resident director needed", f"""          <p>In Ontario, British Columbia and Alberta, every director can live outside Canada. Each province still requires a registered office inside the province.</p>
          <h3>Ontario</h3>
          <p>Ontario's <a href="{SR7_OBCA}" rel="noopener">Business Corporations Act</a> shows subsection 118(3) as repealed by 2020, c. 34, Sched. 1, s. 5, in force on 5 July 2021. Section 118(1) now disqualifies only people under 18, people found incapable, non-individuals and bankrupts. Section 14(1) requires a registered office in Ontario.</p>
          <h3>British Columbia</h3>
          <p>BC's <a href="{SR7_BCBCA_P5}" rel="noopener">Business Corporations Act, s. 124</a> lists who can't act as a director: people under 18, people found incapable, undischarged bankrupts and people convicted of certain offences, subject to exceptions. Residency isn't on the list. Section 34(1) requires a registered office and a records office in BC (<a href="{SR7_BCBCA_P2}" rel="noopener">Part 2</a>).</p>
          <h3>Alberta</h3>
          <p>Alberta's <a href="{SR7_ABCA}" rel="noopener">Business Corporations Act</a> shows subsection 105(3) as repealed by 2020 c25 s1. Alberta has one extra requirement. Under s. 20.1(1), a corporation must appoint an agent for service who is a resident Albertan, meaning a Canadian citizen or permanent resident ordinarily resident in Alberta (s. 1(cc.1)).</p>"""),
        ("tax", "What is a non-resident corporation in Canada?", f"""          <p>For income tax, the CRA's page on <a href="{SR7_CRA_RES}" rel="noopener">residency of a corporation</a> says a corporation incorporated in Canada after 26 April 1965 is deemed resident in Canada throughout a tax year, under Income Tax Act s. 250(4). A non-resident corporation is one that isn't resident under those rules, such as a company incorporated abroad whose central management and control is exercised outside Canada.</p>
          <p>The CRA says a company is generally resident where its central management and control is exercised, which usually means where the board meets. It also says a corporation can be resident in Canada without being a Canadian corporation. Where a tax treaty makes a corporation resident in another country, s. 250(5) deems it non-resident in Canada. The CRA directs corporations with dual residency questions to the International Tax Section of a tax services office.</p>
          <p>If a foreign company doing business in Canada without incorporating here needs a business number or CRA program account, such as GST/HST or payroll, it registers with the CRA as a non-resident. The CRA's <a href="{SR7_CRA_NR}" rel="noopener">non-resident registration page</a> says to use its Non-Resident Business Registration online form if the business is incorporated or located outside Canada, or if you have no SIN or one starting with 0. Tax treatment depends on your facts, so take advice from a tax professional.</p>"""),
        ("ica", "Does the Investment Canada Act apply to a new company?", f"""          <p>It can. Under the <a href="{SR7_ICA}" rel="noopener">Investment Canada Act</a>, s. 11(a), an investment by a non-Canadian to establish a new Canadian business is subject to notification. Section 12 requires the non-Canadian to notify the Director of Investments before the investment is implemented or within 30 days after.</p>
          <p>The Act defines a Canadian business as one carried on in Canada that has a place of business, people employed or self-employed in connection with the business, and assets in Canada used in it. A new Canadian business is one the non-Canadian isn't already carrying on in Canada and that is unrelated to its other Canadian businesses, subject to a cultural-sector exception. Whether your company meets that definition depends on what it will do in Canada.</p>"""),
        ("after", "Registrations and filings after you incorporate", f"""          <p>After incorporating, a non-resident owner still has tax, provincial and corporate filings to keep up, and a regulated business needs its own registration.</p>
          <ul>
            <li><strong>Business number.</strong> The CRA says a <a href="{SR7_CRA_BN}" rel="noopener">federal incorporation</a> gives you a business number and a corporation income tax account. Incorporating in Ontario, BC, Alberta and five other listed provinces does too. GST/HST and payroll accounts are registered separately.</li>
            <li><strong>Provinces where you do business.</strong> Corporations Canada says provincial and territorial laws require a federal corporation to <a href="{SR7_CC_PROV}" rel="noopener">register in each province or territory</a> where it conducts business.</li>
            <li><strong>Annual return and ISC.</strong> A federal corporation files an annual return within 60 days of its anniversary date and files information on individuals with significant control at the same time. ISC changes must be filed within 15 days (<a href="{SR7_CC_NEXT}" rel="noopener">Corporations Canada</a>).</li>
            <li><strong>Directors and office.</strong> Tell Corporations Canada within 15 days of a change of directors or registered office address. Directors' names and addresses are public.</li>
            <li><strong>Regulated services.</strong> A company that will offer money services must <a href="{SR7_F_MSB}" rel="noopener">register with FINTRAC</a> before it begins operating. See <a href="foreign-msb-registration-canada.html">foreign MSB registration</a> if you'll serve Canada from abroad, or <a href="msb-registration.html">MSB registration</a> for a Canadian company.</li>
          </ul>"""),
        ("help", "How we incorporate for non-resident founders", """          <p>We <a href="incorporation-canada.html">incorporate Canadian companies</a> for a fixed fee of US$1,500. Government filing fees are separate and paid to the government. Once we have your details, incorporation typically takes a few hours and is usually done within 24 hours, though that isn't guaranteed.</p>
          <p>If you also want a Canadian base for banking and partners, we offer a <a href="canadian-address.html">Canadian business address</a> for US$200 per month.</p>"""),
    ],
    faqs=[("Can a non-resident with no ties to Canada incorporate in Canada?", "Yes. Ontario, British Columbia and Alberta have no resident director rule, so a board of non-residents is allowed. The company still needs a registered office in the province, and an Alberta company also needs an agent for service who is a resident Albertan. A federal corporation needs at least one resident Canadian director."),
          ("What is a non-resident corporation in Canada?", "For income tax, it's a corporation that isn't resident in Canada. The CRA says a corporation incorporated in Canada after 26 April 1965 is deemed resident, and other corporations are generally resident where their central management and control is exercised. A tax treaty can change the result."),
          ("Can a non-resident be the only director of a federal corporation?", "No. Under CBCA s. 105(3), a federal corporation with fewer than four directors needs at least one resident Canadian director. A sole director must therefore be a resident Canadian."),
          ("Can a foreign owner hold all the shares of a Canadian corporation?", "The residency rules in the CBCA and the Ontario, BC and Alberta statutes apply to directors, and Corporations Canada says one individual can be the sole shareholder, director and officer. Some sectors restrict Canadian ownership, and a non-Canadian establishing a new Canadian business may have to notify under the Investment Canada Act."),
          ("How much does it cost and how long does it take?", "Our fixed fee is US$1,500, with government filing fees separate. Once we have your details, incorporation typically takes a few hours and is usually done within 24 hours. That timing isn't guaranteed.")],
    sources=[("Canada Business Corporations Act (current to 2026-10-19)", SR7_CBCA),
             ("CBCA section 105, qualifications of directors", SR7_CBCA_105),
             ("Ontario Business Corporations Act (e-Laws currency date 5 November 2026)", SR7_OBCA),
             ("BC Business Corporations Act, Part 5 (current to 3 November 2026)", SR7_BCBCA_P5),
             ("Alberta Business Corporations Act (current as of 2 September 2026)", SR7_ABCA),
             ("Corporations Canada, Directors and officers", SR7_CC_DIR),
             ("Corporations Canada, Next steps following incorporation", SR7_CC_NEXT),
             ("Corporations Canada, Register a federal corporation in a province or territory", SR7_CC_PROV),
             ("CRA, Residency of a corporation", SR7_CRA_RES),
             ("CRA, Register as a non-resident doing business in Canada", SR7_CRA_NR),
             ("CRA, When you need a BN", SR7_CRA_BN),
             ("Investment Canada Act", SR7_ICA),
             ("FINTRAC, Money services businesses", SR7_F_MSB)],
    related=["foreign-msb-registration-canada.html", "how-to-register-msb-canada.html", "virtual-office-msb-registration.html"],
)


# ------------------------------------------------------------------ 2026-11-19 outsourced compliance officer + RPAA risk officer guides
# Written from seo-run/BRIEF-2.md; each passed an independent fact check (seo-run/pages/<slug>/verify.md).
# --- outsourced compliance officer run 2026-11-19: outsourced-compliance-officer-how-it-works ---
# Sources checked 19 November 2026. F_G4 and F_CAM come from content_v3.py / guides_v3.py.
OCO_S156 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-156.html"
OCO_S96 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-9.6.html"
OCO_S7 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-7.html"

GUIDES["outsourced-compliance-officer-how-it-works.html"] = dict(
    checked="19 November 2026",
    title="How Does an Outsourced Compliance Officer Work? | AML Canada",
    desc="How an outsourced compliance officer works day to day for a FINTRAC-regulated business: who does what, how escalations run, and who stays responsible in law.",
    crumb="How an outsourced CO works",
    h1="How does an outsourced compliance officer work?",
    lede="An outsourced compliance officer works through escalation. Your business appoints an outside professional as the person responsible for implementing its compliance program, and your operations team runs onboarding and monitoring day to day, escalating files to that person for a compliance decision. Your business stays the reporting entity throughout, and this guide shows how the work divides.",
    label="Guide · Compliance officer",
    service="outsourced-compliance-officer.html",
    date="2026-11-19",
    takeaways=["An outsourced compliance officer makes the compliance decisions on the files and transactions your team escalates. Your team runs operations and all customer contact.",
               "PCMLTFA s. 9.6(1) puts the duty to establish and implement a compliance program on your business, and FINTRAC says meeting the requirements stays your responsibility whoever is appointed.",
               "The officer needs access to your folders, platforms and decision makers. FINTRAC's examiners may confirm direct access to senior management and timely access to information.",
               "Put the split of work, the escalation route, sign-off authority and the effectiveness reviewer in writing before the arrangement starts."],
    sections=[
        ("how", "How does an outsourced compliance officer work day to day?", f"""          <p>An outsourced compliance officer works through escalation. Your operations team handles customers and systems every day, and brings the officer the onboarding files and transactions that need a compliance decision. The officer reviews each one, decides, and your team carries out the decision.</p>
          <p>The legal anchor is paragraph 156(1)(a) of the <a href="{OCO_S156}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations</a> (PCMLTFR), which requires you to appoint a person responsible for implementing your compliance program. FINTRAC's <a href="{F_G4}" rel="noopener">compliance program guidance</a> says that person is responsible for implementing all elements of the program.</p>
          <p>A fractional compliance officer in Canada is usually part-time. In our engagements we are not watching your platforms full time, so the arrangement depends on your team knowing what to escalate and when. Our <a href="outsourced-compliance-officer.html">outsourced compliance officer service</a> page covers the fee and how an engagement starts.</p>"""),
        ("split", "Outsourced compliance officer responsibilities and your team's", """          <p>In our engagements, the outside officer advises, decides and files, and your team operates. The table shows how the work splits across eight areas. It reflects our service scope as of 19 November 2026; other providers may divide the work differently.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Area</th><th scope="col">Outside compliance officer (us)</th><th scope="col">Your team</th></tr></thead>
            <tbody>
              <tr><th scope="row">FINTRAC reports and filings</th><td>Prepares and files STRs, LCTRs, LVCTRs, EFTRs and listed person or entity property reports (formerly terrorist property reports), plus other filings such as MSB registration changes and renewals</td><td>Escalates the transactions behind them through the shared channel</td></tr>
              <tr><th scope="row">Policies, procedures and risk assessment</th><td>Writes and maintains them, and updates them as the business and the rules change</td><td>A senior officer approves the policies and procedures, as PCMLTFR s. 156(1)(b) requires of an entity</td></tr>
              <tr><th scope="row">Onboarding reviews</th><td>Reviews escalated client files, runs a customer risk assessment under your framework, and approves, rejects or requests information</td><td>Escalates complete files, sends requests for information to customers and handles all customer contact</td></tr>
              <tr><th scope="row">Onboarding controls</th><td>Helps design controls across your onboarding journeys</td><td>Builds and integrates the onboarding systems, directly or through its providers</td></tr>
              <tr><th scope="row">Transaction monitoring</th><td>Helps set monitoring rules and thresholds, and reviews the transactions and alerts your team escalates</td><td>Runs day-to-day monitoring, turns rules on and off, and releases transactions that don't need compliance review</td></tr>
              <tr><th scope="row">Training</th><td>Trains staff, and trains the point of contact on what an escalated file must contain</td><td>Names a point of contact in operations who escalates files and handles customer requests for information</td></tr>
              <tr><th scope="row">Access</th><td>Works from one shared Slack channel for all escalations</td><td>Gives access to client folders and to onboarding and monitoring platforms</td></tr>
              <tr><th scope="row">Two-year effectiveness review</th><td>Prepares documentation and records for the reviewer</td><td>Appoints the independent reviewer; for an entity, a senior officer receives the findings (PCMLTFR s. 156(4))</td></tr>
            </tbody>
          </table></div>
          <p>Our onboarding review is a second-line review, and our guide to the <a href="second-line-of-defence-aml-canada.html">second line of defence in AML</a> explains the three-lines model.</p>"""),
        ("escalation", "How an escalation works", """          <p>Every escalation follows four steps, and each step has one owner: your team at the start and the end, the officer in the middle. In our engagements all onboarding and transaction escalations go through one shared Slack channel, so every escalation and decision is in one place.</p>
          <ol>
            <li>Your point of contact posts the client file or transaction in the shared channel, with the information we need to assess it.</li>
            <li>We carry out due diligence: we review the file and run a customer risk assessment under your compliance framework.</li>
            <li>We decide to approve, reject or request more information.</li>
            <li>Your operations or support team applies the decision and sends any request for information to the customer.</li>
          </ol>
          <p>Your team handles all customer contact, so the customer relationship stays with your own staff. For what a complete escalated file should contain, see our <a href="msb-onboarding-file-review-checklist.html">MSB onboarding file review checklist</a>.</p>"""),
        ("contact", "What your team provides: a point of contact and access", f"""          <p>Your team provides two things the officer can't supply alone: a trained point of contact in operations, and access to your records and systems. Without both, the officer can't review files or see the risks they are responsible for managing.</p>
          <p>The point of contact escalates files and handles customer requests for information. We train them on what an escalated file needs to contain, so each file arrives with enough information to complete due diligence. Training is also a legal element of the program: if you have employees, agents or mandataries or other authorized persons, PCMLTFR s. 156(1)(d) requires a written, ongoing compliance training program for them.</p>
          <p>On access, FINTRAC's <a href="{F_CAM}" rel="noopener">compliance assessment manual</a> says examiners may confirm two things about the compliance officer, where applicable:</p>
          <ul>
            <li>direct access to senior management or the board of directors, or to those who make important decisions about compliance issues;</li>
            <li>timely access to information from all business lines, so they know of potential compliance risks or concerns.</li>
          </ul>
          <p>FINTRAC's guidance also says the officer needs the necessary authority and access to resources to implement an effective program and make any desired changes. An outside officer has that authority and access only if you grant them.</p>"""),
        ("monitoring", "How transaction monitoring is shared", """          <p>Monitoring is shared between your team and the outside officer. Your team runs the platforms day to day, and the officer reviews the alerts and transactions that need a compliance decision. As a fractional service, we rely on your team to bring us anything that needs that decision.</p>
          <p>In our engagements your team turns rules on and off and releases transactions that don't need our review. We help deploy the rules and thresholds, review what you escalate, and decide whether a transaction should be reported. The rules themselves, and what FINTRAC expects of ongoing monitoring, are covered in our guide to <a href="fintrac-ongoing-monitoring-transaction-monitoring.html">FINTRAC ongoing and transaction monitoring</a>.</p>
          <p>In our view, a shared model works only if the escalation criteria are written down. Agree in advance which alert types always come to the officer and which your team may close.</p>"""),
        ("responsible", "Who is responsible when AML compliance is outsourced?", f"""          <p>Your business stays responsible. Subsection 9.6(1) of the <a href="{OCO_S96}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Act</a> (PCMLTFA) says every person or entity referred to in section 5 shall establish and implement a compliance program. Subsection 9.6(1.1) adds that the person or entity shall ensure the program is reasonably designed, risk-based and effective.</p>
          <p>The reporting duties sit with the business too. <a href="{OCO_S7}" rel="noopener">PCMLTFA section 7</a> requires every person or entity referred to in section 5 to report suspicious transactions to FINTRAC. When a provider files on your behalf, FINTRAC's compliance assessment manual says examiners check that the reports carry your business's identification information, not the provider's.</p>
          <p>FINTRAC's guidance sets out how responsibility works inside the arrangement:</p>
          <ul>
            <li>the compliance officer may delegate certain duties, but remains responsible for implementing the compliance program;</li>
            <li>while the compliance officer is appointed, it is the reporting entity's responsibility to meet its compliance program requirements.</li>
          </ul>
          <p>Senior management keeps its own legal roles. For an entity, a senior officer approves the written policies and procedures (PCMLTFR s. 156(1)(b)) and receives the effectiveness review findings in writing within 30 days after the review is completed (s. 156(4)).</p>
          <p>Can a compliance officer be outsourced? FINTRAC's guidance doesn't say the officer must be an employee, and our guide to <a href="msb-compliance-officer-requirements-canada.html">FINTRAC compliance officer requirements</a> sets out what the rules say on who can hold the role.</p>"""),
        ("limits", "What an outsourced compliance officer doesn't do", """          <p>An outsourced compliance officer doesn't build your systems, doesn't run your effectiveness review, and doesn't operate your business. In our engagements three limits apply, and each one leaves a task with your team or with someone independent of us.</p>
          <ul>
            <li>Integration is out of scope. We advise on onboarding controls and monitoring rules; building and connecting systems sits with your team or your providers.</li>
            <li>We support the two-year effectiveness review and don't conduct it. PCMLTFR s. 156(3) requires the review to be done by an internal or external auditor, or by you if you have no auditor, and FINTRAC's best practice is a reviewer who isn't directly involved in your compliance program activities.</li>
            <li>Our work is advice, review and decisions on what you escalate. We make sure your documentation and processes meet the requirements, and your team carries out that advice in day-to-day operations.</li>
          </ul>
          <p>Our <a href="fintrac-effectiveness-review-checklist.html">effectiveness review checklist</a> shows what the reviewer tests.</p>"""),
        ("writing", "What to have in writing", """          <p>Before the arrangement starts, record who does what, who can decide, and what the officer can see. FINTRAC's compliance assessment manual says examiners may review documents showing you formally appointed the compliance officer, their job description, documents describing their authority, and an organizational chart.</p>
          <p>In our view, the written agreement or appointment should cover:</p>
          <ul>
            <li>the formal appointment of the outside officer as the person responsible for implementing your compliance program;</li>
            <li>the who-does-what split for reporting, policies, onboarding, monitoring, training and the effectiveness review;</li>
            <li>the escalation channel, what a complete file contains, and which alerts always come to the officer;</li>
            <li>who signs off on FINTRAC reports, policy changes and client decisions;</li>
            <li>the folders and platforms the officer can access, and their line to senior management or the board;</li>
            <li>the name of your point of contact and who sends requests for information to customers;</li>
            <li>who appoints the effectiveness reviewer;</li>
            <li>a statement that your business remains the reporting entity.</li>
          </ul>
          <p>If you are still deciding between providers, our guide to <a href="choosing-outsourced-compliance-officer-canada.html">choosing an outsourced compliance officer</a> sets out what to compare, and our comparison of <a href="outsourced-vs-in-house-compliance-officer.html">outsourced vs in-house compliance officers</a> covers cost and the in-house option.</p>"""),
    ],
    faqs=[("Can a compliance officer be outsourced?", "PCMLTFR s. 156(1)(a) requires you to appoint a person responsible for implementing your compliance program, and FINTRAC's guidance doesn't say that person must be an employee. Our guide to MSB compliance officer requirements covers who can hold the role."),
          ("What exactly does a compliance officer do?", "FINTRAC's guidance says the compliance officer is responsible for implementing all elements of the compliance program. Under PCMLTFR s. 156(1), those elements are written policies and procedures, a risk assessment, a training program and plan, and a plan for the two-year effectiveness review."),
          ("Who is responsible for AML compliance?", "The reporting entity. PCMLTFA s. 9.6(1) requires every person or entity referred to in section 5 to establish and implement a compliance program, and FINTRAC's guidance says meeting those requirements is the reporting entity's responsibility even after a compliance officer is appointed."),
          ("Does an outsourced compliance officer watch transactions full time?", "Not in a fractional arrangement like ours. Your team runs day-to-day monitoring and escalates the alerts and transactions that need a compliance decision, and the officer reviews those and decides whether to report."),
          ("Can the outsourced compliance officer do the effectiveness review?", "We don't. PCMLTFR s. 156(3) requires the review every two years by an internal or external auditor, or by you if you have no auditor, and FINTRAC's best practice is a reviewer not directly involved in your compliance program activities.")],
    sources=[("FINTRAC, Compliance program requirements", F_G4), ("FINTRAC, Compliance assessment manual", F_CAM),
             ("PCMLTFR, section 156", OCO_S156), ("PCMLTFA, section 9.6", OCO_S96), ("PCMLTFA, section 7", OCO_S7)],
    related=["msb-compliance-officer-requirements-canada.html", "outsourced-vs-in-house-compliance-officer.html", "first-90-days-aml-compliance-canada.html"],
)

# Sources checked 19 November 2026. F_G4 and F_CAM come from guides_v3.py / content_v3.py.
SLD_R156 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-156.html"
SLD_R95 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-95.html"
SLD_R1231 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-123.1.html"
SLD_R133 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-133.html"
SLD_A5 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-5.html"
SLD_A6 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-6.html"
SLD_A61 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-6.1.html"
SLD_A7 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-7.html"
SLD_A96 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-9.6.html"
SLD_OSFI_E21 = "https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/operational-risk-management-resilience-guideline"

GUIDES["second-line-of-defence-aml-canada.html"] = dict(
    checked="19 November 2026",
    title="Second Line of Defence in AML: A Canadian Guide | AML Canada",
    desc="What the second line of defence means in AML, how the three lines map onto FINTRAC rules for MSBs, and who should do the two-year effectiveness review.",
    crumb="Second line of defence",
    h1="The second line of defence in AML: how the three lines map to FINTRAC rules",
    lede="The second line of defence in AML is the compliance function that sets the rules, checks the operations team's work and decides on the files the team escalates. The term comes from the three lines of defence, a widely used governance model. FINTRAC's compliance program guidance and assessment manual don't use it, so this guide maps each line onto what the law requires of an MSB.",
    label="Guide · Compliance officer",
    service="outsourced-compliance-officer.html",
    also=["effectiveness-reviews.html"],
    date="2026-11-19",
    takeaways=["\"Lines of defence\" is an industry model. As of 19 November 2026, FINTRAC's compliance program guidance and examination manual don't use the term.",
               "The law puts every duty on the business, and PCMLTFR s. 156 lists the program elements.",
               "The second line is that compliance officer: they write the rules, review what operations escalates and decide whether a transaction is reported.",
               "The two-year effectiveness review is done by an auditor, or by the business if it has none. FINTRAC's best practice is a reviewer not directly involved in the program."],
    sections=[
        ("what", "What is the second line of defence in AML?", f"""          <p>In the three lines of defence model, the second line is the compliance function. It sets the anti-money laundering rules the business follows, monitors whether the operations team applies them, and challenges or decides on cases the team can't settle alone. In a Canadian money services business, that role sits with the compliance officer.</p>
          <p>The model is a way of dividing work. It isn't a legal category in Canada. As of 19 November 2026, FINTRAC's <a href="{F_G4}" rel="noopener">compliance program guidance</a>, its <a href="{F_CAM}" rel="noopener">assessment manual</a> and its risk assessment guidance don't mention lines of defence. What the law does require is a compliance program, and the model is one way to staff it.</p>"""),
        ("three-lines", "What are the first, second and third lines of defence?", f"""          <p>The first line is the business itself: the people who onboard clients and process transactions, and who own the risk those activities create. The second line is the risk and compliance function that sets standards and oversees the first. The third line is internal audit or a similar function, which gives independent assurance that the other two work.</p>
          <p>Banks will recognize the pattern from OSFI. Its <a href="{SLD_OSFI_E21}" rel="noopener">Guideline E-21 on operational risk management and resilience</a> (August 2024) applies to federally regulated financial institutions, so here it is context and not an expectation for MSBs. It describes the same three layers without the label: business and central functions accountable for managing operational risks, independent risk and compliance functions that oversee and challenge them, and internal audit or a similar function that provides independent assurance to senior management and the board.</p>"""),
        ("fintrac-map", "How the three lines map onto FINTRAC rules", f"""          <p>The PCMLTFA gives every duty to the business. Section 6 requires it to keep records, section 6.1 to verify identity, section 7 to report suspicious transactions, and section 9.6 to run a compliance program that is "reasonably designed, risk-based and effective". The lines of defence decide which people carry out each duty. This table maps the model onto those provisions for an MSB.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Line</th><th scope="col">Who, in a small MSB</th><th scope="col">What they do</th><th scope="col">FINTRAC basis</th></tr></thead>
            <tbody>
              <tr><th scope="row">First line</th><td>Operations, onboarding and support staff, and any agents</td><td>Verify clients' identity, keep the required records, run day-to-day monitoring, and escalate unusual files and transactions</td><td>PCMLTFA ss. 6 and 6.1; PCMLTFR s. 95 (MSB identity thresholds) and s. 123.1 (ongoing monitoring)</td></tr>
              <tr><th scope="row">Second line</th><td>The compliance officer, in-house or outsourced</td><td>Implement the program: policies, risk assessment and training; review escalations; decide whether a transaction is reported</td><td>PCMLTFR s. 156(1)(a) to (e); PCMLTFA ss. 7 and 9.6</td></tr>
              <tr><th scope="row">Third line</th><td>An internal or external auditor, or the business itself if it has no auditor</td><td>Test the program's effectiveness at least every two years and document the results</td><td>PCMLTFR s. 156(1)(f) and (3)</td></tr>
              <tr><th scope="row">Oversight of all three</th><td>A senior officer (for an entity)</td><td>Approve the written policies and procedures, and receive the review findings in writing within 30 days</td><td>PCMLTFR s. 156(1)(b) and (4)</td></tr>
            </tbody>
          </table></div>
          <p>This applies to any business in paragraph 5(h) of the Act, which covers money services such as remitting or transmitting funds and dealing in virtual currencies. Paragraph 5(h.1) brings in foreign MSBs serving clients in Canada. For each program element in detail, see our guide to <a href="fintrac-compliance-program-requirements.html">FINTRAC compliance program requirements</a>.</p>"""),
        ("first-line", "Who owns the first line in an MSB?", f"""          <p>The first line is everyone who deals with clients or handles their funds. Section 133 of the regulations says that when an employee does the work, the employer is responsible for complying with the regulations. When an agent acts for the business, the business is responsible. Staff carry out the controls, but the legal duty stays with the MSB.</p>
          <p>FINTRAC's guidance says training should reach people who have contact with clients, such as front-line staff or agents, and people who handle cash, funds or virtual currency. Its <a href="{F_CAM}" rel="noopener">assessment manual</a> says examiners may interview employees and agents to confirm they know the requirements that apply to their duties.</p>"""),
        ("second-line-review", "What a second line compliance review covers", f"""          <p>A second line compliance review is the compliance officer's check of first-line work. It covers the onboarding files, transactions and monitoring alerts the team escalates, and each review should end in a recorded decision. Paragraph 156(1)(a) of the <a href="{SLD_R156}" rel="noopener">regulations</a> makes the appointed person responsible for implementing the program, and that review work is part of implementing it.</p>
          <p>In practice, the second line:</p>
          <ul>
            <li>writes and updates the policies, procedures and risk assessment that tell the first line what to do (s. 156(1)(b) and (c));</li>
            <li>trains staff on their part of the program (s. 156(1)(d) and (e));</li>
            <li>reviews escalated clients and decides to approve, reject or ask for more information;</li>
            <li>reviews alerts the first line can't clear, against the ongoing monitoring purposes in <a href="{SLD_R1231}" rel="noopener">section 123.1</a>, such as checking whether activity is consistent with what the business knows about the client;</li>
            <li>decides whether there are reasonable grounds to suspect, which triggers a suspicious transaction report under <a href="{SLD_A7}" rel="noopener">PCMLTFA s. 7</a>.</li>
          </ul>
          <p>FINTRAC's guidance lets the compliance officer delegate duties to other employees. The officer still remains responsible for implementing the program, and the business remains responsible for meeting its requirements. Who can hold the role, and what they need to know, is covered in our guide to <a href="msb-compliance-officer-requirements-canada.html">FINTRAC compliance officer requirements</a>.</p>"""),
        ("small-business", "How a small business keeps the lines separate", f"""          <p>A small MSB can't put a different team on each line, and the law doesn't ask it to. FINTRAC's guidance says the owner or operator of a small business can be the compliance officer. Its best practice is that the compliance officer of a larger business shouldn't be directly involved in the receipt, transfer or payment of funds.</p>
          <p>FINTRAC's guidance also says the compliance officer should have independent oversight and be able to communicate directly with senior management or the board. With few staff, separation comes from process. In our view, these steps keep the lines apart:</p>
          <ul>
            <li>Write down which files the first line must escalate, and what each escalated file must contain.</li>
            <li>Have the person who onboarded a client avoid approving that same client when it is escalated.</li>
            <li>Log every second-line decision with its reasons, including decisions not to file a report.</li>
            <li>Bring in someone outside daily operations for the second line, the third line, or both.</li>
          </ul>"""),
        ("outsourced", "How an outside compliance officer acts as the second line", """          <p>An outsourced compliance officer sits on top of your operations team. Your team does the first-line work and escalates, and the officer reviews and decides. In our engagements, all onboarding and transaction escalations go through one shared channel. A trained point of contact in your operations team posts each file with the information we need.</p>
          <p>Each escalation follows four steps:</p>
          <ol>
            <li>Your point of contact escalates the client file or transaction in the shared channel.</li>
            <li>We review it and run a customer risk assessment under your compliance framework.</li>
            <li>We decide to approve, reject or request more information.</li>
            <li>Your operations or support team applies the decision and sends any request to the customer.</li>
          </ol>
          <p>Monitoring is shared. We help deploy monitoring rules and thresholds and review the alerts and transactions your team escalates. Your team runs day-to-day monitoring, turns rules on and off, and releases transactions that don't need our review. Building and integrating systems stays with your team or its providers. Our role is advisory: we make sure documents and processes meet the requirements, and applying them in practice is your responsibility.</p>
          <p>The day-to-day workflow is set out in <a href="outsourced-compliance-officer-how-it-works.html">how an outsourced compliance officer works</a>, and scope and fee are on our <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> page.</p>"""),
        ("third-line", "Why the second line shouldn't review itself", f"""          <p>The third line tests whether the first two work. FINTRAC's best practice, to keep the review impartial, is a reviewer who isn't directly involved in your compliance program activities. Under <a href="{SLD_R156}" rel="noopener">PCMLTFR s. 156(3)</a>, the review is carried out and documented every two years by an internal or external auditor, or by the business itself if it has no auditor. The Regulations name who may do it, and FINTRAC's guidance adds the impartiality point.</p>
          <p>FINTRAC's guidance says the reviewer should know the requirements under the Act and regulations. As a best practice, to keep the review impartial, it shouldn't be done by someone directly involved in your compliance program activities. For an entity, the findings, policy updates and implementation status go in writing to a senior officer within 30 days after the review is completed (s. 156(4)).</p>
          <p>For that reason, when we act as compliance officer we prepare the documents and records for the two-year review and don't conduct it, and you appoint the independent reviewer. What the review tests is in our <a href="fintrac-effectiveness-review-checklist.html">effectiveness review checklist</a>, and our <a href="effectiveness-reviews.html">effectiveness reviews</a> page covers having one done.</p>"""),
    ],
    faqs=[("What is the 2nd line of defence in risk?", "It is the risk and compliance function in the three lines of defence model. It sets the rules, oversees day-to-day work and decides on escalated cases. In a Canadian MSB, that is the compliance officer appointed under PCMLTFR s. 156(1)(a)."),
          ("Does FINTRAC require the three lines of defence model?", "No. As of 19 November 2026, FINTRAC's compliance program guidance and examination manual don't use the term. The law requires a compliance program with the elements in PCMLTFR s. 156, and the three lines are one way to staff it."),
          ("Can the compliance officer do the two-year effectiveness review?", "The law says an internal or external auditor does the review, or the business itself if it has no auditor (PCMLTFR s. 156(3)). FINTRAC's best practice is that the reviewer shouldn't be directly involved in the compliance program activities, which in most cases rules out the compliance officer."),
          ("Can a small MSB with two or three staff have three lines of defence?", "Yes, through process. FINTRAC's guidance lets the owner or operator of a small business be the compliance officer. Written escalation rules, recorded decisions and an outside reviewer keep the work separate."),
          ("Is an outsourced compliance officer the second line?", "Yes, when they are appointed as the person responsible for implementing the program. FINTRAC's guidance says the officer stays responsible for implementing it, and the business stays responsible for meeting its requirements.")],
    sources=[("FINTRAC, Compliance program requirements", F_G4), ("FINTRAC, Compliance assessment manual", F_CAM),
             ("PCMLTFR, section 156", SLD_R156), ("PCMLTFR, section 95", SLD_R95), ("PCMLTFR, section 123.1", SLD_R1231),
             ("PCMLTFR, section 133", SLD_R133), ("PCMLTFA, section 5", SLD_A5), ("PCMLTFA, section 6", SLD_A6),
             ("PCMLTFA, section 6.1", SLD_A61), ("PCMLTFA, section 7", SLD_A7), ("PCMLTFA, section 9.6", SLD_A96),
             ("OSFI, Guideline E-21: Operational Risk Management and Resilience", SLD_OSFI_E21)],
    related=["fintrac-compliance-program-requirements.html", "fintrac-effectiveness-review-checklist.html", "msb-compliance-officer-requirements-canada.html"],
)

# msb-onboarding-file-review-checklist: exec() after guides_v3.py definitions
# (GUIDES, F_RBA, F_REC_MSB, F_LPEP, F_SANC, L_PCMLTFA, L_PCMLTFR exist).
# Official sources checked 19 November 2026.
OF_WHEN = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/client/msb-eng"
OF_METHODS = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/Guide11/11-eng"
OF_BOR = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/bor-eng"
OF_TPD = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/tpdr-eng"
OF_PEP = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/pep/pep-non-acct-eng"
OF_BRR = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/brr-eng"
OF_R37 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-37.html"
OF_R95 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-95.html"
OF_R105 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-105.html"
OF_R109 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-109.html"
OF_R120 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-120.html"
OF_R122_1 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-122.1.html"
OF_R136 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-136.html"
OF_R138 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-138.html"
OF_R145 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-145.html"
OF_R157 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-157.html"
OF_A5 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-5.html"
OF_A71 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-7.1.html"
OF_A96 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-9.6.html"
OF_CC8308 = "https://laws-lois.justice.gc.ca/eng/acts/C-46/section-83.08.html"
OF_CC831 = "https://laws-lois.justice.gc.ca/eng/acts/C-46/section-83.1.html"

GUIDES["msb-onboarding-file-review-checklist.html"] = dict(
    checked="19 November 2026",
    title="KYC Checklist for MSBs in Canada: Onboarding Files | AML Canada",
    desc="A KYC checklist for MSBs in Canada: what each client onboarding file must show, the FINTRAC rule behind each item, and what to escalate to compliance.",
    crumb="MSB onboarding file checklist",
    h1="KYC checklist for MSBs in Canada: what an onboarding file needs before review",
    lede="A KYC checklist for MSBs in Canada lists what a client onboarding file needs before the compliance officer can decide on it: verified identity, beneficial ownership, the politically exposed person and third party determinations, the sanctions check, the purpose of the relationship and a risk rating. Each item below is tied to its section of the Regulations or to FINTRAC guidance, as of 19 November 2026.",
    label="Guide · Client onboarding",
    service="outsourced-compliance-officer.html",
    also=["compliance-programs.html"],
    date="2026-11-19",
    takeaways=["PCMLTFR s. 108 sets the identity record for each verification method, such as the document type, number and expiry date for photo ID.",
               "A corporation's file needs its directors and everyone owning or controlling 25% or more (trustees, beneficiaries and settlors for a trust), the ownership and control structure and the confirming measures (PCMLTFR s. 138).",
               "An MSB must take reasonable measures to make a PEP and HIO determination when it enters a business relationship (PCMLTFR s. 120(3)).",
               "A high risk rating triggers the enhanced measures in PCMLTFR s. 157, so the file should show which ones were applied."],
    sections=[
        ("cover", "What should a KYC checklist for MSBs in Canada cover?", f"""          <p>A KYC checklist for an MSB in Canada should cover eight items: how identity was verified, beneficial ownership for entities, the politically exposed person (PEP) and head of an international organization (HIO) determination, the third party determination, the sanctions and listed person check, the purpose of the relationship, the client risk rating, and enhanced measures for high risk.</p>
          <p>The file starts with an identity trigger. Under <a href="{OF_R95}" rel="noopener">PCMLTFR s. 95(1)</a>, an MSB must verify the identity of a person who asks it to initiate an electronic funds transfer of $1,000 or more, exchange $3,000 or more in foreign currency, or transfer or exchange $1,000 or more in virtual currency. Dealing in virtual currencies is an MSB service under <a href="{OF_A5}" rel="noopener">PCMLTFA s. 5(h)(iv)</a>, so virtual currency dealers follow the same rules. FINTRAC's <a href="{OF_WHEN}" rel="noopener">MSB identification guidance</a> lists every trigger.</p>
          <p>Some items attach to the business relationship. <a href="{OF_BRR}" rel="noopener">FINTRAC's guidance</a> says an MSB enters one the second time it must verify a client's identity within five years, or when it signs a service agreement with an entity.</p>"""),
        ("checklist", "Onboarding file review checklist with the FINTRAC basis for each item", """          <p>The table shows what a complete MSB onboarding file contains, the rule behind each item and a gap to check, taken from FINTRAC's guidance or marked as a practical check. A reviewer can work down it before deciding on the file.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Item</th><th scope="col">What the file shows</th><th scope="col">FINTRAC basis</th><th scope="col">Common gap to check</th></tr></thead>
            <tbody>
              <tr><th scope="row">Identity of a person</th><td>Method, name, date and the method's details (for photo ID: type, number, jurisdiction and country of issue, expiry)</td><td>PCMLTFR ss. 105(1) and 108</td><td>FINTRAC says viewing a remote client and their ID on a video call is not enough on its own; dual-process sources must differ (s. 105(4))</td></tr>
              <tr><th scope="row">Identity of an entity</th><td>The record confirming existence, or its registration number, type and source if from a public database</td><td>PCMLTFR ss. 109 and 112</td><td>The record must be authentic, valid and current (s. 109(2))</td></tr>
              <tr><th scope="row">Service agreement</th><td>Signatories' details, an information record on the entity, the power-to-bind extract for a corporation, and employees authorized to order transactions</td><td>PCMLTFR s. 37</td><td>Practical check: the power-to-bind extract and employee list are on file</td></tr>
              <tr><th scope="row">Beneficial ownership</th><td>Directors (for a corporation) or trustees, beneficiaries and settlors (for a trust), owners of 25% or more, ownership and control structure, and the confirming measures</td><td>PCMLTFR s. 138</td><td>FINTRAC says the confirming measure can't be the one used to obtain the information</td></tr>
              <tr><th scope="row">PEP and HIO determination</th><td>The result; where s. 122.1 measures apply, the office, organization, date of determination and source of wealth if known</td><td>PCMLTFR ss. 120(3), 122.1 and 123(4)</td><td>Practical check: a negative result is recorded too</td></tr>
              <tr><th scope="row">Third party determination</th><td>Whether the client acts for a third party, the third party's details, or the reasons for a suspicion</td><td>PCMLTFR s. 136</td><td>FINTRAC says the steps you take must be in your policies</td></tr>
              <tr><th scope="row">Sanctions and listed persons</th><td>Practical record: lists checked, date and how any possible match was resolved</td><td>No rule sets this record. Criminal Code ss. 83.08 and 83.1; PCMLTFA s. 7.1; FINTRAC says your policies must explain how you identify terrorist or sanctioned property</td><td>Practical check: no possible match closed without a reason</td></tr>
              <tr><th scope="row">Purpose and intended nature</th><td>Why the client uses your services</td><td>PCMLTFR s. 145</td><td>FINTRAC's best practice is to note the transactions you expect</td></tr>
              <tr><th scope="row">Client risk rating</th><td>A rating and the reason for it</td><td>PCMLTFA s. 9.6(2); PCMLTFR s. 156(1)(c)</td><td>FINTRAC's guidance says to explain each rating</td></tr>
              <tr><th scope="row">Enhanced measures</th><td>The measures applied to a high-risk client</td><td>PCMLTFA s. 9.6(3); PCMLTFR s. 157</td><td>Practical check: a high rating has measures recorded</td></tr>
            </tbody>
          </table></div>"""),
        ("identity", "How must an MSB verify and record a client's identity?", f"""          <p>An MSB verifies a person's identity using one of the methods in PCMLTFR s. 105(1) and keeps the record that s. 108 sets for that method. FINTRAC's <a href="{OF_METHODS}" rel="noopener">methods guidance</a> describes five methods for a person, including government-issued photo identification, the credit file method and the dual-process method.</p>
          <p>For photo ID with a client who isn't present, FINTRAC says you need a process to authenticate the document and confirm the name and photo are the client's. Under <a href="{OF_R105}" rel="noopener">s. 105(5)</a>, the document must be authentic, valid and current.</p>
          <p>A corporation is verified from its certificate of incorporation or another current record showing its name, address and directors (<a href="{OF_R109}" rel="noopener">s. 109(1)</a>). For a public database, s. 109(5) requires a record of the registration number, record type and source. Under a service agreement, s. 109(4)(g) allows 30 days after the information record is created, and <a href="{OF_R37}" rel="noopener">s. 37</a> lists the agreement records.</p>"""),
        ("ownership", "What beneficial ownership information does an entity file need?", f"""          <p>For a corporation, <a href="{OF_R138}" rel="noopener">PCMLTFR s. 138(1)</a> requires the names of all directors, the names and addresses of everyone who owns or controls 25% or more of the shares, and information establishing ownership, control and structure. Trusts and other entities have their own lists in the same subsection.</p>
          <p>Section 138(2) requires reasonable measures to confirm the information when first obtained. For a high-risk corporation under the Canada Business Corporations Act, you must also consult the information Corporations Canada publishes. If you can't obtain or confirm the information, s. 138(4) requires reasonable measures to verify the chief executive officer's identity, plus the special measures in s. 157.</p>
          <p>FINTRAC's <a href="{OF_BOR}" rel="noopener">beneficial ownership guidance</a> adds that where no one owns or controls 25%, you record the steps you took to reach that conclusion.</p>"""),
        ("pep-third-party", "When does an MSB need PEP, HIO and third party determinations?", f"""          <p>An MSB must take reasonable measures to determine whether a person it enters a business relationship with is a PEP, an HIO, a family member of one, or a close associate of a foreign PEP (<a href="{OF_R120}" rel="noopener">PCMLTFR s. 120(3)</a>). Section 120(1) adds certain transactions of $100,000 or more: sending or receiving an international electronic funds transfer, sending or receiving virtual currency, and transporting cash or negotiable instruments.</p>
          <p>For a foreign PEP, <a href="{OF_R122_1}" rel="noopener">s. 122.1(1)</a> requires reasonable measures to establish the source of wealth, plus the special measures in s. 157. For a domestic PEP or HIO, those measures apply if you consider the risk high. Section 122.1(5) allows 30 days after the relationship starts. FINTRAC's <a href="{OF_PEP}" rel="noopener">PEP guidance for non-account-based sectors</a> covers MSBs.</p>
          <p>Under <a href="{OF_R136}" rel="noopener">s. 136</a>, when you create an information record, such as the one on an entity under a service agreement, you must take reasonable measures to find out whether the client acts for a third party. FINTRAC's <a href="{OF_TPD}" rel="noopener">third party guidance</a> says asking the client is one such measure.</p>"""),
        ("sanctions", "What must an MSB do about sanctions and listed persons?", f"""          <p>The law sets prohibitions and disclosure duties. Under <a href="{OF_CC8308}" rel="noopener">Criminal Code s. 83.08</a>, no person in Canada may knowingly deal in property owned or controlled by or on behalf of a terrorist group, and <a href="{OF_CC831}" rel="noopener">s. 83.1</a> requires disclosure of such property without delay to the RCMP or CSIS.</p>
          <p>When a disclosure is required under s. 83.1, the United Nations Act, the Special Economic Measures Act or the Sergei Magnitsky Law, <a href="{OF_A71}" rel="noopener">PCMLTFA s. 7.1(1)</a> also requires a report to FINTRAC. FINTRAC's <a href="{F_LPEP}" rel="noopener">listed person property guidance</a> says your policies must explain your process to identify terrorist or sanctioned property, and it names the Canadian and UN lists to consult.</p>
          <p>Suspected sanctions evasion goes on a suspicious transaction report, according to FINTRAC's <a href="{F_SANC}" rel="noopener">sanctions evasion guidance</a>. Our <a href="fintrac-reporting-requirements.html">FINTRAC reporting requirements</a> guide covers reports, and <a href="fintrac-travel-rule-ministerial-directives.html">ministerial directives</a> covers the Russia, Iran and North Korea directives.</p>"""),
        ("risk", "How does the file show purpose, risk rating and enhanced measures?", f"""          <p>Once a business relationship forms, <a href="{OF_R145}" rel="noopener">PCMLTFR s. 145</a> requires a record of its purpose and intended nature. FINTRAC's MSB examples include foreign exchange for travel and funds transfers for family support. As a best practice, FINTRAC says the record should help you anticipate the client's transactions.</p>
          <p>The client risk rating comes from your risk assessment under <a href="{OF_A96}" rel="noopener">PCMLTFA s. 9.6(2)</a> and PCMLTFR s. 156(1)(c)(i). FINTRAC's <a href="{F_RBA}" rel="noopener">risk assessment guidance</a> says to rate each relationship, or a logical group, and explain the rating. Building the method is covered in <a href="fintrac-risk-assessment-msb.html">FINTRAC risk assessment for MSBs</a>.</p>
          <p>Where the risk is high, s. 9.6(3) and <a href="{OF_R157}" rel="noopener">PCMLTFR s. 157</a> require written policies for enhanced measures to verify identity, keep client information current and monitor the relationship at a frequency that matches the risk. Monitoring after onboarding is in <a href="fintrac-ongoing-monitoring-transaction-monitoring.html">ongoing monitoring and transaction monitoring</a>.</p>"""),
        ("review", "What to escalate to compliance and how the decision is recorded", """          <p>When we act as your compliance officer, your operations point of contact posts the client file in a shared channel with the information we need. We run a customer risk assessment under your compliance framework and decide whether to approve, reject or request more information. Your team applies the decision and sends any request to the customer.</p>
          <p>In our view, your procedures should name the files that go to compliance: a positive PEP or HIO determination, a possible listed person match, beneficial ownership you can't confirm, a suspected third party, or a high risk rating. We train the point of contact on what an escalated file needs to contain, so we have enough information to complete due diligence.</p>
          <p>In our view, the review record should show the decision, the reason, the reviewer, the date and any information requested, next to the records the Regulations require. The full workflow is in <a href="outsourced-compliance-officer-how-it-works.html">how an outsourced compliance officer works</a>, and the roles in <a href="second-line-of-defence-aml-canada.html">the second line of defence</a>. Our <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> service covers these reviews.</p>"""),
    ],
    faqs=[("What is a KYC checklist for an MSB in Canada?", "A list of what a client onboarding file should contain to meet the PCMLTFA, its Regulations and FINTRAC guidance: the identity record, beneficial ownership, PEP, HIO and third party determinations, the sanctions check, the purpose of the relationship, the risk rating and any enhanced measures."),
          ("When does an MSB enter a business relationship with a client?", "FINTRAC's guidance says an MSB enters a business relationship the second time it must verify a client's identity within five years, or when it signs a service agreement with an entity."),
          ("What happens if an MSB can't confirm an entity's beneficial owners?", "PCMLTFR s. 138(4) requires reasonable measures to verify the identity of the entity's chief executive officer, or the person in that role, and the special measures for high risk in s. 157."),
          ("Do MSBs have to check clients against sanctions lists?", "The Criminal Code bars knowingly dealing in terrorist group property, and PCMLTFA s. 7.1 requires a report to FINTRAC when a disclosure is required. FINTRAC's guidance says your policies must explain how you identify terrorist or sanctioned property.")],
    sources=[("FINTRAC, When to verify the identity of persons and entities: money services businesses", OF_WHEN),
             ("FINTRAC, Methods to verify the identity of persons and entities", OF_METHODS),
             ("FINTRAC, Beneficial ownership requirements", OF_BOR),
             ("FINTRAC, PEP and HIO guidance for non-account-based reporting entity sectors", OF_PEP),
             ("FINTRAC, Third party determination requirements", OF_TPD),
             ("FINTRAC, Business relationship requirements", OF_BRR),
             ("FINTRAC, Reporting listed person or entity property", F_LPEP),
             ("FINTRAC, Report suspected sanctions evasion", F_SANC),
             ("FINTRAC, Risk assessment guidance", F_RBA),
             ("FINTRAC, Record keeping requirements for MSBs", F_REC_MSB),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations", L_PCMLTFR),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA),
             ("Criminal Code, section 83.08", OF_CC8308),
             ("Criminal Code, section 83.1", OF_CC831)],
    related=["fintrac-risk-assessment-msb.html", "fintrac-compliance-program-requirements.html", "fintrac-travel-rule-ministerial-directives.html"],
)

# --- keyword-cluster run 2026-11-19: fintrac-ongoing-monitoring-transaction-monitoring ---
# exec() after guides_v3.py definitions (GUIDES, F_CAM, F_STR, F_24 exist). Official sources checked 19 November 2026.
OM_OMR = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/omr-eng"
OM_BRR = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/brr-eng"
OM_IND = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/indicators-indicateurs/msb_mltf-eng"
OM_A7 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-7.html"
OM_A96 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-9.6.html"
OM_R41 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-4.1.html"
OM_R1231 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-123.1.html"
OM_R138 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-138.html"
OM_R146 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-146.html"
OM_R148 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-148.html"
OM_R156 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-156.html"
OM_R157 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-157.html"

GUIDES["fintrac-ongoing-monitoring-transaction-monitoring.html"] = dict(
    checked="19 November 2026",
    title="FINTRAC Transaction Monitoring Requirements for MSBs | AML Canada",
    desc="FINTRAC transaction monitoring requirements for MSBs: ongoing monitoring under PCMLTFR s. 123.1, risk-based rules and thresholds, alert review and records.",
    crumb="Ongoing and transaction monitoring",
    h1="FINTRAC transaction monitoring requirements: ongoing monitoring for MSBs",
    lede="FINTRAC transaction monitoring requirements for an MSB start with section 123.1 of the Regulations: once you have a business relationship with a client, you must monitor it periodically, at a frequency set by your risk assessment, to detect suspicious transactions and keep client information current. The rules, thresholds and alert reviews that put this into practice come from FINTRAC's guidance and examination manual, and this guide marks which parts are law, guidance or practice.",
    label="Guide · Ongoing monitoring",
    service="outsourced-compliance-officer.html",
    also=["compliance-programs.html"],
    date="2026-11-19",
    takeaways=["PCMLTFR s. 123.1 requires periodic, risk-based ongoing monitoring of every business relationship, for four set purposes.",
               "High-risk clients need enhanced ongoing monitoring under written procedures (PCMLTFA s. 9.6(3), PCMLTFR s. 157).",
               "Monitoring rules, thresholds and alert decisions can be tested in FINTRAC examinations, so tie each one to your risk assessment and write down why.",
               "Keep a record of your monitoring measures and what they found for at least five years (PCMLTFR ss. 146(1) and 148(1)(c))."],
    sections=[
        ("requirements", "What are FINTRAC's transaction monitoring requirements?", f"""          <p>Two legal duties sit behind transaction monitoring for an MSB. Section 7 of the <a href="{OM_A7}" rel="noopener">PCMLTFA</a> requires you to report every completed or attempted transaction where there are reasonable grounds to suspect a link to money laundering, terrorist financing or sanctions evasion. Section 123.1 of the Regulations requires ongoing monitoring of business relationships to detect those transactions.</p>
          <p>The Regulations, current to 29 October 2026, don't use the phrase "transaction monitoring" and set no monitoring rules or thresholds. FINTRAC's <a href="{F_CAM}" rel="noopener">assessment manual</a> says examiners review your policies and procedures to confirm you have a monitoring process that lets you detect, assess and, when required, report suspicious transactions. Examiners may ask whether that process is automated, manual or both.</p>
          <p>The process has to be written down. Section 156(1)(b) of the <a href="{OM_R156}" rel="noopener">Regulations</a> requires written compliance policies and procedures that are kept up to date and, for an entity, approved by a senior officer. FINTRAC's <a href="{F_STR}" rel="noopener">STR guidance</a> says those policies must set out how you identify and assess suspicious transactions.</p>"""),
        ("ongoing", "What are the ongoing monitoring requirements for FINTRAC clients?", f"""          <p>Under section 123.1 of the <a href="{OM_R1231}" rel="noopener">Regulations</a>, a business that enters into a business relationship with a client must periodically monitor that relationship, based on its risk assessment. The law gives the monitoring four purposes:</p>
          <ul>
            <li>detecting transactions you must report under section 7 of the Act;</li>
            <li>keeping client identification information, beneficial ownership information and the record of the relationship's purpose and intended nature up to date;</li>
            <li>reassessing the risk of the client's transactions and activities;</li>
            <li>checking that transactions and activities are consistent with what you know about the client, including your risk assessment of them.</li>
          </ul>
          <p>Under section 4.1 of the <a href="{OM_R41}" rel="noopener">Regulations</a>, an MSB enters into a business relationship at the earliest of three events: opening an account for the client, the second time it must verify the client's identity, or signing a service agreement with a client that is an entity. For a foreign MSB, the service agreement trigger applies to entities in Canada. FINTRAC's <a href="{OM_BRR}" rel="noopener">business relationship guidance</a> reads the second-verification trigger as within a 5-year period.</p>
          <p>Section 145 then requires a record of the purpose and intended nature of the relationship. As a best practice, FINTRAC says this record should help you anticipate the transactions a client may conduct, so you can spot unusual ones. What goes into the file at onboarding is covered in our <a href="msb-onboarding-file-review-checklist.html">MSB onboarding file review checklist</a>.</p>
          <p>For entity clients, section 138(2) of the <a href="{OM_R138}" rel="noopener">Regulations</a> requires reasonable measures to confirm beneficial ownership information in the course of ongoing monitoring.</p>"""),
        ("frequency", "How often must an MSB monitor, and what is enhanced ongoing monitoring?", f"""          <p>Monitoring frequency follows risk. FINTRAC's <a href="{OM_OMR}" rel="noopener">ongoing monitoring guidance</a> says low-risk clients may need less frequent monitoring, while high-risk clients require enhanced measures. FINTRAC expects your policies and procedures to state how often you will monitor each client or group of clients, based on your risk assessment.</p>
          <p>For high risk, the requirement is law. <a href="{OM_A96}" rel="noopener">PCMLTFA s. 9.6(3)</a> requires special measures, and <a href="{OM_R157}" rel="noopener">PCMLTFR s. 157(b)(ii)</a> prescribes written policies and procedures for ongoing monitoring at a frequency appropriate to the level of risk. FINTRAC's guidance suggests these methods for enhanced ongoing monitoring:</p>
          <ul>
            <li>reviewing transactions on an approved schedule that involves management sign-off;</li>
            <li>reviewing reports of high-risk transactions more often;</li>
            <li>flagging activity that deviates from your expectations;</li>
            <li>setting limits or parameters on transactions that trigger early warnings and a mandatory review;</li>
            <li>reviewing transactions more often against suspicious transaction indicators.</li>
          </ul>
          <p>Enhanced monitoring ends when the relationship ends or when your risk assessment no longer rates the client high risk. FINTRAC says ordinary monitoring then continues at the frequency for the client's new rating. How to set those ratings is covered in our <a href="fintrac-risk-assessment-msb.html">FINTRAC risk assessment guide for MSBs</a>.</p>"""),
        ("rules", "What are transaction monitoring rules?", f"""          <p>Transaction monitoring rules are the automated or manual criteria that flag a transaction or pattern for review, such as an amount, a frequency or a change from a client's expected activity. FINTRAC's assessment manual says examiners confirm that your rules are reasonable, put into practice and monitor transactions in keeping with your risk assessment.</p>
          <p>According to the manual, examiners may also:</p>
          <ul>
            <li>ask how often you review and adjust your rules, what causes a change and how you document it;</li>
            <li>assess whether you have a reasonable rationale for the thresholds on your rules;</li>
            <li>assess whether you have enough resources to review transactions for your size and transaction volume;</li>
            <li>check that you identify and address gaps between a client's actual and expected activity, which the manual calls a common indicator.</li>
          </ul>
          <p>A new monitoring system counts as a new technology in FINTRAC's glossary. Section 156(2) of the Regulations requires you to assess and document the risk of a new technology that may affect your clients or services before you introduce it.</p>
          <p>In our view, each rule should trace back to a line in your risk assessment and to an indicator in FINTRAC's <a href="{OM_IND}" rel="noopener">MSB indicators</a>, with its threshold and rationale written down.</p>"""),
        ("alerts", "How should alerts be reviewed and documented?", f"""          <p>FINTRAC's assessment manual describes alerts as transactions flagged by your internal monitoring because they may relate to money laundering or terrorist financing, and says they should be assessed further under your policies and procedures. Examiners may ask how you prioritize alerts and what process you follow to assess and decide on each one.</p>
          <p>Examiners also review the unusual transactions you chose not to report, to confirm those decisions were sound, and check for a sound escalation and decision-making process. FINTRAC's STR guidance says that where an automated system flags transactions, a person may still assess them as a best practice.</p>
          <p>The record is a legal duty. <a href="{OM_R146}" rel="noopener">PCMLTFR s. 146(1)</a> requires a record of the measures you take in ongoing monitoring and of the information you obtain, and <a href="{OM_R148}" rel="noopener">s. 148(1)(c)</a> requires you to keep it for at least five years from the day it was created. FINTRAC says this information is likely to be specific to one relationship, so document it separately from your policies.</p>
          <p>In our view, each closed alert should show the rule that fired, who reviewed it, what they checked, the decision and the date.</p>"""),
        ("str", "When does an alert lead to an STR assessment?", f"""          <p>An alert becomes an STR question when the review turns up facts, context or indicators that point toward suspicion. The legal test is reasonable grounds to suspect, under section 7 of the Act. FINTRAC's MSB indicators guidance says a single indicator may not appear suspicious on its own, and that observing one can lead you to assess the transaction further.</p>
          <p>FINTRAC's STR guidance lists the measures that lead to a decision: screening for suspicious transactions, assessing the facts and context, linking indicators to that assessment, and explaining your grounds in the report. It says the STR is due as soon as practicable after you complete those measures. After a report, FINTRAC says you must keep reporting later transactions while the suspicion remains, and expects you to reassess the client periodically as part of your risk assessment or ongoing monitoring.</p>
          <p>Report types, deadlines and the 24-hour rule are covered in our <a href="fintrac-reporting-requirements.html">FINTRAC reporting guide</a>. For filing tools, see our <a href="fintrac-reporting-software.html">FINTRAC reporting software</a> page.</p>"""),
        ("checklist", "Ongoing monitoring checklist: what FINTRAC expects and how to evidence it", """          <p>As of 19 November 2026, these are the monitoring elements an examiner may test at an MSB, with the source of each. The evidence column is our suggestion.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Monitoring element</th><th scope="col">Source and status</th><th scope="col">How to evidence it</th></tr></thead>
            <tbody>
              <tr><th scope="row">Written monitoring procedure</th><td>PCMLTFR ss. 123.1 and 156(1)(b). Law</td><td>Current, approved procedure with a version history</td></tr>
              <tr><th scope="row">Monitoring frequency for each risk level</th><td>FINTRAC ongoing monitoring guidance</td><td>A frequency stated for each client risk rating or group</td></tr>
              <tr><th scope="row">Business relationship start date and purpose record</th><td>PCMLTFR ss. 4.1 and 145. Law. Deciding within 30 calendar days is FINTRAC best practice</td><td>Date the relationship began; the client's expected activity</td></tr>
              <tr><th scope="row">Client and beneficial ownership information kept current</th><td>PCMLTFR ss. 123.1(b) and 138(2). Law</td><td>Dated updates in the client file</td></tr>
              <tr><th scope="row">Enhanced monitoring of high-risk clients</th><td>PCMLTFA s. 9.6(3), PCMLTFR s. 157(b)(ii). Law; methods are FINTRAC guidance</td><td>High-risk client list, review schedule, management sign-offs</td></tr>
              <tr><th scope="row">Rules and thresholds tied to risk</th><td>FINTRAC assessment manual</td><td>Rule list mapped to the risk assessment, threshold rationale, change log</td></tr>
              <tr><th scope="row">Alert review and decisions</th><td>FINTRAC assessment manual; human review of automated alerts is FINTRAC best practice</td><td>Alert log with rule, reviewer, checks, decision and date</td></tr>
              <tr><th scope="row">New monitoring system assessed first</th><td>PCMLTFR s. 156(2). Law</td><td>Dated risk assessment completed before launch</td></tr>
              <tr><th scope="row">Monitoring records kept</th><td>PCMLTFR ss. 146(1) and 148(1)(c). Law</td><td>Records held at least five years from creation</td></tr>
            </tbody>
          </table></div>"""),
        ("who-does-what", "Who does what when the compliance officer is outsourced", """          <p>When the compliance officer is part-time, monitoring is shared. In our engagements as an <a href="outsourced-compliance-officer.html">outsourced compliance officer</a>, the business's team runs day-to-day monitoring and brings us anything that needs a compliance decision. We aren't watching platforms full time.</p>
          <ul>
            <li>Your team watches the monitoring platform, turns rules on and off, and releases transactions that don't need our review.</li>
            <li>Your team escalates transactions and alerts through a shared channel, sends requests for information to customers and handles all customer contact.</li>
            <li>We help deploy monitoring rules and thresholds, review the transactions and alerts your team escalates, and decide on them.</li>
            <li>We prepare and file STRs and other FINTRAC reports, and maintain your policies, procedures and risk assessment.</li>
            <li>Your team or its providers build and integrate the monitoring system. Integration is outside our scope.</li>
          </ul>
          <p>Our role is advisory, and following that advice in practice is the business's responsibility. The full escalation workflow is set out in <a href="outsourced-compliance-officer-how-it-works.html">how our outsourced compliance officer service works</a>.</p>"""),
    ],
    faqs=[("What is the 24-hour rule in FINTRAC?", "It is FINTRAC's term for treating multiple transactions made within a 24-hour period as a single transaction for threshold reporting. Our <a href=\"fintrac-reporting-requirements.html\">FINTRAC reporting guide</a> explains how it works."),
          ("Does FINTRAC require automated transaction monitoring software?", "The Regulations don't require it. FINTRAC's assessment manual asks whether your monitoring process is automated, manual or both, and checks that your rules are reasonable, match your risk assessment and are backed by enough resources for your transaction volume."),
          ("Do I have to monitor clients who aren't in a business relationship?", "The ongoing monitoring duty in PCMLTFR s. 123.1 applies to business relationships. The STR duty in section 7 of the PCMLTFA covers every completed or attempted transaction, so a suspicious one-off transaction still has to be assessed."),
          ("How long must ongoing monitoring records be kept?", "At least five years from the day each record was created, under PCMLTFR s. 148(1)(c). Section 146(1) requires a record of the monitoring measures you take and the information you obtain."),
          ("Can an outsourced compliance officer run our transaction monitoring?", "In our model, your team runs day-to-day monitoring and releases transactions that don't need review. We help set the rules and thresholds, decide on the alerts you escalate and file any reports. Building and integrating the system stays with your team or its providers.")],
    sources=[("FINTRAC, Ongoing monitoring requirements", OM_OMR), ("FINTRAC, Business relationship requirements", OM_BRR),
             ("FINTRAC, Reporting suspicious transactions to FINTRAC", F_STR), ("FINTRAC assessment manual", F_CAM),
             ("FINTRAC, Money laundering and terrorist financing indicators: money services businesses", OM_IND),
             ("FINTRAC, The 24-hour rule", F_24),
             ("PCMLTFA, section 7", OM_A7), ("PCMLTFA, section 9.6", OM_A96),
             ("PCMLTFR, section 4.1", OM_R41), ("PCMLTFR, section 123.1", OM_R1231), ("PCMLTFR, section 138", OM_R138),
             ("PCMLTFR, section 146", OM_R146), ("PCMLTFR, section 148", OM_R148),
             ("PCMLTFR, section 156", OM_R156), ("PCMLTFR, section 157", OM_R157)],
    related=["fintrac-reporting-requirements.html", "fintrac-risk-assessment-msb.html", "fintrac-compliance-program-requirements.html"],
)

# Sources checked 19 November 2026. F_G4 and F_CAM come from guides_v3.py / content_v3.py.
COC_S156 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-156.html"
COC_S144 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-144.html"
COC_S148 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-148.html"
COC_S149 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-149.html"
COC_S1113 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-11.13.html"
COC_REGREGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-121/FullText.html"
COC_MSBREG = "https://fintrac-canafe.canada.ca/msb-esm/reg-eng"
COC_VIDEO = "https://fintrac-canafe.canada.ca/training-formation/mortgage-hypotheque/video-eng"
COC_PUBLIC = "https://fintrac-canafe.canada.ca/public/businesses-entreprises-eng"

GUIDES["choosing-outsourced-compliance-officer-canada.html"] = dict(
    checked="19 November 2026",
    title="How to Choose an Outsourced Compliance Officer | AML Canada",
    desc="A buyer's checklist for choosing an outsourced compliance officer in Canada: questions to ask, what the agreement should record, and FINTRAC warning signs.",
    crumb="Choosing an outsourced CO",
    h1="How to choose an outsourced compliance officer in Canada",
    lede="How to choose an outsourced compliance officer comes down to three checks: what the provider will do for your FINTRAC program, what the written agreement gives them in authority and access, and whether anything they claim conflicts with FINTRAC's rules. This checklist is for a FINTRAC-regulated business that has already decided to outsource the role.",
    label="Guide · Compliance officer",
    service="outsourced-compliance-officer.html",
    date="2026-11-19",
    takeaways=["You can appoint an outside person as compliance officer under PCMLTFR s. 156(1)(a), but your business stays responsible for meeting its compliance program requirements.",
               "Before you sign, get written answers on reports, onboarding reviews, policy upkeep, training, hours, access, escalation, sign-off and how decisions are recorded.",
               "The agreement should grant access to senior management and information, name who approves what, keep every record in your systems, and set out a handover on exit.",
               "Treat four claims as warning signs: an offer to do your effectiveness review while running your program, \"FINTRAC-approved\" wording, MSB registration called a licence, and a promise that your legal responsibility moves to the provider."],
    sections=[
        ("outsourced", "Can a compliance officer be outsourced?", f"""          <p>A compliance officer can be outsourced: <a href="{COC_S156}" rel="noopener">PCMLTFR s. 156(1)(a)</a> requires you to appoint "a person" responsible for implementing your compliance program, and FINTRAC's <a href="{F_G4}" rel="noopener">compliance program guidance</a> says the officer can be you or another individual. Neither text says the person must be your employee.</p>
          <p>FINTRAC's guidance sets two limits on any outsourced arrangement. The officer may delegate certain duties but remains responsible for implementing the program, and meeting the program requirements is the reporting entity's responsibility.</p>
          <p>Who can legally hold the role is covered in our guide to <a href="msb-compliance-officer-requirements-canada.html">FINTRAC compliance officer requirements</a>. If you're still weighing cost and the in-house option, start with <a href="outsourced-vs-in-house-compliance-officer.html">outsourced vs in-house compliance officer</a>.</p>"""),
        ("questions", "What questions should you ask an outsourced compliance officer?", f"""          <p>Before you sign, ask an outsourced compliance officer ten questions: which FINTRAC reports they file, which onboarding files they review, who keeps your policies and risk assessment current, who trains staff, how hours work, what access they need, how escalation works, who signs off, how decisions are recorded, and whether they would review their own work.</p>
          <p>The table below is our outsourced CAMLO checklist, checked against the law and FINTRAC's guidance as of 19 November 2026.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Question to ask</th><th scope="col">Why it matters</th><th scope="col">A good answer looks like</th></tr></thead>
            <tbody>
              <tr><th scope="row">Which FINTRAC reports will you prepare and file?</th><td>Reporting is your business's obligation. FINTRAC's assessment manual says examiners check that suspicious transaction reports are submitted "as soon as practicable".</td><td>Names each report that applies to you, such as STRs, LCTRs, LVCTRs, EFTRs and listed person or entity property reports, who submits it, and where your copy is kept (PCMLTFR s. 144).</td></tr>
              <tr><th scope="row">Which onboarding files will you review, and what can you decide?</th><td>Examiners assess whether your program is put into practice, and client files show it.</td><td>Names the files your team escalates, runs a client risk assessment under your framework, and ends each file with approve, reject or a request for information.</td></tr>
              <tr><th scope="row">Who keeps the policies, procedures and risk assessment current?</th><td>Policies must be kept up to date (PCMLTFR s. 156(1)(b)), and a new development or technology must be risk-assessed before you introduce it (s. 156(2)).</td><td>Commits to updates when your business or the rules change, and leaves approval with your senior officer.</td></tr>
              <tr><th scope="row">Who trains our staff, and who keeps the records?</th><td>You need a written training program and plan, and must deliver the training (s. 156(1)(d) and (e)).</td><td>Covers front-line staff and your escalation contact, with dated records of who attended and what was covered.</td></tr>
              <tr><th scope="row">How many hours are included, and how is time reported?</th><td>A part-time officer works within an allowance, so you need to know what happens in a busy month.</td><td>A stated monthly allowance, a regular record of time used, and an agreed way to add hours.</td></tr>
              <tr><th scope="row">What access do you need from us?</th><td>FINTRAC's assessment manual says examiners may confirm the officer has timely access to information from all business lines.</td><td>A specific list: client folders, onboarding and monitoring platforms, and the people who can answer questions.</td></tr>
              <tr><th scope="row">How do we escalate, and who is our contact?</th><td>An officer can only decide on what reaches them.</td><td>One written channel for escalations, and one trained point of contact on your side who knows what a complete file contains.</td></tr>
              <tr><th scope="row">Who signs off on reports, policy changes and client decisions?</th><td>For an entity, a senior officer must approve the policies and procedures (s. 156(1)(b)), and the business stays responsible for its program.</td><td>A written split of who decides, who approves and who acts, by name or role.</td></tr>
              <tr><th scope="row">How will decisions be documented for an examiner?</th><td>Records must be kept so they can be provided within 30 days after a request to examine them (PCMLTFR s. 149).</td><td>Every decision recorded with its date and reasons, and stored in your systems.</td></tr>
              <tr><th scope="row">Can you also do our two-year effectiveness review?</th><td>FINTRAC's best practice is that the review isn't done by someone directly involved in your compliance program activities.</td><td>No. They prepare documents and records for an independent reviewer you appoint.</td></tr>
            </tbody>
          </table></div>"""),
        ("agreement", "What should an outsourced compliance officer agreement include?", f"""          <p>An outsourced compliance officer agreement should record the appointment and the officer's authority, their access to senior management, information and resources, who signs off on what, who owns the records, and how the role is handed over when the engagement ends.</p>
          <ul>
            <li>Record the formal appointment and the officer's authority. FINTRAC's <a href="{F_CAM}" rel="noopener">compliance assessment manual</a> says examiners may review documents showing you formally appointed the officer, their job description and documents describing their authority.</li>
            <li>Grant access in writing. FINTRAC's guidance says the officer needs the authority and access to resources to implement an effective program and, as a best practice, the ability to communicate directly with senior management or the board.</li>
            <li>Name who approves. For an entity, PCMLTFR s. 156(1)(b) requires a senior officer to approve the policies and procedures. Section 1(2) defines a senior officer to include a director who is a full-time employee, the CEO, and other officers who report directly to the board, CEO or COO.</li>
            <li>Keep the records yours. Your business must keep its records for at least five years (<a href="{COC_S148}" rel="noopener">PCMLTFR s. 148(1)</a>), keep a copy of every report it sends to FINTRAC (<a href="{COC_S144}" rel="noopener">s. 144</a>), and be able to provide records within 30 days of a request (<a href="{COC_S149}" rel="noopener">s. 149</a>). Under s. 148(2), a person under contract isn't required to keep records that belong to the business after the contract ends, so the agreement should keep every record in your systems.</li>
            <li>Plan the handover. An MSB's registration includes the compliance officer's name, address, phone number and email (<a href="{COC_REGREGS}" rel="noopener">Registration Regulations</a>, Schedule 1, Part B, item 11), and <a href="{COC_S1113}" rel="noopener">PCMLTFA s. 11.13(1)</a> requires you to notify FINTRAC of a change within 30 days after you become aware of it. In our view, the agreement should set a notice period, list what is handed back (open files, pending reports, policies, training records) and say who covers the role in between.</li>
          </ul>"""),
        ("warning-signs", "What are the warning signs when choosing a provider?", f"""          <p>Four warning signs follow from the law and from FINTRAC's own guidance and public statements: an offer to run your program and also review it, a claim to be FINTRAC-approved or certified, MSB registration called a licence, and a promise that your legal responsibility moves to the provider.</p>
          <h3>They offer to review their own work</h3>
          <p>PCMLTFR s. 156(3) requires the two-year review to be carried out and documented by an internal or external auditor, or by you if you have no auditor. FINTRAC's best practice is that the reviewer isn't directly involved in your compliance program activities, and a provider running your program is. In our engagements, we prepare the documents and records, and the client appoints the independent reviewer.</p>
          <h3>They say they are FINTRAC-approved or certified</h3>
          <p>FINTRAC says it "does not endorse any templates or services provided by businesses or industry associations" (<a href="{COC_VIDEO}" rel="noopener">FINTRAC compliance program video</a>), and as of 19 November 2026 we found no FINTRAC program that approves or certifies compliance consultants. FINTRAC's training guidance puts the check on you: with an external service provider, you may need to determine whether their services and content suit your business. Ask what the claim refers to, and look for it on FINTRAC's own website.</p>
          <h3>They call MSB registration a licence</h3>
          <p>FINTRAC's <a href="{COC_MSBREG}" rel="noopener">MSB registry page</a> says registration doesn't indicate that FINTRAC endorses or licenses the business, and that FINTRAC doesn't issue licences or certificates of registration. Its <a href="{COC_PUBLIC}" rel="noopener">consumer page</a> says FINTRAC doesn't have the authority to issue licences to the businesses it regulates.</p>
          <h3>They say the responsibility moves to them</h3>
          <p>FINTRAC's guidance says the compliance officer stays responsible for implementing the program when duties are delegated, and that meeting the program requirements is the reporting entity's responsibility. An agreement can divide the work, and your obligations under the PCMLTFA stay with you.</p>"""),
        ("scope", "What does a well-scoped engagement include?", """          <p>In our engagements, a well-scoped outsourced compliance officer arrangement is written as a split of who does what: we act as compliance officer and file your FINTRAC reports, and your team escalates complete files, handles all customer contact and runs day-to-day monitoring.</p>
          <p>Our side covers FINTRAC reports and other filings, such as MSB registration changes; the policies, procedures and risk assessment; decisions on escalated onboarding files and transactions; help designing onboarding controls and monitoring rules; and staff training. The client's side covers escalating through one shared channel, sending information requests to customers, building and integrating systems, giving us access to folders and platforms, and appointing the independent effectiveness reviewer. Our role is advisory, and following that advice in practice is the client's responsibility.</p>
          <p>The day-to-day workflow after you sign is in <a href="outsourced-compliance-officer-how-it-works.html">how an outsourced compliance officer works</a>, and the service and fee are on our <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> page.</p>"""),
        ("pillars", "What are the 7 pillars of compliance, and what does FINTRAC require?", """          <p>The PCMLTFA and its regulations don't use a seven-pillar list. For a FINTRAC-regulated business, PCMLTFR s. 156(1) sets out the program in six paragraphs, (a) to (f), which FINTRAC groups as five required elements because it treats the training program and training plan as one. A provider's scope should show which ones it covers.</p>
          <ol>
            <li>A compliance officer (s. 156(1)(a)): the provider, with authority set out in writing.</li>
            <li>Written policies and procedures (s. 156(1)(b)): drafted by the provider, approved by your senior officer if you're an entity.</li>
            <li>A documented risk assessment (s. 156(1)(c)): maintained by the provider with information from your team.</li>
            <li>A written, ongoing training program (s. 156(1)(d), part of FINTRAC's single training element): delivered by the provider if training is in scope.</li>
            <li>A training plan and delivery of the training (s. 156(1)(e), the same training element): with records you keep.</li>
            <li>A plan for the effectiveness review (s. 156(1)(f)): carried out every two years under s. 156(3), and, as FINTRAC's best practice, by someone not involved in running the program.</li>
          </ol>
          <p>Each element is explained in our guide to <a href="fintrac-compliance-program-requirements.html">FINTRAC compliance program requirements</a>.</p>"""),
    ],
    faqs=[("Can a compliance officer be outsourced?", "Yes. PCMLTFR s. 156(1)(a) requires you to appoint a person responsible for implementing your compliance program, and FINTRAC's guidance doesn't require that person to be an employee. The officer can delegate duties but stays responsible, and your business stays responsible for meeting its program requirements."),
          ("What are the 7 pillars of compliance?", "Canada's AML law doesn't use a seven-pillar list. PCMLTFR s. 156(1) sets out the compliance program in six paragraphs, which FINTRAC groups as five elements: a compliance officer, written policies and procedures, a risk assessment, an ongoing training program and plan, and a two-year effectiveness review and plan."),
          ("Can my outsourced compliance officer also do our effectiveness review?", "PCMLTFR s. 156(3) says the review is done by an internal or external auditor, or by you if you have no auditor. FINTRAC's best practice is that the reviewer isn't directly involved in your compliance program activities, so the provider running your program shouldn't also review it."),
          ("Is there a list of FINTRAC-approved compliance consultants?", "FINTRAC says it \"does not endorse any templates or services provided by businesses or industry associations\", and as of 19 November 2026 we found no FINTRAC list of approved or certified consultants. FINTRAC's guidance says that if you use an external training provider, you may need to determine whether their services suit your business."),
          ("Do I have to tell FINTRAC if our outsourced compliance officer changes?", "If you're an MSB, yes. The compliance officer's contact details are part of your registration information, and PCMLTFA s. 11.13(1) requires you to notify FINTRAC of a change within 30 days after you become aware of it.")],
    sources=[("FINTRAC, Compliance program requirements video (mortgage sector)", COC_VIDEO),
             ("FINTRAC, Compliance program requirements", F_G4), ("FINTRAC, Compliance assessment manual", F_CAM),
             ("PCMLTFR, section 156", COC_S156), ("PCMLTFR, section 144", COC_S144), ("PCMLTFR, section 148", COC_S148),
             ("PCMLTFR, section 149", COC_S149), ("PCMLTFA, section 11.13", COC_S1113),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Registration Regulations", COC_REGREGS),
             ("FINTRAC, Money Services Business Registry", COC_MSBREG),
             ("FINTRAC, Conducting transactions with a money services business", COC_PUBLIC)],
    related=["outsourced-vs-in-house-compliance-officer.html", "msb-compliance-officer-requirements-canada.html", "fintrac-examination-preparation.html"],
)

# ------------------------------------------------------------------ rpaa-outsourcing-risk-management-psp.html (2026-11-19)
# Official sources for this guide (checked 19 November 2026). Justice Laws: Act current to 2026-10-29
# (last amended 2026-03-26); Regulations current to 2026-10-29 (last amended 2025-09-08).
ORO_ACT = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
ORO_REGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"
ORO_ORIR = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/operational-risk-and-incident-response.pdf"
ORO_FAQ = "https://www.bankofcanada.ca/2026/11/frequently-asked-questions-about-retail-payments-supervision/"

GUIDES["rpaa-outsourcing-risk-management-psp.html"] = dict(
    checked="19 November 2026",
    title="Outsource RPAA Compliance: What a PSP Keeps | AML Canada",
    modified="2026-12-10",
    desc="Can a PSP outsource RPAA risk management? What an outside risk officer can do, what the RPAA keeps with the PSP, and who may do the independent review.",
    crumb="Outsourcing RPAA risk management",
    h1="Outsourcing RPAA compliance: what a PSP can hand over and what it keeps",
    lede="A payment service provider can outsource RPAA compliance work, such as writing its risk management and incident response framework, assessing risks and drafting notices, to an outside risk officer or adviser. The PSP keeps the legal duty: approval by its senior officer and board, the notices and filings, the records and the oversight of anyone it hands work to.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    date="2026-11-19",
    takeaways=["Section 17(1) of the RPAA puts the risk management and incident response framework on the PSP, and section 87 makes it liable for violations by its third-party service providers, agents and mandataries.",
               "The senior officer and any board approve the framework under RPAR s. 5(6), and the PSP itself gives incident notices (RPAA s. 18) and submits the annual report (RPAA s. 21).",
               "If the framework gives a role to an outside party, RPAR s. 5(5) requires it to say how the PSP oversees that party.",
               "A PSP with an internal or external auditor needs an independent review under RPAR s. 10, done by someone with no role in the framework, so the adviser who maintains it can't do it."],
    sections=[
        ("answer", "Can a PSP outsource RPAA risk management?", f"""          <p>Yes. A payment service provider (PSP) can use outside people to write, run and challenge parts of its risk management and incident response framework. It can't hand over the legal duty. Section 17(1) of the <a href="{ORO_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA) requires the PSP itself to establish, implement and maintain the framework.</p>
          <p>The Bank of Canada's <a href="{ORO_ORIR}" rel="noopener">operational risk and incident response guideline</a> (October 2024) allows for outside help. Paragraph 4.1.1 counts people provided by a third party as part of a PSP's human resources. Paragraph 3.3 says an external party, such as a consultant, can be responsible for challenging and overseeing roles in the framework. The <a href="{ORO_REGS}" rel="noopener">Retail Payment Activities Regulations</a> (RPAR) let the framework draw on resources "whether from internal or external sources" (s. 5(1)(c)).</p>
          <p>The PSP stays answerable. The Bank's <a href="{ORO_FAQ}" rel="noopener">retail payments supervision FAQ</a> says every PSP subject to the RPAA is responsible for ensuring compliance with the Act and its regulations. Section 87 of the Act makes a PSP liable for violations committed by its employees, third-party service providers, agents and mandataries acting within their role. As of 19 November 2026, the Justice Laws texts of the Act and the regulations are current to 29 October 2026.</p>"""),
        ("keep", "What must stay with the PSP?", f"""          <p>Five duties stay with the PSP whoever does the drafting:</p>
          <ul>
            <li>Approval. Under RPAR s. 5(6), the senior officer approves the framework at least once a year and after each material change, and the board, if there is one, approves it at least once a year.</li>
            <li>Senior officer oversight. Unless the PSP is an individual, RPAR s. 5(1)(d)(ii) makes a senior officer responsible for overseeing compliance and material decisions on operational risks and incidents.</li>
            <li>Reports to the senior officer. Review findings (RPAR s. 8(4)), test records (s. 9(3)) and independent review gaps (s. 10(3)) go to the senior officer.</li>
            <li>Notices and filings. Section 18 of the Act requires the PSP to notify the Bank and each materially affected end user, PSP or designated clearing house without delay. Section 21 requires the PSP to submit the annual report.</li>
            <li>Records and access. RPAR s. 40 requires records sufficient to show compliance, kept until five years after they stop showing current compliance. Section 42 keeps records held by agents and third-party service providers accessible to the PSP, and section 17(3) of the Act requires the PSP to give the Bank the documents and data it asks for in an assessment.</li>
          </ul>
          <p>What each framework must contain is covered in our guide to <a href="rpaa-compliance-frameworks.html">RPAA compliance frameworks</a>.</p>"""),
        ("senior-officer", "Can an outside risk officer be the PSP's senior officer?", f"""          <p>Only if the person meets the definition in section 1 of the RPAR. A senior officer is a board member who is also a full-time employee; the CEO, COO, CFO, chief risk officer or another listed officer, or someone performing similar functions; or any other officer who reports directly to the board, CEO or COO.</p>
          <p>The Bank's FAQ says that, because of that last branch, a senior officer need not be a direct employee of the PSP, provided they report directly to the board, CEO or COO. The PSP should assess whether the person has the capabilities, including seniority and authority, to fulfil the role.</p>
          <p>Choosing the senior officer is the PSP's decision. Under our risk officer scope, the PSP's team approves the framework at board level.</p>
          <p>The 11 duties the RPAR gives the role are listed in our guide to the <a href="rpaa-senior-officer.html">RPAA senior officer</a>.</p>"""),
        ("oversight", "How must a PSP oversee an outside risk officer?", f"""          <p>If the framework gives any role or responsibility to a third party, RPAR s. 5(5) requires it to set out the systems, policies, procedures, processes, controls or other means the PSP uses to oversee how that party carries it out. Paragraph 3.13 of the guideline says this should include who conducts due diligence and who monitors delivery of the services and performance of the roles.</p>
          <p>Whether an outside adviser is also a third-party service provider under section 2 of the Act depends on the contract and the nature of the services, the Bank's FAQ says. Paragraph 12.1.2 of the guideline says each PSP must assess which of its providers are in scope. For those in scope, the yearly and pre-contract assessments in RPAR s. 5(3) apply.</p>
          <p>Paragraph 3.3 also asks PSPs to respect separation of duties where necessary and feasible, so that one individual doesn't control a process from start to end. Our scope splits the work this way: we design the framework, assess the risks, review and advise, and the PSP's team runs the operations.</p>"""),
        ("independent-review", "Who can carry out the independent review?", f"""          <p>The independent review must be done by a sufficiently skilled individual who has had no role in establishing, implementing or maintaining the framework. RPAR s. 10(1) requires a PSP with an internal or external auditor to have that person review the framework at least once every three years. The review covers whether each element meets section 5 and whether the PSP complies with sections 6 to 9.</p>
          <p>That rules out the outside risk officer who writes and maintains your framework. Paragraph 11.4 of the guideline says the reviewer may be a PSP employee or an external party, provided they meet those conditions. Under paragraph 11.2, a PSP "has an external auditor" when it regularly uses one for independent assurance; ad hoc use for specific testing or reviews doesn't count.</p>
          <p>The PSP must obtain a record of the reviewer's name, or the reviewing entity's name, with the date, scope, methodology and findings (RPAR s. 10(2)). It reports gaps, vulnerabilities and the measures taken to the senior officer (s. 10(3)). Under our scope, we prepare the framework documentation for the reviewer, and the PSP appoints the reviewer and acts on the findings.</p>"""),
        ("who-does-what", "How to outsource RPAA compliance: who does what", f"""          <p>AML Canada acts as a fractional, part-time RPAA risk officer for PSPs in Canada. We design the framework, assess the risks, review and advise, and the PSP's team runs the operations and handles all administration. The table shows the split across eight areas, with the rule in each area that stays with the PSP.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Area</th><th scope="col">Outside risk officer (us)</th><th scope="col">PSP's team</th><th scope="col">Rule that stays with the PSP</th></tr></thead>
            <tbody>
              <tr><th scope="row">Risk framework</th><td>Write and maintain the risk management and incident response framework, and update it when the business or the rules change</td><td>Approve the framework at board level and follow it in day-to-day operations</td><td>Approval by the senior officer and any board, RPAR s. 5(6)</td></tr>
              <tr><th scope="row">Risk assessment</th><td>Identify and assess operational risks, set the risk register methodology and review the register</td><td>Keep the register current, assign risk owners and carry out mitigation actions</td><td>Yearly review with findings to the senior officer, RPAR s. 8</td></tr>
              <tr><th scope="row">Safeguarding of funds</th><td>Document the safeguarding arrangement and review reconciliations for exceptions</td><td>Run daily reconciliations, manage the safeguarding account and keep the records</td><td>Holding end-user funds by a permitted method, RPAA s. 20(1); safeguarding framework, RPAR s. 15</td></tr>
              <tr><th scope="row">Incident response</th><td>Assess escalated incidents, advise on the response and draft Bank of Canada and end-user notices</td><td>Detect and log incidents, escalate them to us, fix the issue and send the notices</td><td>Notice without delay, RPAA s. 18</td></tr>
              <tr><th scope="row">Third-party risk</th><td>Set the due diligence standard and assess the risk of each agent, mandatary and provider</td><td>Collect vendor documents, manage contracts and keep the vendor list current</td><td>Assessments, RPAR s. 5(3) and (4); liability for their violations, RPAA s. 87</td></tr>
              <tr><th scope="row">Business continuity</th><td>Review continuity and recovery plans and advise on test scenarios</td><td>Write the technical recovery procedures, run the tests and record the results</td><td>Test records to the senior officer, RPAR s. 9</td></tr>
              <tr><th scope="row">Reporting</th><td>Prepare risk reports for the board and draft the annual report and significant change notices</td><td>Supply the data, hold board meetings and file with the Bank of Canada</td><td>Annual report, RPAA s. 21; significant change notice, RPAA s. 22</td></tr>
              <tr><th scope="row">Independent review</th><td>Prepare framework documentation for the reviewer</td><td>Appoint the independent reviewer and act on the findings</td><td>Reviewer with no role in the framework, RPAR s. 10</td></tr>
            </tbody>
          </table></div>
          <p>Administrative work is not included: data entry, filing and record keeping, scheduling and minuting meetings, chasing vendors or staff for documents, submitting filings on portals, and building or configuring systems. Those tasks stay with the PSP's team.</p>
          <p>Our guides cover the detail behind several rows: <a href="rpaa-incident-reporting.html">incident notices</a>, <a href="rpaa-safeguarding-end-user-funds.html">safeguarding end-user funds</a>, <a href="rpaa-business-continuity-testing.html">continuity testing</a> and the <a href="rpaa-annual-report.html">annual report</a>.</p>"""),
        ("before-you-sign", "What to settle before you outsource", f"""          <p>Write the outside role into the framework itself, because RPAR s. 5(1)(d) requires the framework to allocate roles and responsibilities. Before the engagement starts, check that:</p>
          <ul>
            <li>the framework names the outside risk officer's role and the means of overseeing it (RPAR s. 5(5));</li>
            <li>you have named a senior officer who meets the section 1 definition and has the seniority and authority the Bank's FAQ describes;</li>
            <li>you have assessed whether the adviser is a third-party service provider and, if so, covered it in your section 5(3) assessments;</li>
            <li>the records the adviser works on stay accessible to you and are kept for the period in RPAR s. 40;</li>
            <li>someone inside the PSP gives the notices and files the reports, since the Act puts those duties on the PSP;</li>
            <li>if you have an internal or external auditor, the independent reviewer is someone other than the adviser who maintains the framework.</li>
          </ul>
          <p>Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> (US$3,500) writes the framework documents, and our risk officer service then maintains and reviews them with your team.</p>"""),
    ],
    faqs=[("Can a PSP outsource risk management under the RPAA?", "It can outsource the work, and the Bank's guideline counts people provided by a third party as part of a PSP's human resources. The legal duties stay with the PSP: section 17(1) of the RPAA requires it to maintain the framework, and section 87 makes it liable for violations by its third-party service providers, agents and mandataries."),
          ("Can an outside consultant be the PSP's senior officer?", "Only if they meet the definition in section 1 of the RPAR. The Bank's FAQ says a senior officer need not be a direct employee if they report directly to the board, CEO or COO, and the PSP should assess their seniority and authority."),
          ("Can the adviser who wrote our framework do the independent review?", "No. RPAR s. 10(1) requires a sufficiently skilled individual who has had no role in establishing, implementing or maintaining the framework. The review is required at least every three years for PSPs with an internal or external auditor."),
          ("Is an outside risk officer a third-party service provider?", "It depends on the contract and the services. The RPAA defines a third-party service provider as one that provides a service related to a payment function under a contract. Either way, RPAR s. 5(5) requires the framework to set out how the PSP oversees any third party given a role in it."),
          ("Who files incident notices and the annual report if risk work is outsourced?", "The PSP. Section 18 of the RPAA requires the PSP to give incident notices and section 21 requires it to submit the annual report. Under our scope, we draft the notices and the annual report, and the PSP's team sends and files them.")],
    sources=[("Retail Payment Activities Act", ORO_ACT), ("Retail Payment Activities Regulations", ORO_REGS),
             ("Bank of Canada, Operational risk and incident response guideline", ORO_ORIR),
             ("Bank of Canada, Retail payments supervision FAQ", ORO_FAQ)],
    related=["rpaa-compliance-frameworks.html", "rpaa-incident-reporting.html", "rpaa-safeguarding-end-user-funds.html"],
)

# ------------------------------------------------------------------ rpaa-business-continuity-testing.html (2026-11-19)
# Official sources read 19 November 2026. Justice Laws: Act current to 2026-10-29 (last amended 2026-03-26);
# Regulations current to 2026-10-29 (last amended 2025-09-08). Bank of Canada guideline PDF dated October 2024.
BCT_ACT = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/page-2.html"
BCT_REGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"
BCT_ORIR = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/operational-risk-and-incident-response.pdf"
BCT_CYBER = "https://www.cyber.gc.ca/en/guidance/developing-your-business-continuity-plan-itsap10005"
BCT_OSC = ("https://www.osc.ca/en/securities-law/instruments-rules-policies/1/11-764/"
           "osc-staff-notice-11-764-business-continuity-planning-industry-testing-exercise")

GUIDES["rpaa-business-continuity-testing.html"] = dict(
    checked="19 November 2026",
    title="RPAA Business Continuity Plan and Testing for PSPs | AML Canada",
    desc="What an RPAA business continuity plan must cover, the recovery targets the Bank of Canada recommends, how and how often to test it, and what records to keep.",
    crumb="RPAA continuity and testing",
    h1="RPAA business continuity plan: recovery and testing for PSPs",
    lede="An RPAA business continuity plan is the recovery part of the risk management and incident response framework every payment service provider must keep. The regulations require a response and recovery plan, measurable reliability targets and a testing methodology with a record of each test. This guide covers what the plan contains, how and how often to test it, and what to keep.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    date="2026-11-19",
    takeaways=["Continuity and recovery sit inside the risk management and incident response framework under RPAA s. 17(1) and RPAR s. 5.",
               "RPAR s. 9 sets no fixed test frequency: your methodology sets it, and you must test before any material change.",
               "Each test needs a record of its date, methodology, results and actions, sent to the senior officer if there is one.",
               "Tests must take into account your reliance on third-party service providers."],
    sections=[
        ("answer", "What must an RPAA business continuity plan cover?", f"""          <p>The <a href="{BCT_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA) has no stand-alone business continuity rule. Continuity and recovery sit inside the risk management and incident response framework that section 17(1) requires of every payment service provider (PSP). Section 5 of the <a href="{BCT_REGS}" rel="noopener">Retail Payment Activities Regulations</a> (RPAR) sets out the contents.</p>
          <p>The continuity parts are:</p>
          <ul>
            <li>an objective of performing retail payment activities without reduction, deterioration or breakdown, including keeping systems and data available (s. 5(1)(a)(i));</li>
            <li>measurable reliability targets and indicators (s. 5(1)(b));</li>
            <li>business continuity and resilience risks and their causes (s. 5(1)(f)(i));</li>
            <li>a response and recovery plan that covers incidents involving agents, mandataries or third-party service providers (s. 5(1)(i));</li>
            <li>manual processes or alternate solutions if primary systems fail, and how quickly they start (s. 5(1)(i)(ii));</li>
            <li>how you will confirm the status of all transactions, recover lost or corrupted data and correct integrity issues (s. 5(1)(i)(vii)).</li>
          </ul>
          <p>Section 5(2) requires all of it to be proportionate to the impact a breakdown could have on end users and other PSPs. Our guide to <a href="rpaa-compliance-frameworks.html">RPAA compliance frameworks</a> covers the rest of the framework, and our guide to <a href="rpaa-incident-reporting.html">RPAA incident reporting</a> covers notices to the Bank.</p>"""),
        ("recovery", "What recovery objectives does the Bank of Canada recommend?", f"""          <p>Paragraph 2.7 of the Bank's <a href="{BCT_ORIR}" rel="noopener">Operational risk and incident response guideline</a> (October 2024) recommends that more ubiquitous or interconnected PSPs set, at a minimum, system availability targets, recovery time objectives, maximum tolerable downtimes and recovery point objectives. Every PSP still needs measurable reliability targets under RPAR s. 5(1)(b).</p>
          <p>Appendix B defines them:</p>
          <ul>
            <li>A system availability target is the percentage of time a system or service should be fully available.</li>
            <li>A recovery time objective is the maximum time, set by the PSP, within which a disrupted system or service should resume.</li>
            <li>A maximum tolerable downtime is the recovery time objective plus the work recovery time needed to verify data and bring it up to date.</li>
            <li>A recovery point objective is the maximum data loss, measured in time, you will accept.</li>
          </ul>"""),
        ("what", "What is business continuity testing?", f"""          <p>Under RPAR s. 9(1), business continuity testing is part of a testing methodology every PSP must establish and implement. Its purpose is to find gaps in the effectiveness of, and vulnerabilities in, the systems, policies, procedures, processes and controls in its risk management and incident response framework.</p>
          <p>The methodology must be proportionate (s. 9(1)(a)) and cover high-likelihood and high-impact risks (s. 9(1)(b)). Its tests must involve internal stakeholders, including agents, mandataries and decision-makers, and take into account reliance on third-party service providers (s. 9(1)(c)). It must set the frequency and scope of testing (s. 9(1)(d)) and test before any material change (s. 9(1)(e)).</p>
          <p>Paragraph 10.7 of the guideline expects three categories of test: verifying and validating controls, scenario-based testing, and testing of changes.</p>"""),
        ("how", "How do you test a business continuity plan?", f"""          <p>You test a business continuity plan by running exercises on scenarios drawn from your own identified risks, then checking whether people, backups and workarounds perform as written. Appendix G of the Bank's guideline lists methods: documentation review, interviews, sample-based testing, desktop reviews, tabletop exercises, walk-throughs and simulations.</p>
          <p>Appendix G says incident response plan tests should cover:</p>
          <ul>
            <li>escalation channels and decision-making arrangements;</li>
            <li>whether staff can follow the plan and return to normal operations;</li>
            <li>whether backups work and backed-up data can be reliably retrieved;</li>
            <li>any manual workarounds or alternative processing the plan relies on.</li>
          </ul>
          <p>Scenarios should be based on known operational risks, change as operations develop, and come with a documented rationale, according to Appendix G. The Canadian Centre for Cyber Security's <a href="{BCT_CYBER}" rel="noopener">ITSAP.10.005</a> is general guidance and not an RPAA requirement. It names seminars, tabletop exercises and live simulations as ways to test a plan.</p>"""),
        ("frequency", "How often should a business continuity plan be tested?", f"""          <p>As of 19 November 2026, the RPAR sets no fixed number of tests per year. Section 9(1)(d) makes your own testing methodology set the frequency and scope of testing. Section 9(1)(e) adds a test before you adopt any material change to the framework's systems, policies, procedures, processes or controls, or to operations that affect them.</p>
          <p>Paragraph 10.4 of the guideline asks for a risk-based approach that tests more important systems more often and in more depth. Section 8(1) of the RPAR requires a framework review at least once a year, so an exercise before each review gives it current results.</p>
          <p>Securities regulators set yearly cycles for some of their own sectors. The OSC's <a href="{BCT_OSC}" rel="noopener">Staff Notice 11-764</a> (2011) notes that National Instrument 21-101 requires marketplaces to test their plans at least annually. That rule does not apply to PSPs.</p>"""),
        ("records", "What to record and how results feed the framework review", f"""          <p>RPAR s. 9(2) requires a record of each test showing its date, methodology, results and the measures taken or planned in response. Section 9(3) requires the record to go to the senior officer, if you have one. Paragraph 10.20 of the guideline adds the scope tested and your reasons for leaving any gap unremedied.</p>
          <p>Section 8(2)(b) requires the framework review to evaluate how well you met your objectives against your targets and indicators. Appendix F of the guideline lists lessons learned from testing, and the status of resulting actions, among the review's sources. Section 40 requires records to be kept until five years after they stop showing current compliance.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Requirement</th><th scope="col">Source</th><th scope="col">Evidence to keep</th></tr></thead>
            <tbody>
              <tr><th scope="row">Reliability targets</th><td>RPAR s. 5(1)(b); guideline Appendix B</td><td>Recovery time and recovery point objectives per critical system</td></tr>
              <tr><th scope="row">Manual workarounds</th><td>RPAR s. 5(1)(i)(ii)</td><td>Procedures with expected activation times</td></tr>
              <tr><th scope="row">Written methodology</th><td>RPAR s. 9(1)(d)</td><td>Approved methodology and test calendar</td></tr>
              <tr><th scope="row">Scenarios</th><td>RPAR s. 9(1)(b); guideline Appendix G</td><td>Scenario list with reasons</td></tr>
              <tr><th scope="row">Stakeholders and providers</th><td>RPAR s. 9(1)(c)</td><td>Participants and provider assumptions tested</td></tr>
              <tr><th scope="row">Backups</th><td>Guideline Appendix G</td><td>Restore test results</td></tr>
              <tr><th scope="row">Pre-change test</th><td>RPAR s. 9(1)(e)</td><td>Test record and fix-first decision</td></tr>
              <tr><th scope="row">Test record to senior officer</th><td>RPAR s. 9(2) and (3)</td><td>Record and sign-off</td></tr>
              <tr><th scope="row">Results in the review</th><td>RPAR s. 8; guideline Appendix F</td><td>Review record citing test results</td></tr>
            </tbody>
          </table></div>"""),
        ("third-parties", "How do third-party providers fit into a continuity plan?", f"""          <p>RPAR s. 5(1)(i)(i) requires your response and recovery plan to take into account each third-party service provider's incident response procedures and the need to coordinate with them. Section 9(1)(c)(ii) requires tests that take into account your reliance on those providers.</p>
          <ul>
            <li>Paragraph 10.14 of the guideline suggests testing assumptions about whether a provider's services will be available.</li>
            <li>Appendix H lists a provider's business continuity and disaster recovery arrangements, and its testing of them, among the practices to assess.</li>
            <li>Paragraph 12.26 lists adding a provider's services to your testing methodology as a compensating control.</li>
          </ul>
          <p>Paragraph 10.6 lets you use testing done for other purposes if it meets the objectives of section 9. What you can hand to a provider is covered in our guide to <a href="rpaa-outsourcing-risk-management-psp.html">RPAA outsourcing risk management</a>.</p>"""),
        ("who", "Who does what when we act as your risk officer", f"""          <p>When we act as a PSP's part-time risk officer under the RPAA, we review its continuity and recovery plans and advise on test scenarios. The PSP's own team writes the technical recovery procedures, runs the tests and records the results.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Area</th><th scope="col">Us</th><th scope="col">PSP's team</th></tr></thead>
            <tbody>
              <tr><th scope="row">Business continuity</th><td>Review continuity and recovery plans and advise on test scenarios.</td><td>Write the technical recovery procedures, run the tests and record the results.</td></tr>
              <tr><th scope="row">Independent review</th><td>Prepare framework documentation for the reviewer.</td><td>Appoint the independent reviewer and act on the findings.</td></tr>
            </tbody>
          </table></div>
          <p>Administrative work, such as scheduling meetings or chasing vendors for documents, is not included. Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> page describes the frameworks we write.</p>"""),
    ],
    faqs=[("Does the RPAA require a business continuity plan by that name?", "No. RPAR s. 5 requires a response and recovery plan, reliability targets and the identification of business continuity and resilience risks inside the risk management and incident response framework."),
          ("Does a PSP have to test its plan every year?", "The RPAR sets no fixed frequency. Your testing methodology sets it under s. 9(1)(d), and s. 9(1)(e) requires a test before any material change."),
          ("Who has to see the test results?", "RPAR s. 9(3) requires the record of each test to go to the senior officer, if the PSP has one."),
          ("Can testing done for another purpose count?", "Yes, if it meets the objectives of section 9, according to paragraph 10.6 of the Bank's guideline. If its scope falls short, run additional tests."),
          ("Are Cyber Centre or OSC documents binding on PSPs?", "No. The binding rules are the RPAA and the RPAR. The Bank of Canada's guideline sets out its supervisory expectations for meeting them.")],
    sources=[("Retail Payment Activities Act, ss. 17 to 19", BCT_ACT),
             ("Retail Payment Activities Regulations (SOR/2023-229)", BCT_REGS),
             ("Bank of Canada, Operational risk and incident response guideline (October 2024)", BCT_ORIR),
             ("Canadian Centre for Cyber Security, Developing your business continuity plan (ITSAP.10.005)", BCT_CYBER),
             ("Ontario Securities Commission, Staff Notice 11-764", BCT_OSC)],
    related=["rpaa-compliance-frameworks.html", "rpaa-incident-reporting.html", "psp-insolvency-end-user-funds-canada.html"],
)

# 2026-11-19 additions to existing guides (seo-run/pages/_refresh, fact checked)
# Additions to three existing guides (drafted 19 November 2026). Exec in the guides_v3 namespace:
# uses its constants B_SG, B_SG_FAQ, L_RPAR, F_G4, L_PCMLTFR. Sources checked 19 November 2026.

# 1. rpaa-safeguarding-end-user-funds.html
SAFEGUARD_SECTION = ("reconcile", "How should a PSP reconcile safeguarded funds?", f"""          <p>Reconciling safeguarded funds means comparing the end-user funds your ledger says you hold with the funds in your safeguarding account or the insurance or guarantee cover. The Bank's <a href="{B_SG}" rel="noopener">safeguarding guideline</a> treats it as a shortfall when the safeguarded or covered amount is less than the funds held, and says a PSP should take daily measures to find one as a best practice.</p>
          <h3>What the ledger must show</h3>
          <ul>
            <li>Under paragraph 15(2)(b) of the <a href="{L_RPAR}" rel="noopener">Retail Payment Activities Regulations</a> (RPAR), the ledger sets out each end user's name and contact information and the amount held for each at the end of each day.</li>
            <li>Paragraph 3.9 says you must update it each day, and as a best practice in real time.</li>
            <li>Paragraph 3.7.1 says it must record three totals: funds held, funds safeguarded and funds still to be safeguarded.</li>
            <li>Under paragraphs 2.7 and 4.8, funds not placed on receipt due to unavoidable processing constraints are recorded as yet to be placed, and count as a shortfall.</li>
            <li>Under paragraph 2.9, if end users expect their funds to be in trust, a delay leaving them outside the trust account may breach your duties as trustee.</li>
          </ul>
          <p>If you use insurance or a guarantee, the Bank's <a href="{B_SG_FAQ}" rel="noopener">FAQ</a> says your coverage valuation should account for daily changes in held funds, and you should monitor it on an ongoing basis. RPAR section 40 requires records showing your compliance, kept until five years after they stop demonstrating your current compliance.</p>
          <h3>Who does what</h3>
          <p>When we act as a PSP's risk officer:</p>
          <ul>
            <li>The PSP's team runs daily reconciliations, manages the safeguarding account and keeps the records.</li>
            <li>We document the safeguarding arrangement and review the reconciliations for exceptions.</li>
          </ul>
          <p>RPAR subsection 17(1) bars anyone who identified shortfalls from the three-year independent review, so the PSP appoints someone else.</p>""")
SAFEGUARD_AFTER = "shortfalls"
SAFEGUARD_SOURCES = []  # guideline, FAQ and RPAR are already listed on the page

# 2. outsourced-vs-in-house-compliance-officer.html
INHOUSE_SECTION = ("trade-offs", "What are the benefits and trade-offs of outsourcing?", f"""          <p>Outsourcing the compliance officer role gives you someone who already files FINTRAC reports and reviews onboarding files, hours that grow with your workload, and a second-line reviewer above your operations team. The trade-offs are that monitoring becomes shared work, your business keeps its obligations, and your team still builds the systems.</p>
          <h3>Benefits</h3>
          <ul>
            <li>An outsourced officer brings experience of preparing and filing reports such as STRs, LCTRs, LVCTRs and EFTRs, and of reviewing escalated client files.</li>
            <li>With us, each escalated file gets a customer risk assessment under your compliance framework and a decision to approve, reject or request more information.</li>
            <li>You can start with a small number of hours and add more as volumes grow.</li>
            <li>Your operations team stays the first line. It escalates files and transactions through a shared channel and handles customer contact, and the officer makes the compliance decision.</li>
          </ul>
          <h3>Trade-offs</h3>
          <ul>
            <li>Monitoring is shared. A part-time officer isn't watching your platforms full time, so your team runs day-to-day monitoring and brings the officer anything that needs a compliance decision.</li>
            <li>The officer documents the requirements and advises on them. Following that advice in practice is your business's responsibility.</li>
            <li>With us, integration is out of scope. The officer advises on onboarding controls and monitoring rules, and your team or providers build and connect the systems.</li>
            <li>The effectiveness review is best done by someone else. <a href="{F_G4}" rel="noopener">FINTRAC's guidance</a> says that as a best practice the review shouldn't be done by someone directly involved in your compliance program activities, so an outsourced officer prepares the records for it and you appoint an independent reviewer.</li>
          </ul>""")
INHOUSE_AFTER = "compare"
INHOUSE_SOURCES = []  # FINTRAC compliance program guidance (F_G4) is already listed

# 3. fintrac-effectiveness-review-checklist.html
EFFREVIEW_FAQ = ("Can our compliance officer do the two-year effectiveness review?",
                 "It's best avoided. PCMLTFR s. 156(3) says an internal or external auditor carries out the review, or the business itself if it has no auditor. FINTRAC's guidance says the compliance officer is responsible for implementing every element of the program, and that as a best practice the review shouldn't be done by someone directly involved in compliance program activities. A reviewer outside the officer's work meets that best practice.")
EFFREVIEW_SOURCES = [("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations", L_PCMLTFR)]

def _add_section(slug, after, section, sources):
    secs = GUIDES[slug]["sections"]
    secs.insert([sid for sid, *_ in secs].index(after) + 1, section)
    GUIDES[slug]["sources"] = list(GUIDES[slug]["sources"]) + list(sources)
    GUIDES[slug]["modified"] = "2026-11-19"


_add_section("rpaa-safeguarding-end-user-funds.html", SAFEGUARD_AFTER, SAFEGUARD_SECTION, SAFEGUARD_SOURCES)
_add_section("outsourced-vs-in-house-compliance-officer.html", INHOUSE_AFTER, INHOUSE_SECTION, INHOUSE_SOURCES)
GUIDES["fintrac-effectiveness-review-checklist.html"]["faqs"] = list(GUIDES["fintrac-effectiveness-review-checklist.html"]["faqs"]) + [EFFREVIEW_FAQ]
GUIDES["fintrac-effectiveness-review-checklist.html"]["sources"] = list(GUIDES["fintrac-effectiveness-review-checklist.html"]["sources"]) + list(EFFREVIEW_SOURCES)
GUIDES["fintrac-effectiveness-review-checklist.html"]["modified"] = "2026-11-23"


# --- 2026-11-25: msb-bank-account-canada (notes: seo-run/notes-msb-banking.md). Official sources checked 25 November 2026.
BK_A5 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-5.html"
BK_A931 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-9.31.html"
BK_A96 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-9.6.html"
BK_R41 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-4.1.html"
BK_R86 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-86.html"
BK_R1231 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-123.1.html"
BK_R138 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-138.html"
BK_R145 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-145.html"
BK_R156 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-156.html"
BK_R157 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/section-157.html"
BK_RPAA20 = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/section-20.html"
BK_RPAA23 = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/section-23.html"
BK_BRR = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/brr-eng"
BK_OMR = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/omr-eng"

GUIDES["msb-bank-account-canada.html"] = dict(
    checked="25 November 2026",
    title="MSB Bank Account in Canada: What Banks Check | AML Canada",
    desc="What a bank must check when it opens an MSB bank account in Canada, the readiness file to prepare, and why banks review MSB accounts after opening.",
    crumb="MSB bank account",
    h1="MSB bank account in Canada: what a bank must check and what to have ready",
    lede="An MSB bank account in Canada depends on the bank's own legal duties: under the PCMLTFA, a bank must verify your business and the people who give instructions on the account, collect your ownership information and take reasonable measures to confirm it, record why you want the account, assess your risk and keep monitoring you. FINTRAC registration doesn't guarantee an account, and each bank makes its own decision. Below are the rules behind the bank's questions, as of 25 November 2026, and a checklist of what to have ready.",
    label="Guide · Banking",
    service="compliance-programs.html",
    also=["msb-registration.html"],
    date="2026-11-25",
    takeaways=["FINTRAC registration doesn't guarantee a bank account. FINTRAC says registration doesn't mean it endorses or licenses the business.",
               "A bank opening an account for an MSB must verify the corporation and its signing authorities (PCMLTFR s. 86), collect ownership information at the 25% level (s. 138) and record the purpose of the relationship (s. 145).",
               "PCMLTFA s. 9.31 bars a bank from opening or maintaining an account for a foreign MSB that isn't registered with FINTRAC.",
               "Ongoing monitoring under PCMLTFR s. 123.1 continues after opening, so changes in your activity, ownership or registration can lead the bank to review the account."],
    sections=[
        ("list", "Is there a list of MSB-friendly banks in Canada?", f"""          <p>We don't publish a list of MSB-friendly banks, and we can't tell you which bank will open an account for your business. Each bank decides on the basis of its own risk assessment, which the PCMLTFA requires it to carry out and apply to its clients.</p>
          <p>FINTRAC registration doesn't settle the question. FINTRAC's <a href="{F_MSB_REGISTRY}" rel="noopener">MSB registry page</a> says registration "does not indicate that FINTRAC endorses or licenses the business". It shows only that the business met the legal requirements to register. Registration doesn't come with a bank account and doesn't guarantee one, as our guide to <a href="buy-or-register-msb-canada.html">buying or registering an MSB</a> also explains. The duties the law places on the bank are public, and they explain where its questions come from.</p>"""),
        ("bank-duties", "What must a bank check when it opens an MSB bank account in Canada?", f"""          <p>When it opens an account for a corporation, a bank must verify the corporation's identity and the identity of each person authorized to give instructions on the account, before the first transaction other than the initial deposit (PCMLTFR ss. 105(7)(b) and 109(4)(c)). It must also collect beneficial ownership information and record the purpose and intended nature of the relationship. It then rates the client's risk and applies enhanced measures if that risk is high.</p>
          <ul>
            <li>Banks, authorized foreign banks, credit unions, caisses populaires and trust and loan companies are covered by <a href="{BK_A5}" rel="noopener">PCMLTFA s. 5</a>. The Regulations call them financial entities.</li>
            <li><a href="{BK_R86}" rel="noopener">PCMLTFR s. 86</a> requires a financial entity to verify the identity of a corporation it opens an account for (s. 86(b)) and of any person, other than the account holder, who is authorized to give instructions on the account (s. 86(a)(ii)).</li>
            <li><a href="{BK_R138}" rel="noopener">Section 138(1)</a> requires the names of all directors, the names and addresses of everyone who owns or controls 25% or more of the shares, and information establishing the corporation's ownership, control and structure.</li>
            <li>Opening an account is the point at which a bank enters a business relationship with the client (<a href="{BK_R41}" rel="noopener">s. 4.1(a)</a>). <a href="{BK_R145}" rel="noopener">Section 145</a> then requires a record of the relationship's purpose and intended nature. FINTRAC's <a href="{BK_BRR}" rel="noopener">business relationship guidance</a> says that, as a best practice, the record should help the bank anticipate the types of transactions the client may conduct.</li>
            <li>Under <a href="{BK_A96}" rel="noopener">PCMLTFA s. 9.6(2)</a> and <a href="{BK_R156}" rel="noopener">PCMLTFR s. 156(1)(c)</a>, the bank's risk assessment considers its clients and business relationships, its products, services and delivery channels, and the geographic location of its activities.</li>
            <li>If the bank considers the risk high, s. 9.6(3) and <a href="{BK_R157}" rel="noopener">s. 157</a> require enhanced measures to verify identity, keep client and ownership information up to date, and monitor the relationship at a frequency that matches the risk.</li>
          </ul>"""),
        ("registration", "Does the bank have to confirm your FINTRAC registration?", f"""          <p>For a foreign MSB, yes. Under <a href="{BK_A931}" rel="noopener">PCMLTFA s. 9.31(1)</a>, a bank or other entity covered by the section shall not "open or maintain an account for" a foreign MSB, or have a correspondent banking relationship with one, unless it is registered with FINTRAC. FINTRAC's <a href="{F_REG}" rel="noopener">registration page</a> notes that financial entities such as banks may ask you whether you're registered.</p>
          <p>Section 9.31 names foreign MSBs, meaning businesses with no place of business in Canada that direct and provide money services to clients here (s. 5(h.1)). An MSB with a place of business in Canada isn't named in it, but a bank can still look the business up in the public <a href="{F_MSB_REGISTRY}" rel="noopener">Money Services Business Registry</a>. FINTRAC updates the registry monthly and says it's important to verify the name, number and status listed there.</p>
          <p>Check your entry before you approach a bank. The registry shows your legal and operating names, address, website, services offered, status and expiry date. A business that applied to renew before its expiry date remains Registered until FINTRAC processes the renewal. Our guide shows <a href="check-fintrac-msb-registration.html">how to check FINTRAC MSB registration</a>, and our <a href="msb-registration.html">MSB registration</a> service prepares the application.</p>"""),
        ("risk", "Why might a bank rate an MSB as higher risk?", f"""          <p>A bank rates each client under its own risk assessment. FINTRAC's <a href="{F_RBA}" rel="noopener">risk assessment guidance</a> includes, among its examples of higher risk, several features that can describe an MSB. A high rating brings the enhanced measures in PCMLTFR s. 157, so an MSB can expect more questions at opening and later on.</p>
          <ul>
            <li>International electronic funds transfers and international correspondent banking services are among the potentially higher risk services the guidance names.</li>
            <li>The guidance says a client that is a reporting entity under the PCMLTFA and is not otherwise regulated may present higher risks.</li>
            <li>A business structure that seems unusually or unnecessarily complex may indicate that a client is trying to hide transactions.</li>
            <li>Account activity that doesn't match the client profile may indicate higher risk, and so may transactions involving third parties when the link to the client isn't obvious.</li>
          </ul>
          <p>The guidance gives these as indicators to weigh in an assessment. In our view, a clear readiness file helps the bank document how each one applies to you. Our guide to <a href="fintrac-risk-assessment-msb.html">FINTRAC risk assessment for MSBs</a> covers your side of the same exercise.</p>"""),
        ("checklist", "MSB bank readiness checklist", f"""          <p>An MSB should have each item below ready before it approaches a bank. The third column gives the rule or source behind the question. Rows marked as practical are our advice, because no section names that exact document.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Item</th><th scope="col">What to have ready</th><th scope="col">Rule or source</th></tr></thead>
            <tbody>
              <tr><th scope="row">FINTRAC registration</th><td>Your registration number and a registry entry whose names, address, services and expiry date match what you tell the bank</td><td>PCMLTFA s. 9.31 for foreign MSBs; FINTRAC's MSB registry</td></tr>
              <tr><th scope="row">Corporate records</th><td>A certificate of incorporation or another current record showing the name, address and directors. FINTRAC asks for the same records at registration</td><td>PCMLTFR s. 86(b)</td></tr>
              <tr><th scope="row">Signing authorities</th><td>Identification for each person who will give instructions on the account</td><td>PCMLTFR s. 86(a)(ii)</td></tr>
              <tr><th scope="row">Ownership chart</th><td>All directors, everyone owning or controlling 25% or more, and the ownership, control and structure, consistent with what FINTRAC has on file</td><td>PCMLTFR s. 138(1)</td></tr>
              <tr><th scope="row">Business description and expected activity</th><td>Services, expected volumes and values, the countries you send to and receive from, and your client types. Use the same annual estimates per service that you gave FINTRAC at registration</td><td>PCMLTFR ss. 145 and 156(1)(c); FINTRAC business relationship guidance (best practice)</td></tr>
              <tr><th scope="row">Source of funds</th><td>Where the opening capital and operating float come from</td><td>Practical: supports the purpose record and the bank's risk rating</td></tr>
              <tr><th scope="row">Compliance program</th><td>Your named compliance officer, written policies and procedures approved by a senior officer, the documented risk assessment, the written training program and its plan, and the effectiveness review plan</td><td>PCMLTFA s. 9.6(1) and (1.1); PCMLTFR s. 156(1)</td></tr>
              <tr><th scope="row">Effectiveness review</th><td>The latest two-year review and the report to a senior officer. A new MSB shows its review plan instead</td><td>PCMLTFR s. 156(1)(f), (3) and (4)</td></tr>
              <tr><th scope="row">Agents and mandataries</th><td>A list of agents and how you train them</td><td>FINTRAC registration asks for every agent; PCMLTFR s. 156(1)(d)</td></tr>
              <tr><th scope="row">Virtual currency</th><td>Travel rule policies and procedures, including when you allow, suspend or reject a transfer that arrives without the required information</td><td>FINTRAC travel rule guidance</td></tr>
              <tr><th scope="row">Quebec licence</th><td>Your Revenu Québec licence, if you operate a money-services business there</td><td>Quebec Money-Services Businesses Act</td></tr>
              <tr><th scope="row">Bank of Canada registration</th><td>PSP registration if you perform retail payment activities, and your safeguarding arrangement if you hold end-user funds</td><td>RPAA ss. 20 and 23</td></tr>
            </tbody>
          </table></div>
          <p>Section 9.6(1.1) of the Act requires the program to be reasonably designed, risk-based and effective, and s. 156(3) of the Regulations requires the effectiveness review every two years. See our guides to <a href="fintrac-compliance-program-requirements.html">compliance program requirements</a> and the <a href="fintrac-effectiveness-review-checklist.html">effectiveness review</a>.</p>"""),
        ("after-opening", "Why can an MSB bank account be closed after it opens?", f"""          <p>A bank's checks continue after the account opens. <a href="{BK_R1231}" rel="noopener">PCMLTFR s. 123.1</a> requires it to monitor each business relationship periodically, based on its risk assessment. The purpose is to detect reportable transactions, keep identification, ownership and purpose information up to date, reassess the client's risk and check that activity is consistent with what it knows. A change in your activity, ownership or registration can therefore lead the bank to review the account.</p>
          <ul>
            <li>FINTRAC's <a href="{BK_OMR}" rel="noopener">ongoing monitoring guidance</a> says the frequency depends on the client's risk level. Its examples for high-risk clients include setting limits on accounts or transactions that trigger a mandatory review.</li>
            <li>A new corridor or service can make your activity inconsistent with the purpose and expected transactions on the bank's file, which is what s. 123.1(d) asks the bank to check. In our view, tell the bank before you launch it.</li>
            <li>Section 138(2) requires the bank to take reasonable measures to confirm beneficial ownership information during ongoing monitoring, and a change of control changes that information. If you're buying an MSB, read <a href="fintrac-msb-change-of-ownership.html">FINTRAC MSB change of ownership</a> and <a href="buying-an-msb-canada.html">buying an MSB in Canada</a>, and check with the bank whether existing accounts continue after the change.</li>
            <li>FINTRAC must be told of changes to your registration information within 30 days, and registration is valid for two years, according to its <a href="{F_UPD}" rel="noopener">update and renewal page</a>. For a foreign MSB, s. 9.31 bars a bank from maintaining an account for a business that isn't registered, so an expired or revoked registration affects the account directly. See <a href="msb-registration-renewal-canada.html">MSB registration renewal</a>.</li>
          </ul>"""),
        ("other-regimes", "What else will a bank ask a crypto MSB, a PSP or a Quebec MSB?", f"""          <p>Dealing in virtual currencies is an MSB service under PCMLTFA s. 5(h)(iv), so a crypto MSB goes through the same bank checks and can expect questions about virtual currency rules. Payment service providers and MSBs operating in Quebec also hold a separate registration or licence that a bank may ask to see.</p>
          <ul>
            <li>Under FINTRAC's <a href="{F_TRAVEL}" rel="noopener">travel rule guidance</a>, an MSB must include originator and beneficiary information when it sends a virtual currency transfer and take reasonable measures to ensure it's included when it receives one. See our <a href="crypto-registration-canada.html">crypto registration guide</a> and <a href="fintrac-travel-rule-ministerial-directives.html">travel rule guide</a>.</li>
            <li>A payment service provider must be registered with the Bank of Canada before it performs any retail payment activities (<a href="{BK_RPAA23}" rel="noopener">RPAA s. 23</a>). The Bank's <a href="{B_CRIT}" rel="noopener">registration criteria</a> explain who is covered, and this regime is separate from FINTRAC's. See <a href="rpaa-vs-fintrac-msb-registration.html">RPAA vs FINTRAC MSB registration</a>.</li>
            <li>If a PSP holds end-user funds, <a href="{BK_RPAA20}" rel="noopener">RPAA s. 20(1)</a> requires it to hold them in a trust account not used for any other purpose, in a prescribed account or manner, or in an account not used for any other purpose with insurance or a guarantee. Our guide to <a href="rpaa-safeguarding-end-user-funds.html">safeguarding end-user funds</a> explains the options.</li>
            <li>Revenu Québec says a licence under the Money-Services Businesses Act is required to operate a money-services business, for services that include currency exchange, funds transfer and cheque cashing (<a href="{RQ_MSB}" rel="noopener">Revenu Québec</a>). Our guide <a href="msb-licence-canada.html">Is there an MSB licence in Canada?</a> explains how it differs from FINTRAC registration.</li>
          </ul>"""),
        ("our-role", "What AML Canada does and doesn't do for your bank application", """          <p>We prepare the compliance documents a bank asks an MSB about. We don't arrange or guarantee bank accounts, and we can't promise that a bank will open one for you.</p>
          <p>Our <a href="compliance-programs.html">compliance program documents</a> include an AML/ATF compliance policy, a KYC and CDD procedure, an ongoing monitoring procedure, a business-wide risk assessment, a travel rule policy and procedure, a staff AML training policy, and a compliance testing and effectiveness review plan. We also handle <a href="msb-registration.html">FINTRAC MSB registration</a> and <a href="effectiveness-reviews.html">effectiveness reviews</a>. If we act as your <a href="outsourced-compliance-officer.html">outsourced compliance officer</a>, we keep your compliance program documents and risk assessment up to date as your business and the rules change.</p>"""),
    ],
    faqs=[("Does FINTRAC registration guarantee an MSB bank account?", "No. FINTRAC says registration does not indicate that it endorses or licenses the business, only that the business met the legal requirements to register. Each bank decides under its own risk assessment, and we can't promise that a bank will open an account."),
          ("Can a Canadian bank open an account for an unregistered foreign MSB?", "No. PCMLTFA s. 9.31(1) bars the banks, credit unions and trust companies it covers from opening or maintaining an account for a foreign MSB, or having a correspondent banking relationship with one, unless the foreign MSB is registered with FINTRAC."),
          ("What documents does a bank ask an MSB for?", "Expect to provide your FINTRAC registration, corporate records, identification for signing authorities, an ownership chart down to 25% owners, a description of your services and expected activity, and your compliance program. The identification, ownership and purpose items follow from the bank's duties under PCMLTFR ss. 86, 138 and 145; the compliance program is your own duty under PCMLTFA s. 9.6 and PCMLTFR s. 156, and a bank may ask to see it."),
          ("Why do banks review MSB accounts after opening?", "PCMLTFR s. 123.1 requires a bank to monitor each business relationship periodically, keep client and ownership information up to date, reassess risk and check that activity matches what it knows. New corridors, new services or a change of control can lead to a review."),
          ("Does a crypto MSB need anything extra?", "Dealing in virtual currencies is an MSB service under PCMLTFA s. 5(h)(iv). Under FINTRAC's travel rule guidance, virtual currency transfers must carry originator and beneficiary information, and you need written procedures for transfers that arrive without it.")],
    sources=[("Proceeds of Crime (Money Laundering) and Terrorist Financing Act, s. 5", BK_A5),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act, s. 9.31", BK_A931),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act, s. 9.6", BK_A96),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations", L_PCMLTFR),
             ("FINTRAC, Money Services Business Registry", F_MSB_REGISTRY),
             ("FINTRAC, Register your MSB or FMSB", F_REG),
             ("FINTRAC, Update, renew or cancel your registration", F_UPD),
             ("FINTRAC, Business relationship requirements", BK_BRR),
             ("FINTRAC, Ongoing monitoring requirements", BK_OMR),
             ("FINTRAC, Risk assessment guidance", F_RBA),
             ("FINTRAC, Travel rule for electronic funds and virtual currency transfers", F_TRAVEL),
             ("Retail Payment Activities Act, ss. 20 and 23", BK_RPAA23),
             ("Bank of Canada, Criteria for registering payment service providers", B_CRIT),
             ("Revenu Québec, Money-services business licence application", RQ_MSB)],
    related=["check-fintrac-msb-registration.html", "fintrac-risk-assessment-msb.html", "fintrac-compliance-program-requirements.html"],
)



# --- apostille-vs-notarization-canada (apostille cluster, 2026-11-26) ---
# Sources checked 26 November 2026. AG_* constants come from guides_v3.py (apostille guides set).
AV_HCCH_TEXT = "https://www.hcch.net/en/instruments/conventions/full-text/?cid=41"

GUIDES["apostille-vs-notarization-canada.html"] = dict(
    checked="26 November 2026",
    title="Apostille vs Notary in Canada: What Each Step Does | AML Canada",
    desc="Apostille vs notary in Canada: what a notary certifies, what an apostille adds, how authentication and legalization differ, and who does each step.",
    crumb="Apostille vs notary",
    h1="Apostille vs notary in Canada: what each step does and who does it",
    lede="The apostille vs notary question comes down to who signs what. A notary public witnesses a signature, takes an oath or certifies a copy. An apostille is a certificate from a government competent authority that confirms that signature and seal, so the document can be used in another Apostille Convention country.",
    label="Guide · Apostille",
    service="apostille-notarization-canada.html",
    date="2026-11-26",
    takeaways=["A notary performs an act on the document. An apostille certifies the signature, capacity and seal of the official or notary who signed it.",
               "Global Affairs Canada and five provinces (Alberta, British Columbia, Ontario, Quebec and Saskatchewan) issue apostilles in Canada.",
               "For a country outside the Apostille Convention, the document is authenticated in Canada and may then need legalization at that country's embassy or consulate.",
               "Ontario won't apostille documents commissioned by a commissioner for taking affidavits or documents notarized remotely."],
    sections=[
        ("difference", "Apostille vs notary: what is the difference?", f"""          <p>A notary public performs a notarial act on your document, such as witnessing a signature, receiving a declaration or affidavit, or certifying a true copy, according to the <a href="{AG_GAC_GLOSS}" rel="noopener">Global Affairs Canada glossary</a>. An apostille comes later. It is a certificate from a government competent authority confirming the signature and seal already on the document.</p>
          <p>The Apostille Convention sets out what the certificate covers. Under <a href="{AV_HCCH_TEXT}" rel="noopener">Article 5 of the Convention</a>, an apostille certifies the authenticity of the signature, the capacity in which the signer acted and, where appropriate, the identity of the seal or stamp. <a href="{AG_QC_ABOUT}" rel="noopener">Quebec</a> says an apostille does not certify the document's content.</p>
          <p>In Canada, notaries public are appointed by the province or territory where they practise, according to the glossary.</p>"""),
        ("terms", "Apostille vs authentication vs legalization", f"""          <p>Authentication, apostille and legalization are steps in the same chain. Global Affairs Canada's <a href="{AG_GAC_FAQ}" rel="noopener">frequently asked questions</a> say authentication proves that the signature and seal on a document are genuine, so another country can recognize it. An apostille is a specific type of authentication certificate, issued by parties to the 1961 Apostille Convention.</p>
          <p>Legalization is a further certification by the destination country. Article 2 of the Convention defines it as the formality by which that country's diplomatic or consular agents certify the signature, the signer's capacity and any seal or stamp.</p>
          <p>Article 3 makes the apostille the only formality a member country may require to certify a signature, capacity and seal. Canada acceded to the Convention on May 12, 2023, and it entered into force for Canada on January 11, 2024, according to the <a href="{AG_HCCH}" rel="noopener">Hague Conference status table</a>.</p>"""),
        ("compare", "Notarization, authentication, apostille and legalization compared", f"""          <p>The four steps differ in who performs them, what they confirm and where they count. The table follows Canadian authorities and the Convention, as of 26 November 2026.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Step</th><th scope="col">Who does it in Canada</th><th scope="col">What it certifies</th><th scope="col">Where it is used</th></tr></thead>
            <tbody>
              <tr><th scope="row">Notarization</th><td>A notary public appointed by a province or territory; in Quebec, a document from a person or body that isn't a public body but has an establishment in Quebec must be officially certified by a lawyer or notary</td><td>A witnessed signature, an oath or declaration, or a true copy</td><td>The first step for private documents and copies; the competent authority checks the notary's signature and seal against its records</td></tr>
              <tr><th scope="row">Authentication certificate</th><td>Global Affairs Canada, or a provincial authority such as Ontario's Official Documents Services</td><td>That the signature and seal of the official or notary are genuine</td><td>Countries outside the Convention, where legalization may follow</td></tr>
              <tr><th scope="row">Apostille</th><td>Global Affairs Canada, or the competent authority in Alberta, British Columbia, Ontario, Quebec or Saskatchewan</td><td>The signature, the signer's capacity and the seal or stamp (Convention, Article 5)</td><td>Countries where the Convention is in force with Canada, with no legalization</td></tr>
              <tr><th scope="row">Legalization</th><td>The destination country's embassy, high commission or consulate in or accredited to Canada</td><td>The signature, capacity and seal, certified by that country's diplomatic or consular agents (Convention, Article 2)</td><td>That destination country only</td></tr>
            </tbody>
          </table></div>
          <p>Ontario's <a href="{AG_ON}" rel="noopener">Official Documents Services</a> compares the signature and seal against what it holds on file, and says it doesn't validate the contents of documents.</p>"""),
        ("chain", "How can I apostille my documents? The Canadian chain", f"""          <p>A Canadian document going abroad can pass through up to four hands: the receiving party, a notary, a competent authority and, for some countries, an embassy. The destination country's law decides whether you need authentication at all, according to Global Affairs Canada's <a href="{AG_GAC_REQ}" rel="noopener">requirements</a>.</p>
          <ol>
            <li>The receiving party, or the destination country's nearest representative office, tells you what it needs; Global Affairs Canada says to check requirements with them.</li>
            <li>A notary public notarizes the document if needed. Global Affairs Canada expects a valid certificate of appointment, an ink signature, and a stamp or seal showing the notary's full name and province or territory.</li>
            <li>The competent authority issues the apostille or authentication certificate. Global Affairs Canada handles federal documents and documents issued or notarized in Manitoba, New Brunswick, Newfoundland and Labrador, Nova Scotia, Prince Edward Island and the three territories. A document notarized in Alberta, Ontario or Saskatchewan goes to that province. British Columbia and Quebec authenticate a notarized document only if the original was issued in the province.</li>
            <li>For a country outside the Convention, the destination's embassy, high commission or consulate may legalize the document.</li>
          </ol>
          <p>Our guide to <a href="apostille-canada-guide.html">getting an apostille in Canada</a> covers forms and fees. Provincial steps are in our guides for <a href="apostille-ontario.html">Ontario</a>, <a href="apostille-quebec.html">Quebec</a>, <a href="apostille-alberta.html">Alberta</a> and <a href="apostille-british-columbia.html">British Columbia</a>.</p>"""),
        ("notary-first", "When do you need a notary before the apostille?", f"""          <p>You need a notary first when the competent authority can't verify the signature on the document itself. Global Affairs Canada says that if it can't authenticate a signature, for example because the signer isn't a public official known to its office, it may be able to authenticate a notarized copy.</p>
          <p>Some government originals skip the notary. <a href="{AG_ON}" rel="noopener">Ontario</a> apostilles vital statistics documents, business registry documents issued since 1991, Superior Court of Justice and Ontario Court of Justice documents issued since July 10, 2023, and public postsecondary degrees, diplomas and transcripts issued since January 1, 2019, without notarization.</p>
          <p>Plain photocopies can't be authenticated, but Global Affairs Canada may authenticate a copy certified by a notary. For Vital Statistics documents, it apostilles only originals or certified copies issued by those offices. Our guide to <a href="certified-true-copy-canada.html">certified true copies</a> explains who can certify a copy for each purpose.</p>
          <p>In <a href="{AG_QC_ABOUT}" rel="noopener">Quebec</a>, a document issued by a person or body that isn't a public body but has an establishment in Quebec must be officially certified by a lawyer or notary, and the certificate must come with a signature authentication from the Barreau du Québec or the Chambre des notaires du Québec.</p>"""),
        ("commissioner", "Can a commissioner of oaths do the notary's step?", f"""          <p>A commissioner of oaths generally can't replace the notary for a document going for an apostille. The <a href="{AG_ON_NOTARY}" rel="noopener">Ministry of the Attorney General</a> says commissioned documents cannot be apostilled, and that Ontario's Official Documents Services doesn't process them.</p>
          <p>In Ontario, a commissioner for taking affidavits may administer oaths and take affidavits, declarations and affirmations. A notary public has those powers too, and under section 3 of the Notaries Act can also attest the signing of a document and certify a true copy. Quebec says commissioners for oaths can't make copies or administer oaths for affidavits related to documents requiring an apostille.</p>
          <p>Global Affairs Canada understands that commissioners for oaths in Canada generally aren't authorized to certify copies. Each province sets these powers, as our guide to <a href="commissioner-of-oaths-vs-notary-public.html">commissioner of oaths vs notary public</a> explains.</p>"""),
        ("countries", "What countries accept apostilles?", f"""          <p>Apostilles are accepted in countries where the Apostille Convention is in force with Canada. The <a href="{AG_HCCH}" rel="noopener">Hague Conference status table</a> listed 130 Contracting Parties at its last update on June 30, 2026, including some for which it isn't yet in force.</p>
          <p>Under Article 12 of the Convention, an accession takes effect only between the acceding country and members that didn't object within six months, and the status table marks accessions that drew an objection. Global Affairs Canada also says some countries accept only its own authentication, so check with the destination before relying on a provincial apostille.</p>"""),
        ("fastest", "What is the fastest way to get an apostille?", f"""          <p>The fastest route is a complete, eligible document sent to the right competent authority the first time, because Global Affairs Canada returns documents that don't meet its requirements unauthenticated. As of 26 November 2026, <a href="{AG_GAC}" rel="noopener">Global Affairs Canada</a> was processing requests received 25 business days earlier, plus 5 to 10 business days of mailing time within Canada.</p>
          <p>Global Affairs Canada offers no expedited service and considers priority processing only for urgent, exceptional circumstances outside your control. It says processing times are the same whether you apply directly or through a third-party service provider.</p>
          <p>For corporate records going to a foreign bank or regulator, see our guide to <a href="apostille-corporate-documents-canada.html">apostilling Canadian corporate documents</a>. Our <a href="apostille-notarization-canada.html">apostille and notarization service</a> coordinates the chain for corporate documents only. AML Canada is not a notary; a licensed Ontario partner notary or lawyer does the notarization, and the fee is quoted per document set, with government fees separate.</p>"""),
    ],
    faqs=[("Is a notarized document the same as an apostilled document?", "No. A notarized document carries a notary's signature and seal. An apostilled document also carries a certificate from a competent authority confirming that signature and seal for use in an Apostille Convention country."),
          ("What is the purpose of an apostille?", "It lets a public document from one Convention country be used in another without legalization. Under Article 5 of the Convention, it certifies the signature, the signer's capacity and any seal or stamp."),
          ("Do I need both a notary and an apostille?", "Often. Private documents and copies are usually notarized first so the competent authority can verify a known signature. Some government originals, such as Ontario vital statistics documents, go straight to the authority."),
          ("Can a document notarized remotely in Ontario be apostilled?", "No. The Notaries Act doesn't permit remote notarization, and Ontario's Official Documents Services won't authenticate or apostille documents notarized remotely.")],
    sources=[("Global Affairs Canada, Authentication of documents", AG_GAC), ("Requirements", AG_GAC_REQ), ("Frequently asked questions", AG_GAC_FAQ),
             ("Glossary", AG_GAC_GLOSS), ("HCCH, Apostille Convention full text", AV_HCCH_TEXT), ("HCCH, Apostille Convention status table", AG_HCCH),
             ("Ontario, Authenticate a document for use outside Canada", AG_ON), ("Ontario, Information for notaries public", AG_ON_NOTARY),
             ("Quebec, About apostille", AG_QC_ABOUT)],
    related=["apostille-canada-guide.html", "certified-true-copy-canada.html", "commissioner-of-oaths-vs-notary-public.html"],
)

# --- apostille-ontario (apostille cluster, 2026-11-26) ---
# Official sources for apostille-ontario.html (checked 26 November 2026). Prefix AO_ avoids clashes.
AO_ON = "https://www.ontario.ca/page/authenticate-document-use-outside-canada"
AO_ON_NOTARY = "https://www.ontario.ca/page/information-notaries-public-ontario"
AO_PORTAL = "https://www.officialdocuments.mgcs.gov.on.ca/en-US/authentication-landingpage/"
AO_VERIFY = "https://www.officialdocuments.mgcs.gov.on.ca/en-US/validity-check/"
AO_FORM = "https://forms.mgcs.gov.on.ca/en/dataset/002-35-5118"
AO_BOOK = "https://services.ontario.ca/appointment-booking/home"
AO_GAC_REQ = "https://international.canada.ca/en/global-affairs/services/document-authentication/requirements"
AO_HCCH = "https://www.hcch.net/en/instruments/conventions/status-table/?cid=41"
AO_CTTIC = "https://www.cttic.org/member-societies/"

GUIDES["apostille-ontario.html"] = dict(
    checked="26 November 2026",
    title="Apostille in Ontario: Steps, Fees and Timing | AML Canada",
    desc="How to get an Ontario apostille from Official Documents Services: which documents qualify, when to notarize, how to submit, and the published fees and times.",
    crumb="Apostille in Ontario",
    h1="How to get an apostille in Ontario",
    lede="An Ontario apostille is issued by Official Documents Services (ODS), the provincial office that authenticates documents for use outside Canada. ODS handles documents issued in Ontario and documents notarized by an Ontario notary public. Original federal documents go to Global Affairs Canada.",
    label="Guide · Apostille",
    service="apostille-notarization-canada.html",
    date="2026-11-26",
    takeaways=["Official Documents Services issues apostilles in Ontario, in person at five offices or by mail to Toronto.",
               "Ontario birth certificates, business registry documents since 1991, Superior Court or Ontario Court of Justice documents since July 10, 2023, and public post-secondary records since 2019 can go to ODS without notarization.",
               "Any document notarized by an Ontario notary goes to Ontario, even a copy of a federal document.",
               "As of 26 November 2026, ODS charges CA$16 per notarized document and CA$32 per Ontario government document, and processes mail-in requests within 15 business days."],
    sections=[
        ("who", "Who issues apostilles in Ontario?", f"""          <p>Official Documents Services (ODS) is the authority that issues apostilles and certificates of authentication in Ontario, according to <a href="{AO_ON}" rel="noopener">Ontario's authentication page</a>. ODS checks that the signature and seal on a document match its records. It doesn't validate what the document says.</p>
          <p>Canada joined the Hague Apostille Convention on January 11, 2024. Since then, ODS issues an apostille for a document going to a country that belongs to the Convention, and a certificate of authentication for a country that doesn't. The <a href="{AO_HCCH}" rel="noopener">Hague Conference status table</a> lists member countries. A certificate of authentication may still need legalization at the destination country's embassy or consulate. If you're unsure which of these steps your document needs, our guide to <a href="apostille-vs-notarization-canada.html">apostille vs notarization</a> explains the chain.</p>"""),
        ("serviceontario", "Does ServiceOntario do apostilles?", f"""          <p>Only at five locations. Ontario accepts in-person requests at the ODS office in ServiceOntario Toronto College Park, 777 Bay Street, Lower Level, and at ServiceOntario centres in Ottawa (Ottawa Courthouse), Sault Ste. Marie, Windsor (City Hall) and Thunder Bay. Other ServiceOntario centres aren't listed for authentication.</p>
          <p>All five locations open Monday to Friday, except statutory holidays. Since November 1, 2023, you can <a href="{AO_BOOK}" rel="noopener">book an authentication appointment</a> before you visit. ODS in Toronto is the only office that processes mail-in requests.</p>"""),
        ("which", "Which documents Ontario apostilles", f"""          <p>ODS authenticates Ontario-issued public documents and documents notarized by an Ontario notary public. <a href="{AO_GAC_REQ}" rel="noopener">Global Affairs Canada</a> says a document notarized in Ontario goes to Ontario's competent authority, wherever the original was issued. Original federal documents go to Global Affairs Canada, which charges no fee. As of 26 November 2026, <a href="{AO_ON}" rel="noopener">Ontario</a> and Global Affairs Canada list these routes:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Document</th><th scope="col">Notarize first?</th><th scope="col">Who apostilles it</th></tr></thead>
            <tbody>
              <tr><th scope="row">Ontario vital statistics documents, including polymer birth certificates</th><td>No</td><td>ODS</td></tr>
              <tr><th scope="row">Business registry documents issued since 1991 by the Business and Personal Property Branch or the Ontario Business Registry</th><td>No</td><td>ODS</td></tr>
              <tr><th scope="row">Superior Court of Justice or Ontario Court of Justice documents issued since July 10, 2023</th><td>No</td><td>ODS</td></tr>
              <tr><th scope="row">Ontario court documents issued before July 10, 2023</th><td>Yes (a certificate of divorce can be reissued instead)</td><td>ODS</td></tr>
              <tr><th scope="row">Ontario public post-secondary degrees, diplomas and transcripts issued since January 1, 2019</th><td>No</td><td>ODS</td></tr>
              <tr><th scope="row">Private documents and copies, including copies of federal documents, notarized by an Ontario notary</th><td>Already notarized</td><td>ODS</td></tr>
              <tr><th scope="row">Original Government of Canada documents not notarized in Ontario</th><td>Depends on the document; Global Affairs Canada says which</td><td>Global Affairs Canada</td></tr>
              <tr><th scope="row">Documents issued outside Canada</th><td>Not eligible, except a signature witnessed by an Ontario notary</td><td>The issuing country</td></tr>
            </tbody>
          </table></div>
          <p>Ontario won't authenticate documents commissioned by a commissioner for taking affidavits, religious documents, documents already legalized by a consulate or embassy, or pseudo-legal documents. Check each document on the <a href="{AO_PORTAL}" rel="noopener">document authentication portal</a>, which also says whether it needs notarizing.</p>"""),
        ("notarize", "When you need an Ontario notary first", f"""          <p>A document outside the categories above, such as a power of attorney or a copy, is eligible at ODS once an Ontario notary public has notarized it. ODS doesn't have an in-house notary. Under section 3 of the Notaries Act, a notary may witness the signing of a document and certify a true copy, according to the <a href="{AO_ON_NOTARY}" rel="noopener">Ministry of the Attorney General</a>.</p>
          <ul>
            <li>The notary must be physically present with the signer. Remote notarization isn't permitted, and ODS won't apostille a remotely notarized document.</li>
            <li>The full signature and seal must appear on the same page, and match the specimen ODS holds on file.</li>
            <li>Lawyers and paralegals aren't notaries by right; they must apply and be appointed.</li>
            <li>A notary who isn't a lawyer or paralegal may notarize only documents tied to the business or organization named in their appointment.</li>
          </ul>
          <p>A commissioner for taking affidavits can't stand in for a notary here, because ODS doesn't process commissioned documents. Our guide to <a href="commissioner-of-oaths-vs-notary-public.html">commissioners of oaths and notaries</a> explains the difference.</p>"""),
        ("how", "How can I get an apostille on a document in Ontario?", f"""          <p>Ontario sets out five steps on its <a href="{AO_ON}" rel="noopener">official page</a>:</p>
          <ol>
            <li>Confirm the requirements with the embassy, consulate or receiving party. ODS can't advise on what they want.</li>
            <li>Check eligibility on the <a href="{AO_PORTAL}" rel="noopener">document authentication portal</a>.</li>
            <li>Have the document notarized by an Ontario notary, if the portal says it's needed.</li>
            <li>Prepare a hard copy. For documents thicker than one-quarter inch (7 mm), punch 2 holes in the upper-left corner.</li>
            <li>Submit a service request online through the portal, or complete the <a href="{AO_FORM}" rel="noopener">service request form</a> for mail-in or in-person submission.</li>
          </ol>
          <p>An online request gives you a service request number by email. You still deliver that number, the documents and payment by mail or in person. Mail goes to Official Documents Services, 777 Bay Street, Lower Level, Toronto, ON M7A 2J8. ODS returns mail-in documents by regular mail; include a prepaid return envelope or a computer-generated return waybill if you want tracking.</p>"""),
        ("cost", "How much does an apostille cost in Ontario, and how long does it take?", f"""          <p>As of 26 November 2026, <a href="{AO_ON}" rel="noopener">Ontario</a> charges these fees per document, in Canadian dollars and exempt from tax:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Document type</th><th scope="col">Fee</th></tr></thead>
            <tbody>
              <tr><th scope="row">Notarized legal document</th><td>CA$16</td></tr>
              <tr><th scope="row">Ontario government official document</th><td>CA$32</td></tr>
              <tr><th scope="row">Ontario court-issued document</th><td>CA$32</td></tr>
              <tr><th scope="row">Ontario public post-secondary degree, diploma or transcript</th><td>CA$32</td></tr>
              <tr><th scope="row">Filing with a foreign consulate or embassy</th><td>CA$32</td></tr>
              <tr><th scope="row">Status of good standing for a notary public</th><td>CA$16</td></tr>
            </tbody>
          </table></div>
          <p>Two notarized documents cost CA$32. In person, ODS takes cash, Visa, Mastercard, debit, certified cheque or money order. By mail, it takes a certified cheque or money order payable to the Minister of Finance, or Visa or Mastercard through the mail-in form.</p>
          <p>ODS issues mail-in apostilles within 15 business days of receiving the documents. The standard in-person wait is about 30 minutes if the request is complete, and longer for several items. Court-issued documents can take up to 10 business days in person.</p>"""),
        ("translation", "Documents in other languages", f"""          <p>Ontario only apostilles a document in a language other than English or French if it was issued in Canada, notarized by an Ontario notary public and accompanied by a translation. The translation can come from a certified translator who belongs to a recognized provincial association, listed by the <a href="{AO_CTTIC}" rel="noopener">Canadian Translators, Terminologists and Interpreters Council</a>. An Ontario notary who speaks both languages can attest it instead, stating that they speak English or French and the original language and certifying the translation is accurate.</p>"""),
        ("check", "Checklist before you send, and verifying an Ontario apostille", f"""          <p>ODS says it will only authenticate a document if the request meets its conditions. Before you submit, check that:</p>
          <ul>
            <li>the receiving party has confirmed it wants an apostille or certificate of authentication;</li>
            <li>the portal shows the document is eligible at ODS, and not at Global Affairs Canada;</li>
            <li>the document is a paper original or a notarized paper copy, never an electronic file;</li>
            <li>any notarization was done in person by an Ontario notary, not commissioned;</li>
            <li>the notary's signature and seal are on the same page;</li>
            <li>translations meet Ontario's two options;</li>
            <li>the service request form or number and the fee for each document are included.</li>
          </ul>
          <p>A recipient can check an Ontario apostille on the <a href="{AO_VERIFY}" rel="noopener">ODS verification page</a> with the apostille number and issue date. The tool covers apostilles issued after January 11, 2024; certificates of authentication are verified by contacting ODS.</p>
          <p>Our general guide covers <a href="apostille-canada-guide.html">apostilles across Canada</a>, and our guide to <a href="apostille-corporate-documents-canada.html">apostilling corporate documents</a> covers records for foreign banks and regulators. Our <a href="apostille-notarization-canada.html">apostille and notarization service</a> coordinates corporate documents only, with notarization by a licensed Ontario partner notary or lawyer. We aren't a notary, and we don't handle personal documents.</p>"""),
    ],
    faqs=[("Does ServiceOntario do apostilles?", "Some locations do. Official Documents Services takes in-person requests at ServiceOntario Toronto College Park and at ServiceOntario centres in Ottawa, Sault Ste. Marie, Windsor and Thunder Bay. Mail-in requests go only to ODS in Toronto."),
          ("How long does an apostille take in Ontario?", "As of 26 November 2026, ODS issues mail-in apostilles within 15 business days of receiving the documents. In person, the standard wait is about 30 minutes for a complete request, and court-issued documents can take up to 10 business days."),
          ("How much does an apostille cost in Ontario?", "As of 26 November 2026, CA$16 per notarized document and CA$32 per Ontario government, court-issued or public post-secondary document. Fees apply to each document."),
          ("Can Ontario apostille a federal document?", "Not an original. Original Government of Canada documents go to Global Affairs Canada. Global Affairs Canada says a document notarized in Ontario goes to Ontario, so a notarized copy of a federal document is apostilled by ODS."),
          ("Can I apostille a document notarized online in Ontario?", "No. The Notaries Act doesn't permit remote notarization, and the Ministry of the Attorney General says ODS won't authenticate or apostille documents notarized remotely.")],
    sources=[("Ontario, Authenticate a document for use outside Canada", AO_ON), ("Ontario, Information for notaries public", AO_ON_NOTARY),
             ("Official Documents Services, Document authentication portal", AO_PORTAL), ("Official Documents Services, Apostille verification", AO_VERIFY),
             ("Ontario, Authentication service request form", AO_FORM),
             ("Global Affairs Canada, Authentication requirements", AO_GAC_REQ), ("HCCH, Apostille Convention status table", AO_HCCH)],
    related=["apostille-canada-guide.html", "apostille-vs-notarization-canada.html", "apostille-corporate-documents-canada.html"],
)

# --- apostille-quebec (apostille cluster, 2026-11-26) ---
AQ_ABOUT = "https://www.quebec.ca/en/justice-and-civil-status/services/apostille/about"
AQ_APPLY = "https://www.quebec.ca/en/justice-and-civil-status/services/apostille/applying"
AQ_BODIES = "https://www.quebec.ca/en/justice-and-civil-status/services/apostille/bodies"
AQ_AFTER = "https://www.quebec.ca/en/justice-and-civil-status/services/apostille/after-request"
AQ_HUB = "https://www.quebec.ca/en/justice-and-civil-status/services/apostille"
AQ_FORM = "https://apostille.justice.gouv.qc.ca/"
AQ_REGISTER = "https://registreapostilles.gouv.qc.ca/"
AQ_ACT = "https://www.legisquebec.gouv.qc.ca/en/document/cs/A-19.3"
AQ_BARREAU = "https://www.barreau.qc.ca/en/general-public/doing-business-with-lawyer/verifying-status-lawyer/"
AQ_HCCH = "https://www.hcch.net/en/instruments/conventions/status-table/?cid=41"
AQ_GAC_REQ = "https://international.canada.ca/en/global-affairs/services/document-authentication/requirements"

GUIDES["apostille-quebec.html"] = dict(
    checked="26 November 2026",
    title="Apostille in Quebec: How to Apply in 2026 | AML Canada",
    desc="How to get an apostille in Quebec: which documents qualify, when a lawyer or notary certificate is needed, the form, the CA$66.50 fee and how to verify one.",
    crumb="Apostille in Quebec",
    h1="How to get an apostille in Quebec (2026 guide)",
    lede="An apostille in Quebec is issued by the Ministère de la Justice du Québec for documents issued in Quebec, and requests go in by mail. As of 26 November 2026 the fee is CA$66.50 per document. Quebec issues its apostilles in French only.",
    label="Guide · Apostille",
    service="apostille-notarization-canada.html",
    date="2026-11-26",
    takeaways=["Quebec apostilles only documents issued in Quebec. Federal, territorial and other provincial documents go elsewhere.",
               "A private document needs an official certificate from a Quebec lawyer or notary, plus a signature authentication from their professional order.",
               "As of 26 November 2026, Quebec charges CA$66.50 per document and takes requests by mail to its Montreal office.",
               "Anyone can check a Quebec apostille issued on or after January 11, 2024 in the online apostille register."],
    sections=[
        ("who", "Who issues apostilles in Quebec?", f"""          <p>The Ministère de la Justice du Québec issues apostilles for documents issued in Quebec, through its Délivrance des apostilles office in Montreal. Quebec's apostille register describes the apostilles it checks as those issued by the ministry, and fees are paid to the ministry's Register Fund. Quebec's application page also links to the province's <a href="{AQ_ACT}" rel="noopener">Act respecting Apostilles</a>.</p>
          <p>Quebec says it doesn't issue apostilles for documents from a federal authority, a territory or another province. <a href="{AQ_GAC_REQ}" rel="noopener">Global Affairs Canada</a> adds that in Quebec, the competent authority can authenticate a notarized document only if the original was issued in the province. Our guide to <a href="apostille-canada-guide.html">getting an apostille in Canada</a> covers the other authorities, and <a href="apostille-vs-notarization-canada.html">apostille vs notarization</a> explains how the two steps differ.</p>
          <p>The Apostille Convention entered into force for Canada on January 11, 2024, according to the <a href="{AQ_HCCH}" rel="noopener">Hague Conference status table</a>, which listed 130 contracting parties at its June 30, 2026 update. <a href="{AQ_ABOUT}" rel="noopener">Quebec</a> also issues apostilles for countries outside the Convention, but says those countries may still require legalization.</p>"""),
        ("documents", "Which documents can be apostilled in Quebec?", f"""          <p>Quebec apostilles originals, or copies certified true by the person or body that produced them, of four kinds of document: public body documents, court documents, authentic acts such as notarized documents, and documents from a private person or body with an establishment in Quebec. An apostille confirms the document's origin and the signature or seal on it. It doesn't certify the content.</p>
          <p>Quebec's page on <a href="{AQ_BODIES}" rel="noopener">bodies that issue public documents</a> says you must get each document from the body authorized to issue it. This table summarizes that page:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Issuing body</th><th scope="col">Examples</th><th scope="col">What Quebec asks for</th></tr></thead>
            <tbody>
              <tr><th scope="row">Directeur de l'état civil</th><td>Birth, marriage and death certificates</td><td>Certificates and copies of acts issued in 2015 or later; other documents issued in 2019 or later</td></tr>
              <tr><th scope="row">Registraire des entreprises du Québec</th><td>Certificate of regularity, company name change certificate, merger certificate</td><td>A copy or certificate ordered from the Registraire des entreprises</td></tr>
              <tr><th scope="row">Registre foncier</th><td>Certified copy of a land register document</td><td>The certified copy from the land register</td></tr>
              <tr><th scope="row">Ministère de l'Éducation, Ministère de l'Enseignement supérieur, schools and universities</th><td>Secondary school diploma, Diploma of College Studies, transcripts, university degrees</td><td>Diplomas from the ministry; transcripts from the school or college; degrees from the university. A non-subsidized or unrecognized private college's document needs a lawyer's or notary's official certificate</td></tr>
              <tr><th scope="row">Quebec notaries</th><td>Marriage contracts, wills, sales contracts, hypothecs</td><td>A certified true copy from the notary who made the act, plus an authenticity certificate from the Chambre des notaires du Québec</td></tr>
              <tr><th scope="row">Quebec courts</th><td>Court of Québec, Superior Court and Court of Appeal rulings; divorce certificates</td><td>Request from the clerk's office in the district; a judgment and certificate of no appeal can need one or two apostilles, depending on the recipient country</td></tr>
              <tr><th scope="row">Police</th><td>Police verification for civil purposes, Sûreté du Québec record check</td><td>A check from a private firm needs a lawyer's or notary's official certificate; RCMP documents go to Global Affairs Canada</td></tr>
            </tbody>
          </table></div>
          <p>Some documents can't be apostilled because of their format. Quebec gives a driver's licence, a social insurance number and a passport as examples, and returns them by regular mail without an apostille.</p>"""),
        ("private", "When is a lawyer's or notary's official certificate needed?", f"""          <p>A document from a person or body that isn't a public body must be officially certified by a Quebec lawyer or notary before Quebec will apostille it. <a href="{AQ_ABOUT}" rel="noopener">Quebec</a> gives a single status affidavit, a consent letter for children travelling abroad, a baptismal certificate and a power of attorney as examples.</p>
          <p>The notarized document or the official certificate must come with a signature authentication from the professional order, which is the Barreau du Québec for lawyers and the Chambre des notaires du Québec for notaries. Quebec also says commissioners for oaths can't make copies or administer oaths for affidavits related to documents that need an apostille.</p>
          <p>A document in a language other than French or English also needs a lawyer's or notary's official certificate. The lawyer or notary must declare that they understand the document, or that they obtained a translation from a member of the Ordre des traducteurs, terminologues et interprètes agréés du Québec (OTTIAQ).</p>"""),
        ("authentication", "How do you get the signature authentication?", f"""          <p>For a lawyer, the <a href="{AQ_BARREAU}" rel="noopener">Barreau du Québec</a> Registry Office authenticates the signature. You email a copy of the signed document, and the office checks the signature against the sample in the lawyer's professional record and confirms the lawyer is or was on the Roll. As of 26 November 2026, the Barreau charges CA$50 plus taxes and sends the original certificate electronically within five business days of receiving the request and payment.</p>
          <p>For a notarial act, Quebec says to get a certified true copy from the notary who made the original act. You then get an authenticity certificate from the Chambre des notaires du Québec confirming that the notary is a member and signed the document.</p>"""),
        ("apply", "How do I apply for an apostille in Quebec?", f"""          <p>You fill out Quebec's <a href="{AQ_FORM}" rel="noopener">online apostille request form</a>, print it and mail it with your documents. Before you start, <a href="{AQ_APPLY}" rel="noopener">Quebec</a> asks you to have the recipient country, your contact details, a payment method and the documents on hand, and to check that each document's issue date meets the recipient's requirements.</p>
          <ol>
            <li>Confirm each document is issued in Quebec and qualifies, using the table above.</li>
            <li>Get any lawyer's or notary's certificate and the matching signature authentication.</li>
            <li>Ask the recipient whether a translation must also be apostilled. If it must, the translation needs a lawyer's or notary's official certificate too.</li>
            <li>Fill out the form and choose credit card, money order or bank draft.</li>
            <li>Print the form, without stapling it to any document.</li>
            <li>Keep the documents for each apostille together, and use an envelope large enough to avoid damage.</li>
            <li>Mail everything to Délivrance des apostilles, 276, rue Saint-Jacques, bureau 301, Montréal (Québec) H2Y 1N3.</li>
          </ol>
          <p>Quebec cancels any application whose documents aren't received within 3 months, and you then need a new application. A federal document with a translation by an OTTIAQ member is apostilled by Global Affairs Canada.</p>"""),
        ("fees", "How much does it cost and how long does it take?", f"""          <p>As of 26 November 2026, Quebec charges CA$66.50 for each document, so a request with three documents costs CA$199.50. You can pay online by credit card, or by money order or bank draft payable to the Register Fund of the Ministère de la Justice. Quebec doesn't accept personal cheques.</p>
          <p>Quebec publishes the receipt date of the applications it is working on. On its <a href="{AQ_HUB}" rel="noopener">apostille page</a> updated November 24, 2026, it was processing applications received on November 24, 2026, and it says times vary with volume. Processing starts once all required documents reach the office, so mail time comes on top.</p>
          <p>Apostilled documents come back by regular mail without a tracking number. For a courier or Canada Post expedited return, include a prepaid shipping label and an envelope of at least 8.5 x 11 inches at your own expense.</p>"""),
        ("verify", "How do I verify a Quebec apostille?", f"""          <p>Quebec's <a href="{AQ_REGISTER}" rel="noopener">apostille register</a> checks apostilles issued by a Quebec competent authority on or after January 11, 2024. You enter the apostille's issue date and number, both of which appear on the apostille issued by the Ministère de la Justice.</p>
          <p>Quebec lists these <a href="{AQ_AFTER}" rel="noopener">reasons for refusing a request</a>:</p>
          <ul>
            <li>the document was issued too long ago to be validated;</li>
            <li>the document is from outside Quebec;</li>
            <li>the document has been altered;</li>
            <li>the document is glued or laminated;</li>
            <li>the document isn't an original or a true copy.</li>
          </ul>"""),
        ("corporate", "Quebec corporate documents", f"""          <p>Certificates from the Registraire des entreprises du Québec, such as a certificate of regularity, appear on Quebec's list of documents it can apostille. Company records you prepare yourself, like resolutions or a power of attorney, are private documents and need a lawyer's or notary's official certificate first.</p>
          <p>If a Quebec document is notarized in Ontario, <a href="{AQ_GAC_REQ}" rel="noopener">Global Affairs Canada</a> says it goes to Ontario's competent authority, wherever it was issued. Our guide to <a href="apostille-corporate-documents-canada.html">apostilling corporate documents</a> covers what foreign banks and regulators ask for. Our <a href="apostille-notarization-canada.html">apostille and notarization service</a> coordinates corporate documents only, with notarization by a licensed Ontario partner notary. A <a href="certified-true-copy-canada.html">certified true copy</a> is a separate step that our guide explains.</p>"""),
    ],
    faqs=[("How do I get a document apostilled in Quebec?", "Get the document from the Quebec body that issued it. If it is a private document, add a Quebec lawyer's or notary's official certificate plus a signature authentication from the Barreau du Québec or the Chambre des notaires du Québec (a notarial act needs a certified true copy and a Chambre des notaires authenticity certificate). Then fill out Quebec's online form and mail the printed form with the documents and payment to the Délivrance des apostilles office in Montreal."),
          ("Where is the Quebec apostille request form?", "Quebec's application page links to an online form at apostille.justice.gouv.qc.ca. You fill it out, choose a payment method, print it and mail it with your documents."),
          ("How much is an apostille in Quebec?", "As of 26 November 2026, CA$66.50 per document, payable by credit card online, money order or bank draft. Quebec doesn't accept personal cheques."),
          ("Can Quebec apostille a federal or Ontario document?", "No. Quebec says it doesn't apostille documents issued by a federal authority, a territory or another province. Federal documents go to Global Affairs Canada, and Ontario documents to Ontario."),
          ("Which countries accept a Quebec apostille?", "Countries where the Apostille Convention is in force. The Hague Conference listed 130 contracting parties at its June 30, 2026 update, including Thailand, where the Convention takes effect on February 28, 2027. Quebec also issues apostilles for other countries, which may still require legalization.")],
    sources=[("Quebec, Apostille", AQ_HUB), ("Quebec, About apostille", AQ_ABOUT), ("Quebec, Bodies that issue public documents", AQ_BODIES),
             ("Quebec, Applying for an apostille", AQ_APPLY), ("Quebec, After sending your request", AQ_AFTER),
             ("Quebec, Apostille request form", AQ_FORM), ("Quebec, Registre des apostilles", AQ_REGISTER),
             ("Act respecting Apostilles, CQLR c. A-19.3", AQ_ACT), ("Barreau du Québec, Verifying the status of a lawyer", AQ_BARREAU),
             ("HCCH, Apostille Convention status table", AQ_HCCH), ("Global Affairs Canada, Authentication of documents: Requirements", AQ_GAC_REQ)],
    related=["apostille-canada-guide.html", "apostille-ontario.html", "apostille-vs-notarization-canada.html"],
)

# --- apostille-alberta (apostille cluster, 2026-11-26) ---
# Official sources for apostille-alberta.html (checked 26 November 2026).
AB_PAGE = "https://www.alberta.ca/document-authentication-other-jurisdictions-countries"
AB_PAY = "https://eservices.alberta.ca/certificates-of-apostille.html"
AB_FORM = "https://www.alberta.ca/system/files/jus-apostille-request-form.pdf"
AB_NOTARY = "https://www.alberta.ca/notaries-public"
AB_COMM = "https://www.alberta.ca/commissioners-for-oaths"
AB_GAC_REQ = "https://international.canada.ca/en/global-affairs/services/document-authentication/requirements"
AB_GAC_UPD = "https://international.canada.ca/en/global-affairs/services/document-authentication/updates"
AB_GAC_VERIFY = "https://apostille-gac.powerappsportals.com/en/eregister-eregistre/"
AB_GAC_CONSULAR = "https://w05.international.gc.ca/Protocol-Protocole/Consular-Consulats.aspx?lang=eng"
AB_HCCH = "https://www.hcch.net/en/instruments/conventions/status-table/?cid=41"

GUIDES["apostille-alberta.html"] = dict(
    checked="26 November 2026",
    title="How to Get an Apostille in Alberta (2026 Guide) | AML Canada",
    desc="How to get an apostille in Alberta: which documents qualify, Alberta notary rules, the CA$25 fee, mail-in steps, processing time and the no walk-in rule.",
    crumb="Apostille in Alberta",
    h1="How to get an apostille in Alberta",
    lede="To get an apostille in Alberta, you mail or courier your documents to Official Documents and Appointments in Edmonton with a request form and an online payment receipt. As of 26 November 2026, Alberta charges CA$25 per document, offers no walk-in service and asks you to allow at least 7 to 10 business days.",
    label="Guide · Apostille",
    service="apostille-notarization-canada.html",
    date="2026-11-26",
    takeaways=["Alberta's Official Documents and Appointments office apostilles documents issued in Alberta and any document notarized in Alberta.",
               "Corporate records, powers of attorney and similar documents need a notarized copy from an Alberta notary public.",
               "As of 26 November 2026, the fee is CA$25 per document, paid online through Alberta eServices before you mail anything.",
               "The front counter is closed, and rush, walk-in and while-you-wait services aren't available."],
    sections=[
        ("who", "Who issues apostilles in Alberta?", f"""          <p>Apostilles in Alberta are issued by Official Documents and Appointments, an office of Alberta's Ministry of Justice in Edmonton, as the province's <a href="{AB_FORM}" rel="noopener">Apostille Request Form</a> shows. Which authority handles your document depends on where it was issued and where it was notarized. <a href="{AB_GAC_REQ}" rel="noopener">Global Affairs Canada's requirements</a> set these rules:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Your document</th><th scope="col">Who apostilles it</th></tr></thead>
            <tbody>
              <tr><th scope="row">Issued in Alberta, with an original signature or seal</th><td>Alberta</td></tr>
              <tr><th scope="row">Notarized by an Alberta notary, wherever it was issued</th><td>Alberta</td></tr>
              <tr><th scope="row">Notarized in Ontario or Saskatchewan, even if issued in Alberta</th><td>That province</td></tr>
              <tr><th scope="row">Issued by the Government of Canada and not notarized</th><td>Global Affairs Canada</td></tr>
              <tr><th scope="row">RCMP criminal record check</th><td>Global Affairs Canada, according to Alberta's page</td></tr>
            </tbody>
          </table></div>
          <p>An apostille certifies the public official's signature, the capacity in which they acted and, where relevant, the seal or stamp on the document, as Alberta's <a href="{AB_PAGE}" rel="noopener">document authentication page</a> explains. It doesn't validate what the document says. The Apostille Convention entered into force for Canada on January 11, 2024, according to the <a href="{AB_HCCH}" rel="noopener">Hague Conference status table</a>. Our guide to <a href="apostille-vs-notarization-canada.html">apostille vs notarization</a> explains how the two steps differ.</p>"""),
        ("documents", "Which documents can Alberta apostille?", f"""          <p>Alberta lists birth, marriage and death certificates, education records, notarized documents, export records and corporate records among the public documents it can apostille. Each type has a condition it must meet first. As of 26 November 2026, <a href="{AB_PAGE}" rel="noopener">Alberta's page</a> sets these:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Document</th><th scope="col">What Alberta needs before it will apostille</th></tr></thead>
            <tbody>
              <tr><th scope="row">Alberta birth certificate</th><td>An original on polymer paper, issued in Alberta after February 1, 2008</td></tr>
              <tr><th scope="row">Alberta marriage or death certificate</th><td>An original issued in Alberta after January 1, 1999; no laminated or wallet-size versions</td></tr>
              <tr><th scope="row">Certificate of Divorce</th><td>The original signature of the clerk of the court and an impressed court seal</td></tr>
              <tr><th scope="row">Education records</th><td>Certified by an official of the institution as an official record or true copy, with a wet signature and embossed seal</td></tr>
              <tr><th scope="row">Criminal record check not issued by the RCMP</th><td>Notarized, then sent to Alberta</td></tr>
              <tr><th scope="row">Power of attorney, certificate of life, export or corporate records</th><td>A notarized copy from an Alberta notary public only, signed, sealed and dated</td></tr>
            </tbody>
          </table></div>
          <p>If a Vital Statistics document is laminated or wallet size, Alberta says to order an updated original from a registry agent. Documents over 10 pages must be double-sided. Our guide to <a href="apostille-corporate-documents-canada.html">apostilling Canadian corporate documents</a> covers which company records a foreign bank or regulator usually asks for.</p>"""),
        ("notary", "Who can notarize a document for an Alberta apostille?", f"""          <p>Alberta asks for corporate records, powers of attorney and similar documents to be notarized by an Alberta notary public only. Under the Notaries and Commissioners Act, every Alberta notary can certify and attest a true copy of a document and witness the execution of a document, according to Alberta's <a href="{AB_NOTARY}" rel="noopener">notaries public page</a>. Judges, lawyers and students-at-law are notaries because of their office.</p>
          <p>An Alberta notary's seal must show the notary's name, the words "Notary Public" and the words "Province of Alberta". A commissioner for oaths can't act as a notary public in Alberta, according to the province's <a href="{AB_COMM}" rel="noopener">commissioners for oaths page</a>. Our guide to <a href="commissioner-of-oaths-vs-notary-public.html">commissioners of oaths and notaries</a> explains the difference, and our guide to <a href="certified-true-copy-canada.html">certified true copies</a> covers who can certify a copy.</p>
          <p>Where a document notarized outside Alberta goes depends on the province. Global Affairs Canada says a document notarized in Ontario or Saskatchewan goes to that province, one notarized in Manitoba, the Atlantic provinces or the territories goes to Global Affairs Canada, and in British Columbia and Quebec the competent authority authenticates a notarized document only if the original was issued in that province. Our guide to <a href="apostille-british-columbia.html">British Columbia</a> covers the B.C. rules.</p>"""),
        ("walk-in", "Can I walk in or get an apostille online?", f"""          <p>Neither, as of 26 November 2026. Alberta's front counter is closed and the office doesn't accept documents for authentication in person. Rush, walk-in and while-you-wait services aren't available, so every request goes by mail or courier.</p>
          <p>The only online step is payment. Alberta's <a href="{AB_PAY}" rel="noopener">Certificates of Apostille eServices page</a> takes the fee, and you must sign in with an Alberta.ca Account or an Alberta.ca Account for Organizations to use it. The paper documents still have to reach Edmonton.</p>"""),
        ("cost", "How much does an apostille cost in Alberta?", f"""          <p>As of 26 November 2026, an Alberta apostille costs CA$25 per document. You make one payment per submission, so five documents cost CA$125. Alberta says not to send cash. It emails a receipt once the payment is processed, and you print it and include it with your documents as proof of payment.</p>
          <p>The <a href="{AB_PAY}" rel="noopener">eServices rules</a> say a missing receipt will delay the request, and an overpayment is refunded in the form of payment you used. Global Affairs Canada charges no fee for the documents it handles, as its <a href="{AB_GAC_REQ}" rel="noopener">requirements page</a> states. Notary, courier and translation costs are separate.</p>"""),
        ("steps", "How to send an Alberta apostille request", f"""          <p>Alberta's process has three steps: gather your documents, pay online, and mail everything with the receipt. This checklist puts every instruction from <a href="{AB_PAGE}" rel="noopener">Alberta's page</a> and the request form in order:</p>
          <ol>
            <li>Check each document against Alberta's requirements, and have any notarized copy made by an Alberta notary.</li>
            <li>Complete the <a href="{AB_FORM}" rel="noopener">Apostille Request Form</a> as your cover sheet. It asks for your contact details, a shipping address if different, each document type with the number of documents and the country of use, and your eServices payment order number and date paid.</li>
            <li>Pay CA$25 per document online and print the emailed receipt.</li>
            <li>Arrange the return. For a courier return, include a prepaid electronic waybill. For Canada Post, include a prepaid Priority Courier or Xpresspost envelope with the return address filled in legibly and in full.</li>
            <li>Keep any tracking number, then mail or courier the form, documents and receipt to Official Documents and Appointments, #111, 9833 109 Street, Edmonton, Alberta T5K 2E8.</li>
          </ol>
          <p>Alberta doesn't accept handwritten waybills, and it returns those packages by Canada Post without notice. A return to an address outside Canada needs a prepaid electronic waybill. If you make your own cover sheet, include your name, telephone number, email address, return address and the country where the document will be used. The office's phone number is 780-427-5069.</p>"""),
        ("time", "How long does an Alberta apostille take?", f"""          <p>As of 26 November 2026, Alberta asks you to allow at least 7 to 10 business days for processing. Documents are processed in the order the office receives them. Because of high volumes, Alberta says it can't provide status updates, and Global Affairs Canada only gives updates on requests sent to its own office.</p>
          <p>If Alberta can't apostille a document, it returns the document and explains why in writing. Unless you included a prepaid envelope or courier waybill, documents come back by Canada Post. A recipient abroad can check an Alberta apostille with Global Affairs Canada's <a href="{AB_GAC_VERIFY}" rel="noopener">verification tool</a>, which since June 20, 2025 covers apostilles issued by Global Affairs Canada, Alberta, Saskatchewan and British Columbia, according to its <a href="{AB_GAC_UPD}" rel="noopener">notices page</a>.</p>"""),
        ("abroad", "Countries outside the Convention and translations", f"""          <p>Alberta issues an apostille for all documents, even when the destination country hasn't signed the Apostille Convention. A document going to a non-member country may still need legalization by that country's foreign representative office, and Alberta tells applicants to contact the country's <a href="{AB_GAC_CONSULAR}" rel="noopener">representative in Canada</a>. Alberta's page doesn't set translation rules, so ask the receiving party whether it needs a translation and whether that translation needs an apostille too.</p>
          <p>Our national guide to <a href="apostille-canada-guide.html">getting an apostille in Canada</a> compares every competent authority. For corporate documents, our <a href="apostille-notarization-canada.html">apostille and notarization service</a> coordinates the process, with notarization by a licensed Ontario partner notary. Because that notary is in Ontario, Global Affairs Canada's rule sends those documents to Ontario's competent authority. Personal documents such as birth certificates and degrees are outside that service.</p>"""),
    ],
    faqs=[("Can I walk in to get an apostille in Alberta?", "No. As of 26 November 2026, Alberta's front counter is closed, and rush, walk-in and while-you-wait services aren't available. Documents must be sent by mail or courier."),
          ("Can I do my Alberta apostille online?", "Only the payment. You pay through Alberta eServices, which needs an Alberta.ca Account. The request form, documents and printed receipt still have to be mailed or couriered to Edmonton."),
          ("How much does an apostille cost in Alberta?", "As of 26 November 2026, CA$25 per document, paid in one online payment per submission. Five documents cost CA$125."),
          ("How long does an Alberta apostille take?", "Alberta asks you to allow at least 7 to 10 business days for processing. It processes documents in the order received and can't provide status updates."),
          ("Can Alberta apostille a document notarized in another province?", "Alberta asks for notarized copies from an Alberta notary public only. Global Affairs Canada says a document notarized in Ontario or Saskatchewan goes to that province's competent authority.")],
    sources=[("Alberta, Document authentication for other jurisdictions and countries", AB_PAGE),
             ("Alberta eServices, Certificates of Apostille", AB_PAY), ("Alberta, Apostille Request Form", AB_FORM),
             ("Alberta, Notaries public", AB_NOTARY), ("Alberta, Commissioners for oaths", AB_COMM),
             ("Global Affairs Canada, Authentication of documents: Requirements", AB_GAC_REQ),
             ("Global Affairs Canada, Notices and updates", AB_GAC_UPD), ("Global Affairs Canada, Verify an apostille", AB_GAC_VERIFY),
             ("Global Affairs Canada, Foreign representatives in Canada", AB_GAC_CONSULAR),
             ("HCCH, Apostille Convention status table", AB_HCCH)],
    related=["apostille-canada-guide.html", "apostille-british-columbia.html", "apostille-vs-notarization-canada.html"],
)

# --- apostille-british-columbia (apostille cluster, 2026-11-26) ---
APBC_BASE = "https://www2.gov.bc.ca/gov/content/governments/government-id/guide-to-the-authentication-of-documents"
APBC_GUIDE = APBC_BASE
APBC_ABOUT = APBC_BASE + "/about"
APBC_APOSTILLE = APBC_BASE + "/about/apostille"
APBC_PROCESS = APBC_BASE + "/process"
APBC_NOTARIZED = APBC_BASE + "/process/notarized-docs"
APBC_REGISTRIES = APBC_BASE + "/process/registries-online-docs"
APBC_VITAL = APBC_BASE + "/process/vital-stats-docs"
APBC_COURT = APBC_BASE + "/process/court-docs"
APBC_POSTSEC = APBC_BASE + "/process/post-education-docs"
APBC_LAWYERS = APBC_BASE + "/lawyers-notaries"
APBC_TRANSLATION = APBC_BASE + "/translation-requirements"
APBC_FEES = APBC_BASE + "/fees"
APBC_TIMES = APBC_BASE + "/times"
APBC_INSTRUCTIONS = APBC_BASE + "/instructions"
APBC_RETURN = APBC_BASE + "/return-mail-service"
APBC_AFTER = APBC_BASE + "/post-document-submission"
APBC_FAQ = APBC_BASE + "/authentication-faq"
APBC_CONTACT = APBC_BASE + "/contact-information"
APBC_FORM = "https://pay.gov.bc.ca/public/lsb/bcDocAuthRequest"
APBC_GAC_REQ = "https://international.canada.ca/en/global-affairs/services/document-authentication/requirements"
APBC_GAC_UPD = "https://international.canada.ca/en/global-affairs/services/document-authentication/updates"

GUIDES["apostille-british-columbia.html"] = dict(
    checked="26 November 2026",
    title="Apostille BC: How to Get One in British Columbia | AML Canada",
    desc="Apostille in BC: which documents British Columbia apostilles, the notary-on-file rule, the CA$20 fee, mail or courier filing, processing times, translations.",
    crumb="Apostille in British Columbia",
    h1="Apostille in BC: how to get a British Columbia apostille",
    lede="An apostille in BC comes from the B.C. Authentication Program in Victoria, which authenticates British Columbia public documents for use outside Canada. As of 26 November 2026 the fee is CA$20 per document, requests go by mail or courier only, and the published processing time is 2 to 4 weeks plus mail time.",
    label="Guide · Apostille",
    service="apostille-notarization-canada.html",
    date="2026-11-26",
    takeaways=["B.C. apostilles B.C. public documents. It won't apostille a document issued in another province, even if it was notarized in B.C.",
               "A notarized document must be signed and sealed by a B.C. lawyer or notary already on file with the B.C. Authentication Program.",
               "There is no walk-in or rush service. The request form is online, the fee can be paid online by card or mailed with the documents, and the paper documents go by mail or courier.",
               "As of 26 November 2026, B.C. charges CA$20 per document and quotes 2 to 4 weeks, not including mail time."],
    sections=[
        ("who", "Who issues apostilles in British Columbia?", f"""          <p>The B.C. Authentication Program issues apostilles for British Columbia public documents. It is run by the Order in Council (OIC) Administration Office in the Ministry of Attorney General, where the Registrar or Deputy Registrar, Official Documents, authenticates each document, according to the province's <a href="{APBC_ABOUT}" rel="noopener">About Authentication page</a>.</p>
          <p>The Apostille Convention came into effect in Canada on January 11, 2024. B.C. attaches an apostille certificate to every document it has authenticated since that date. It confirms the signature, seal and signer's authority, and B.C. says it doesn't certify the contents.</p>
          <p>Our <a href="apostille-canada-guide.html">guide to getting an apostille in Canada</a> shows which of the six Canadian authorities handles documents from each province.</p>"""),
        ("documents", "Which documents can be apostilled in BC?", f"""          <p>B.C. authenticates B.C. public documents and certain federal documents notarized in B.C., for use outside Canada. It won't authenticate a Canadian document issued in another province or territory, even if it was notarized in B.C. The program can't authenticate foreign documents or documents for use in Canada, according to its <a href="{APBC_ABOUT}" rel="noopener">eligibility rules</a>.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Document type</th><th scope="col">What to send</th><th scope="col">Points the province flags</th></tr></thead>
            <tbody>
              <tr><th scope="row"><a href="{APBC_VITAL}" rel="noopener">B.C. Vital Statistics</a>: birth, death, marriage and change of name certificates</th><td>The original only</td><td>Notarized photocopies are refused. Originals issued before 1985, laminated or wallet size are refused.</td></tr>
              <tr><th scope="row"><a href="{APBC_REGISTRIES}" rel="noopener">B.C. Registries and Online Services</a>: Notice of Articles, incorporation certificate, certificate of good standing, certificate of status, certified true copy</th><td>The original</td><td>With no raised seal, enclose the online receipt. Notarize it if there is no Registrar's signature, or no seal and no receipt.</td></tr>
              <tr><th scope="row"><a href="{APBC_COURT}" rel="noopener">B.C. court documents</a>: affidavits, divorce certificates, Supreme Court orders, letters of probate</th><td>The original, stamped and signed in ink by a court employee</td><td>Most court documents are issued to the public as certified true copies.</td></tr>
              <tr><th scope="row"><a href="{APBC_POSTSEC}" rel="noopener">B.C. post-secondary documents</a>: transcripts, diplomas, enrolment letters</th><td>The original signed by a signatory on file, or a notarized document</td><td>Documents from B.C. private institutions must be notarized.</td></tr>
              <tr><th scope="row"><a href="{APBC_NOTARIZED}" rel="noopener">Notarized documents</a>: statutory declarations, powers of attorney, affidavits, wills, ICBC records, translations</th><td>The document notarized by a B.C. notary on file</td><td>Contact the office first if a document is over 40 pages.</td></tr>
            </tbody>
          </table></div>
          <p>The personal documents in this table are general information. Our service handles corporate documents only.</p>"""),
        ("notary", "Does a document need a BC notary first?", f"""          <p>Only some documents need notarizing, and vital statistics certificates must not be. Where notarization is needed, the notary must be a B.C. notary public who is already on file with the program. All B.C. lawyers are notaries public, and B.C. also has non-lawyer notaries, according to the <a href="{APBC_NOTARIZED}" rel="noopener">notarized documents page</a>.</p>
          <p>The notary must sign, date and seal the document as a notary. B.C. won't authenticate a document signed or sealed as a commissioner for taking affidavits. See our guide to <a href="commissioner-of-oaths-vs-notary-public.html">commissioners of oaths and notaries</a>. The province publishes a monthly list of lawyers and notaries on file.</p>
          <h3>If your notary isn't on file</h3>
          <p>The province's <a href="{APBC_LAWYERS}" rel="noopener">page for B.C. lawyers and notaries</a> gives three options:</p>
          <ul>
            <li>the notary applies to go on file, which can take a few weeks;</li>
            <li>for B.C. lawyers only, the Law Society of British Columbia attaches its own certificate first, which can take 2 to 3 weeks;</li>
            <li>the document is notarized again by a lawyer or notary already on file.</li>
          </ul>
          <h3>Federal documents and notaries outside B.C.</h3>
          <p>B.C. accepts certain federal documents notarized in B.C., such as an RCMP criminal record check and Canada Pension Plan or Canada Revenue Agency documents. As a temporary courtesy it accepts any federal document notarized in B.C., and warns this may change. B.C. verifies only the notary, so if the destination wants the federal signature verified, the original goes to Global Affairs Canada.</p>
          <p><a href="{APBC_GAC_REQ}" rel="noopener">Global Affairs Canada</a> says B.C. can authenticate a notarized document only if the original was issued in B.C., so check before sending a federal document. It also says a document notarized in Alberta, Ontario or Saskatchewan goes to that province, wherever it was issued.</p>"""),
        ("apply", "How do you get an apostille in BC?", f"""          <p>You complete an online request form, then mail or courier it with the paper documents to Victoria. The province's <a href="{APBC_INSTRUCTIONS}" rel="noopener">submission instructions</a> set out these steps:</p>
          <ol>
            <li>Ask the destination country's embassy or consulate what it needs.</li>
            <li>Prepare each document as its type requires, stapled or clipped separately.</li>
            <li>Complete the <a href="{APBC_FORM}" rel="noopener">B.C. Document Authentication Request form</a> on a desktop or laptop. List each document's type, the name on it and its destination country, which can't be Canada.</li>
            <li>Pay online by card, or choose to mail the fee with the documents.</li>
            <li>Print, sign and date the form, and keep its order number.</li>
            <li>Send the form, the documents and any payment by mail or courier to the Ministry of Attorney General, OIC Administration Office, Attention: BC Authentication Program, 1001 Douglas Street, Victoria, BC V8W 2C5.</li>
          </ol>
          <p>One form covers up to 20 documents. B.C. offers no rush, walk-in, drop-off or while-you-wait service. Only the form and payment are online.</p>"""),
        ("cost", "How much does an apostille cost in BC?", f"""          <p>As of 26 November 2026, B.C. charges a standard CA$20 for each document authenticated, according to its <a href="{APBC_FEES}" rel="noopener">fee page</a>. The total is the number of documents times CA$20.</p>
          <ul>
            <li>A single CA$20 payment for a stack of pages means one multi-page document with one certificate.</li>
            <li>The fee includes return by regular Canada Post mail, with no tracking.</li>
            <li>B.C. accepts cards online, or a money order, bank draft, or personal or business cheque in CAD or USD payable to the "Minister of Finance."</li>
            <li>Documents sent without payment are returned unprocessed.</li>
          </ul>
          <p>Fees differ by province: compare <a href="apostille-alberta.html">Alberta</a> and <a href="apostille-ontario.html">Ontario</a>.</p>"""),
        ("time", "How long does a BC apostille take?", f"""          <p>As of 26 November 2026, the B.C. <a href="{APBC_GUIDE}" rel="noopener">authentication guide</a> gives a current processing time of 2 to 4 weeks, not including mail time. Its <a href="{APBC_TIMES}" rel="noopener">processing times page</a> says the office aims for 14 business days when at full capacity. A blank email to BCAuthentication@gov.bc.ca returns the date of the requests now being processed.</p>
          <p>Missing information, disorganized documents or a signatory not on file slow a request down. B.C.'s <a href="{APBC_FAQ}" rel="noopener">FAQ</a> says to mark an urgent request under the special return mail instructions on the form.</p>
          <p>B.C. warns that Canada Post delivery may be delayed and suggests a courier. Its <a href="{APBC_RETURN}" rel="noopener">return mail page</a> accepts prepaid electronic UPS, FedEx or Purolator labels, and returns documents by regular mail if you send a handwritten waybill.</p>"""),
        ("translation", "Do you need a translation for a BC apostille?", f"""          <p>Usually, if any part of the document isn't in English. B.C. lists exceptions, such as official bilingual English-French documents from a Canadian government agency and Latin or Greek diplomas from recognized Canadian institutions. B.C. requires it to be translated into English and then notarized as a set with the original by a B.C. notary on file. It refuses unnotarized translations, according to its <a href="{APBC_TRANSLATION}" rel="noopener">translation requirements</a>.</p>
          <ul>
            <li>The translator must be certified through the Society of Translators and Interpreters of British Columbia or a member society of the Canadian Translators, Terminologists and Interpreters Council.</li>
            <li>Or a B.C. notary on file who is fluent in both languages translates it and signs a declaration.</li>
            <li>If the destination wants the translation kept apart from the original, say so on the request form.</li>
          </ul>"""),
        ("after", "What happens after BC issues the apostille?", f"""          <p>B.C. rivets the apostille to the front of the document with a hole punch. If the certificate is removed, the province says the authentication is null and void. Whether an apostille expires is for the destination to decide, according to the B.C. <a href="{APBC_FAQ}" rel="noopener">FAQ</a>.</p>
          <p>Since June 20, 2025, a <a href="{APBC_GAC_UPD}" rel="noopener">Global Affairs Canada tool</a> lets recipients verify apostilles issued by British Columbia online. A country outside the Convention may still need legalization at its consulate or embassy. Reasons B.C. lists for returning a document include:</p>
          <ul>
            <li>missing payment or no signed request form;</li>
            <li>a signatory or notary not on file, or a missing notarization date, signature or seal;</li>
            <li>a photocopy, or a document over 40 pages;</li>
            <li>a document issued outside B.C.</li>
          </ul>
          <p>For company records going to a foreign bank or regulator, see our guide to <a href="apostille-corporate-documents-canada.html">apostilling Canadian corporate documents</a>. Our <a href="apostille-notarization-canada.html">apostille and notarization service</a> coordinates corporate documents only, with notarization by a licensed Ontario partner notary.</p>"""),
    ],
    faqs=[("Can I walk in to get an apostille in BC?", "No. The B.C. Authentication Program has no walk-in, drop-off or while-you-wait service. Requests must arrive by mail or courier at its office in Victoria."),
          ("Can I get a BC apostille online?", "Partly. The request form is online and you can pay online by card, but the signed form, the documents and any mailed payment must go by mail or courier."),
          ("Can a BC commissioner for taking affidavits sign a document for an apostille?", "No. B.C. says it won't authenticate a document signed or sealed by a commissioner for taking affidavits. The document must be notarized by a B.C. lawyer or notary on file."),
          ("Will BC apostille a document from another province?", "No. B.C. refuses documents issued in another province, territory or country. Global Affairs Canada handles Canadian documents from other provinces and territories that don't issue their own apostilles.")],
    sources=[("B.C., Guide to the Authentication of Documents", APBC_GUIDE), ("About Authentication", APBC_ABOUT), ("Apostille Convention", APBC_APOSTILLE),
             ("Preparing your documents", APBC_PROCESS), ("B.C. notarized documents", APBC_NOTARIZED), ("B.C. Registries and Online Services documents", APBC_REGISTRIES),
             ("B.C. Vital Statistics documents", APBC_VITAL), ("B.C. court documents", APBC_COURT), ("B.C. post-secondary documents", APBC_POSTSEC),
             ("Information for B.C. lawyers and notaries", APBC_LAWYERS), ("Translation requirements", APBC_TRANSLATION), ("Document authentication fee", APBC_FEES),
             ("Processing times", APBC_TIMES), ("Submitting your documents", APBC_INSTRUCTIONS), ("Return mail service", APBC_RETURN),
             ("After document submission", APBC_AFTER), ("Frequently asked questions", APBC_FAQ), ("Contact information", APBC_CONTACT),
             ("Global Affairs Canada, Requirements", APBC_GAC_REQ), ("Global Affairs Canada, Notices and updates", APBC_GAC_UPD)],
    related=["apostille-canada-guide.html", "apostille-alberta.html", "apostille-vs-notarization-canada.html"],
)

# --- certified-true-copy-canada (apostille cluster, 2026-11-26) ---
# Sources checked 26 November 2026. AG_GAC_FAQ, AG_GAC_REQ, AG_ON and AG_ON_NOTARY come from guides_v3.py.
CT_PASSPORT = "https://www.canada.ca/en/immigration-refugees-citizenship/services/canadian-passports/certified-true-copies.html"
CT_IRCC_GLOSS = "https://www.canada.ca/en/services/immigration-citizenship/helpcentre/glossary.html"
CT_IRCC_TRANS = "https://www.canada.ca/en/immigration-refugees-citizenship/corporate/publications-manuals/operational-bulletins-manuals/standard-requirements/translation.html"
CT_SC_ISP1730 = "https://catalogue.servicecanada.gc.ca/apps/EForms/pdf/en/ISP-1730_CPP.pdf"
CT_PS = "https://www.publicsafety.gc.ca/cnt/ntnl-scrt/cntr-trrrsm/pssngr-prtct/crtfd-cps-nstrctns-en.aspx"
CT_QC_MIFI = "https://www.quebec.ca/en/immigration/required-documents-formats/certifying-documents"
CT_RAMQ = "https://www.ramq.gouv.qc.ca/en/definition/certified-true-copy"
CT_CORPCAN = "https://ised-isde.canada.ca/site/corporations-canada/en/order-copies-corporate-documents"
CT_ON_COURT = "https://www.ontario.ca/page/get-copies-family-law-documents-court"

GUIDES["certified-true-copy-canada.html"] = dict(
    checked="26 November 2026",
    title="Certified True Copy in Canada: Who Can Certify | AML Canada",
    desc="Who can certify a true copy in Canada for IRCC, Service Canada, passports and apostilles, and how a notarized copy differs from a certified or apostilled copy.",
    crumb="Certified true copy",
    h1="Certified true copy in Canada: who can certify and when you need a notary",
    lede="A certified true copy is a photocopy that an authorized person has compared with the original and marked as a true copy. Canada has no single list of who may certify one. IRCC, Service Canada and Public Safety Canada each publish their own list, the Passport Program certifies passport copies itself, and Global Affairs Canada accepts notary-certified copies for authentication. In practice, a copy going abroad with an apostille usually needs a notary.",
    label="Guide · Apostille",
    service="apostille-notarization-canada.html",
    date="2026-11-26",
    takeaways=["Several Canadian authorities publish their own list of who may certify a copy, so check the recipient's rule first.",
               "IRCC, Service Canada and Public Safety Canada accept a commissioner of oaths, but Global Affairs Canada says commissioners generally aren't authorized to certify copies for authentication.",
               "A copy for use abroad with an apostille usually needs a notary, and Ontario won't apostille commissioned or remotely notarized documents.",
               "Some recipients prefer a copy certified by the office that issued the original, such as Corporations Canada at $40 per document."],
    sections=[
        ("what", "What is a certified true copy?", f"""          <p>A certified true copy is a photocopy of an original document that an authorized person has compared with the original and certified as a true copy. <a href="{CT_IRCC_GLOSS}" rel="noopener">IRCC's glossary</a> says the person marks the photocopy with their name and signature, their position or title, the name of the original document, the date, and the statement "I certify that this is a true copy of the original document."</p>
          <p>Some bodies use the term more narrowly. Quebec's health insurance board, <a href="{CT_RAMQ}" rel="noopener">RAMQ</a>, defines a certified true copy as a copy whose official value is recognized by the organization that issued the original, and says it isn't a simple photocopy. Before you start, ask the recipient which of the two it means.</p>"""),
        ("who", "Who can certify a true copy in Canada?", f"""          <p>Who can certify a true copy in Canada depends on who asked for it: several authorities publish their own list. A commissioner of oaths is on the IRCC, Service Canada and Public Safety Canada lists, but not the Global Affairs Canada one. As of 26 November 2026, the official pages say:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Who is asking</th><th scope="col">Who may certify</th><th scope="col">Conditions on the official page</th></tr></thead>
            <tbody>
              <tr><th scope="row"><a href="{CT_IRCC_GLOSS}" rel="noopener">IRCC</a> (immigration and citizenship applications)</th><td>In Canada, examples include a notary public, a commissioner of oaths and a commissioner of taking affidavits</td><td>Check with provincial or territorial authorities; you and your family members can't certify your copies</td></tr>
              <tr><th scope="row"><a href="{CT_SC_ISP1730}" rel="noopener">Service Canada</a> (Canada Pension Plan and Old Age Security)</th><td>Service Canada staff, free, at any Service Canada Centre; or a listed professional such as an accountant, lawyer, notary, commissioner for oaths, justice of the peace, police officer, pharmacist, professional engineer or teacher</td><td>You can't certify your own documents or ask a relative to do it</td></tr>
              <tr><th scope="row"><a href="{CT_PS}" rel="noopener">Public Safety Canada</a> (Passenger Protect Recourse Office)</th><td>Judge, magistrate, justice of the peace, lawyer, notary (in Quebec), mayor, notary public, police officer or commissioner of oaths</td><td>The certifier must be a registered member of their professional association; a commissioner needs an official government agency appointment and a seal or stamp</td></tr>
              <tr><th scope="row"><a href="{CT_PASSPORT}" rel="noopener">Passport Program</a> (copy of a Canadian passport)</th><td>The Passport Program itself, on form PPTC 516</td><td>The copy is validated against the electronic passport record and leaves out pages with visas or stamps</td></tr>
              <tr><th scope="row"><a href="{CT_QC_MIFI}" rel="noopener">Quebec immigration ministry</a></th><td>The document's issuer, or a recognized authority of the country or territory that issued it</td><td>An issuer-certified copy is always preferred; lawyers and police officers, with certain exceptions, aren't recognized</td></tr>
              <tr><th scope="row"><a href="{AG_GAC_FAQ}" rel="noopener">Global Affairs Canada</a> (authentication and apostille)</th><td>A notary</td><td>Plain photocopies can't be authenticated; commissioners for oaths generally aren't authorized to certify copies</td></tr>
            </tbody>
          </table></div>
          <p>A foreign bank, university or regulator sets its own rule, and none of these Canadian lists binds it. Ask the recipient in writing who it accepts as a certifier and whether it also needs an apostille.</p>"""),
        ("how", "How do you get a certified true copy?", f"""          <p>To get a certified true copy, take the original and a clear photocopy to a person the recipient accepts. That person compares the two and certifies the copy. <a href="{CT_SC_ISP1730}" rel="noopener">Service Canada's instructions</a> (form ISP-1730) ask the certifier to:</p>
          <ul>
            <li>compare the original document with the photocopy;</li>
            <li>state their official position or title, and sign and print their name;</li>
            <li>give their telephone number;</li>
            <li>write the date they certified the document;</li>
            <li>write "This photocopy is a true copy of the original document which has not been altered in any way."</li>
          </ul>
          <p>For a document of more than one page, Service Canada says to copy every page. The certifier can certify each page, or only the first page if they state the total number of pages, including blank ones. Service Canada refuses a copy that is missing any of these elements.</p>
          <p>IRCC asks for different wording, so use the statement of the authority you're sending the copy to. For a translated document, IRCC's <a href="{CT_IRCC_TRANS}" rel="noopener">translation instructions</a> say the translator must stamp both the certified copy and the translation.</p>"""),
        ("issuer", "Copies certified by the issuing office", f"""          <p>Many offices certify copies of their own records, and some recipients prefer that. The <a href="{CT_QC_MIFI}" rel="noopener">Quebec immigration ministry</a> says a copy certified by the document issuer is always the preferred format. As of 26 November 2026:</p>
          <ul>
            <li><a href="{CT_CORPCAN}" rel="noopener">Corporations Canada</a> charges $40 per document for certified copies of corporate documents, requested by email or mail only, and notes that some institutions, such as courts, may require them.</li>
            <li><a href="{CT_ON_COURT}" rel="noopener">Ontario family courts</a> charge $1 per page for hard copies or $3.50 to $4.00 for each page certified by court staff, requested from the court location where the case started.</li>
            <li>The <a href="{CT_PASSPORT}" rel="noopener">Passport Program</a> certifies copies of Canadian passports. A copy with an ink stamp uses form PPTC 670 and needs a clear and strong reason.</li>
          </ul>
          <p>Global Affairs Canada applies the same idea to vital statistics records. It issues apostilles only for originals or for certified copies issued by those offices, and not for copies certified by a notary public.</p>"""),
        ("compare", "Notarized copy vs certified true copy vs apostilled copy", f"""          <p>A notarized copy is a certified true copy made by a notary public. Under section 3 of Ontario's Notaries Act, a notary may certify and attest a true copy of a document, according to the <a href="{AG_ON_NOTARY}" rel="noopener">Ministry of the Attorney General</a>. An apostilled copy adds a further step: a competent authority confirms the notary's signature and seal so the copy can be used in another Apostille Convention country.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Type</th><th scope="col">Who makes it</th><th scope="col">What it confirms</th><th scope="col">Typical use</th></tr></thead>
            <tbody>
              <tr><th scope="row">Certified true copy</th><td>A person on the requesting authority's list, or the issuing office</td><td>The copy matches the original</td><td>Canadian applications such as IRCC, CPP and OAS</td></tr>
              <tr><th scope="row">Notarized copy</th><td>A notary public</td><td>The copy matches the original, under the notary's signature and seal</td><td>Recipients that ask for a notary, and the first step before an apostille</td></tr>
              <tr><th scope="row">Apostilled copy</th><td>A notary, then Global Affairs Canada or a provincial authority</td><td>The notary's signature and seal are genuine</td><td>Use in a country that belongs to the Apostille Convention</td></tr>
            </tbody>
          </table></div>
          <p>Global Affairs Canada's <a href="{AG_GAC_FAQ}" rel="noopener">FAQ</a> says authentication proves that the signature and seal on a document are genuine. Our guide to <a href="apostille-vs-notarization-canada.html">apostille vs notarization</a> walks through the full chain, including legalization for countries outside the Convention.</p>"""),
        ("abroad", "When does a copy need a notary and an apostille?", f"""          <p>A copy going to a foreign authority usually needs a notary's certification and then an apostille, if the destination country asks for one. Global Affairs Canada says it can't authenticate plain photocopies without an original signature and seal, and may authenticate copies certified by a notary.</p>
          <p>Ontario's rules are stricter. The <a href="{AG_ON_NOTARY}" rel="noopener">Ministry of the Attorney General</a> says commissioned documents can't be apostilled and Ontario's Official Documents Services doesn't process them. An Ontario notary must be physically present, and documents notarized remotely won't be authenticated or apostilled. As of 26 November 2026, <a href="{AG_ON}" rel="noopener">Ontario</a> charges $16 to authenticate a notarized legal document.</p>
          <p>Global Affairs Canada says a certified, notarized copy can be sent without the original, and suggests one if you want to keep an original such as a diploma unaltered and the destination country accepts copies. Our guides to <a href="apostille-canada-guide.html">getting an apostille in Canada</a> and <a href="apostille-ontario.html">apostille in Ontario</a> cover which authority to send it to.</p>"""),
        ("cost", "How much does a certified true copy cost?", f"""          <p>The cost of a certified true copy depends on who makes it. As of 26 November 2026, Service Canada staff certify documents for CPP and OAS applications free of charge at any Service Canada Centre. Corporations Canada charges $40 per certified document, and Ontario family courts charge $3.50 to $4.00 per certified page.</p>
          <p>The official pages we checked don't set fees for notaries or lawyers, so ask for a quote. For a passport copy, check the Passport Program's fee list.</p>"""),
        ("corporate", "Certified copies of corporate documents", f"""          <p>For corporate records going abroad, such as articles or resolutions, the receiving bank or regulator decides whether a Corporations Canada certified copy will do or a notarized and apostilled copy is needed. Our guide to <a href="apostille-corporate-documents-canada.html">apostilling corporate documents</a> lists which records need notarizing, and our comparison of a <a href="commissioner-of-oaths-vs-notary-public.html">commissioner of oaths vs a notary public</a> explains what each may sign.</p>
          <p>Our <a href="apostille-notarization-canada.html">apostille and notarization service</a> coordinates this for corporate documents only, with notarization by a licensed Ontario partner notary or lawyer. AML Canada isn't a notary and doesn't handle personal documents such as birth certificates, degrees or police checks.</p>"""),
    ],
    faqs=[("What is meant by certified true copy?", "A photocopy that an authorized person has compared with the original and certified as a true copy, with their name, signature, title and the date. Some bodies, such as RAMQ, use the term for a copy certified by the office that issued the original."),
          ("Who can certify a true copy in Canada?", "It depends on who asks. IRCC gives notaries public and commissioners as examples, Service Canada accepts its own staff and a list of professionals, and Global Affairs Canada may authenticate copies certified by a notary."),
          ("Can a commissioner of oaths certify a true copy?", "For IRCC, Service Canada and Public Safety Canada, yes. Global Affairs Canada says commissioners generally aren't authorized to certify copies, and Ontario won't apostille commissioned documents."),
          ("Is a notarized copy the same as a certified true copy?", "A notarized copy is a certified true copy made by a notary public. A copy certified by someone else, such as a commissioner of oaths, may satisfy a Canadian agency, but Ontario says it won't apostille commissioned documents, so it may not be accepted there.")],
    sources=[("IRCC, Glossary: certified photocopy", CT_IRCC_GLOSS), ("IRCC, Translation of supporting documents", CT_IRCC_TRANS),
             ("Service Canada, How to certify photocopies (ISP-1730)", CT_SC_ISP1730), ("Public Safety Canada, Certified copies: instructions to applicants", CT_PS),
             ("IRCC, Certified true copies of a passport", CT_PASSPORT), ("Quebec, Authorities recognized for certifying documents", CT_QC_MIFI),
             ("RAMQ, Certified true copy", CT_RAMQ), ("Corporations Canada, Order copies of corporate documents", CT_CORPCAN),
             ("Ontario, Get copies of family law documents from court", CT_ON_COURT), ("Global Affairs Canada, Frequently asked questions", AG_GAC_FAQ),
             ("Ontario, Information for notaries public", AG_ON_NOTARY), ("Ontario, Authenticate a document for use outside Canada", AG_ON)],
    related=["apostille-vs-notarization-canada.html", "commissioner-of-oaths-vs-notary-public.html", "apostille-corporate-documents-canada.html"],
)

# --- commissioner-of-oaths-vs-notary-public (apostille cluster, 2026-11-26) ---
# Commissioner of oaths vs notary public guide. Sources checked 26 November 2026.
CN_ON_NOTARY = "https://www.ontario.ca/page/information-notaries-public-ontario"
CN_ON_FIND = "https://www.ontario.ca/page/find-notary-public-or-commissioner-oaths-taking-affidavits"
CN_ON_APPLY = "https://www.ontario.ca/page/becoming-commissioner-taking-affidavits-or-notary-public-non-lawyer-and-non-paralegal"
CN_ON_GUIDE = "https://www.ontario.ca/page/guide-newly-appointed-commissioners-taking-affidavits-ontario"
CN_ON_LAWYER = "https://www.ontario.ca/page/how-become-notary-public-ontario-lawyers-and-paralegals"
CN_ON_AUTH = "https://www.ontario.ca/page/authenticate-document-use-outside-canada"
CN_GAC_REQ = "https://international.canada.ca/en/global-affairs/services/document-authentication/requirements"
CN_GAC_FAQ = "https://international.canada.ca/en/global-affairs/services/document-authentication/faq"
CN_NS = "https://novascotia.ca/just/legal_services/commissioner_oaths.asp"
CN_NL_OATHS = "https://www.gov.nl.ca/jps/faq/oaths/"
CN_NL_NOTARY = "https://www.gov.nl.ca/jps/faq/notaries/"

GUIDES["commissioner-of-oaths-vs-notary-public.html"] = dict(
    checked="26 November 2026",
    title="Commissioner of Oaths vs Notary Public in Ontario | AML Canada",
    desc="Commissioner of oaths vs notary public in Ontario: what each may do by law, who qualifies, remote rules, and which one a document going abroad needs.",
    crumb="Commissioner vs notary",
    h1="Commissioner of oaths vs notary public: what each can do in Ontario",
    lede="Commissioner of oaths vs notary public comes down to powers. In Ontario, a commissioner for taking affidavits can administer oaths and take affidavits, declarations and affirmations. A notary public can do all of that and can also witness and attest signatures and certify true copies, which matters for documents going abroad.",
    label="Guide · Apostille",
    service="apostille-notarization-canada.html",
    date="2026-11-26",
    takeaways=["In Ontario, a notary public has all the powers of a commissioner for taking affidavits, plus the power to attest signatures and certify true copies.",
               "Every Ontario lawyer and paralegal is a commissioner automatically, but no one is a notary by virtue of office. A lawyer must still apply to be appointed.",
               "Ontario's Official Documents Services won't authenticate or apostille a document commissioned by a commissioner for taking affidavits.",
               "Other provinces set their own rules. Newfoundland and Labrador says its commissioners can't take affidavits for use outside the province."],
    sections=[
        ("commissioner", "What does a commissioner of oaths do in Ontario?", f"""          <p>A commissioner for taking affidavits, often called a commissioner of oaths, takes affidavits and declarations by asking you to swear or affirm that a document is true. In Ontario, commissioners are governed by the Commissioners for Taking Affidavits Act, according to the <a href="{CN_ON_FIND}" rel="noopener">Ontario government</a>. An affidavit is a written statement confirmed by oath or affirmation, often used as evidence in court.</p>
          <p>Section 9(1) of the Act requires every oath and declaration to be taken in the physical presence of the commissioner, unless the regulations allow otherwise. Section 9(3) requires the commissioner to be satisfied that the signature is genuine before signing the jurat. Section 10 of the Act makes it an offence, with a fine of up to $2,000, for a commissioner to sign a jurat or declaration without duly administering the oath or declaration. The Ministry of the Attorney General's <a href="{CN_ON_GUIDE}" rel="noopener">guide for commissioners</a> also covers this offence.</p>
          <p>A commissioner checks who is swearing and that they understand the document. The ministry says commissioners do this without verifying whether the facts in it are accurate.</p>"""),
        ("notary", "What can a notary public do in Ontario?", f"""          <p>Under section 3 of the Notaries Act, an Ontario notary public may witness or certify, and attest, the execution of a document, certify and attest a true copy of a document, and exercise the powers of a commissioner for taking affidavits. The <a href="{CN_ON_NOTARY}" rel="noopener">Ministry of the Attorney General</a> lists these powers, subject to any restrictions in the notary's appointment.</p>
          <p>A notary must be physically present with the person when notarizing. Remote notarization isn't permitted under the Notaries Act, and the ministry says documents notarized remotely won't be authenticated or apostilled by Ontario's Official Documents Services. Every Ontario notary uses an embossed notarial seal showing "Notary Public" and "Ontario". Non-lawyer notaries also use an approved stamp.</p>"""),
        ("same", "Is a notary public the same as a commissioner for taking oaths in Ontario?", f"""          <p>No. A notary public holds every power a commissioner has, but a commissioner doesn't hold a notary's powers. The ministry's <a href="{CN_ON_APPLY}" rel="noopener">comparison of the two roles</a> says commissioners can't notarize documents, notarize their own affidavit or certify true copies. This table sets the Ontario rules side by side, from the ministry's own pages.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Question</th><th scope="col">Commissioner for taking affidavits</th><th scope="col">Notary public</th></tr></thead>
            <tbody>
              <tr><th scope="row">Governing law</th><td>Commissioners for Taking Affidavits Act</td><td>Notaries Act</td></tr>
              <tr><th scope="row">Take affidavits, oaths, declarations and affirmations</th><td>Yes</td><td>Yes</td></tr>
              <tr><th scope="row">Witness or certify, and attest, the signing of a document</th><td>No</td><td>Yes, under section 3</td></tr>
              <tr><th scope="row">Certify a true copy</th><td>No; the Act doesn't itself authorize it</td><td>Yes, under section 3</td></tr>
              <tr><th scope="row">Remote service</th><td>Allowed if Regulation 431/20 conditions are met</td><td>Not permitted</td></tr>
              <tr><th scope="row">Holds the role automatically</th><td>Lawyers, paralegals, municipal clerks and other listed office holders</td><td>No one; every notary must apply</td></tr>
              <tr><th scope="row">Term</th><td>10 years for appointments made from January 1, 2026; office holders while in office</td><td>Lifetime for licensed lawyers and paralegals; 10 years for others</td></tr>
              <tr><th scope="row">Stamp or seal</th><td>Approved stamp, except office holders</td><td>Embossed seal; non-lawyers also need a stamp</td></tr>
              <tr><th scope="row">Ontario will apostille the document</th><td>No</td><td>Yes, if the signature and seal match Ontario's records</td></tr>
            </tbody>
          </table></div>"""),
        ("qualify", "Who qualifies as a commissioner of oaths in Ontario?", f"""          <p>People holding certain offices, including lawyers, paralegals and municipal clerks, are commissioners automatically and don't apply. Anyone else must apply to the Ministry of the Attorney General and work at a registered Ontario business or organization that needs commissioner services as part of its regular business, according to the <a href="{CN_ON_APPLY}" rel="noopener">ministry's application page</a>.</p>
          <p>Notary status is never automatic. Ontario lawyers and paralegals licensed by the Law Society of Ontario apply to Official Documents Services and, once approved, hold a <a href="{CN_ON_LAWYER}" rel="noopener">lifetime appointment</a> while they stay in good standing. Other applicants must show that notarizing is a required part of their job, and the ministry doesn't grant a notary appointment to someone who only needs a commissioner's powers. As of 26 November 2026, the ministry lists a $75 fee for a new commissioner application and $110 for a new non-lawyer notary application. Ontario lists a $145 one-time fee for lawyers and paralegals.</p>"""),
        ("notarize", "Can a commissioner of oaths notarize documents in Ontario?", f"""          <p>No. The Ministry of the Attorney General says commissioners cannot notarize documents or certify true copies. Its guide adds that the Commissioners for Taking Affidavits Act doesn't itself authorize commissioners to certify true copies, though another legal document may give a particular commissioner that authority.</p>
          <p>Global Affairs Canada takes the same line nationally. Its <a href="{CN_GAC_FAQ}" rel="noopener">authentication FAQ</a> says the rules are set by each province or territory, and that commissioners for oaths in Canada generally aren't authorized to certify copies. Our guide to <a href="certified-true-copy-canada.html">certified true copies in Canada</a> explains who can certify a copy for different recipients.</p>"""),
        ("abroad", "Which one do you need for a document going abroad?", f"""          <p>For a document that needs an apostille from Ontario, you usually need a notary. Ontario's <a href="{CN_ON_AUTH}" rel="noopener">Official Documents Services</a> lists documents commissioned by a commissioner for taking affidavits among those it cannot authenticate. It authenticates notarized documents by comparing the notary's signature and seal with its records, and both must appear on the same page.</p>
          <p>Some Ontario public documents, such as business registry documents issued since 1991, can be apostilled without notarizing. <a href="{CN_GAC_REQ}" rel="noopener">Global Affairs Canada</a> says the destination country's law decides whether authentication is needed, and that a document notarized in Ontario goes to Ontario whatever its origin. Before booking, check:</p>
          <ul>
            <li>what the foreign recipient asks for: a sworn affidavit, a witnessed signature or a certified copy;</li>
            <li>whether the document can go to the competent authority without notarizing, using the official eligibility portal;</li>
            <li>which province the notary is appointed in, since that largely decides where the apostille comes from;</li>
            <li>that the notary will meet you in person, as Ontario won't apostille a remote notarization.</li>
          </ul>
          <p>Our guides to <a href="apostille-vs-notarization-canada.html">apostille vs notarization</a> and <a href="apostille-ontario.html">apostilles in Ontario</a> cover the next steps, and our general guide explains <a href="apostille-canada-guide.html">how to get an apostille in Canada</a>.</p>"""),
        ("provinces", "How other provinces draw the line", f"""          <p>Each province sets its own rules, so the Ontario answer doesn't carry over. In <a href="{CN_NS}" rel="noopener">Nova Scotia</a>, the Minister of Justice appoints commissioners of oaths under the Notaries and Commissioners Act, and notary appointments are limited to MLAs and practising lawyers. Nova Scotia says a notary may certify true copies, and that another province's law may require a notary for an affidavit used there.</p>
          <p><a href="{CN_NL_OATHS}" rel="noopener">Newfoundland and Labrador</a> says its commissioners for oaths cannot verify true copies, cannot take affidavits or statutory declarations for use outside the province, and cannot issue deeds and contracts. Its <a href="{CN_NL_NOTARY}" rel="noopener">notary policy</a> restricts appointments to lawyers and articled clerks in good standing, apart from cases of public need, and notaries there are appointed for life.</p>"""),
        ("find", "Where to find a notary or commissioner in Ontario", f"""          <p>Where you go depends on what the document is for. Ontario says court affidavits can be sworn before a court official at the courthouse where you file, and ServiceOntario centres that offer commissioner services can commission affidavits needed for Ontario government services. ServiceOntario doesn't commission oaths for certain legal, financial or federal purposes. Municipal licence and zoning affidavits can be sworn before a clerk at city hall.</p>
          <p>For private and commercial documents, you need a notary or commissioner of your own choosing. Official Documents Services says it has no in-house notary. For corporate documents going abroad, our <a href="apostille-notarization-canada.html">apostille and notarization service</a> coordinates the process, with notarization by a licensed Ontario partner notary. AML Canada isn't a notary or commissioner itself.</p>"""),
    ],
    faqs=[("Can a lawyer notarize documents in Ontario?", "Only if appointed as a notary. Every Ontario lawyer and paralegal is a commissioner for taking affidavits automatically, but the Ministry of the Attorney General says there are no notaries by virtue of office and lawyers must apply to be appointed."),
          ("Can a commissioner of oaths certify a true copy in Ontario?", "No. The ministry says commissioners cannot certify true copies, and the Commissioners for Taking Affidavits Act doesn't itself give them that power. A notary public can certify and attest a true copy under section 3 of the Notaries Act."),
          ("Can documents be commissioned or notarized remotely in Ontario?", "An oath or declaration can be commissioned remotely if the conditions in Regulation 431/20 are met. Notarization can't be done remotely under the Notaries Act, and Ontario won't apostille a remotely notarized document."),
          ("Will Ontario apostille an affidavit sworn before a commissioner?", "No. Ontario's Official Documents Services lists documents commissioned by a commissioner for taking affidavits among the documents it cannot authenticate."),
          ("Does ServiceOntario notarize documents?", "Ontario says ServiceOntario centres that offer commissioner services can commission affidavits needed for Ontario government services. Official Documents Services says it has no in-house notary.")],
    sources=[("Ontario, Information for notaries public", CN_ON_NOTARY),
             ("Ontario, Find a notary public or commissioner of oaths", CN_ON_FIND),
             ("Ontario, Becoming a commissioner or notary public (non-lawyer and non-paralegal)", CN_ON_APPLY),
             ("Ontario, Guide for newly appointed commissioners for taking affidavits", CN_ON_GUIDE),
             ("Ontario, How to become a notary public (lawyers and paralegals)", CN_ON_LAWYER),
             ("Ontario, Authenticate a document for use outside Canada", CN_ON_AUTH),
             ("Global Affairs Canada, Requirements", CN_GAC_REQ), ("Global Affairs Canada, Frequently asked questions", CN_GAC_FAQ),
             ("Nova Scotia, Commissioners of oaths and notaries public", CN_NS),
             ("Newfoundland and Labrador, Commissioner for oaths FAQ", CN_NL_OATHS),
             ("Newfoundland and Labrador, Notaries public FAQ", CN_NL_NOTARY)],
    related=["apostille-vs-notarization-canada.html", "certified-true-copy-canada.html", "apostille-ontario.html"],
)

EFT_F_GUIDE = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/eft-dt/eft-dt-eng"
EFT_F_24 = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/24hour/1-eng"
EFT_F_API = "https://fintrac-canafe.canada.ca/reporting-declaration/info/api/api-eng"
EFT_L_PCMLTFR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/FullText.html"
EFT_L_PCMLTFA = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/FullText.html"

GUIDES["fintrac-eft-reporting.html"] = dict(
    checked="28 November 2026",
    title="FINTRAC EFT Reporting: Who Files an EFTR and When | AML Canada",
    desc="FINTRAC EFT reporting: which international transfers of $10,000 or more you report, initiation vs final receipt, the 24-hour rule and the 5-day deadline.",
    crumb="EFT reporting",
    h1="FINTRAC EFT reporting: who files an EFTR, and when",
    lede="FINTRAC EFT reporting applies when a financial entity, money services business, foreign money services business or casino initiates or finally receives an international electronic funds transfer of $10,000 or more. The Electronic Funds Transfer Report (EFTR) is due within 5 working days. Transfers within Canada are not reported.",
    label="Guide · EFT reporting",
    service="fintrac-reporting-software.html",
    date="2026-11-28",
    takeaways=["Only international transfers of $10,000 or more are reported, sent or finally received.",
               "The business that initiates or finally receives the transfer files. Intermediaries keep records instead.",
               "Linked transfers in a static 24-hour window are added together, SWIFT and non-SWIFT alike.",
               "The EFTR is due within 5 working days after the day you initiate or finally receive the transfer."],
    sections=[
        ("what-is-eftr", "What is FINTRAC EFT reporting?", f"""          <p>An EFTR tells FINTRAC about an international electronic funds transfer of $10,000 or more that your business initiates or finally receives. FINTRAC defines an international transfer as any electronic funds transfer "other than for the transfer of funds within Canada." See <a href="{EFT_F_GUIDE}" rel="noopener">FINTRAC's guidance on reporting electronic funds transfers</a>.</p>
          <p>For SWIFT messages, only SWIFT MT-103 messages and their equivalent count. Direct deposits, pre-authorized debits, cheque imaging and presentment, and a beneficiary withdrawing cash from their own account are excluded, as are certain clearing and internal treasury transfers.</p>
          <p>The EFTR sits alongside your other reports. Our <a href="fintrac-reporting-requirements.html">FINTRAC reporting requirements guide</a> compares every report, its threshold and its deadline.</p>"""),
        ("who-must-report", "Who must report electronic funds transfers?", """          <p>Three sectors must comply with FINTRAC's EFT reporting requirements: financial entities, money services businesses (including foreign money services businesses) and casinos. Since July 1, 2024, armoured car businesses must register as money services businesses.</p>
          <p>If you are an agent acting for another reporting entity, the entity you act for carries the reporting obligation for that activity. A service provider can submit and correct EFTRs on your behalf, but FINTRAC says the legal responsibility "cannot be delegated" (PCMLTFR s. 133).</p>"""),
        ("initiation-final-receipt", "Initiation vs final receipt: which side files?", """          <p>The business at each end of the transfer files its own EFTR. Initiation is the first transmission of instructions, made by the first reporting entity at a client's request. Final receipt is when you are the last reporting entity to receive the transfer for remittance to a beneficiary.</p>
          <p>If you only pass a transfer along as an intermediary, you don't report it to FINTRAC. You still keep records of it and send the requester and beneficiary details with it under the travel rule.</p>
          <div class="table-wrap">
            <table>
              <thead><tr><th scope="col">Your role</th><th scope="col">Report to FINTRAC?</th><th scope="col">Rule</th></tr></thead>
              <tbody>
                <tr><th scope="row">Financial entity or casino initiates</th><td>Yes, at $10,000 or more</td><td>PCMLTFR ss. 7(1)(b), 70(1)(b)</td></tr>
                <tr><th scope="row">Financial entity or casino finally receives</th><td>Yes, at $10,000 or more</td><td>PCMLTFR ss. 7(1)(c), 70(1)(c)</td></tr>
                <tr><th scope="row">MSB initiates or finally receives</th><td>Yes, at $10,000 or more</td><td>PCMLTFR s. 30(1)(b), (c)</td></tr>
                <tr><th scope="row">MSB both initiates and finally receives</th><td>Yes, if requester and beneficiary have different residential status</td><td>PCMLTFR s. 30(1)(d), (e)</td></tr>
                <tr><th scope="row">Foreign MSB</th><td>Yes, if the client in Canada sends or receives country to country</td><td>PCMLTFR s. 33(1)(b) to (e)</td></tr>
                <tr><th scope="row">Intermediary only</th><td>No, but keep records and apply the travel rule</td><td>PCMLTFA s. 9.5</td></tr>
              </tbody>
            </table>
          </div>"""),
        ("msb-residential-status", "How do MSBs decide if a transfer is international?", """          <p>An MSB that is both the initiator and the final receiver of the same transfer must check the residential status of the requester and the beneficiary. FINTRAC treats a client as "in Canada" when, for example, their address is in Canada, their ID was issued in Canada, or their banking or payment service is based in Canada.</p>
          <p>If the requester is in Canada and the beneficiary is outside Canada, you report the initiation. In the reverse case, you report the final receipt. If both are in Canada, there is no EFTR. FINTRAC says this rule captures transfers between clients of the same MSB that may never cross a border.</p>
          <p>When you only initiate or only finally receive a transfer to or from Canada, you don't need to determine residential status.</p>"""),
        ("threshold", "What is the $10,000 EFT threshold, and how do you convert currency?", """          <p>The threshold is $10,000 CAD or more in a single transfer, or in linked transfers under the 24-hour rule. For a transfer in a foreign currency, convert it using the Bank of Canada exchange rate in effect at the time of the transaction (PCMLTFR s. 125).</p>
          <p>If the Bank of Canada doesn't publish a rate for that currency, use the rate you set in the normal course of business. FINTRAC expects your compliance policies and procedures to describe how you set it.</p>"""),
        ("24-hour-rule", "How does the 24-hour rule apply to EFTs?", f"""          <p>You must file an EFTR when two or more international transfers total $10,000 or more within a static 24-hour window and you know they are linked (PCMLTFR ss. 127(1), 128(1)). The links that count depend on the direction of the transfer.</p>
          <ul>
            <li>Transfers you initiate: requested by the same person or entity, on behalf of the same person or entity, or for the same beneficiary.</li>
            <li>Transfers you finally receive: requested by the same person or entity, or for the same beneficiary.</li>
          </ul>
          <p>SWIFT and non-SWIFT transfers are added together and reported in the same EFTR. FINTRAC's example: a $12,000 SWIFT transfer and a $7,000 non-SWIFT transfer requested by the same client in one window go on one report. Our <a href="fintrac-24-hour-rule.html">guide to the FINTRAC 24-hour rule</a> compares how the rule works for each report type, and <a href="{EFT_F_24}" rel="noopener">FINTRAC's 24-hour rule guidance</a> lists the exceptions.</p>"""),
        ("deadline", "What is the EFTR deadline?", f"""          <p>You must send the EFTR to FINTRAC within five working days after the day you initiate or finally receive the transfer (<a href="{EFT_L_PCMLTFR}" rel="noopener">PCMLTFR s. 132(1)</a>). The clock starts the day after the transfer, so a Monday transfer is due by the following Monday, unless a public holiday falls in between.</p>"""),
        ("what-to-include", "What information goes on an EFTR?", f"""          <p>The EFTR has two parts: general information and transaction information. The general part covers your business, the direction (initiation or final receipt), the aggregation type and the 24-hour window. The transaction part covers SWIFT or non-SWIFT, date and time, amount, currency, exchange rate and source of funds.</p>
          <p>It also names the requester, any account holder or third party, the initiator, sender, receiver, beneficiary and any third party to the beneficiary. MSBs add the client's residential status. FINTRAC marks each field as mandatory, mandatory for processing or reasonable efforts.</p>
          <h3>How to submit</h3>
          <p>EFTRs go through the FINTRAC Web Reporting System, suited to lower volumes, or <a href="fintrac-api-report-submission.html">FINTRAC API report submission</a>, a system-to-system channel. Paper is only for businesses without the technical capability to report electronically (PCMLTFR s. 131). If you send many transfers, you can <a href="fintrac-reporting-software.html">file EFTRs through the API with our reporting software</a>, which applies 24-hour checks and validates each report before it is approved.</p>"""),
        ("checklist", "EFTR process checklist", """          <ul>
            <li>Your system flags every transfer that leaves or enters Canada, and excludes domestic ones.</li>
            <li>Foreign currency amounts are converted at the Bank of Canada rate in effect at the time.</li>
            <li>Your policies define your static 24-hour window, and the system adds linked transfers for each direction.</li>
            <li>SWIFT and non-SWIFT transfers feed the same aggregation.</li>
            <li>MSBs record residential status when they are both initiator and final receiver.</li>
            <li>The deadline is counted in working days from the day after the transfer.</li>
            <li>Intermediary transfers are recorded and carry travel-rule information, but aren't reported.</li>
            <li>Any service provider filing for you is monitored, since the responsibility stays with you.</li>
          </ul>"""),
    ],
    faqs=[("Does FINTRAC share EFTRs with the CRA?", "Only in the circumstances the Act sets. Under PCMLTFA s. 55(3)(b), FINTRAC must disclose designated information to the Canada Revenue Agency when it has reasonable grounds to suspect the information would be relevant to a money laundering, terrorist financing or sanctions evasion offence, and also to a tax evasion or false refund offence."),
          ("Are domestic EFTs reported to FINTRAC?", "No. EFT reporting covers only transfers other than those within Canada. An MSB that sends money between two clients in Canada has no EFTR to file."),
          ("How long do I have to file an EFTR?", "Five working days after the day you initiate or finally receive the transfer, under PCMLTFR s. 132(1)."),
          ("Do I report incoming and outgoing transfers?", "Yes. You report the initiation of outgoing international transfers and the final receipt of incoming ones, each at $10,000 or more. Each direction has its own 24-hour rule links."),
          ("Can a service provider file EFTRs for us?", "Yes. A service provider can submit and correct EFTRs on your behalf, but your business stays legally responsible for meeting the requirements.")],
    sources=[("FINTRAC, Reporting electronic funds transfers to FINTRAC", EFT_F_GUIDE), ("FINTRAC, The 24-hour rule", EFT_F_24),
             ("FINTRAC API report submission", EFT_F_API),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations, SOR/2002-184", EFT_L_PCMLTFR),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act, S.C. 2000, c. 17", EFT_L_PCMLTFA)],
    related=["fintrac-24-hour-rule.html", "fintrac-api-report-submission.html", "large-cash-transaction-report-canada.html"],
)


# fintrac-24-hour-rule: exec() after guides_v3.py definitions (GUIDES, F_24, F_LCTR, F_EFT, F_LVCTR exist).
# Official sources checked 28 November 2026.
H24_REGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/page-14.html"

GUIDES["fintrac-24-hour-rule.html"] = dict(
    checked="28 November 2026",
    title="FINTRAC 24-Hour Rule: How Aggregation Works | AML Canada",
    desc="The FINTRAC 24-hour rule explained: the static window, conductor, on behalf of and beneficiary aggregation, and how it differs for LCTR, LVCTR and EFTR.",
    crumb="24-hour rule",
    h1="The FINTRAC 24-hour rule: when separate transactions become one report",
    lede="The FINTRAC 24-hour rule treats two or more transactions of the same type that total $10,000 or more within 24 consecutive hours as a single transaction, when you know they share a conductor, an on-behalf-of party or a beneficiary. It applies to large cash, large virtual currency, electronic funds transfer and casino disbursement reports. The parties you aggregate on, and the exceptions, differ for each report.",
    label="Guide · 24-hour rule",
    service="fintrac-reporting-software.html",
    date="2026-11-28",
    takeaways=["PCMLTFR ss. 126 to 130 deem linked transactions totalling $10,000 or more within 24 consecutive hours to be a single transaction.",
               "FINTRAC's guidance says you set a static 24-hour window, document it in your policies and state it in each report.",
               "Since June 1, 2021, FINTRAC's guidance says transactions of any amount are aggregated, including ones of $10,000 or more.",
               "Final receipt of an EFT aggregates only on requester and beneficiary, and the public body exceptions apply differently to each report."],
    sections=[
        ("what-it-is", "What is the FINTRAC 24-hour rule?", f"""          <p>The 24-hour rule is the requirement to add together two or more transactions of the same type that total $10,000 or more within 24 consecutive hours, when you know they are linked by the same party. The Regulations then treat them as a single transaction of $10,000 or more, which triggers the report.</p>
          <p>The rule is set out in <a href="{H24_REGS}" rel="noopener">sections 126 to 130 of the Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations</a>. FINTRAC's <a href="{F_24}" rel="noopener">24-hour rule guidance</a> says all reporting entities must comply with it. Amounts are in Canadian dollars or the equivalent in foreign or virtual currency.</p>
          <p>FINTRAC's guidance says the rule applies to all reports with a $10,000 threshold. The thresholds and deadlines for each report are covered in our guide to <a href="fintrac-reporting-requirements.html">FINTRAC reporting requirements</a>.</p>"""),
        ("three-tests", "The three conditions for aggregation", """          <p>FINTRAC's guidance says you must aggregate transactions when all three of these conditions are met. If any one is missing, the rule doesn't combine them.</p>
          <ul>
            <li>They are the same transaction type, for example two receipts of cash.</li>
            <li>Together they total $10,000 or more within a consecutive 24-hour window, which cannot exceed 24 hours.</li>
            <li>They share the same aggregation type: the same conductor, the same on-behalf-of party (third party) or the same beneficiary.</li>
          </ul>
          <p>The Regulations add a knowledge test. Transactions are deemed to be one only if you know they are linked in one of those ways. FINTRAC's guidance also says you should consider the rule across all your locations, including ones in different cities or provinces.</p>"""),
        ("static-window", "What is the static 24-hour window?", """          <p>A static 24-hour window is a fixed 24-hour period that you choose in advance, such as 9 a.m. Monday to 8:59 a.m. Tuesday. FINTRAC's guidance says you must set where your window begins and ends, and your policies and procedures should record those times.</p>
          <p>You can use different static windows for different transaction types or business lines. FINTRAC gives the example of 12 a.m. to 11:59 p.m. for wire transfers and 8 p.m. to 7:59 p.m. for cash. Each transaction belongs to one window only and cannot overlap two.</p>
          <p>You also enter your window's start and end times in a mandatory field when you submit a report. If you operate in more than one time zone, FINTRAC's examples convert every transaction to the time zone your window is based on.</p>
          <p>The static window is for threshold reporting only. FINTRAC's guidance says you must still monitor all transactions, regardless of the window, for suspicious activity.</p>"""),
        ("by-report", "How does the 24-hour rule apply to each report?", f"""          <p>The parties you aggregate on are set separately for each report in the Regulations. This table brings them together, with the exceptions that switch some of them off.</p>
          <div class="table-wrap">
            <table>
              <thead><tr><th scope="col">Report</th><th scope="col">Aggregate on</th><th scope="col">Exception (public body, $75 million listed corporation or trust, regulated pension fund administrator)</th><th scope="col">Regulation</th></tr></thead>
              <tbody>
                <tr><th scope="row">Large cash transaction report (LCTR)</th><td>Same conductor, same on-behalf-of party, same beneficiary</td><td>None in s. 126</td><td>PCMLTFR s. 126</td></tr>
                <tr><th scope="row">Large virtual currency transaction report (LVCTR)</th><td>Same conductor, same on-behalf-of party, same beneficiary</td><td>Beneficiary aggregation doesn't apply if the beneficiary is one of these</td><td>PCMLTFR s. 129</td></tr>
                <tr><th scope="row">EFTR, initiation of an international EFT</th><td>Same requester, same on-behalf-of party, same beneficiary</td><td>Requester and on-behalf-of aggregation don't apply if the request is made by or for one of these</td><td>PCMLTFR s. 127</td></tr>
                <tr><th scope="row">EFTR, final receipt of an EFT</th><td>Same requester, same beneficiary (no on-behalf-of test)</td><td>Beneficiary aggregation doesn't apply if the beneficiary is one of these</td><td>PCMLTFR s. 128</td></tr>
                <tr><th scope="row">Casino disbursement report</th><td>Requested by, received by, requested on behalf of, or received on behalf of the same person or entity</td><td>None in s. 130</td><td>PCMLTFR s. 130</td></tr>
              </tbody>
            </table>
          </div>
          <p>FINTRAC's guidance says the EFT rule applies to financial entities, money services businesses, foreign money services businesses and casinos. Our guides on <a href="large-cash-transaction-report-canada.html">large cash transaction reports</a>, <a href="large-virtual-currency-transaction-report.html">large virtual currency transaction reports</a> and <a href="fintrac-eft-reporting.html">FINTRAC EFT reporting</a> cover each report in full.</p>"""),
        ("exceptions", "When can't you use the 24-hour rule exceptions?", """          <p>FINTRAC's guidance says you cannot use the public body, large corporation or pension fund exception for any transaction that is $10,000 or more on its own. You report that transaction in a separate report, because it meets the threshold by itself.</p>
          <p>The exception for very large corporations and trusts needs all of these: minimum net assets of $75 million on the last audited balance sheet, shares or units traded on a Canadian stock exchange or one designated under subsection 262(1) of the Income Tax Act, and operations in a Financial Action Task Force member country.</p>"""),
        ("any-amount", "Do transactions over $10,000 count toward the rule?", """          <p>Yes. FINTRAC's guidance says that as of June 1, 2021, you aggregate transactions of any amount, at, below or above $10,000, when together they meet the rule. Before that date, transactions of $10,000 or more in the same window were reported separately.</p>
          <p>A single transaction of $10,000 or more goes in its own report unless it can be aggregated with others. If it is already included in a 24-hour rule report, FINTRAC's guidance says you don't need to report it again on its own.</p>"""),
        ("roles", "Same conductor, on behalf of or beneficiary: worked examples", """          <p>Aggregation follows the role a party plays. FINTRAC's guidance says a person who is the conductor in one transaction and the on-behalf-of party in another doesn't trigger aggregation on either role.</p>
          <ol>
            <li>Martha deposits $9,000 cash into Mike's account, and Iris deposits $4,000 on behalf of Martha into Tom's account. No roles match, so nothing is aggregated.</li>
            <li>Martha deposits $9,000 cash into Mike's account, and Iris deposits $8,000 on behalf of Martha into Mike's account. Both have Mike as beneficiary, so you submit one report with both transactions, aggregated on the beneficiary.</li>
          </ol>
          <p>These examples come from FINTRAC's guidance. One person can hold two roles in the same transaction, such as a client depositing cash into their own account. When two reports contain exactly the same transactions under different aggregation types, FINTRAC says you may send only one, and should document that choice. If the reports overlap only partly, you must send all of them.</p>"""),
        ("process", "What your 24-hour rule process should include", """          <p>FINTRAC's guidance says your business must have a process to review and aggregate transactions under the rule, documented in your compliance policies and procedures. This checklist turns the guidance into points to test.</p>
          <ul>
            <li>The start and end time of each static window, by transaction type or business line, and the time zone it uses.</li>
            <li>How you link transactions by conductor, on-behalf-of party and beneficiary, across all locations.</li>
            <li>Which aggregation types apply to each report, including the narrower set for EFT final receipt.</li>
            <li>When you apply the public body, large corporation and pension fund exceptions, and the check for single transactions of $10,000 or more.</li>
            <li>How you handle identical and partly overlapping reports, and where you record the decision.</li>
            <li>How the window times are entered in the mandatory report field.</li>
          </ul>
          <p>Doing this by hand gets hard as volumes grow. Our <a href="fintrac-reporting-software.html">FINTRAC reporting software</a> runs configurable 24-hour aggregation checks for each report type and surfaces potentially related transactions for your team to confirm, so you can file aggregated LCTRs, LVCTRs and EFTRs through FINTRAC's API where you are enrolled.</p>"""),
    ],
    faqs=[("What is the 24-hour rule in money laundering reporting?", "In Canada, it is the requirement under PCMLTFR ss. 126 to 130 to treat two or more linked transactions of the same type that total $10,000 or more within 24 consecutive hours as one transaction for FINTRAC reporting."),
          ("What is the FINTRAC static 24-hour rule?", "FINTRAC's guidance says you fix a static 24-hour window, such as 9 a.m. Monday to 8:59 a.m. Tuesday, and aggregate within it. You can use different windows for different transaction types or business lines."),
          ("How does the 24-hour rule apply to EFTs?", "For international EFTs you initiate, you aggregate on the same requester, on-behalf-of party or beneficiary (PCMLTFR s. 127). For EFTs you finally receive, you aggregate on the same requester or beneficiary only (s. 128)."),
          ("Does the static window change how I monitor for suspicious transactions?", "No. FINTRAC's guidance says you must monitor all transactions for suspicion regardless of the static 24-hour window."),
          ("Do I aggregate transactions across branches?", "Yes. FINTRAC's guidance says to consider the 24-hour rule broadly across your business, including transactions at multiple locations in the same 24-hour window.")],
    sources=[("FINTRAC, The 24-hour rule", F_24),
             ("PCMLTFR SOR/2002-184, ss. 126 to 130", H24_REGS),
             ("Reporting large cash transactions", F_LCTR),
             ("Reporting electronic funds transfers", F_EFT),
             ("Reporting large virtual currency transactions", F_LVCTR)],
    related=["large-cash-transaction-report-canada.html", "large-virtual-currency-transaction-report.html", "fintrac-eft-reporting.html"],
)


LV_GUIDE = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/lvctr/lvctr-eng"
LV_24 = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/24hour/1-eng"
LV_PCMLTFR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/FullText.html"

GUIDES["large-virtual-currency-transaction-report.html"] = dict(
    checked="28 November 2026",
    title="Large Virtual Currency Transaction Report (LVCTR) | AML Canada",
    desc="When a large virtual currency transaction report is due, how to convert crypto to Canadian dollars, how the 24-hour rule applies, and the exceptions.",
    crumb="LVCTR",
    h1="Large virtual currency transaction report: when and how to file",
    lede="A large virtual currency transaction report (LVCTR) is due to FINTRAC within 5 working days when you receive virtual currency worth $10,000 or more, in one transaction or in linked receipts within 24 hours. You value the receipt with your own documented exchange rate, because the Bank of Canada publishes no virtual currency rates.",
    label="Guide · Large virtual currency transactions",
    service="fintrac-reporting-software.html",
    date="2026-11-28",
    takeaways=["An LVCTR is due when you receive virtual currency worth $10,000 or more, alone or in linked receipts within 24 consecutive hours.",
               "You receive virtual currency when the transaction can no longer be reversed or cancelled.",
               "The deadline is 5 working days after the day of receipt, counting Monday to Friday without public holidays.",
               "You use your own exchange rate, set out in your policies, and report the rate on each transaction."],
    sections=[
        ("what-is-an-lvctr", "What is a large virtual currency transaction report?", f"""          <p>A large virtual currency transaction report tells FINTRAC that you received virtual currency equivalent to $10,000 or more in a single transaction, or in 2 or more receipts that the 24-hour rule adds together. FINTRAC's guidance says all reporting entities must comply with this requirement (<a href="{LV_GUIDE}" rel="noopener">FINTRAC's LVCTR guidance</a>, citing PCMLTFR s. 133).</p>
          <p>Virtual currency is a digital representation of value, or a private key that gives access to one, that can be used for payment or investment and can be readily exchanged for funds or for another virtual currency that can (PCMLTFR s. 1(2)). Gaming tokens that can't be exchanged for funds, and currencies redeemable only for gift cards or loyalty rewards, fall outside the definition.</p>
          <p>The report covers receipts only. Sending virtual currency is handled by other obligations, such as the <a href="fintrac-travel-rule-ministerial-directives.html">travel rule</a>.</p>"""),
        ("when-is-it-received", "When do you receive virtual currency for reporting purposes?", """          <p>FINTRAC's guidance says you are in receipt of virtual currency when the transaction can no longer be reversed or cancelled. That moment starts both the threshold test and the deadline clock.</p>
          <p>The guidance sets the order: first decide when you received the virtual currency, then decide whether the amount meets the $10,000 threshold. Your policies should say what event your business treats as irreversible receipt, so staff and systems apply it the same way each time.</p>"""),
        ("deadline", "What is the LVCTR deadline?", f"""          <p>You must submit the LVCTR within 5 working days after the day on which you receive the amount (PCMLTFR s. 132(2), as cited in <a href="{LV_GUIDE}" rel="noopener">FINTRAC's guidance</a>). A working day for an EFT report or an LVCTR is Monday to Friday, excluding Saturday, Sunday and public holidays.</p>
          <p>Receipt on a Friday therefore gives you until the following Friday, if no public holiday falls in between. The deadlines for other reports are compared in our <a href="fintrac-reporting-requirements.html">FINTRAC reporting requirements</a> guide.</p>"""),
        ("exchange-rate", "Which exchange rate do you use to convert virtual currency?", f"""          <p>You must use the exchange rate you establish in the normal course of your business, because the Bank of Canada does not publish exchange rates for virtual currency (<a href="{LV_GUIDE}" rel="noopener">FINTRAC's guidance</a>, citing PCMLTFR s. 125). Your compliance policies and procedures must describe how you set that rate.</p>
          <p>FINTRAC's guidance says your policies must cover how you select exchange rates and their source. Each reported transaction carries a mandatory "Exchange rate used for the transaction" field, which is the rate to Canadian dollars you used.</p>
          <p>As of 28 November 2026, FINTRAC's guidance names no required price feed or time of day. In our view, a rate that is written down, applied consistently and kept with the record is easier to explain in an examination than one picked case by case.</p>"""),
        ("24-hour-rule", "How does the 24-hour rule apply to virtual currency?", f"""          <p>You must also file when you receive 2 or more amounts of virtual currency totalling $10,000 or more within a consecutive 24-hour window and you know they were conducted by the same person or entity, on behalf of the same third party, or for the same beneficiary (PCMLTFR s. 129(1)). The individual amounts can be any size.</p>
          <p>The LVCTR form asks for the start and end date and time of your 24-hour period, with the UTC offset. FINTRAC's guidance notes you aggregate on each party separately, so you can have one window for conductors and another for beneficiaries. The full mechanics, including how the rule differs for EFTs, are in our <a href="fintrac-24-hour-rule.html">FINTRAC 24-hour rule</a> guide and <a href="{LV_24}" rel="noopener">FINTRAC's 24-hour rule guidance</a>.</p>"""),
        ("exceptions", "When is an LVCTR not required?", f"""          <p>FINTRAC's guidance lists 3 exceptions for the initial receipt of virtual currency (<a href="{LV_GUIDE}" rel="noopener">section 7 of the LVCTR guidance</a>). Later transactions involving the same virtual currency can still carry their own obligations.</p>
          <ul>
            <li>Linked receipts each under $10,000 that total $10,000 or more within 24 consecutive hours, when you know they are for a public body, a very large corporation or trust, or a regulated pension fund administration.</li>
            <li>A receipt of $10,000 or more received as compensation for validating a transaction recorded in a distributed ledger, or as a nominal amount sent only to validate another transaction or a transfer of information.</li>
            <li>Virtual currency received for your own operational purposes, such as currency received or bought as holdings for your business.</li>
          </ul>"""),
        ("form-and-fields", "What information goes in the LVCTR?", f"""          <p>The LVCTR form has 4 sections: general information, transaction information, starting action and completing action. One report can hold several transactions totalling $10,000 or more within one 24-hour period, at the same or different locations.</p>
          <p>Fields are marked mandatory (*), mandatory for processing (‡), mandatory if applicable (†) or reasonable measures. When a report combines several receipts and none is $10,000 or more alone, mandatory fields not obtained at the time become reasonable measures fields (PCMLTFR s. 152(2)). Field-by-field rules are in Annex A of <a href="{LV_GUIDE}" rel="noopener">FINTRAC's LVCTR guidance</a>.</p>
          <div class="table-wrap">
            <table>
              <thead><tr><th scope="col">Check before you submit</th><th scope="col">Where FINTRAC sets it</th></tr></thead>
              <tbody>
                <tr><th scope="row">Receipt time is when the transaction became irreversible</th><td>Section 3 of the guidance</td></tr>
                <tr><th scope="row">Exchange rate to Canadian dollars is entered for each transaction</th><td>Annex A, starting action</td></tr>
                <tr><th scope="row">Virtual currency type is selected, or "Other" with its full name</th><td>Annex A, starting action</td></tr>
                <tr><th scope="row">Sending virtual currency address is given for every starting action</th><td>Annex A, starting action</td></tr>
                <tr><th scope="row">24-hour period start and end include the UTC offset</th><td>Annex A, general information</td></tr>
                <tr><th scope="row">Each transaction is marked above or below threshold</th><td>Annex A, transaction information</td></tr>
                <tr><th scope="row">The report is filed within 5 working days of receipt</th><td>PCMLTFR s. 132(2)</td></tr>
              </tbody>
            </table>
          </div>"""),
        ("how-to-submit", "How do you submit an LVCTR to FINTRAC?", """          <p>You submit the report electronically through the FINTRAC Web Reporting System, which FINTRAC describes as geared to lower reporting volumes, or through FINTRAC API report submission, a system-to-system transfer (PCMLTFR s. 131(1)). Paper is allowed only if you lack the technical capability to report electronically.</p>
          <p>A service provider can submit and correct LVCTRs for you, but FINTRAC's guidance says the legal responsibility stays with you and cannot be delegated. You must keep a copy of each LVCTR for at least 5 years from the date it was created (PCMLTFR ss. 144 and 148(1)(c)). How enrolment and acknowledgements work is covered in our <a href="fintrac-api-report-submission.html">FINTRAC API reporting</a> guide.</p>
          <p>Our <a href="fintrac-reporting-software.html">software can prepare and file LVCTRs through the API</a>, with 24-hour aggregation checks for your team to confirm and validation before approval. Validation doesn't guarantee FINTRAC accepts a report.</p>"""),
    ],
    faqs=[("Is an LVCTR needed if the receipt is also suspicious?", "Possibly both. FINTRAC's guidance says you may need to submit an LVCTR and a suspicious transaction report for the same transaction. See our guide on <a href=\"how-to-file-str-fintrac.html\">how to file an STR</a>."),
          ("Does sending $10,000 in virtual currency trigger an LVCTR?", "No. The LVCTR covers virtual currency you receive. Outgoing transfers carry other obligations, such as the travel rule."),
          ("Can a stablecoin receipt need an LVCTR?", "Yes, if it meets the definition of virtual currency. A FINTRAC example in the LVCTR guidance reports a receipt of 16,000 USDT valued at $21,580."),
          ("Who can file the LVCTR for us?", "A service provider can submit and correct the report for you, but as the reporting entity you remain legally responsible and that responsibility can't be delegated."),
          ("How long do we keep a copy of an LVCTR?", "At least 5 years from the date the report was created, under PCMLTFR ss. 144 and 148(1)(c).")],
    sources=[("FINTRAC, Reporting large virtual currency transactions to FINTRAC", LV_GUIDE),
             ("FINTRAC, Reporting transactions to FINTRAC: The 24-hour rule", LV_24),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations, SOR/2002-184", LV_PCMLTFR)],
    related=["fintrac-24-hour-rule.html", "fintrac-eft-reporting.html", "how-to-file-str-fintrac.html"],
)


LCTR_G = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/lctr-doie/lctr-doie-eng"
LCTR_24 = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/24hour/1-eng"
LCTR_REGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/FullText.html"

GUIDES["large-cash-transaction-report-canada.html"] = dict(
    checked="28 November 2026",
    title="Large Cash Transaction Report in Canada (LCTR) | AML Canada",
    desc="How a large cash transaction report works in Canada: what counts as cash, the 24-hour rule, foreign cash conversion, the 4 form sections, deadline and records.",
    crumb="Large cash transaction report",
    h1="Large cash transaction report in Canada: how to file an LCTR",
    lede="A large cash transaction report in Canada is filed with FINTRAC when you receive $10,000 or more in cash in one transaction, or in several that the 24-hour rule links. You must submit it within 15 calendar days after the day you receive the cash, and keep a copy for at least 5 years.",
    label="Guide · Large cash transactions",
    service="fintrac-reporting-software.html",
    date="2026-11-28",
    takeaways=["An LCTR applies when you receive $10,000 or more in cash, alone or linked under the 24-hour rule.",
               "Cash means bank notes and coins, Canadian or foreign. Cheques and virtual currency are not cash.",
               "The report is due within 15 calendar days after the day you receive the cash.",
               "Keep a copy of each LCTR for at least 5 years from the date it was created."],
    sections=[
        ("what-is-an-lctr", "What is a large cash transaction report?", f"""          <p>A large cash transaction report (LCTR) tells FINTRAC that you received $10,000 or more in cash in a single transaction, according to <a href="{LCTR_G}" rel="noopener">FINTRAC's LCTR guidance</a>. All reporting entities must meet the requirement. If you are a reporting entity and also an employee of one, your employer is responsible for the report.</p>
          <p>A foreign money services business reports only cash of $10,000 or more received in a single transaction from a person or entity in Canada.</p>"""),
        ("what-counts-as-cash", "What counts as cash for an LCTR?", """          <p>For an LCTR, cash means coins and bank notes issued by the Bank of Canada for circulation in Canada, coins and bank notes of other countries, and fiat currency. FINTRAC's guidance lists what is excluded: cheques, money orders, other similar negotiable instruments and virtual currency.</p>
          <p>Virtual currency of $10,000 or more goes on a different report. See our guide to the <a href="large-virtual-currency-transaction-report.html">large virtual currency transaction report</a>.</p>"""),
        ("24-hour-rule", "How does the 24-hour rule apply to cash?", f"""          <p>You must also file an LCTR when you receive 2 or more amounts of cash totalling $10,000 or more within a consecutive 24-hour window and you know they were conducted by the same person or entity, on behalf of the same person or entity, or for the same beneficiary (PCMLTFR s. 126).</p>
          <p>The individual amounts can be below $10,000, and they can happen at the same or different locations. One report can hold all of them. How to set the window and which transactions count is covered in our guide to the <a href="fintrac-24-hour-rule.html">FINTRAC 24-hour rule</a> and in <a href="{LCTR_24}" rel="noopener">FINTRAC's 24-hour rule guidance</a>.</p>"""),
        ("foreign-cash", "How do you convert foreign cash?", """          <p>Convert foreign cash into Canadian dollars using the Bank of Canada exchange rate in effect at the time of the transaction to see whether you have reached $10,000 CAD (PCMLTFR s. 125(a)). If the Bank of Canada does not publish a rate for that currency, use the rate you set in the normal course of business at the time of the transaction (PCMLTFR s. 125(b)).</p>
          <p>FINTRAC's guidance says your process for setting that rate should be written into your compliance policies and procedures.</p>"""),
        ("deadline-and-filing", "When and how do you file an LCTR?", """          <p>You must submit the LCTR within 15 calendar days after the day you receive the cash. FINTRAC's guidance lists two electronic channels: the FINTRAC Web Reporting System (FWR), aimed at lower reporting volumes, and FINTRAC API report submission, a secure system-to-system transfer (PCMLTFR s. 131(1)).</p>
          <p>If you do not have the technical capability to report electronically, you must submit a paper report (PCMLTFR s. 131(2)). To file through FWR you enrol first and use the 7-digit reporting entity number FINTRAC assigns. Teams with steady volumes can <a href="fintrac-reporting-software.html">file LCTRs through the API with our reporting software</a>, which validates each report before it goes for approval.</p>"""),
        ("form-fields", "What goes in the LCTR form?", """          <p>As of 28 November 2026, the LCTR form has 4 sections: general information, transaction information, starting action and completing action. FINTRAC's guidance describes what each one holds.</p>
          <div class="table-wrap">
            <table>
              <thead><tr><th scope="col">Section</th><th scope="col">Main information</th><th scope="col">Check before you submit</th></tr></thead>
              <tbody>
                <tr><th scope="row">General information</th><td>Your business and contact details, aggregation type and 24-hour window, ministerial directives, your report reference number</td><td>The aggregation type matches how the transactions were linked</td></tr>
                <tr><th scope="row">Transaction information</th><td>Date and time, method, location, purpose, whether the transaction is below or above $10,000 CAD, transaction reference number</td><td>Each transaction has its own date and time</td></tr>
                <tr><th scope="row">Starting action</th><td>Amount and currency of cash received, source of cash, conductor, third party</td><td>Foreign cash amount and currency are both recorded</td></tr>
                <tr><th scope="row">Completing action</th><td>Disposition, amount and currency, account or reference details, other people involved, beneficiary</td><td>Any reportable EFT in the disposition is flagged for its own report</td></tr>
              </tbody>
            </table>
          </div>
          <p>Fields are mandatory (marked *), mandatory for processing, mandatory if applicable, or reasonable measures. Leave fields that don't apply blank. FINTRAC says not to enter "N/A", "unknown" or symbols such as "x" or "-".</p>
          <p>Where a report groups several transactions and information for a mandatory field was not obtained at the time, that field becomes a reasonable measures field. If one of those transactions is $10,000 CAD or more, the mandatory fields apply (PCMLTFR s. 152(2)).</p>"""),
        ("exceptions", "When is an LCTR not required?", """          <p>You don't file an LCTR for $10,000 or more in cash received from a financial entity, a public body, or a person acting on behalf of a client that is a financial entity or public body (PCMLTFR s. 7(2) and the matching sector sections).</p>
          <p>FINTRAC's guidance lists sector carve-outs. Life insurance companies, brokers and agents have exceptions for reinsurance and certain annuity and registered products. Financial entities can stop reporting on certain corporate clients if they give FINTRAC specified information on them (PCMLTFR s. 8). For a financial entity, life insurance company or securities dealer, the requirement does not apply to the operations of its foreign subsidiaries or branches outside Canada.</p>"""),
        ("related-reports-records", "Which other reports and records go with an LCTR?", """          <p>The same transaction can need an LCTR and a suspicious transaction report when you have reasonable grounds to suspect money laundering or terrorist financing. See <a href="how-to-file-str-fintrac.html">how to file a suspicious transaction report</a>. If the cash is sent on by a reportable electronic funds transfer, you file an electronic funds transfer report as well; see <a href="fintrac-eft-reporting.html">FINTRAC EFT reporting</a>.</p>
          <p>When you submit an LCTR, you must keep a copy for at least 5 years from the date the report was created. For how the LCTR sits beside every other FINTRAC report, see <a href="fintrac-reporting-requirements.html">FINTRAC reporting requirements</a>.</p>"""),
    ],
    faqs=[("How long do I have to file a large cash transaction report?", "15 calendar days after the day on which you receive the cash."),
          ("Do banks report cash deposits of $10,000 or more?", "Yes. Banks are reporting entities, and all reporting entities must file an LCTR when they receive $10,000 or more in cash, including linked amounts under the 24-hour rule."),
          ("Does foreign cash count toward the $10,000?", "Yes. Coins and bank notes of other countries are cash. Convert them at the Bank of Canada rate in effect at the time of the transaction, or your normal business rate if the Bank publishes none."),
          ("Can I file an LCTR on paper?", "Only if you don't have the technical capability to submit electronically. Otherwise you file through FWR or FINTRAC API report submission."),
          ("Do I need an LCTR and an STR for the same deposit?", "You may. If you have reasonable grounds to suspect the transaction is related to money laundering or terrorist financing, you file both.")],
    sources=[("FINTRAC, Reporting large cash transactions to FINTRAC", LCTR_G),
             ("FINTRAC, Reporting transactions to FINTRAC: the 24-hour rule", LCTR_24),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations", LCTR_REGS)],
    related=["fintrac-24-hour-rule.html", "how-to-file-str-fintrac.html", "fintrac-api-report-submission.html"],
)


# Checked 28 November 2026.
API_PAGE = "https://fintrac-canafe.canada.ca/reporting-declaration/info/api/api-eng"
API_METHODS = "https://fintrac-canafe.canada.ca/reporting-declaration/electron-eng"
API_PORTAL = "https://www140.fintrac-canafe.canada.ca/home"
API_SWAGGER = "https://www148.fintrac-canafe.canada.ca/swagger"
API_LCTR_RULES = "https://fintrac-canafe.canada.ca/reporting-declaration/info/api/validation/lctr-doie-api-eng"
API_MSG_SAMPLE = "https://fintrac-canafe.canada.ca/reporting-declaration/info/api/validation/validation-message-sample.json"
API_FORMS = "https://fintrac-canafe.canada.ca/reporting-declaration/form/form-eng"

GUIDES["fintrac-api-report-submission.html"] = dict(
    checked="28 November 2026",
    title="FINTRAC API Reporting: How API Submission Works | AML Canada",
    desc="How FINTRAC API reporting works: which reports it takes, enrolment through the API portal, endpoints, submission limits, schemas and validation responses.",
    crumb="FINTRAC API reporting",
    h1="FINTRAC API reporting: how report submission by API works",
    lede="FINTRAC API reporting is a secure system-to-system connection that sends report data straight to FINTRAC. It takes suspicious transaction, large cash, large virtual currency, electronic funds transfer and casino disbursement reports, and FINTRAC gears it to businesses with higher reporting volumes.",
    label="Guide · Reporting",
    service="fintrac-reporting-software.html",
    date="2026-11-28",
    takeaways=["FINTRAC's API takes STRs, LCTRs, LVCTRs, EFTRs and casino disbursement reports.",
               "You need at least one application and secret, set up through FINTRAC's API portal.",
               "A single report holds up to 500 transactions; a bulk file up to 5,000 reports within 300 MB.",
               "FINTRAC's response shows whether each report was accepted, accepted with warnings or rejected."],
    sections=[
        ("what-it-is", "What is FINTRAC API report submission?", f"""          <p>FINTRAC API report submission is one of FINTRAC's two electronic reporting options. It allows for "the secure system-to-system transfer of report information", according to <a href="{API_PAGE}" rel="noopener">FINTRAC's API report submission page</a>. The other option, the FINTRAC Web Reporting System, submits reports one at a time and is geared to lower volumes.</p>
          <p>Businesses with an Internet connection must submit their suspicious transaction, large cash, large virtual currency, electronic funds transfer and casino disbursement reports electronically, as FINTRAC's <a href="{API_METHODS}" rel="noopener">methods to report page</a> states. A business without the technical capability to report electronically must use <a href="{API_FORMS}" rel="noopener">FINTRAC's paper forms</a>.</p>"""),
        ("which-reports", "Which reports can you send through the API?", f"""          <p>As of 28 November 2026, FINTRAC's API accepts five report types. Listed person or entity property reports can't go through the API and must be sent on the paper form.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Report</th><th scope="col">Through the API?</th><th scope="col">API transition period for higher-volume filers</th><th scope="col">API validation rules last updated</th></tr></thead>
            <tbody>
              <tr><th scope="row">Suspicious transaction report</th><td>Yes</td><td>Ended July 3, 2024</td><td>February 14, 2025</td></tr>
              <tr><th scope="row">Large cash transaction report</th><td>Yes</td><td>Ended November 6, 2023</td><td>July 12, 2025</td></tr>
              <tr><th scope="row">Large virtual currency transaction report</th><td>Yes</td><td>Ended November 6, 2023</td><td>July 12, 2025</td></tr>
              <tr><th scope="row">Electronic funds transfer report</th><td>Yes</td><td>Ended August 22, 2024</td><td>July 12, 2025</td></tr>
              <tr><th scope="row">Casino disbursement report</th><td>Yes</td><td>Ended August 22, 2024</td><td>June 23, 2026</td></tr>
              <tr><th scope="row">Listed person or entity property report</th><td>No, paper form only</td><td>Not applicable</td><td>Not applicable</td></tr>
            </tbody>
          </table></div>
          <p>The transition periods applied to businesses that submitted higher volumes through systems FINTRAC is decommissioning. Our <a href="fintrac-reporting-requirements.html">FINTRAC reporting requirements guide</a> covers when each report is due.</p>"""),
        ("enrolment", "How do you enrol for FINTRAC API reporting?", f"""          <p>To submit by API you need an application, and FINTRAC says at a minimum one application and secret is required. Your technical administrator signs in to the <a href="{API_PORTAL}" rel="noopener">FINTRAC API portal</a> to get enrolment instructions and to learn how to create the application and secret keys that authenticate your submissions.</p>
          <p>A business that submits larger volumes of reports and doesn't yet have API access contacts FINTRAC at F2R@fintrac-canafe.gc.ca. The same address handles technical support questions about API report submission.</p>"""),
        ("endpoints", "How do the API endpoints work?", f"""          <p>FINTRAC has two groups of API endpoints: one for a single report and one for bulk submission of many reports at once. Both groups support three actions: create a report submission, change a report submission and delete a report submission. FINTRAC publishes the endpoint definitions on its <a href="{API_SWAGGER}" rel="noopener">Swagger page</a>.</p>
          <p>FINTRAC also publishes a separate delete schema for removing a report you submitted.</p>"""),
        ("limits", "What are the API submission limits?", f"""          <p>The single endpoint takes up to 500 transactions in one report, with a maximum file size of 25 MB. A bulk file is limited to 300 MB and can include up to 5,000 reports and up to 5,000 transactions per report, depending on how much data the reports hold. Over those limits, FINTRAC says you must create a new report for the extra transactions.</p>
          <ul>
            <li>To link transactions split across reports, add a suffix such as -01 or -02 to your report reference number, and keep counting transactions from one report to the next.</li>
            <li>A single transaction can include up to 50 starting actions and 50 completing actions, as long as they occurred on the same date and time.</li>
            <li>Actions at a different date and time need a new transaction in the same report, even if you are under 50.</li>
          </ul>"""),
        ("schemas", "What technical documentation does FINTRAC publish?", f"""          <p>FINTRAC publishes a JSON schema and a set of validation rules for each report type, plus shared schemas for bulk submission, validation messages and deletion. It also publishes JSON samples for some reports, for example four EFTR scenarios covering initiation and final receipt, and EFTR mock forms in PDF.</p>
          <p>Each rule names a field, a rule type and an action. In FINTRAC's <a href="{API_LCTR_RULES}" rel="noopener">LCTR API validation rules</a>, for example, a missing activity sector is a presence rule with the action "Reject" and the message "Field is mandatory. (329)". Other rules have the action "Warning". The documents carry their own update dates, listed on FINTRAC's API report submission page.</p>"""),
        ("acknowledgements", "What does FINTRAC send back after a submission?", f"""          <p>FINTRAC returns a response that acknowledges each report by your report reference. In FINTRAC's <a href="{API_MSG_SAMPLE}" rel="noopener">validation message sample</a>, a bulk response gives an overall status, a processing time and counts of reports accepted with no warnings, accepted with warnings and rejected.</p>
          <p>Business-rule messages give the field path, the rule number, the type ("reject" or "warning") and an error code with English and French text; schema errors give the schema path and a message instead. The response counts reports accepted with warnings separately from rejected reports.</p>"""),
        ("build-or-use", "Building your own connection or using reporting software", f"""          <p>A business can build its own connection against FINTRAC's schemas and rules, or use software that does. Either way the business stays responsible for what it reports.</p>
          <p>Our <a href="fintrac-reporting-software.html">FINTRAC reporting software</a> prepares STRs, LCTRs, EFTRs, LVCTRs and CDRs, runs validation before approval and submits through FINTRAC API report submission where you're enrolled, capturing FINTRAC's acknowledgements, warnings and rejections. We also help with API enrolment. Validation doesn't guarantee FINTRAC will accept a report. For the reports themselves, see our guides to <a href="fintrac-eft-reporting.html">filing EFTRs</a> and <a href="large-cash-transaction-report-canada.html">large cash transaction reports</a>.</p>"""),
    ],
    faqs=[("Is FINTRAC API reporting mandatory?", "FINTRAC requires electronic reporting from businesses with an Internet connection. Its API page says businesses sending higher volumes through decommissioned systems had to complete their move to the API by the transition dates. FINTRAC gears its Web Reporting System to lower volumes."),
          ("Can I file a listed person or entity property report through the API?", "No. FINTRAC says listed person or entity property reports must be submitted on the paper form."),
          ("How many transactions can one API report hold?", "Up to 500 transactions in a single report through the single endpoint, with a 25 MB maximum. Bulk files can hold up to 5,000 reports and 5,000 transactions per report within 300 MB."),
          ("Can I change or delete a report sent by API?", "Yes. Both the single and bulk endpoint groups support creating, changing and deleting a report submission."),
          ("Who do I contact about FINTRAC API access?", "FINTRAC asks businesses to email F2R@fintrac-canafe.gc.ca for API access and for technical support with API report submission.")],
    sources=[("FINTRAC, FINTRAC API report submission", API_PAGE), ("FINTRAC, Methods to report to FINTRAC", API_METHODS),
             ("FINTRAC, LCTR API validation rules", API_LCTR_RULES), ("FINTRAC, Validation message sample (JSON)", API_MSG_SAMPLE),
             ("FINTRAC API endpoints (Swagger)", API_SWAGGER), ("FINTRAC, Paper reporting forms", API_FORMS)],
    related=["large-cash-transaction-report-canada.html", "fintrac-eft-reporting.html", "how-to-file-str-fintrac.html"],
)


STRG_FINTRAC = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/str-dod/str-dod-eng"
STRG_PCMLTFA = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/FullText.html"

GUIDES["how-to-file-str-fintrac.html"] = dict(
    checked="28 November 2026",
    title="How to File a Suspicious Transaction Report | AML Canada",
    desc="How to file a suspicious transaction report with FINTRAC: when it's due, who files it, the six form sections, the narrative, changes and record keeping.",
    crumb="Filing an STR",
    h1="How to file a suspicious transaction report with FINTRAC",
    lede="To file a suspicious transaction report with FINTRAC, you complete your assessment, confirm you have reasonable grounds to suspect, then submit the report as soon as practicable through the FINTRAC Web Reporting System, FINTRAC API report submission or, if you can't report electronically, on paper. The form has six sections, and two of them are your own written narrative.",
    label="Guide · Reporting",
    service="fintrac-reporting-software.html",
    also=["outsourced-compliance-officer.html"],
    date="2026-11-28",
    takeaways=["There is no monetary threshold for a suspicious transaction report.",
               "The report is due as soon as practicable once you reach reasonable grounds to suspect.",
               "A service provider can file for you, but the legal responsibility stays with your business.",
               "Keep a copy of every STR for at least 5 years after the day you send it."],
    sections=[
        ("when", "When must an STR be filed?", f"""          <p>An STR must be filed as soon as practicable after you have completed the measures that let you establish reasonable grounds to suspect a transaction is related to money laundering or terrorist financing. FINTRAC's <a href="{STRG_FINTRAC}" rel="noopener">suspicious transaction reporting guidance</a> says the report "must be treated as a priority".</p>
          <p>The duty to report comes from <a href="{STRG_PCMLTFA}" rel="noopener">PCMLTFA section 7</a>, and FINTRAC's guidance says it covers attempted transactions as well as completed ones. FINTRAC also says there is no monetary threshold, so a transaction of any amount can need a report.</p>
          <p>FINTRAC says the greater the delay in submitting, the greater the need for a suitable explanation. You must finish the measures that led to your conclusion before you submit.</p>"""),
        ("grounds", "What counts as reasonable grounds to suspect?", """          <p>Reasonable grounds to suspect is the threshold for filing, and FINTRAC describes it as a step above simple suspicion: there is a possibility that an offence has occurred. You don't have to verify the facts or prove that an offence took place.</p>
          <p>FINTRAC says reaching this threshold means you considered the facts, the context, the money laundering or terrorist financing indicators and any sanctions evasion characteristics. The measures it lists include:</p>
          <ul>
            <li>screening for and identifying suspicious transactions</li>
            <li>assessing the facts and context around the transaction</li>
            <li>linking indicators to your assessment of the facts and context</li>
            <li>explaining your grounds for suspicion in the report</li>
          </ul>
          <p>FINTRAC also says you should not ask for information you wouldn't normally request if you believe it would tip off the client.</p>"""),
        ("who", "Who is responsible for submitting an STR to FINTRAC?", """          <p>The reporting entity is responsible for submitting the STR. FINTRAC's guidance says all reporting entities and their employees must report suspicious transactions, but an employee is only expected to report directly in the rare case where they believe their employer has not filed as required.</p>
          <p>A service provider can submit and correct an STR on your behalf. FINTRAC says you remain ultimately responsible and that "this legal responsibility cannot be delegated". FINTRAC also says no one will be prosecuted for sending an STR in good faith.</p>
          <p>FINTRAC's guidance says your compliance policies and procedures must set out how you identify and assess STRs and how you submit them to FINTRAC.</p>"""),
        ("how", "How do you submit an STR?", """          <p>FINTRAC's guidance gives three ways to submit an STR: the FINTRAC Web Reporting System (FWR), which it describes as geared to lower reporting volumes; FINTRAC API report submission, a secure system-to-system transfer; and paper, only if you don't have the technical capability to report electronically.</p>
          <p>Paper reports go by fax or mail, and FINTRAC says there is no official acknowledgement of receipt for a paper form. To file electronically through FWR you enrol and receive a 7-digit reporting entity number.</p>
          <p>Each report needs a reporting entity report reference number that is unique to your business and used only once. One report can include one or more transactions.</p>"""),
        ("fields", "What fields does the STR form contain?", """          <p>The STR form has 6 sections, and FINTRAC groups its fields as mandatory, mandatory for processing or reasonable efforts. The table follows FINTRAC's form structure and adds a check your team can run before each section is complete.</p>
          <div class="table-wrap">
            <table>
              <thead><tr><th scope="col">Section</th><th scope="col">What FINTRAC asks for</th><th scope="col">Check before you submit</th></tr></thead>
              <tbody>
                <tr><th scope="row">General information</th><td>Report reference number, your business and contact details, ministerial directives</td><td>Is the reference number new and unique?</td></tr>
                <tr><th scope="row">Transaction information</th><td>Completed or attempted status, date and time, method, location, purpose, your transaction reference</td><td>If attempted, have you said why it wasn't completed?</td></tr>
                <tr><th scope="row">Starting action</th><td>Direction, amount and type of funds or virtual currency, source, how the funds were obtained, conductor and third party</td><td>Is every conductor and third party you know about entered?</td></tr>
                <tr><th scope="row">Completing action</th><td>Disposition, amount, currency, account or address, others involved, beneficiary</td><td>Does each disposition match the starting action?</td></tr>
                <tr><th scope="row">Details of suspicion</th><td>Free-text grounds for suspicion: facts, context and indicators</td><td>Could an outsider follow your reasoning?</td></tr>
                <tr><th scope="row">Action taken</th><td>Free-text account of any action taken or planned</td><td>Have you recorded what you did, or that you took no action?</td></tr>
              </tbody>
            </table>
          </div>
          <p>Annex A of FINTRAC's guidance has the full field instructions and each field's category.</p>"""),
        ("narrative", "How do you write the STR narrative?", """          <p>The narrative is the Details of suspicion and Action taken sections, and FINTRAC asks for clear, simple and concise language that an outsider can understand. It says to avoid jargon and terms or acronyms specific to your organization.</p>
          <p>FINTRAC says a well-completed STR answers who, when, what, where, why and how:</p>
          <ul>
            <li>Who: the conductors, third parties, beneficiaries, account holders and sources of funds, their roles and their relationships.</li>
            <li>When: the date of the transaction, and why it wasn't completed if it was only attempted.</li>
            <li>What: the financial instruments or mechanisms used.</li>
            <li>Where: the place the transaction happened.</li>
            <li>Why: the indicators or sanctions evasion characteristics behind your suspicion, and the suspected offence if known.</li>
            <li>How: the transactions themselves, entered in the structured fields of the form.</li>
          </ul>
          <p>In Details of suspicion you can also indicate whether the activity relates to money laundering, terrorist financing or sanctions evasion, and whether the report includes a politically exposed person.</p>"""),
        ("after", "What happens after you file an STR?", """          <p>After you file, you must keep a copy of the STR for at least 5 years after the day you send it. FINTRAC's guidance cites section 12 of the Suspicious Transaction Reporting Regulations, SOR/2001-317, for this.</p>
          <p>You can change a submitted STR to add missing information or correct it, but you must explain the change. FINTRAC says the revised report must be submitted within 20 days of the date you made the request for change.</p>
          <p>If transactions continue, you must keep reporting them as long as the suspicion remains, and a later STR can reference the earlier one in the Related Report(s) section. A suspicious transaction can also need another report, such as a large cash transaction report. See <a href="fintrac-reporting-requirements.html">FINTRAC reporting requirements</a> for thresholds and deadlines, and <a href="fintrac-24-hour-rule.html">the 24-hour rule</a> for linked transactions.</p>"""),
        ("software", "Can software file an STR for you?", """          <p>Software can prepare and submit an STR, but a person still decides whether to file. FINTRAC's guidance says that where you use an automated system to detect suspicious transactions, a person may still assess the transactions as a best practice.</p>
          <p>Our <a href="fintrac-reporting-software.html">FINTRAC reporting software</a> prepares STRs with structured narrative fields, validates them before approval, routes them through maker-checker review and can file STRs through FINTRAC's API where your business is enrolled. It doesn't decide whether to file, it doesn't transfer your legal responsibility, and validation doesn't guarantee FINTRAC acceptance. For how API filing works, see <a href="fintrac-api-report-submission.html">FINTRAC API report submission</a>.</p>"""),
    ],
    faqs=[("At what point should you file an STR?", "Once you have completed the measures that establish reasonable grounds to suspect, and then as soon as practicable. FINTRAC says the report must be treated as a priority."),
          ("Is there a minimum amount for a suspicious transaction report?", "No. FINTRAC's guidance says there is no monetary threshold for reporting a suspicious transaction, and attempted transactions are included."),
          ("Can a consultant or service provider file our STRs?", "Yes. FINTRAC says a service provider can submit and correct STRs for you, but your business stays legally responsible and that responsibility can't be delegated."),
          ("Can I correct an STR after submitting it?", "Yes. You must explain the change, and FINTRAC says the revised report must be submitted within 20 days of the date you made the request for change."),
          ("What happens if we don't file an STR?", "FINTRAC says failing to submit an STR, or submitting it late, may impede its ability to carry out its mandate. Our guide to FINTRAC penalties covers the consequences.")],
    sources=[("FINTRAC, Reporting suspicious transactions to FINTRAC", STRG_FINTRAC),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", STRG_PCMLTFA)],
    related=["large-cash-transaction-report-canada.html", "fintrac-eft-reporting.html", "fintrac-24-hour-rule.html"],
)



# ------------------------------------------------------------------ RPAA holding funds cluster (4 December 2026)
# RPAA holding funds cluster (4 Dec 2026). Sources read 4 December 2026.
HF_CRIT = "https://www.bankofcanada.ca/2026/12/criteria-for-registering-payment-service-providers/"
HF_CS = "https://www.bankofcanada.ca/2024/10/case-scenarios-about-holding-funds/"
HF_CPM = "https://www.bankofcanada.ca/2024/10/case-scenarios-about-card-program-managers/"
HF_ACQ = "https://www.bankofcanada.ca/2024/10/case-scenarios-about-acquirers/"
HF_EMR24 = "https://www.legislation.gov.uk/uksi/2011/99/regulation/24"
HF_MKT = "https://www.bankofcanada.ca/2025/12/case-scenarios-about-marketplaces/"

GUIDES["rpaa-holding-funds.html"] = dict(
    checked="4 December 2026",
    title="RPAA Holding Funds: 6 Bank of Canada Scenarios | AML Canada",
    desc="When a PSP is holding funds under the RPAA: the Bank of Canada's at-rest and indebtedness test, its six case scenarios and a self-check for your product.",
    crumb="RPAA holding funds",
    h1="RPAA holding funds: the Bank of Canada's six scenarios",
    lede="Holding funds is one of the payment functions in the Retail Payment Activities Act (RPAA). Under the Bank of Canada's criteria, a payment service provider (PSP) is holding funds when it keeps end-user money at rest and available for future withdrawal or transfer, and is indebted to the end user for that money. The Bank's six case scenarios show where the line falls.",
    label="Guide · RPAA",
    service="rpaa-registration.html",
    also=["rpaa-compliance-program.html"],
    date="2026-12-04",
    takeaways=["You hold funds when money sits with you without an instruction for immediate transfer and you owe it to the end user.",
               "Processing delays don't turn an immediate transfer into holding funds. A stored balance, a future transfer date or a payee who hasn't collected does.",
               "A PSP can hold funds for the person receiving money as well as the person sending it.",
               "A PSP that holds no funds may still need to register for its other payment functions."],
    sections=[
        ("test", "When is a PSP holding funds under the RPAA?", f"""          <p>A PSP is holding funds when it keeps a payer's or payee's funds at rest and available for future withdrawal or transfer, and it is indebted to the end user for those funds. Both conditions must be met. That is the test in the Bank of Canada's supervisory policy, <a href="{HF_CRIT}" rel="noopener">Criteria for registering payment service providers</a>, last updated 2 December 2026.</p>
          <p>The Act itself says less. Paragraph (b) of the "payment function" definition in section 2 of the <a href="{L_RPAA}" rel="noopener">RPAA</a> reads: "the holding of funds on behalf of an end user until they are withdrawn by the end user or transferred to another individual or entity." The Bank's criteria explain each condition:</p>
          <ul>
            <li>Funds are at rest if you have no instruction for their immediate transfer. They are in transit from the point you receive an instruction to transfer or withdraw them immediately until the transfer or withdrawal is complete.</li>
            <li>Indebtedness can be explicit, as in a contract, or implicit, as in the end user's expectation or the common understanding of the arrangement. The Bank's example is end-user funds credited into an account you own.</li>
            <li>Holding starts once you receive an end user's funds in an account that you own. It stops when you receive an instruction for immediate withdrawal or transfer or, for a future-dated transfer, when the transfer date arrives.</li>
            <li>Funds that arrive with a concurrent instruction for immediate transfer are not at rest, so they are not held.</li>
          </ul>
          <p>Two consequences follow. The end user can be the payer or the payee, so you can hold funds for the person receiving money. And physical custody doesn't settle the question: a bank can keep the cash in an account in your name while you are the one holding funds under the RPAA. The Bank's criteria and case scenarios don't address money that lands in an account in a partner's name while you are the one who owes the customer, so don't read "an account that you own" as an exemption for that structure.</p>"""),
        ("questions", "Four questions to classify a product", f"""          <p>The Bank's <a href="{HF_CS}" rel="noopener">case scenarios about holding funds</a> (published 21 August 2024, last updated 2 October 2024) reduce to four questions. Ask them for each product or feature separately, in this order.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Step</th><th scope="col">Question</th><th scope="col">If yes</th><th scope="col">If no</th></tr></thead>
            <tbody>
              <tr><th scope="row">1</th><td>Are you indebted to the end user for the funds, under your terms or by the common understanding of your service? Funds credited to an account you own, including a pooled account, point strongly to yes.</td><td>Go to step 2.</td><td>Test the no against Scenario 6 and the Bank's <a href="{HF_MKT}" rel="noopener">marketplace scenarios</a>. If the end user has their own account and contract with a bank or another PSP, the money is paid there directly, and it never enters your custody, you are likely not holding funds; go to step 4. If your terms, your app or the way customers understand the service suggest you owe them the money, treat the answer as yes.</td></tr>
              <tr><th scope="row">2</th><td>Is your only role to pass funds from one PSP to another under an immediate instruction, with no contract with the payer or payee?</td><td>You are likely not holding funds (Scenario 5). Go to step 4.</td><td>Go to step 3. The Bank notes that your end users may not be your direct customers.</td></tr>
              <tr><th scope="row">3</th><td>At any point while you have the funds, can they sit with you without an instruction to transfer or withdraw them immediately? Think of a stored balance, a future transfer date, a payee who hasn't collected or a scheduled payout date.</td><td>You are likely holding funds from that point (Scenarios 1, 3 and 4; for payout schedules, the <a href="{HF_ACQ}" rel="noopener">acquirer</a> and <a href="{HF_MKT}" rel="noopener">marketplace</a> scenarios). Go to step 4.</td><td>The funds are in transit and you are likely not holding them (Scenario 2). The same applies if you pay the end user from your own funds before theirs reach you (the first <a href="{HF_ACQ}" rel="noopener">acquirer scenario</a>). Go to step 4.</td></tr>
              <tr><th scope="row">4</th><td>Do you perform any other payment function, such as maintaining an account for future transfers, initiating or authorizing transfers, transmitting instructions, or clearing and settlement?</td><td>You likely need to register, unless those functions are incidental to a non-payment business (Marketplace B, and Merchant A in the card program manager scenarios), or you fall outside the geographic scope or an exclusion.</td><td>If you hold funds (step 3), that is a payment function in itself and you likely need to register, if you meet the other criteria. If you hold no funds and perform no other function, you are likely not a PSP. Confirm against the incidental test, geographic scope and exclusions.</td></tr>
            </tbody>
          </table></div>"""),
        ("scenarios", "The six holding funds scenarios", f"""          <p>The Bank asks readers to take the scenarios in order because each builds on the last. They are fictional and illustrate how the Bank reads the test.</p>
          <h3>Scenario 1: e-wallet funds in the PSP's own bank account</h3>
          <p>Company A offers an e-wallet. Customers load it by debit card or linked bank account, which moves their money into Company A's bank account, and they spend the balance or send it to other users. Company A holds funds from the moment it receives them until it receives an instruction to transfer all of them. The account is at Company A's financial institution, but it is in Company A's name and Company A is indebted to its customers, so the Bank finds that Company A holds the funds and must safeguard them.</p>
          <h3>Scenario 2: immediate transfers that take 48 to 72 hours</h3>
          <p>Company B allows only immediate transfers and no balances. Fraud and anti-money laundering checks and partners abroad mean funds reach the payee 48 to 72 hours after Company B receives them. Company B isn't holding funds, because the money is subject to an instruction for immediate transfer the whole time. The criteria exclude immediate transfers delayed by processing, including overnight or interday screening for fraud or money laundering risk. The criteria and scenarios don't address longer holds, such as funds frozen while a customer answers a request for information.</p>
          <h3>Scenario 3: pre-funded and future-dated transfers</h3>
          <p>Company B adds an account that keeps a balance and lets customers schedule transfers, for example ten days out, and change or cancel them until then. Company B now holds funds from receipt until the transfer date, because the funds are at rest and not in transit until it begins processing. The difference from Scenario 2 is that the money now waits for a later date, and the customer can change the transfer or take the money back until then.</p>
          <h3>Scenario 4: funds waiting for the recipient to collect</h3>
          <p>A customer sends an immediate domestic transfer to a family member. The next day Company B can pay out, and the recipient chooses to collect cash in person a week later. Once processing is complete, Company B holds the funds on behalf of the recipient. The Bank states that a PSP can hold end-user funds for customers at either end of a transaction.</p>
          <h3>Scenario 5: the intermediary PSP</h3>
          <p>Company B instructs PSP C to complete an immediate transfer to Country X, and PSP C works with the recipient's PSP there. Neither Company B nor PSP C holds funds. While PSP C has the funds they are not at rest, and PSP C has no contract with the payer or payee to hold their funds; its only role is to support the flow of funds from one PSP to another. The criteria state the general rule: where funds pass through intermediaries, only the initial and final PSP can be holding funds.</p>
          <h3>Scenario 6: an account in the end user's name at a partner bank</h3>
          <p>Company C runs an online platform. Its partner, Bank A, opens a deposit account in each end user's name, and users send money directly to Bank A, with which they also have a contract. Company C isn't indebted to them for those funds and isn't holding funds, even though users may feel they reach their accounts through Company C. The conclusion rests on three facts together: the account is in the end user's name, the end user has their own contract with the bank, and money flows directly to the bank. Compare the Bank's <a href="{HF_CPM}" rel="noopener">card program manager scenarios</a>, where a neobank's client funds are "received and held under Company Z's name" at a partner bank, and Company Z holds funds.</p>"""),
        ("glance", "All six scenarios at a glance", """          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Scenario</th><th scope="col">Account in whose name</th><th scope="col">Funds at rest?</th><th scope="col">Holding funds?</th><th scope="col">Safeguarding?</th></tr></thead>
            <tbody>
              <tr><th scope="row">1. E-wallet (Company A)</th><td>Company A</td><td>Yes, as a balance</td><td>Yes</td><td>Yes</td></tr>
              <tr><th scope="row">2. Immediate transfer, 48 to 72 hours (Company B)</th><td>Not stated</td><td>No, in transit</td><td>No</td><td>No</td></tr>
              <tr><th scope="row">3. Future-dated transfer (Company B)</th><td>Not stated</td><td>Yes, until the transfer date</td><td>Yes</td><td>Yes</td></tr>
              <tr><th scope="row">4. Funds awaiting pickup (Company B)</th><td>Not stated</td><td>Yes, after processing ends</td><td>Yes, for the payee</td><td>Yes</td></tr>
              <tr><th scope="row">5. Intermediary (PSP C)</th><td>Not stated</td><td>No, in transit</td><td>No</td><td>No</td></tr>
              <tr><th scope="row">6. Deposit account at Bank A (Company C)</th><td>End user, at Bank A</td><td>Not held by Company C</td><td>No</td><td>No</td></tr>
            </tbody>
          </table></div>
          <p>The Bank's disclaimer applies here too: the scenarios aren't legal advice, each entity must assess its own facts, and each is responsible for deciding whether it must register.</p>"""),
        ("register", "Do you need to register if you don't hold funds?", """          <p>Probably, if you perform another payment function. Holding funds decides whether safeguarding under section 20 of the RPAA applies. Registration is a separate question: section 23 requires a PSP to be registered before it performs any retail payment activities. In Scenario 6, Company C holds nothing but maintains accounts, initiates and authorizes transfers and transmits instructions, and the Bank says it needs to register, assuming it meets the other criteria.</p>
          <p>The criteria add that you must maintain an account to hold funds, but you don't need to hold funds to maintain an account. Storing an end user's personal or financial information for future transfers is enough. Our guide to <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a> covers the full test, and our <a href="rpaa-registration.html">RPAA registration</a> service handles the application.</p>"""),
        ("mistakes", "Where holding funds classifications go wrong", f"""          <p>Your answer becomes a fact you report to the Bank. Under subsection 24(6) of the <a href="{L_RPAR}" rel="noopener">Retail Payment Activities Regulations</a>, an application includes the average value of end-user funds held at the end of each day for each of the previous 12 months (projected, for a new business) and the currencies held. Subsection 24(7) asks how you safeguard the funds and who provides the account, insurance or guarantee. The Bank's registry then shows your payment functions; our guide on <a href="check-bank-of-canada-psp-registration.html">checking PSP registration</a> explains what it displays. These errors recur:</p>
          <ol>
            <li>Treating processing time as the test. A three-day immediate transfer is in transit. A weekly payout date isn't an immediate instruction, so funds waiting for it are at rest. Our guide to <a href="rpaa-holding-funds-vs-in-transit.html">funds in transit vs funds at rest</a> works through settlement schedules.</li>
            <li>Forgetting the payee side. Funds that wait for a recipient to claim them are held for the payee (Scenario 4).</li>
            <li>Borrowing Scenario 6 without its facts. Without the end user's name on the account, their own contract with the institution and a direct flow of money, its conclusion may not carry over.</li>
            <li>Classifying the whole business once. Classify each product. A stored balance or scheduled transfers added later can bring you into the function. Section 22 of the RPAA requires notice before a significant change, and section 20 of the regulations sets the notice at least five business days in advance.</li>
            <li>Assuming a foreign partner's safeguarding covers you. Where your customers' money sits with a UK electronic money institution, UK safeguarding protects the institution's own e-money holders (<a href="{HF_EMR24}" rel="noopener">regulation 24 of the Electronic Money Regulations 2011</a>). If the account is in your name, the holder is your company. See <a href="rpaa-psp-emi-baas-holding-funds.html">Canadian PSPs using EU and UK EMIs</a>.</li>
          </ol>"""),
        ("self-check", "Self-check: apply the scenarios to your product", f"""          <p>Answer these for each product, and keep the evidence you would show the Bank.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Question</th><th scope="col">Evidence</th><th scope="col">Closest scenario</th><th scope="col">Likely result</th></tr></thead>
            <tbody>
              <tr><th scope="row">Can a customer keep a balance and spend or withdraw it later?</th><td>App screens, terms, ledger</td><td>1</td><td>Holding funds, unless the balance sits in an account in the customer's own name at a partner, under the customer's own contract, with money paid there directly (Scenario 6)</td></tr>
              <tr><th scope="row">Does customer money land in an account in your company's name, including a pooled account?</th><td>Account agreements, statements</td><td>1</td><td>Holding funds if you also owe the customer and the money can wait with you without an instruction for immediate transfer (Scenario 2 is the counter-example)</td></tr>
              <tr><th scope="row">Can customers schedule or pre-fund a transfer, or pick a later transfer date?</th><td>Product settings, instructions</td><td>3</td><td>Holding until the transfer date</td></tr>
              <tr><th scope="row">Can funds wait for a recipient to collect or claim them?</th><td>Payout methods, unclaimed funds reports</td><td>4</td><td>Holding for the payee</td></tr>
              <tr><th scope="row">Do you pay out on a fixed day, weekly or monthly, after the money arrives?</th><td>Settlement policy, merchant terms</td><td><a href="{HF_ACQ}" rel="noopener">Acquirer scenarios</a> and Marketplace C in the <a href="{HF_MKT}" rel="noopener">marketplace scenarios</a></td><td>Holding until payout if the money waits in an account you own, even if a payout PSP makes the final transfer (Marketplace C). Not holding if you pay out from your own funds before the money reaches you (first acquirer scenario), or if the funds go straight to a payout PSP that holds them for the sellers and never enter your custody (Marketplace B)</td></tr>
              <tr><th scope="row">Do you take funds only with an instruction to send them immediately?</th><td>Product flow, screening queues</td><td>2</td><td>In transit</td></tr>
              <tr><th scope="row">Is each account in the customer's own name at a partner, under their own contract, with money flowing there directly and nothing in your terms making you answerable for the balance?</th><td>Account opening records, customer agreements with the institution</td><td>6</td><td>Not holding funds. Check your other payment functions: Company C still had to register for them</td></tr>
            </tbody>
          </table></div>
          <p>Before you answer the holding funds questions in your application, put your customer terms, your agreement with the account provider and a fund-flow diagram side by side. If they tell different stories about who owes the customer, fix the documents or the classification first.</p>"""),
        ("safeguarding", "What holding funds triggers", f"""          <p>If you hold funds, section 20(1) of the RPAA requires you to safeguard them, in trust in a trust account or in a segregated account backed by insurance or a guarantee. The regulations add a written framework, a daily ledger and an independent review every three years, and the <a href="{B_FW}" rel="noopener">Bank's supervisory framework</a> says these requirements came into force on 8 September 2025. Our guide to <a href="rpaa-safeguarding-end-user-funds.html">RPAA safeguarding of end-user funds</a> covers the methods, and <a href="rpaa-safeguarding-vs-emi-safeguarding.html">RPAA safeguarding vs EMI safeguarding</a> explains why a partner's safeguarding isn't yours. Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> builds the safeguarding framework.</p>"""),
    ],
    faqs=[("What does holding funds mean under the RPAA?", "It is a payment function in section 2 of the RPAA: holding funds on behalf of an end user until they are withdrawn or transferred. The Bank of Canada's criteria treat you as holding funds if you keep a payer's or payee's funds at rest and available for future withdrawal or transfer, and you are indebted to the end user for them."),
          ("Is a PSP holding funds if the money sits in a bank's account?", "Usually yes, if the account is in the PSP's name, the PSP owes the customer and the money can sit there until the customer asks for it. In the Bank's e-wallet scenario, funds in Company A's account at its financial institution were held by Company A, because the account was in its name and it was indebted to its customers."),
          ("Do processing delays of a few days mean I am holding funds?", "Not if the funds arrived with an instruction for immediate transfer. The Bank's money transfer scenario has 48 to 72 hours of processing and no holding of funds, and the criteria exclude immediate transfers delayed overnight or interday by processing, including fraud or money laundering screening."),
          ("Can a PSP hold funds for the person receiving the money?", "Yes. The Bank states that a PSP can hold end-user funds for customers at either end of a transaction. Funds waiting for a payee to collect them after processing is complete are held on the payee's behalf."),
          ("What if my product changes after I register?", "Notify the Bank first. Section 22 of the RPAA requires notice before a significant change or a new retail payment activity, and section 20 of the regulations requires it at least five business days in advance, with your assessment of the effect on how end-user funds are safeguarded.")],
    sources=[("Bank of Canada, Criteria for registering payment service providers", HF_CRIT), ("Bank of Canada, Case scenarios about holding funds", HF_CS),
             ("Bank of Canada, Case scenarios about card program managers", HF_CPM), ("Bank of Canada, Case scenarios about acquirers", HF_ACQ), ("Bank of Canada, Case scenarios about marketplaces", HF_MKT),
             ("Bank of Canada, Supervisory framework", B_FW), ("UK Electronic Money Regulations 2011, regulation 24", HF_EMR24), ("Retail Payment Activities Act", L_RPAA), ("Retail Payment Activities Regulations", L_RPAR)],
    related=["who-must-register-psp-rpaa.html", "rpaa-safeguarding-end-user-funds.html", "rpaa-registration-guide.html"],
)

# RPAA holding funds cluster (4 Dec 2026): PSPs using UK and EU e-money institutions. Sources read 4 December 2026.
# Uses HF_* constants from rpaa-holding-funds/guide.py.
EMI_UK_EMR20 = "https://www.legislation.gov.uk/uksi/2011/99/regulation/20"
EMI_FCA_SG = "https://www.fca.org.uk/firms/emi-payment-institutions-safeguarding-requirements"
EMI_EMD2 = "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32009L0110"

GUIDES["rpaa-psp-emi-baas-holding-funds.html"] = dict(
    checked="4 December 2026",
    title="PSPs Using EU and UK EMIs: RPAA Holding Funds | AML Canada",
    desc="Canadian PSPs using a UK or EU e-money institution: three account structures, which ones mean you hold funds under the RPAA, and the clauses that decide it.",
    crumb="PSPs using EMIs",
    h1="Canadian PSPs using UK and EU EMIs: do you hold funds under the RPAA?",
    lede="A Canadian payment service provider (PSP) that offers accounts through a UK or EU electronic money institution (EMI) usually holds funds under the Retail Payment Activities Act (RPAA) when customer money sits in an account in the PSP's name, customers can leave a balance there, and the PSP owes it to them. It usually doesn't when the EMI opens the account in the customer's own name under the EMI's own terms. Hybrids turn on the contracts.",
    label="Guide · RPAA",
    service="rpaa-registration.html",
    also=["rpaa-compliance-program.html"],
    date="2026-12-04",
    takeaways=["A master account in your name with virtual IBANs or sub-ledgers for customers, where customers can keep a balance, looks like the Bank's e-wallet scenario: in our reading, you likely hold funds.",
               "An account the EMI opens in the customer's own name, under the customer's own contract with the EMI, looks like the Bank's partner-bank scenario: you likely don't.",
               "The EMI's safeguarding generally protects its own customer. In a master-account setup that customer is you, so in our reading your end users have no direct claim under it.",
               "Whether a UK or EU EMI can provide your RPAA safeguarding account isn't settled. Confirm it against section 13 of the regulations before relying on it."],
    sections=[
        ("test", "Which test decides it?", f"""          <p>The Bank's holding funds test looks at your own role with end-user funds, so in our reading it applies the same way whether your partner is a Canadian bank or a foreign EMI. Under the Bank of Canada's <a href="{HF_CRIT}" rel="noopener">criteria for registering PSPs</a>, you hold funds when you keep end-user funds at rest and available for future withdrawal or transfer, and you are indebted to the end user for them. Our guide to <a href="rpaa-holding-funds.html">RPAA holding funds</a> walks through the Bank's six scenarios. Two of them matter most for EMI and banking-as-a-service (BaaS) setups: Company A, whose e-wallet funds sit in a bank account in its own name, and Company C, whose users have accounts in their own names at a partner bank.</p>
          <p>The criteria say holding begins once you receive an end user's funds in an account that you own, and that indebtedness can be explicit in a contract or implicit in the end user's expectation. So two documents decide most cases, together with how your product presents the balance: the agreement between you and the EMI, and the terms between your customer and whoever they contract with.</p>"""),
        ("structures", "Three account structures compared", f"""          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Structure</th><th scope="col">Account in whose name</th><th scope="col">Who owes the end user</th><th scope="col">Holding funds?</th><th scope="col">Safeguarding under s. 20?</th><th scope="col">Registration?</th></tr></thead>
            <tbody>
              <tr><th scope="row">1. Master account in the PSP's name, with virtual IBANs or sub-ledgers per customer, where customers can keep a balance</th><td>The PSP</td><td>The PSP, under its customer terms</td><td>Likely yes (Company A, e-wallet)</td><td>Yes, if you hold funds</td><td>Likely yes</td></tr>
              <tr><th scope="row">2. EMI opens the account or issues e-money in the customer's own name, under the customer's own contract with the EMI, and customer money goes straight to the EMI</th><td>The customer, at the EMI</td><td>The EMI, under its contract with the customer</td><td>Likely no (Company C, partner bank)</td><td>No, for those funds</td><td>Likely yes, if you maintain accounts, initiate or authorize transfers, or transmit instructions</td></tr>
              <tr><th scope="row">3. Hybrids, such as a customer-named IBAN with no customer contract with the EMI, or a PSP acting as the EMI's agent or distributor</th><td>Varies</td><td>Decided by the contracts</td><td>Depends on the facts</td><td>If you hold funds</td><td>Likely yes, unless you act only as a listed agent of a PSP registered with the Bank (RPAA s. 10)</td></tr>
            </tbody>
          </table></div>
          <p>This is our reading of how the Bank's scenarios apply. The Bank hasn't published a scenario about a foreign EMI, and each PSP must assess its own facts.</p>"""),
        ("master", "Structure 1: a master account with virtual IBANs", f"""          <p>Here the EMI opens one account in your company's name, sometimes described as a for-benefit-of or pooled account. Each customer gets a virtual IBAN or a sub-ledger that routes their money into it, and you track balances in your own ledger. In our reading, this mirrors the Bank's Company A: money is credited to an account in your name, customers can leave it there, and your terms make you responsible for paying it out. The Bank found that Company A held the funds, even though they sat at its financial institution.</p>
          <p>In our reading, the Bank's <a href="{HF_CPM}" rel="noopener">card program manager scenarios</a> point the same way. A neobank whose client funds are "received and held under Company Z's name" at a partner bank, with a program manager keeping the ledger, performs the holding funds function. A virtual IBAN carrying the customer's name doesn't change whose account the money lands in.</p>"""),
        ("customer-named", "Structure 2: accounts in the customer's own name", f"""          <p>Here the EMI onboards each customer as its own customer, opens the account or issues the e-money in the customer's name, and the customer accepts the EMI's terms. Your app is the front end. In our reading, this mirrors the Bank's Company C, which wasn't holding funds because users sent money directly to Bank A, held accounts in their own names and had their own contract with Bank A.</p>
          <p>You likely still need to register. Company C maintained accounts, initiated and authorized transfers and transmitted instructions, and the Bank says it needs to register, assuming it meets the other criteria. Our guide to <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a> covers those functions. The analogy holds only on Company C's facts: the end user's name on the account, their own contract with the institution, and a direct flow of money. If any of these is missing, look again.</p>"""),
        ("hybrid", "Structure 3: hybrids", """          <p>Many setups sit between the two. The answer turns on the documents, and three questions settle most of them:</p>
          <ul>
            <li>Who issues the e-money or provides the account, and who is the EMI's customer under the EMI agreement?</li>
            <li>Does the EMI's safeguarding record show each end user's balance as owed to that end user, or your company as a single customer? A per-customer record doesn't on its own move the debt away from you if your terms still make you responsible for the balance.</li>
            <li>If the EMI or your company failed tomorrow, whom could your customer claim against for the balance?</li>
          </ul>
          <p>A customer-named IBAN where the only contract is between the EMI and you points toward structure 1, because the customer's claim runs to you. Acting as the EMI's agent or distributor, where the customer contracts with the EMI and money flows to it, points toward structure 2. Section 10 of the RPAA excludes an agent from the Act only when it acts for a PSP registered with the Bank, within the scope of its authority, and is named on the agent list that PSP gave the Bank. If your EMI isn't registered with the Bank, or doesn't list you, section 10 doesn't help you, so check your own registration position as well.</p>"""),
        ("safeguarding", "Does the EMI's safeguarding count?", f"""          <p>Generally not for your end users. In the UK, regulation 20 of the <a href="{EMI_UK_EMR20}" rel="noopener">Electronic Money Regulations 2011</a> requires an EMI to safeguard "funds that have been received in exchange for electronic money that has been issued", and the <a href="{EMI_FCA_SG}" rel="noopener">FCA's safeguarding page</a> adds the CASS 15 rules that took effect in May 2026. Article 7 of the EU's <a href="{EMI_EMD2}" rel="noopener">second E-Money Directive</a> uses the same wording. Those rules protect the EMI's own customers. In structure 1 that customer is your company, so the EMI's safeguarding protects you against the EMI's failure. It does nothing for your end users if your company fails.</p>
          <p>Section 20 of the <a href="{L_RPAA}" rel="noopener">RPAA</a> puts the duty on the PSP that holds the funds: in trust in a trust account, or in a segregated account backed by insurance or a guarantee. Section 13 of the <a href="{L_RPAR}" rel="noopener">Retail Payment Activities Regulations</a> lists who can provide the account: the Canadian institutions it names, or "a foreign financial institution" regulated under a regime with comparable standards for capital, liquidity, governance, supervision and risk management. The regulations don't define "foreign financial institution", and the Bank hasn't said whether an EMI qualifies. Get legal advice before you rely on an EMI account as your RPAA safeguarding account. Our guide to <a href="rpaa-safeguarding-vs-emi-safeguarding.html">RPAA safeguarding vs EMI safeguarding</a> sets out the differences.</p>"""),
        ("checklist", "Contract review checklist", """          <p>Before you answer the holding funds questions in your application, read these clauses:</p>
          <ol>
            <li>EMI agreement: who is the EMI's customer, and is the account opened in your name or each end user's name?</li>
            <li>EMI agreement: does the EMI onboard end users itself, and do they accept its terms?</li>
            <li>EMI agreement: does the EMI claim any right of set-off against the account? If you plan to use this account to safeguard end-user funds, section 20(3) of the RPAA bars set-off or compensation against it, and section 13 of the regulations must also be met, which for an EMI isn't settled.</li>
            <li>Customer terms: who promises to pay out the balance, and who handles refunds and complaints about it?</li>
            <li>Customer terms and app screens: does the product present the balance as held with you?</li>
            <li>Fund flow: does customer money go straight to an account in the customer's name, or first to an account in yours?</li>
            <li>Ledger: does the EMI record each end user's balance as owed to that end user, or is your ledger the only record of who owns what? A per-customer record at the EMI doesn't on its own move the debt away from you.</li>
          </ol>
          <p>If the answers point in different directions, align the documents or the classification before the Bank reads them. Our <a href="rpaa-registration.html">RPAA registration</a> service covers the Bank of Canada application.</p>"""),
        ("mistake", "The \"we only send instructions\" mistake", """          <p>A PSP says the EMI holds the money and it only sends instructions, so it doesn't hold funds. In the Bank's Company A scenario, money credited to an account in the PSP's name, where customers could keep a balance, was held by the PSP even though the account sat at its financial institution. In our reading, the same applies when the account is at a UK or EU EMI. Ask whom your customer could claim the balance from. If the answer is your company, you are probably indebted, and the safeguarding rules in our guide to <a href="rpaa-safeguarding-end-user-funds.html">RPAA safeguarding of end-user funds</a> apply.</p>"""),
    ],
    faqs=[("Is a virtual IBAN account holding funds under the RPAA?", "Usually yes when the virtual IBAN routes money into a master account in the PSP's name, customers can keep a balance there, and the PSP owes them that balance. In our reading that mirrors the Bank of Canada's e-wallet scenario. If every payment into the IBAN arrives with a concurrent instruction to transfer it immediately, the Bank's criteria treat those funds as not at rest, so they aren't held. If the account behind the IBAN is in the customer's name under their own contract with the EMI, the answer may differ."),
          ("Can a UK or EU EMI provide my RPAA safeguarding account?", "It isn't settled. Section 13 of the Retail Payment Activities Regulations allows a foreign financial institution regulated under a regime with comparable standards, but doesn't define the term, and the Bank hasn't said whether an EMI qualifies. Get legal advice first."),
          ("Does my EMI's safeguarding protect my Canadian customers?", "Generally not. UK and EU rules require an EMI to safeguard funds received for e-money it issued, for its own customers. If your company is the EMI's customer, the protection runs to you, and if you hold your end users' funds, the RPAA requires you to safeguard them."),
          ("Do I still register with the Bank of Canada if the EMI holds the accounts?", "Likely yes. In the Bank's partner-bank scenario, a platform that held no funds still needed to register because it maintained accounts, initiated and authorized transfers and transmitted instructions."),
          ("Is there an EMI licence in Canada?", "No. The RPAA doesn't create an e-money licence. A business that performs retail payment activities within the RPAA's scope registers with the Bank of Canada as a PSP, and may also need FINTRAC registration as a money services business.")],
    sources=[("Bank of Canada, Criteria for registering payment service providers", HF_CRIT), ("Bank of Canada, Case scenarios about holding funds", HF_CS),
             ("Bank of Canada, Case scenarios about card program managers", HF_CPM), ("Retail Payment Activities Act", L_RPAA),
             ("Retail Payment Activities Regulations", L_RPAR), ("UK Electronic Money Regulations 2011, regulation 20", EMI_UK_EMR20),
             ("FCA, Safeguarding requirements for payment and e-money institutions", EMI_FCA_SG), ("Directive 2009/110/EC (EU E-Money Directive)", EMI_EMD2)],
    related=["rpaa-holding-funds.html", "who-must-register-psp-rpaa.html", "psp-licence-canada.html"],
)

# RPAA holding funds cluster (4 Dec 2026): RPAA safeguarding compared with UK/EU e-money safeguarding.
# Uses HF_* (rpaa-holding-funds) and EMI_* (rpaa-psp-emi-baas-holding-funds) constants. Sources read 4 December 2026.

GUIDES["rpaa-safeguarding-vs-emi-safeguarding.html"] = dict(
    checked="4 December 2026",
    title="RPAA vs EMI Safeguarding: 5 Differences for PSPs | AML Canada",
    desc="Why a UK or EU e-money institution's safeguarding doesn't meet the RPAA: five differences in who is protected, methods, providers, records and timing.",
    crumb="RPAA vs EMI safeguarding",
    h1="RPAA safeguarding vs EMI safeguarding: five differences",
    lede="RPAA safeguarding protects a payment service provider's (PSP's) end users if the PSP becomes insolvent. UK and EU e-money safeguarding protects an e-money institution's (EMI's) own customers if the EMI fails. A Canadian PSP that holds funds through an EMI therefore can't rely on the EMI's safeguarding to meet section 20 of the Retail Payment Activities Act (RPAA).",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    also=["rpaa-registration.html"],
    date="2026-12-04",
    takeaways=["The EMI's safeguarding protects the EMI's customer. In a master-account setup that customer is your company, and your end users have no claim under it.",
               "The RPAA allows a trust account, or a segregated account backed by insurance or a guarantee. Section 13 of the regulations limits who can provide the account, and section 14 limits who can provide the insurance or guarantee.",
               "The RPAA adds its own records and checks: a ledger updated each day, a framework approved every year and an independent review every three years.",
               "Deposit insurance doesn't satisfy RPAA safeguarding."],
    sections=[
        ("who", "1. Who the safeguarding protects", f"""          <p>RPAA safeguarding protects your end users against your insolvency. EMI safeguarding protects the EMI's customers against the EMI's insolvency. Regulation 20 of the UK <a href="{EMI_UK_EMR20}" rel="noopener">Electronic Money Regulations 2011</a> requires an EMI to safeguard "funds that have been received in exchange for electronic money that has been issued", and Article 7 of the EU's <a href="{EMI_EMD2}" rel="noopener">second E-Money Directive</a> uses the same words.</p>
          <p>If your customers' money sits in a master account in your company's name at the EMI, the EMI's customer is your company. Its safeguarding then protects your company if the EMI fails, and does nothing for your end users if your company fails. Section 20(1) of the <a href="{L_RPAA}" rel="noopener">RPAA</a> puts the duty on the PSP that holds the funds. Our guide to <a href="rpaa-psp-emi-baas-holding-funds.html">PSPs using UK and EU EMIs</a> explains which account structures mean you hold funds.</p>"""),
        ("methods", "2. The methods allowed", f"""          <p>Section 20(1) of the RPAA allows three routes: in trust in a trust account not used for any other purpose; in a prescribed account or manner, with any prescribed measures; or in an account not used for any other purpose, backed by insurance or a guarantee equal to or greater than the amount in the account. The <a href="{EMI_FCA_SG}" rel="noopener">FCA's safeguarding page</a> describes the UK routes as segregating relevant funds from all other funds, or covering them with an insurance policy from an authorized insurer or a comparable guarantee.</p>
          <p>The trust route brings its own evidence. The Bank of Canada's <a href="{B_FAQ}" rel="noopener">retail payments supervision FAQ</a> says it will ask for a written legal opinion on the trust, from a lawyer or firm with trust-law expertise. Our guide to the <a href="rpaa-safeguarding-legal-opinion-trust-account.html">trust account legal opinion</a> covers what the Bank asks. The FAQ also says retaining interest earned on end-user funds must not invalidate the trust or the insurance or guarantee.</p>"""),
        ("providers", "3. Who can provide the account, insurance or guarantee", f"""          <p>Section 13 of the <a href="{L_RPAR}" rel="noopener">Retail Payment Activities Regulations</a> limits who can provide an RPAA safeguarding account: the Canadian institutions listed in paragraphs 9(a) to (d) and (f) to (h) of the Act, or "a foreign financial institution that is regulated by a regulatory regime that imposes standards in respect of capital, liquidity, governance, supervision and risk management that are comparable" to the Canadian ones. Section 14 sets similar limits on insurers and guarantors and requires that they not be affiliated with you.</p>
          <p>The regulations don't define "foreign financial institution", and the Bank hasn't said whether a UK or EU EMI qualifies. Its FAQ also says it won't pre-approve insurance or guarantee products or provide a list of insurance or guarantee providers. Get legal advice before you name an EMI as your safeguarding account provider. Section 20(3) of the Act also bars the account provider from asserting set-off or compensation against the funds.</p>"""),
        ("records", "4. Records, approvals and reviews", f"""          <p>The RPAA requires its own framework, whatever your EMI does. Section 15 of the regulations requires a written safeguarding-of-funds framework with a ledger of each end user's funds at the end of each day, a named senior officer, and approval at least once a year. Section 16 requires you to find and fix any instance where funds wouldn't have been payable to end users on your insolvency. Section 17 requires an independent review at least once every three years, and section 18 sets the annual report deadline of March 31.</p>
          <p>The UK rules have a different rhythm. The FCA page lists daily internal and external reconciliations on each reconciliation day, resolution packs, safeguarding audits and a monthly safeguarding return. Those obligations bind the EMI. None of them produces your RPAA ledger, framework or independent review, so map each RPAA requirement to a document you own.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Point</th><th scope="col">RPAA (your PSP)</th><th scope="col">UK e-money rules (the EMI)</th></tr></thead>
            <tbody>
              <tr><th scope="row">Protects</th><td>Your end users, on your insolvency</td><td>The EMI's customers, on the EMI's insolvency</td></tr>
              <tr><th scope="row">Methods</th><td>Trust account, or segregated account with insurance or a guarantee (s. 20(1))</td><td>Segregation, or insurance or a comparable guarantee</td></tr>
              <tr><th scope="row">Providers</th><td>Listed Canadian institutions or a comparably regulated foreign financial institution (RPAR s. 13; insurers and guarantors, s. 14)</td><td>Set by UK rules</td></tr>
              <tr><th scope="row">Records and checks</th><td>Daily ledger, yearly approval, review every three years (RPAR ss. 15 to 17)</td><td>Daily reconciliations, resolution pack, audits, monthly return (FCA)</td></tr>
              <tr><th scope="row">Supervisor</th><td>Bank of Canada</td><td>FCA</td></tr>
            </tbody>
          </table></div>"""),
        ("timing", "5. When safeguarding starts", f"""          <p>The timing rules differ too. The Bank's <a href="{B_SG}" rel="noopener">safeguarding guideline</a> expects end-user funds to go into the safeguarding account on receipt, or by the end of the next business day at the latest where processing constraints you can't avoid make that impossible. Under regulation 20(4) of the UK regulations, funds received by payment instrument need not be safeguarded until they are credited to the EMI's account or otherwise made available to it, and must be safeguarded by the end of five business days after the e-money is issued. The EMI's timetable doesn't tell you when your RPAA obligation starts. Under the Bank's <a href="{HF_CRIT}" rel="noopener">criteria</a>, you begin holding funds once you receive them in an account you own.</p>"""),
        ("deposit", "Isn't deposit insurance enough?", f"""          <p>No. The Bank's <a href="{B_FAQ}" rel="noopener">FAQ</a> says deposit insurance protects the accountholder, which is the PSP, if the financial institution fails. It doesn't pay out when the PSP itself becomes insolvent, so it doesn't meet section 20(1). The exception in section 20(2) covers a PSP that itself accepts provincially insured or guaranteed deposits, and only for end-user funds that are those deposits. Our guide to <a href="psp-insolvency-end-user-funds-canada.html">what happens to end-user funds on PSP insolvency</a> explains the consequences.</p>"""),
        ("fix", "What to fix before the Bank asks", """          <ol>
            <li>Decide, product by product, whether you hold funds. Our guide to <a href="rpaa-holding-funds.html">RPAA holding funds</a> sets out the Bank's test.</li>
            <li>Choose the RPAA method: trust account, or segregated account with insurance or a guarantee, or a mix.</li>
            <li>Confirm the account provider meets section 13 of the regulations, with legal advice if it is a foreign institution.</li>
            <li>Get the account provider's written acknowledgement that it has no right of set-off against the funds.</li>
            <li>Build the ledger, name the senior officer and get the framework approved.</li>
            <li>Plan the independent review and the safeguarding section of your annual report.</li>
          </ol>
          <p>Our guide to <a href="rpaa-safeguarding-end-user-funds.html">RPAA safeguarding of end-user funds</a> covers each requirement in detail, and our <a href="rpaa-compliance-program.html">RPAA compliance program</a> service builds the framework.</p>"""),
    ],
    faqs=[("Does my EMI's safeguarding count as RPAA safeguarding?", "Generally not. UK and EU rules require an EMI to safeguard funds received for e-money it issued, for its own customers. Section 20 of the RPAA requires the PSP that holds end-user funds to safeguard them for its own end users."),
          ("Can a UK or EU EMI be my RPAA safeguarding account provider?", "It isn't settled. Section 13 of the Retail Payment Activities Regulations allows a comparably regulated foreign financial institution but doesn't define the term, and the Bank hasn't said whether an EMI qualifies. Get legal advice first."),
          ("Does the Bank of Canada approve insurance or guarantee providers?", "No. The Bank's FAQ says it won't pre-approve insurance or guarantee products or provide a list of insurance or guarantee providers. You must show your arrangement meets the Act and regulations."),
          ("How often must an RPAA safeguarding framework be reviewed?", "The framework is reviewed and approved at least once a year, and after changes such as a new account provider. An independent review of your compliance is needed at least once every three years under section 17 of the regulations.")],
    sources=[("Retail Payment Activities Act", L_RPAA), ("Retail Payment Activities Regulations", L_RPAR),
             ("Bank of Canada, FAQ on retail payments supervision", B_FAQ), ("Bank of Canada, Guideline on safeguarding end-user funds", B_SG),
             ("Bank of Canada, Criteria for registering payment service providers", HF_CRIT),
             ("UK Electronic Money Regulations 2011, regulation 20", EMI_UK_EMR20), ("FCA, Safeguarding requirements for payment and e-money institutions", EMI_FCA_SG),
             ("Directive 2009/110/EC (EU E-Money Directive)", EMI_EMD2)],
    related=["rpaa-safeguarding-end-user-funds.html", "rpaa-safeguarding-legal-opinion-trust-account.html", "psp-insolvency-end-user-funds-canada.html"],
)

# RPAA holding funds cluster (4 Dec 2026): funds in transit vs funds at rest. Uses HF_* constants. Sources read 4 December 2026.
TR_REMIT = "https://www.bankofcanada.ca/2024/08/case-scenarios-about-remittance-service-providers/"

GUIDES["rpaa-holding-funds-vs-in-transit.html"] = dict(
    checked="4 December 2026",
    title="Holding Funds or In Transit? 7 RPAA Payment Flows | AML Canada",
    desc="Funds in transit vs funds at rest under the RPAA: seven payment flows PSPs misclassify, the Bank of Canada scenario each maps to and what flips the answer.",
    crumb="Holding funds vs in transit",
    h1="Holding funds or in transit? Seven payment flows PSPs misclassify",
    lede="Under the Bank of Canada's criteria, end-user funds are in transit from the moment a payment service provider (PSP) receives an instruction to transfer or withdraw them immediately until the transfer is complete. Funds with no such instruction are at rest, and a PSP that owes them to the end user is holding funds under the Retail Payment Activities Act (RPAA). These seven flows are where the line gets misread.",
    label="Guide · RPAA",
    service="rpaa-registration.html",
    also=["rpaa-compliance-program.html"],
    date="2026-12-04",
    takeaways=["The at-rest test is whether an instruction for immediate transfer applies while you have the funds, and funds at rest are held only if you owe them to the end user. A processing delay, even one lasting days, doesn't by itself put funds at rest.",
               "A payout date fixed in advance, a stored balance and a payee who hasn't collected all leave funds at rest.",
               "Advancing your own money before end-user funds arrive isn't holding funds.",
               "Classify each flow separately. One business can have flows on both sides of the line."],
    sections=[
        ("rule", "Funds in transit vs funds at rest: the rule", f"""          <p>Funds are at rest when you have no instruction for their immediate transfer, and in transit from the point you receive one until the transfer or withdrawal is complete. That is how the Bank's <a href="{HF_CRIT}" rel="noopener">criteria for registering PSPs</a>, last updated 2 December 2026, define the two states. The criteria exclude immediate transfers delayed by processing, including overnight or interday delays such as screening for fraud or money laundering risk, and say that funds arriving with a concurrent instruction for immediate transfer aren't held.</p>
          <p>At rest is half the test. You also have to be indebted to the end user. Our guide to <a href="rpaa-holding-funds.html">RPAA holding funds</a> covers both conditions and the Bank's six scenarios. This guide applies them to seven flows.</p>"""),
        ("flows", "Seven flows at a glance", """          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Flow</th><th scope="col">Likely verdict</th><th scope="col">Closest Bank scenario</th><th scope="col">What flips it</th></tr></thead>
            <tbody>
              <tr><th scope="row">1. Immediate remittance</th><td>In transit</td><td>Holding funds Scenario 2; remittance scenarios</td><td>A balance, a delay the customer chooses, or funds waiting to be collected</td></tr>
              <tr><th scope="row">2. Future-dated or scheduled transfer</th><td>Held from receipt until the transfer date</td><td>Holding funds Scenario 3</td><td>Collecting the funds only when the transfer date arrives, or accepting funds only with an immediate instruction</td></tr>
              <tr><th scope="row">3. Unclaimed payee funds</th><td>Held for the payee</td><td>Holding funds Scenario 4</td><td>Paying straight into the payee's own account elsewhere</td></tr>
              <tr><th scope="row">4. Pre-funded wallet</th><td>Held</td><td>Holding funds Scenario 1; remittance wallet</td><td>Not owing the balance to the customer, for example an account in the customer's own name at a partner, under their own contract (Scenario 6)</td></tr>
              <tr><th scope="row">5. Payout float with a foreign partner</th><td>Float not held (your own money); customer funds depend on the instruction</td><td>Acquirer scenarios (own working capital) by analogy; holding funds Scenario 5 for the partner</td><td>Customer money left in your account with no immediate instruction, or a payout waiting for a recipient you owe</td></tr>
              <tr><th scope="row">6. Marketplace or merchant payout on a schedule</th><td>Held until payout</td><td>Marketplace C; acquirer scenarios</td><td>Paying out immediately on receipt, or never taking sellers' funds into your own account (Marketplaces A and B)</td></tr>
              <tr><th scope="row">7. Refunds and returned payments</th><td>Likely held while they wait</td><td>No direct scenario</td><td>An immediate instruction to send the money back</td></tr>
            </tbody>
          </table></div>
          <p>Flows 5 and 7 are our reading of the criteria. The Bank hasn't published a scenario on either, and each PSP must assess its own facts. Your answers feed the funds-held figures in your application, so classify each flow before you file. See our <a href="rpaa-registration.html">RPAA registration</a> service.</p>"""),
        ("remittance", "1. Immediate remittance", f"""          <p>Funds sent with an instruction for immediate transfer are in transit, even when they take days to arrive. In the Bank's holding funds Scenario 2, transfers take 48 to 72 hours because of fraud and anti-money laundering checks and partners abroad, and Company B doesn't hold funds. The Bank's <a href="{TR_REMIT}" rel="noopener">remittance scenarios</a> reach the same result for a money transfer operator that sends funds straight away. The criteria's processing-delay exclusion names compliance screening and delays that last overnight or interday, and the Bank's scenarios go up to 72 hours. Neither speaks directly to a longer hold, such as funds frozen while you wait for a customer to answer a request for information, so assess each long hold on its facts. If the instruction for immediate transfer still applies and the customer can't withdraw or redirect the funds while you wait, they look like funds in transit, as in Scenario 2. If the customer can take the funds back or send them elsewhere, they likely look like funds at rest, and you hold them if you owe them to the customer. Record your reasoning.</p>"""),
        ("scheduled", "2. Future-dated and scheduled transfers", """          <p>A transfer scheduled for later leaves the funds at rest until the transfer date. In holding funds Scenario 3, Company B holds funds from receipt until the scheduled date, because the customer can change the transfer or take the money back until then. The criteria say you stop holding funds on a future-dated transfer when the transfer date arrives.</p>"""),
        ("unclaimed", "3. Unclaimed payee funds", f"""          <p>Funds that wait for a payee to collect them are held for the payee once processing ends. In holding funds Scenario 4, a recipient chooses to collect cash a week later, and Company B holds the funds on the recipient's behalf. The <a href="{HF_CRIT}" rel="noopener">criteria</a> also cover funds awaiting action by a payee, including where the payer could still revoke or cancel the transfer.</p>"""),
        ("wallet", "4. Pre-funded wallets", f"""          <p>A balance the customer loads and spends later is held. That is holding funds Scenario 1, where Company A's e-wallet funds sit in a bank account in its name. In the <a href="{TR_REMIT}" rel="noopener">remittance scenarios</a>, a provider that adds a multi-currency wallet holds funds as well. The answer changes if you don't owe the balance to the customer, as in holding funds Scenario 6, where the account is in the customer's own name at a partner institution and the customer has its own contract with that institution. Our guide to <a href="rpaa-psp-emi-baas-holding-funds.html">PSPs using UK and EU EMIs</a> applies this to virtual IBAN and master-account setups.</p>"""),
        ("float", "5. Payout float and prefunding with a foreign partner", f"""          <p>Money you send ahead to a payout partner from your own funds isn't end-user money, so it isn't held for an end user. The criteria say holding begins once you receive an end user's funds in an account you own. In the Bank's <a href="{HF_ACQ}" rel="noopener">acquirer scenarios</a>, an acquirer that pays merchants daily from its own working capital, before card funds arrive, isn't holding funds. The Bank's <a href="{B_SG}" rel="noopener">safeguarding guideline</a> treats own funds advanced to a merchant before settlement the same way.</p>
          <p>Look at what happens next. If you have already paid the recipient from the float, the customer's funds that arrive afterwards repay your advance, much as the acquirer in the Bank's scenario recovers its advance at settlement, and you don't owe them to the customer. If the customer's funds arrive before the payout, they are in transit if an immediate instruction applies to them. If they sit in your account with no instruction, flow 4 applies. If the payout waits for a recipient to collect it, flow 3 applies to the PSP that owes the funds to the recipient. In holding funds Scenario 5, a PSP that passes funds to a partner under an immediate instruction isn't holding them. Where funds pass through intermediaries, the criteria say only the initial and final PSP can be holding funds.</p>"""),
        ("payout", "6. Marketplace and merchant payouts on a schedule", f"""          <p>A payout date fixed in advance isn't an instruction for immediate transfer, so funds waiting for it are at rest. In the Bank's <a href="{HF_MKT}" rel="noopener">marketplace scenarios</a>, Marketplace C receives sale proceeds into its bank account and pays sellers on a fixed weekly schedule, and holds funds. In the <a href="{HF_ACQ}" rel="noopener">acquirer scenarios</a>, an acquirer that offers payouts on a fixed day, weekly or monthly holds funds from receipt until the payout day, while a payment facilitator that pays out immediately on receipt doesn't. The Bank hasn't published a scenario on next-day payouts. A next-day payout is likely in transit only if the funds are under an instruction for immediate transfer from the moment you receive them and the delay is processing, so record which processing step causes it.</p>"""),
        ("refunds", "7. Refunds and returned payments", f"""          <p>The Bank hasn't published a scenario on refunds or returned payments, so apply the criteria. A returned payment credited back to your account and owed to the customer, with no instruction yet on where to send it, looks like funds at rest that you owe, and is likely held until you return it. A refund processed under an immediate instruction to send the money back to its source looks like funds in transit. The Bank's <a href="{B_SG}" rel="noopener">safeguarding guideline</a> says funds a merchant processor reserves specifically to cover chargebacks or fraud aren't held, so classify reserves separately from customer refunds. The exclusion covers only funds reserved for those purposes. Merchant proceeds you keep until a later payout date are held, as in the acquirer scenarios. If you hold funds in any of these flows, our guide to <a href="rpaa-safeguarding-end-user-funds.html">RPAA safeguarding of end-user funds</a> explains what follows.</p>"""),
    ],
    faqs=[("What is the difference between funds in transit and funds at rest?", "Under the Bank of Canada's criteria, funds are in transit from the point a PSP receives an instruction to transfer or withdraw them immediately until the transfer is complete. Funds with no such instruction are at rest."),
          ("Does a processing delay mean I'm holding funds?", "Not if the funds arrived with an instruction for immediate transfer. The criteria exclude immediate transfers delayed by processing, including overnight or interday screening for fraud or money laundering risk."),
          ("Are weekly merchant payouts holding funds?", "Likely yes, if the funds come into your own account first. In the Bank's marketplace and acquirer scenarios, funds waiting in the provider's account for a payout on a fixed weekly or other set date are held until the payout day. A marketplace whose seller funds go straight to another PSP, as in Marketplace B, doesn't hold them."),
          ("Are chargeback reserves held funds?", "The Bank's safeguarding guideline says funds a merchant processor reserves specifically to cover chargebacks or fraud aren't held.")],
    sources=[("Bank of Canada, Criteria for registering payment service providers", HF_CRIT), ("Bank of Canada, Case scenarios about holding funds", HF_CS),
             ("Bank of Canada, Case scenarios about acquirers", HF_ACQ), ("Bank of Canada, Case scenarios about marketplaces", HF_MKT),
             ("Bank of Canada, Case scenarios about remittance service providers", TR_REMIT), ("Bank of Canada, Guideline on safeguarding end-user funds", B_SG)],
    related=["rpaa-holding-funds.html", "rpaa-safeguarding-end-user-funds.html", "who-must-register-psp-rpaa.html"],
)


# ------------------------------------------------------------------ 2026-12-10 RPAA senior officer guide (Run 14)
# Sources read 10 Dec 2026: RPAA and RPAR on Justice Laws (current to 2026-11-12); Bank of Canada
# operational risk guideline (Oct 2024) paras 2.15-2.16, 3.3, 3.5-3.10; safeguarding guideline (Dec 2024)
# paras 3.36-3.38, 3.43, 5.6; Bank FAQ (17 Nov 2026) "Who can be the senior officer". Our service scope:
# seo-run/SCOPE-2026-11-19.md section 2 (no fee stated for the risk officer service).
GUIDES["rpaa-senior-officer.html"] = dict(
    checked="10 December 2026",
    title="RPAA Senior Officer: 11 Duties and Scope | AML Canada",
    desc="Who can be a PSP's senior officer under the RPAA, the 11 duties the RPAR gives the role, and what its oversight covers for risk and safeguarding.",
    crumb="RPAA senior officer",
    h1="RPAA senior officer: 11 duties and the scope of the role",
    lede="Under the Retail Payment Activities Regulations, a payment service provider's framework must make a senior officer responsible for overseeing its compliance with the operational risk and incident rules and the material decisions it makes about operational risks and incidents. A PSP that holds end-user funds must also name a senior officer for safeguarding. Between them, the two roles carry 11 duties.",
    label="Guide · RPAA",
    service="rpaa-compliance-program.html",
    date="2026-12-10",
    takeaways=["The senior officer is defined in section 1 of the RPAR: a board member who is also a full-time employee, a listed officer such as the CEO, CFO or chief risk officer, or any other officer who reports directly to the board, CEO or COO.",
               "The Bank of Canada's FAQ says the senior officer need not be a direct employee if they report directly to the board, CEO or COO, and need not be located in Canada.",
               "Seven duties come from the risk management and incident response framework (RPAR ss. 5 and 8 to 10) and four from the safeguarding-of-funds framework (RPAR ss. 15 and 17).",
               "The senior officer approves the framework at least once a year and after each material change, and approves the findings of each review of it, including the review required before any material change."],
    sections=[
        ("answer", "What is the senior officer under the RPAA?", f"""          <p>The senior officer is the person a payment service provider (PSP) makes responsible for overseeing its compliance with the operational risk and incident rules of the <a href="{ORO_ACT}" rel="noopener">Retail Payment Activities Act</a> (RPAA). Subparagraph 5(1)(d)(ii) of the <a href="{ORO_REGS}" rel="noopener">Retail Payment Activities Regulations</a> (RPAR) requires the PSP's risk management and incident response framework to give a senior officer that responsibility, together with oversight of material decisions about identifying, mitigating and responding to operational risks and incidents.</p>
          <p>The RPAR has no separate risk officer role: chief risk officer appears only as one of the positions in the section 1 definition of senior officer. A PSP can call the person its risk officer or chief risk officer, as long as they meet that definition and the framework gives them the role.</p>
          <p>A PSP that holds end-user funds has a second senior officer role. Subsection 15(4) of the RPAR requires its safeguarding-of-funds framework to identify a senior officer who oversees its safeguarding practices. Neither requirement applies to a PSP that is an individual.</p>"""),
        ("who", "Who can be the senior officer?", f"""          <p>Section 1 of the RPAR defines a senior officer of an entity as:</p>
          <ul>
            <li>a member of its board of directors who is also one of its full-time employees;</li>
            <li>its chief executive officer, chief operating officer, president, chief risk officer, secretary, treasurer, controller, chief financial officer, chief accountant, chief auditor or chief actuary, or anyone performing similar functions; or</li>
            <li>any other officer who reports directly to its board of directors, chief executive officer or chief operating officer.</li>
          </ul>
          <p>The Bank of Canada's <a href="{ORO_FAQ}" rel="noopener">retail payments supervision FAQ</a> (17 November 2026) says that, because of the last branch, a senior officer need not be a direct employee of the PSP, provided they report directly to the board, CEO or COO. They also don't need to be located in Canada. When appointing one, the PSP should assess whether the person has the capabilities, including seniority and authority, to carry out the responsibilities.</p>"""),
        ("duties", "The 11 duties of an RPAA senior officer", f"""          <p>The RPAR gives the senior officer these duties. Duties 5, 6, 7 and 11 are things the PSP must give or route to the senior officer. Duties 1 to 7 belong to the senior officer named in the risk management and incident response framework. Duties 8 to 11 apply only if the PSP holds end-user funds.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">#</th><th scope="col">Duty</th><th scope="col">Rule</th></tr></thead>
            <tbody>
              <tr><th scope="row">1</th><td>Oversee compliance with RPAA s. 17(1) (the framework), s. 18 (incident notices) and s. 19(3) (follow-up notice orders), and with RPAR ss. 6 to 10</td><td>RPAR s. 5(1)(d)(ii)</td></tr>
              <tr><th scope="row">2</th><td>Oversee material decisions about identifying, mitigating and responding to operational risks and incidents</td><td>RPAR s. 5(1)(d)(ii)</td></tr>
              <tr><th scope="row">3</th><td>Approve the risk management and incident response framework at least once a year and after each material change</td><td>RPAR s. 5(6)(a)</td></tr>
              <tr><th scope="row">4</th><td>Approve the findings of each review of the framework</td><td>RPAR s. 8(4)</td></tr>
              <tr><th scope="row">5</th><td>Receive the record of each test of the framework</td><td>RPAR s. 9(3)</td></tr>
              <tr><th scope="row">6</th><td>Receive the gaps and vulnerabilities found by the independent review, and the measures being taken to address them</td><td>RPAR s. 10(3)</td></tr>
              <tr><th scope="row">7</th><td>Be included in the PSP's procedures for reporting incidents and coordinating the response</td><td>RPAR s. 5(1)(i)(vi)</td></tr>
              <tr><th scope="row">8</th><td>Oversee the PSP's practices for safeguarding end-user funds and ensure its compliance with RPAA s. 20(1) and RPAR ss. 13 to 17</td><td>RPAR s. 15(4)</td></tr>
              <tr><th scope="row">9</th><td>Approve the safeguarding-of-funds framework at least once a year and after each material change</td><td>RPAR s. 15(5)(a)</td></tr>
              <tr><th scope="row">10</th><td>Approve the findings of each review of the safeguarding-of-funds framework</td><td>RPAR s. 15(8)</td></tr>
              <tr><th scope="row">11</th><td>Receive the gaps and vulnerabilities found by the safeguarding independent review, and the measures being taken to address them</td><td>RPAR s. 17(3)</td></tr>
            </tbody>
          </table></div>
          <p>The board, if there is one, also approves each framework at least once a year (RPAR ss. 5(6)(b) and 15(5)(b)). The senior officer's approval is the one needed after every material change.</p>"""),
        ("scope", "What does the senior officer's oversight cover?", f"""          <p>The oversight in duty 1 covers the whole operational risk side of the RPAA. Sections 6 to 10 of the RPAR deal with keeping the framework available to the people who use it, training them, reviewing the framework at least once a year and before any material change, testing it and, for PSPs with an internal or external auditor, an independent review at least once every three years. The RPAA sections add the framework itself, notices of incidents that have a material impact, and compliance with any follow-up notice the Bank orders.</p>
          <p>The Bank's <a href="{ORO_ORIR}" rel="noopener">operational risk and incident response guideline</a> (October 2024) adds detail:</p>
          <ul>
            <li>the senior officer and any board should approve the PSP's objectives, reliability targets and indicators, as part of approving the framework (paragraph 2.15);</li>
            <li>the senior officer should be aware of the PSP's performance against its objectives (paragraph 2.16);</li>
            <li>the PSP decides whether a decision or change is material, but every significant change, and any major, non-administrative decision or change in how it manages operational risk, should be treated as material (paragraph 3.9).</li>
          </ul>
          <p>Paragraph 3.10 lists what the PSP must give the senior officer: review findings for approval, test findings, independent reviews and information about incidents.</p>"""),
        ("limits", "What the senior officer doesn't do alone", f"""          <p>The PSP itself still carries the duties. It gives incident notices under RPAA s. 18 and submits the annual report under s. 21, and section 87 makes it liable for violations by its employees, agents, mandataries and third-party service providers.</p>
          <p>The framework must also say who challenges and oversees each role in it (RPAR s. 5(1)(d)(i)). Paragraph 3.3 of the guideline says that can be senior officers, management, an independent function or an external party such as a consultant, and that roles should respect separation of duties where necessary and feasible. Paragraph 3.5 says the Bank expects more ubiquitous and interconnected PSPs to use a three-lines-of-defence model.</p>
          <p>The independent reviewer must be a sufficiently skilled individual who has had no role in establishing, implementing or maintaining the framework (RPAR s. 10(1)). The safeguarding independent review has a matching condition (s. 17(1)).</p>"""),
        ("two-roles", "One senior officer or two?", f"""          <p>The RPAR describes the two roles separately: one in the risk management and incident response framework (s. 5(1)(d)(ii)) and one in the safeguarding-of-funds framework (s. 15(4)). The Bank's <a href="{B_SG}" rel="noopener">safeguarding guideline</a> (December 2024) applies the same section 1 definition to the safeguarding role and says that senior officer doesn't have to be located in Canada either (paragraph 3.37).</p>
          <p>A PSP that doesn't hold end-user funds needs only the first role. What each framework must contain is covered in our guide to <a href="rpaa-compliance-frameworks.html">RPAA compliance frameworks</a>, and the safeguarding rules in our guide to <a href="rpaa-safeguarding-end-user-funds.html">safeguarding end-user funds</a>.</p>"""),
        ("help", "How we support a PSP's senior officer", f"""          <p>AML Canada acts as a part-time risk officer for PSPs under the RPAA. We write and maintain the risk management and incident response framework, assess operational risks, prepare risk reports for the board, draft the annual report and significant change notices, and prepare the framework documentation for the independent reviewer. The PSP's team approves the framework at board level, sends the notices and files with the Bank of Canada.</p>
          <p>Choosing the senior officer stays with the PSP. Whether an outside adviser can hold the role is covered in our guide to <a href="rpaa-outsourcing-risk-management-psp.html">outsourcing RPAA compliance</a>. Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> writes the framework documents. <a href="contact.html">Contact us</a> to talk about your PSP.</p>"""),
    ],
    faqs=[("Does every PSP need a senior officer under the RPAA?", "Every PSP that isn't an individual must give a senior officer responsibility for overseeing its operational risk and incident compliance (RPAR s. 5(1)(d)(ii)). A PSP that holds end-user funds must also name a senior officer in its safeguarding-of-funds framework (RPAR s. 15(4))."),
          ("Can the senior officer be outside Canada?", "Yes. The Bank of Canada's FAQ says a senior officer doesn't need to be located in Canada, provided they meet the definition in section 1 of the RPAR."),
          ("Does the senior officer have to be an employee?", "Not necessarily. The Bank's FAQ says a senior officer need not be a direct employee if they report directly to the PSP's board of directors, CEO or COO."),
          ("What must the senior officer approve?", "The risk management and incident response framework at least once a year and after each material change (RPAR s. 5(6)), and the findings of each review of the framework, whether the yearly review or one done before a material change (s. 8(4)). For PSPs holding funds, the same applies to the safeguarding-of-funds framework (s. 15(5) and (8))."),
          ("Is the RPAA senior officer the same as a chief risk officer?", "A chief risk officer is one of the positions listed in the section 1 definition, so a CRO can be the senior officer. The role can also go to another listed officer or to an officer who reports directly to the board, CEO or COO.")],
    sources=[("Retail Payment Activities Act", ORO_ACT), ("Retail Payment Activities Regulations", ORO_REGS),
             ("Bank of Canada, Operational risk and incident response guideline", ORO_ORIR),
             ("Bank of Canada, Safeguarding end-user funds guideline", B_SG),
             ("Bank of Canada, Retail payments supervision FAQ", ORO_FAQ)],
    related=["rpaa-outsourcing-risk-management-psp.html", "rpaa-compliance-frameworks.html", "rpaa-safeguarding-end-user-funds.html"],
)

GUIDES = dict(sorted(GUIDES.items(), key=lambda kv: (kv[1].get("date", PUBLISHED), list(GUIDES).index(kv[0])), reverse=True))
