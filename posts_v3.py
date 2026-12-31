"""Dated news and analysis posts ("Latest updates") for site-v3.

Posts use the same shape as a guide in guides_v3.py, plus:
  date      ISO date the post was published, e.g. "2026-10-13"
  kind      "update" (always)
The build lists posts newest first under "Latest updates" on guides.html, gives
them Article structured data with that date, and adds them to the sitemap and
llms files. Newest entries go at the TOP of POSTS.

Rules (see AUTOMATION.md): every fact comes from an official source linked in
"sources" (FINTRAC, Bank of Canada, Government of Canada, Revenu Québec, court or
legislation sites). Penalty amounts, names and dates are copied exactly from the
public notice. No speculation about why a business was penalized beyond what the
notice says. No invented statistics, quotes or client stories.
"""

from content_v3 import F_G4, F_REC_MSB, F_STR, F_SANCTIONS, F_LPEP, F_CHANGES

L_PCMLTFA = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/FullText.html"
L_PCMLTFR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/FullText.html"
F_AMP_NEW = "https://fintrac-canafe.canada.ca/pen/3-eng"
F_VC_IND = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/indicators-indicateurs/vc_mltf-eng"

POSTS = {}

# ------------------------------------------------------------------ 2026-12-31 Bill C-219 sanctions changes
# Facts checked 31 December 2026 against the Royal Assent text of Bill C-219 (S.C. 2026, c. 28), Global Affairs Canada's
# sanctions pages (FAQ, legislation, deemed ownership, dealings prohibition, financial sector), SOR/2026-269 (Canada Gazette,
# Part II, 30 December 2026) and FINTRAC's listed property and sanctions evasion guidance. The procedure steps are ours.
C219_RA = "https://www.parl.ca/DocumentViewer/en/45-1/bill/C-219/royal-assent"
C219_GAC = "https://www.international.gc.ca/world-monde/international_relations-relations_internationales/sanctions/"
C219_FAQ = C219_GAC + "faq.aspx?lang=eng"
C219_LEG = C219_GAC + "legislation-lois.aspx?lang=eng"
C219_OWN = C219_GAC + "deemed-ownership-propriete-presumee.aspx?lang=eng"
C219_DEAL = C219_GAC + "dealings-prohibition-interdiction-operations.aspx?lang=eng"
C219_FIN = C219_GAC + "financial-sector-secteur-financier.aspx?lang=eng"
C219_LIST = C219_GAC + "consolidated-consolide.aspx?lang=eng"
C219_IRAN = "https://gazette.gc.ca/rp-pr/p2/2026/2026-12-30/html/sor-dors269-eng.html"
C219_LPEPR = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/Guide5/5-eng"
C219_EVA = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/sanctions/sanctions-eng"

POSTS["bill-c-219-canada-sanctions-changes-msb.html"] = dict(
    checked="31 December 2026",
    title="Bill C-219 Sanctions Changes: What MSBs Should Check | AML Canada",
    desc="Bill C-219 raised the top summary fine under Canada's autonomous sanctions laws to $100,000 on 16 December 2026. What MSBs should check and update.",
    crumb="Bill C-219 sanctions changes",
    h1="Bill C-219 changed Canada's sanctions law: what MSBs should check",
    lede="Bill C-219 received Royal Assent on 16 December 2026. It raised the maximum summary conviction penalty under Canada's two autonomous sanctions laws to a $100,000 fine, three years in prison or both, gave the government wider grounds to list people and entities, and renamed the Special Economic Measures Act. The reports a money services business (MSB) sends to FINTRAC stay the same.",
    label="Update · Regulation",
    service="compliance-programs.html",
    also=["outsourced-compliance-officer.html"],
    kind="update",
    date="2026-12-31",
    takeaways=["The maximum summary conviction fine for breaching these sanctions went from $25,000 to $100,000, and the maximum prison term from one year to three.",
               "Transnational repression is now a ground for sanctions, and SEMA's peace and security test is wider.",
               "New listings can apply before they appear in the Canada Gazette. The Iran listings of 8 December 2026 were published on 30 December.",
               "If you have reason to believe property in your possession or control belongs to a listed person, you disclose it to the RCMP (or CSIS, depending on the regulation) and send FINTRAC a Listed Person or Entity Property Report immediately."],
    sections=[
        ("what-changed", "What did Bill C-219 change?", f"""          <p><a href="{C219_RA}" rel="noopener">Bill C-219</a> is chapter 28 of the Statutes of Canada 2026. It amends the Special Economic Measures Act (SEMA) and the Justice for Victims of Corrupt Foreign Officials Act (JVCFOA), the two laws Canada uses to impose sanctions without a United Nations decision. The Act sets no later start date for these changes, and <a href="{C219_LEG}" rel="noopener">Global Affairs Canada</a> says Royal Assent brought them into effect.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Point</th><th scope="col">Before</th><th scope="col">Since 16 December 2026</th></tr></thead>
            <tbody>
              <tr><th scope="row">Name of SEMA</th><td>Special Economic Measures Act</td><td>Global Sanctions and Special Economic Measures Act (Sergei Magnitsky Law No. 2)</td></tr>
              <tr><th scope="row">Maximum penalty on summary conviction, SEMA and JVCFOA</th><td>$25,000 fine, one year in prison, or both</td><td>$100,000 fine, three years in prison, or both</td></tr>
              <tr><th scope="row">Maximum penalty on indictment, SEMA and JVCFOA</th><td>Five years in prison</td><td>Not amended by the bill</td></tr>
              <tr><th scope="row">Peace and security ground in SEMA</th><td>A grave breach that has resulted, or is likely to result, in a serious international crisis</td><td>International peace, security or stability has been undermined or is likely to be undermined</td></tr>
              <tr><th scope="row">Peace and security ground in the JVCFOA</th><td>None</td><td>A foreign national has engaged in activities that undermine, or are likely to undermine, international peace, security or stability</td></tr>
              <tr><th scope="row">Human rights ground in the JVCFOA</th><td>Gross violations against people exposing illegal activity by foreign officials, or seeking to exercise or defend rights and freedoms</td><td>Gross violations of internationally recognized human rights, with no victim category</td></tr>
              <tr><th scope="row">Transnational repression</th><td>Not a named ground</td><td>A ground under both laws</td></tr>
            </tbody>
          </table></div>
          <p>The earlier penalties come from Global Affairs Canada's <a href="{C219_FAQ}" rel="noopener">sanctions FAQ</a>, which still showed the old figures when we checked on 31 December 2026. The department says it will update its pages over the coming weeks and months, so use the text of the Act for the new amounts.</p>
          <p>The bill defines transnational repression as tactics a foreign state uses to intimidate, harass, surveil, threaten or physically harm people outside its borders in order to silence dissent.</p>"""),
        ("msb-effect", "What does Bill C-219 mean for an MSB?", f"""          <p>Bill C-219 does not add any name to a sanctions list. That still takes a separate order or regulation. The wider grounds give the government more ways to list people and entities, so your screening has to keep up with new names.</p>
          <p>For your FINTRAC obligations, the bill only updates the name of SEMA in the Proceeds of Crime (Money Laundering) and Terrorist Financing Act (PCMLTFA) and its suspicious transaction regulations. The provisions it touches include the definition of a sanctions evasion offence and the duty to report listed property. On our reading, the triggers and deadlines are the same.</p>
          <p>Sanctions law applies to every person in Canada and every Canadian abroad, whether or not they are a FINTRAC reporting entity. <a href="{C219_FIN}" rel="noopener">Global Affairs Canada's financial sector guidance</a> gives two examples that match everyday remittance work:</p>
          <ul>
            <li>When the sender is listed, the funds are treated at some point as the sender's property, and dealing in them is prohibited. This applies even if neither financial institution is listed.</li>
            <li>When the recipient is listed, the transfer counts as a financial service for the benefit of a listed person.</li>
          </ul>
          <p>In practice, these examples mean screening both ends of a transfer. Some regulations contain exceptions, including for remittances between family members, so check the one that applies. For crypto businesses, the same guidance suggests screening wallets or clients before a transaction, and screening afterwards to find where the funds ended up.</p>"""),
        ("iran", "Why the December Iran listings matter for screening", f"""          <p>On 8 December 2026, Canada added five individuals and two entities to its Iran sanctions, including Shiraz Central Prison and the First Branch of the Revolutionary Court of Shiraz. The <a href="{C219_IRAN}" rel="noopener">amending regulations</a> took effect that day. The Canada Gazette published them on 30 December, 22 days later, and they state that they apply before publication. They were made before Bill C-219 became law, under the earlier grounds.</p>
          <p>An MSB that waits for the Gazette would have been out of date for three weeks. Global Affairs Canada offers email alerts and keeps the <a href="{C219_LIST}" rel="noopener">Consolidated Canadian Autonomous Sanctions List</a>. The list does not cover everyone: you also need the United Nations Security Council list, the schedule to Canada's United Nations terrorism regulations and the terrorist entities listed under the Criminal Code.</p>
          <p>Transactions connected to Iran also fall under a separate ministerial directive, which our guide to <a href="fintrac-travel-rule-ministerial-directives.html">the travel rule and ministerial directives</a> explains. Our post on the <a href="ofac-sanctions-canadian-msbs-iran-fintrac.html">US sanctions against eight Canadian MSBs</a> covers the American side.</p>"""),
        ("ownership", "When is an unlisted company treated as sanctioned?", f"""          <p>A company can be off every list and still be covered. Under the <a href="{C219_OWN}" rel="noopener">deemed ownership rules</a> in SEMA and the JVCFOA, a listed person controls an entity if any one of these is true:</p>
          <ul>
            <li>The person holds, directly or indirectly, 50% or more of its shares, ownership interests or voting rights.</li>
            <li>The person can change the composition or powers of its board.</li>
            <li>It is reasonable to conclude, in all the circumstances, that the person can direct its activities.</li>
          </ul>
          <p>Global Affairs Canada adds together the holdings of all listed persons, so two listed shareholders with 25% each reach the threshold. This is a different test from the 25% beneficial ownership threshold in anti-money laundering rules. Records kept at 25% can miss smaller listed holders who together reach 50%. Our post on <a href="beneficial-ownership-discrepancy-reporting-msb.html">beneficial ownership discrepancy reports</a> explains how to confirm the owners you record.</p>"""),
        ("reports", "Which report do you file?", f"""          <p>The answer depends on how sure you are. This table follows FINTRAC's <a href="{C219_LPEPR}" rel="noopener">listed property guidance</a> and <a href="{C219_EVA}" rel="noopener">sanctions evasion guidance</a>.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">What you have</th><th scope="col">What to do</th></tr></thead>
            <tbody>
              <tr><th scope="row">Reason to believe that property in your possession or control is owned, held or controlled by or for a person listed under SEMA, the JVCFOA or United Nations regulations</th><td>Disclose it without delay to the RCMP (or CSIS, depending on the regulation) and send FINTRAC a Listed Person or Entity Property Report immediately. No transaction is needed to trigger this</td></tr>
              <tr><th scope="row">The same, with a completed or attempted transaction</th><td>Do both of the above, include the transaction in your disclosure, and assess whether a suspicious transaction report is also due</td></tr>
              <tr><th scope="row">Only a suspicion about who owns the property, with a completed or attempted transaction</th><td>Assess whether to file a suspicious transaction report. A property report is not required at this level</td></tr>
              <tr><th scope="row">Reasonable grounds to suspect a completed or attempted transaction is related to a sanctions evasion offence</th><td>File a <a href="how-to-file-str-fintrac.html">suspicious transaction report</a></td></tr>
            </tbody>
          </table></div>
          <p>Thresholds can vary between regulations, so read the one that applies. For terrorist property under the Criminal Code, the disclosure test is knowledge. If you know a transaction involves a listed person's property, FINTRAC says you should not complete it, and sanctions law prohibits dealing in that property.</p>
          <p>The property report goes by fax, or by mail if you cannot fax. FINTRAC does not acknowledge receipt, so we suggest keeping the fax confirmation. You must keep a copy of the report for at least five years from the day you send it.</p>"""),
        ("checklist", "What should an MSB update now?", """          <p>These steps are our suggestions, based on the changes and the guidance above:</p>
          <ol>
            <li>Replace the old name of SEMA and the old penalty figures in your policies and training.</li>
            <li>Subscribe to Global Affairs Canada's sanctions alerts and name the person who acts on them.</li>
            <li>Rescreen existing clients when a list changes, and record the date, the list used and the result.</li>
            <li>Screen senders, recipients and the owners of business clients, and write down how staff clear a possible match.</li>
            <li>Confirm that your listings provider had the 8 December Iran names, and note when they were added.</li>
            <li>Write the steps for a true match: stop, escalate, disclose, report to FINTRAC and keep the record.</li>
          </ol>
          <p>FINTRAC requires your policies to explain how you identify sanctioned property and submit the report, and your training and two-year effectiveness review to cover it too. A client who holds or controls a listed person's property is automatically high risk in your <a href="fintrac-risk-assessment-msb.html">risk assessment</a>. Our <a href="compliance-programs.html">compliance program page</a> sets out what the written documents include.</p>"""),
    ],
    faqs=[("When did Bill C-219 come into force?", "It received Royal Assent on 16 December 2026. The Act sets no later date for its sanctions amendments, and Global Affairs Canada says Royal Assent brought them into effect."),
          ("What is the penalty for breaching Canadian sanctions?", "Under SEMA and the JVCFOA, the maximum on summary conviction is now a $100,000 fine, three years in prison or both. Conviction on indictment can bring up to five years in prison. The United Nations Act and the Criminal Code have their own penalties."),
          ("Did Bill C-219 change the Listed Person or Entity Property Report?", "No, on our reading. It updated the name of the Special Economic Measures Act in the PCMLTFA. You still send the report to FINTRAC immediately when you are required to make a disclosure under the sanctions laws or section 83.1 of the Criminal Code."),
          ("Is checking the Canadian sanctions list enough?", "No. The Consolidated Canadian Autonomous Sanctions List covers SEMA and JVCFOA listings. FINTRAC also points to the United Nations Security Council list, the schedule to the Regulations Implementing the United Nations Resolutions on the Suppression of Terrorism, and the list of terrorist entities under the Criminal Code. An unlisted company can also be covered if listed persons own or control it.")],
    sources=[("Parliament of Canada, Bill C-219, Royal Assent text (S.C. 2026, c. 28)", C219_RA),
             ("Global Affairs Canada, Canadian sanctions legislation", C219_LEG),
             ("Global Affairs Canada, Sanctions frequently asked questions", C219_FAQ),
             ("Global Affairs Canada, Sanctions guidance for the financial sector", C219_FIN),
             ("Global Affairs Canada, Deemed ownership", C219_OWN),
             ("Global Affairs Canada, Dealings prohibition and asset freeze", C219_DEAL),
             ("Canada Gazette, Part II, SOR/2026-269, Regulations Amending the Special Economic Measures (Iran) Regulations", C219_IRAN),
             ("FINTRAC, Reporting listed person or entity property", C219_LPEPR),
             ("FINTRAC, Report suspected sanctions evasion", C219_EVA)],
    related=["fintrac-reporting-requirements.html", "ofac-sanctions-canadian-msbs-iran-fintrac.html", "beneficial-ownership-discrepancy-reporting-msb.html"],
)

# ------------------------------------------------------------------ 2026-12-29 FINTRAC PEP and HIO requirements for MSBs
# Update post on existing rules (tracked keyword "fintrac pep requirements" had no page). Facts checked 29 December 2026 against
# FINTRAC's PEP/HIO guidance (general and non-account-based), business relationship guidance, glossary, and the 12 public notices
# naming an MSB or foreign MSB published 6 February 2025 to 14 May 2026. Section numbers are those FINTRAC's guidance cites;
# Justice Laws was not readable this run. Procedure steps are ours and labelled as such.
PEP_GEN = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/pep/pep-eng"
PEP_NA = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/pep/pep-non-acct-eng"
PEP_BRR = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/brr-eng"
PEP_GLO = "https://fintrac-canafe.canada.ca/guidance-directives/glossary-glossaire/1-eng"
PEP_LIST = "https://fintrac-canafe.canada.ca/pen/4-eng"
PEP_MP = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-12-18-eng"
PEP_JUBA = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-12-11-eng"
PEP_IC = "https://fintrac-canafe.canada.ca/pen/amps/pen-2026-02-05-eng"
PEP_XEL = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-10-22-eng"
PEP_CRY = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-05-29-eng"

POSTS["fintrac-pep-requirements-msb.html"] = dict(
    checked="29 December 2026",
    title="FINTRAC PEP Requirements for MSBs: Checks and Records | AML Canada",
    desc="FINTRAC PEP requirements for MSBs: when to check for politically exposed persons, what to do at $100,000, the 30-day limits and the records to keep.",
    crumb="PEP requirements for MSBs",
    h1="FINTRAC PEP requirements for MSBs: when to check, what to do and what to record",
    lede="A money services business (MSB) must take reasonable measures to find out whether a client is a politically exposed person (PEP) or the head of an international organization (HIO) when a business relationship starts, during periodic monitoring, when it detects a relevant fact, and for certain transactions of $100,000 or more. A foreign PEP is always high risk. A domestic PEP or HIO is high risk if your risk assessment says so.",
    label="Update · FINTRAC",
    service="compliance-programs.html",
    also=["outsourced-compliance-officer.html"],
    kind="update",
    date="2026-12-29",
    takeaways=["Five of the 12 penalty notices FINTRAC published about MSBs and foreign MSBs between February 2025 and May 2026 cite gaps in PEP and HIO policies.",
               "Foreign PEP status never expires. Domestic PEP and HIO status ends five years after the person leaves office or dies.",
               "For a listed transaction of $100,000 or more, you have 30 days to take reasonable measures to make the determination and, for a foreign PEP or a high-risk domestic PEP or HIO, to complete the required measures, including senior management review.",
               "Family members count too, and so do close associates in the situations FINTRAC lists."],
    sections=[
        ("who", "Who counts as a PEP or HIO?", f"""          <p>FINTRAC's <a href="{PEP_GEN}" rel="noopener">PEP and HIO guidance</a> lists every office covered. The main differences are:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Group</th><th scope="col">Examples of offices</th><th scope="col">How long the status lasts</th></tr></thead>
            <tbody>
              <tr><th scope="row">Foreign PEP</th><td>Head of state or government, member of a legislature, ambassador, president of a state-owned company or bank, in or on behalf of a foreign state</td><td>Forever, including after death</td></tr>
              <tr><th scope="row">Domestic PEP</th><td>Member of Parliament or of a provincial legislature, deputy minister, head of a government agency, mayor of a municipality of any size</td><td>Until five years after leaving office or five years after death</td></tr>
              <tr><th scope="row">HIO</th><td>The primary person leading an international organization set up by governments, an institution of one, or an international sports organization</td><td>Until five years after leaving the position or five years after death</td></tr>
            </tbody>
          </table></div>
          <p>Certain family members are covered: a spouse or common-law partner, including a former one, children, parents, parents-in-law and siblings. Stepchildren who are not legally adopted, nieces and nephews are outside the definition, although FINTRAC says you may want to consider them as close associates. A close associate is someone connected for personal or business reasons, such as a business partner.</p>"""),
        ("when", "When does an MSB have to make a PEP determination?", f"""          <p>FINTRAC's <a href="{PEP_NA}" rel="noopener">guidance for non-account-based sectors</a> covers MSBs and foreign MSBs and sets two kinds of trigger.</p>
          <h3>Business relationship triggers</h3>
          <ul>
            <li>You enter into a business relationship with a person. For an individual client, that is generally <a href="{PEP_BRR}" rel="noopener">the second time within five years</a> that you have to verify their identity.</li>
            <li>You carry out periodic monitoring of that relationship.</li>
            <li>You or your staff detect a fact that gives reasonable grounds to suspect an existing client is a PEP, an HIO, a family member or a close associate.</li>
          </ul>
          <p>FINTRAC does not require a proactive process for detecting facts, but you must act on what you find. A name match alone may not reach reasonable grounds to suspect. FINTRAC suggests comparing other details, such as date of birth and address.</p>
          <p>At the first two triggers, the close associates you look for are those of foreign PEPs. When you detect a fact, and for the transactions below, close associates of domestic PEPs and HIOs count as well.</p>
          <h3>Transaction triggers at $100,000 or more</h3>
          <ul>
            <li>Initiating an international electronic funds transfer (EFT), where you check the person requesting it</li>
            <li>Transferring virtual currency, where you check the requester</li>
            <li>Transporting cash, money orders, traveller's cheques, similar negotiable instruments (except cheques payable to a named person or entity) or virtual currency, where you check the requester</li>
            <li>Final receipt of an international EFT, or receipt of virtual currency, for a beneficiary, where you check the beneficiary</li>
          </ul>
          <p>These triggers can apply to a client's first transaction with you, before any business relationship exists. FINTRAC describes the measures for these transactions as applying when an MSB or foreign MSB provides services to people located in Canada. You do not have to repeat the determination for someone you already identified as a foreign PEP or a family member of one.</p>"""),
        ("measures", "What must you do after a positive determination?", f"""          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Trigger</th><th scope="col">Foreign PEP, family member or close associate</th><th scope="col">Domestic PEP, HIO, family member or close associate</th></tr></thead>
            <tbody>
              <tr><th scope="row">Business relationship</th><td>Take reasonable measures to establish source of wealth, and apply enhanced measures</td><td>The same, if you consider the risk high. Close associates are covered here only when you detect a fact</td></tr>
              <tr><th scope="row">Sending an international EFT or virtual currency, $100,000 or more</th><td>Take reasonable measures to establish source of the funds or virtual currency and source of wealth, plus senior management review</td><td>The same, if you consider the risk high</td></tr>
              <tr><th scope="row">Receiving an international EFT or virtual currency for a beneficiary, $100,000 or more</th><td>Senior management review</td><td>The same, if you consider the risk high</td></tr>
              <tr><th scope="row">Transporting cash or the other listed items, $100,000 or more</th><td>Take reasonable measures to establish source of the funds or virtual currency and source of wealth, plus senior management review</td><td>No measures listed in section 4 of the guidance, but the determination is still required</td></tr>
            </tbody>
          </table></div>
          <p>The table follows section 4 of the <a href="{PEP_NA}" rel="noopener">guidance</a>. Annex 2 of the same page differs on two rows: it also marks source of funds and wealth as required when you receive a transfer for a beneficiary, and its transport row refers to foreign PEPs or HIOs. We suggest taking the fuller measures in both cases or asking FINTRAC in writing.</p>
          <p>Enhanced measures include additional steps to verify identity, enhanced <a href="fintrac-ongoing-monitoring-transaction-monitoring.html">ongoing monitoring</a> and anything else needed to mitigate the risk. Your <a href="fintrac-risk-assessment-msb.html">risk assessment</a> decides the rating of a domestic PEP or HIO.</p>
          <p>Source of funds and source of wealth are different questions. FINTRAC's <a href="{PEP_GLO}" rel="noopener">glossary</a> defines source of funds as how the money for a specific transaction was acquired, and says it is not where the money was transferred from. Source of wealth is the origin of a person's total assets. Asking the client and checking open sources are both acceptable measures. If the answers do not fit and you reach reasonable grounds to suspect money laundering or terrorist financing, you must <a href="how-to-file-str-fintrac.html">file a suspicious transaction report</a>.</p>"""),
        ("deadlines", "How long do you have, and who can review?", """          <p>For a business relationship, you have 30 days after the day it starts, or after the day you detect the fact, to take reasonable measures to establish source of wealth. For a listed transaction, the 30 days run from the day after the transaction. They cover the determination and, after a positive one that calls for further measures, the source of funds and wealth and the review.</p>
          <p>The reviewer must be a member of senior management. FINTRAC describes that as someone who has authority over transaction decisions and is accountable for them, knows the money laundering and terrorist financing risks the business is exposed to, and understands the PEP and HIO obligations.</p>"""),
        ("records", "What PEP records does FINTRAC expect?", f"""          <p>After a positive determination in a business relationship, keep a record of the office or position and the organization, the date of the determination, and the source of wealth if known. Keep it for at least five years after the day it was created.</p>
          <p>For a reviewed transaction of $100,000 or more, add the source of the funds or virtual currency if known, the name of the senior management member who reviewed it and the date of the review. The <a href="{PEP_NA}" rel="noopener">guidance</a> sets retention for these at five years or more from the day of the last business transaction.</p>
          <p>The guidance lists these records for positive determinations. We suggest recording negative ones too, with the date and what you checked.</p>"""),
        ("penalties", "What have FINTRAC penalty notices said about PEP gaps?", f"""          <p>We read the 12 notices on FINTRAC's <a href="{PEP_LIST}" rel="noopener">public list</a> that name an MSB or foreign MSB and were published from 6 February 2025 to 14 May 2026. Five mention PEP and HIO requirements, each time as part of a policies and procedures violation:</p>
          <ul>
            <li><a href="{PEP_IC}" rel="noopener">Commerciale I.C. - Pacific Inc.</a> (published February 2026) had incomplete and missing PEP and HIO requirements in its written policies.</li>
            <li><a href="{PEP_MP}" rel="noopener">MP Technology Services Ltd.</a> (published December 2025), a MoonPay subsidiary, was missing procedures for monitoring and identifying domestic PEPs or HIOs.</li>
            <li><a href="{PEP_JUBA}" rel="noopener">Juba Express Inc.</a> (published December 2025) did not outline the full PEP and HIO requirements in its policies and procedures.</li>
            <li><a href="{PEP_XEL}" rel="noopener">Xeltox Enterprises Ltd.</a> (published October 2025), operating as Cryptomus, had deficiencies in its policies and procedures on PEP, HIO and third party determinations.</li>
            <li><a href="{PEP_CRY}" rel="noopener">Crystal Currency Exchange Inc.</a> (published May 2025) did not adequately address PEPs and HIOs in its policies and procedures.</li>
          </ul>
          <p>Each penalty covered several violations, so no amount can be tied to the PEP gap alone. FINTRAC's list shows that all five businesses have appealed to the Federal Court, as of 29 December 2026.</p>"""),
        ("procedure", "What should your written PEP procedure cover?", """          <p>These are our suggestions, based on the guidance and the notices above:</p>
          <ol>
            <li>Name every group covered and each trigger that applies to your services.</li>
            <li>Say how staff check, such as a client question, a database search or both, and how they clear a name match.</li>
            <li>Set out how you rate a domestic PEP or HIO, and what makes one high risk.</li>
            <li>Name the senior management reviewer and a backup, and track the 30 days from the transaction date.</li>
            <li>Repeat the check at each periodic review and record the date.</li>
            <li>Test a sample of files in your <a href="fintrac-effectiveness-review-checklist.html">two-year effectiveness review</a>.</li>
          </ol>
          <p>Our <a href="msb-onboarding-file-review-checklist.html">KYC checklist for MSBs</a> covers the rest of the client file, and our <a href="compliance-programs.html">compliance program page</a> explains what written policies include.</p>"""),
    ],
    faqs=[("Is a mayor a politically exposed person in Canada?", "Yes. FINTRAC's guidance treats the mayor of a city, town, village or rural or metropolitan municipality as a domestic PEP, regardless of population. The status lasts until five years after the mayor leaves office."),
          ("Does an MSB have to use PEP screening software?", "FINTRAC's PEP guidance does not name any tool as required. It requires reasonable measures, which its glossary says can include asking the client, searching open sources, using information you already hold or consulting commercially available information."),
          ("Can an MSB serve a client who is a PEP?", "The guidance does not prohibit it. It requires you to make the determination, apply the measures that match the person's status and risk, and keep the records."),
          ("Does the $100,000 PEP trigger apply to a one-time client?", "Yes. The transaction triggers do not depend on a business relationship, so a first international transfer of $100,000 or more requires you to take reasonable measures to make a determination within 30 days after the day of the transaction.")],
    sources=[("FINTRAC, Politically exposed persons and heads of international organizations guidance", PEP_GEN),
             ("FINTRAC, PEP and HIO guidance for non-account-based reporting entity sectors", PEP_NA),
             ("FINTRAC, Business relationship requirements", PEP_BRR),
             ("FINTRAC, Guidance glossary", PEP_GLO),
             ("FINTRAC, Public notice of administrative monetary penalties", PEP_LIST),
             ("FINTRAC, Administrative monetary penalty on Commerciale I.C. - Pacific Inc.", PEP_IC),
             ("FINTRAC, Administrative monetary penalty on MP Technology Services Ltd.", PEP_MP),
             ("FINTRAC, Administrative monetary penalty on Juba Express Inc.", PEP_JUBA),
             ("FINTRAC, Administrative monetary penalty on Xeltox Enterprises Ltd.", PEP_XEL),
             ("FINTRAC, Administrative monetary penalty on Crystal Currency Exchange Inc.", PEP_CRY)],
    related=["msb-onboarding-file-review-checklist.html", "fintrac-risk-assessment-msb.html", "fintrac-ongoing-monitoring-transaction-monitoring.html"],
)

# ------------------------------------------------------------------ 2026-12-27 Beneficial ownership discrepancy reporting
# Update post on a duty in force since 1 October 2025. Facts checked 27 December 2026 against SOR/2025-68 (Canada Gazette,
# Part II, 26 March 2025: ss. 13, 14, 23, 24 and Schedule 7), FINTRAC's beneficial ownership guidance (modified 30 July 2026),
# MSB identification guidance, changes page and AMP policy, and Corporations Canada's discrepancy reporting and ISC pages.
# The procedure steps and the provincial-corporation reading are ours and labelled as such.
BOD_GAZ = "https://gazette.gc.ca/rp-pr/p2/2025/2025-03-26/html/sor-dors68-eng.html"
BOD_BOR = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/bor-eng"
BOD_WHEN = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/client/msb-eng"
BOD_CHG = "https://fintrac-canafe.canada.ca/businesses-entreprises/changes-changements-eng"
BOD_POL = "https://fintrac-canafe.canada.ca/pen/compliance-conformite/2-eng"
BOD_CC = "https://ised-isde.canada.ca/site/corporations-canada/en/beneficial-ownership-discrepancy-reporting"
BOD_ISC = "https://ised-isde.canada.ca/site/corporations-canada/en/individuals-significant-control"
BOD_FILE = "https://ised-isde.canada.ca/site/corporations-canada/en/individuals-significant-control/individuals-significant-control-file-your-information"
BOD_FIN = "https://www.canada.ca/en/department-finance/programs/financial-sector-policy/action-minister-finance-national-revenue-combat-financial-crime.html"

POSTS["beneficial-ownership-discrepancy-reporting-msb.html"] = dict(
    checked="27 December 2026",
    title="Beneficial Ownership Discrepancy Reports: MSB Rules | AML Canada",
    desc="MSBs must check high-risk federal corporations against Corporations Canada's database and report material ownership discrepancies within 30 days. How it works.",
    crumb="Ownership discrepancy reports",
    h1="Beneficial ownership discrepancy reports: what MSBs must check and file",
    lede="A money services business (MSB) that rates a federal corporation as high risk must compare the ownership information it collected with Corporations Canada's public database, and report a material discrepancy to Corporations Canada within 30 days. The duty has applied since 1 October 2025 to every reporting entity except title insurers. Reports are filed through a My ISED account, and you must keep the acknowledgement.",
    label="Update · Regulation",
    service="compliance-programs.html",
    also=["outsourced-compliance-officer.html"],
    kind="update",
    date="2026-12-27",
    takeaways=["The check is mandatory for clients incorporated under the Canada Business Corporations Act (CBCA) that you assess as high risk, at the start and during ongoing monitoring.",
               "A material discrepancy goes to Corporations Canada within 30 days after the day you identify it, unless it is resolved in that time.",
               "Spelling errors, minor name or address variations and a service address in place of a home address do not count.",
               "Keep the acknowledgement for five years. Corporations Canada emails it once and it cannot be re-issued."],
    sections=[
        ("rule", "What is a beneficial ownership discrepancy report?", f"""          <p>It is a report telling Corporations Canada that its public record of who controls a federal corporation does not match what you found. <a href="{BOD_GAZ}" rel="noopener">SOR/2025-68</a> added the duty to the Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations (PCMLTFR) as section 138.1, and changed section 138(2) to require the database check.</p>
          <p>Federal corporations file information on their individuals with significant control (ISCs) with Corporations Canada, and part of it is public. You compare that list with the ownership information in your client file: the directors, the people who directly or indirectly own or control at least 25% of the shares, and what you hold on the corporation's ownership, control and structure.</p>
          <p>The rule is more than a year old, and in our view MSBs have a reason to review it now. The <a href="{BOD_FIN}" rel="noopener">Minister of Finance's instruction of 7 December 2026</a> told FINTRAC to focus its supervisory resources on risks in the MSB registry and on identifying non-compliant MSBs and revoking their registrations. Our post on the <a href="fintrac-not-accepting-new-msb-applications.html">pause on new MSB registrations</a> covers that instruction.</p>"""),
        ("when", "When does an MSB have to check the database?", f"""          <p>You must check when both of these are true:</p>
          <ul>
            <li>the client is a corporation incorporated under the CBCA</li>
            <li>your risk assessment puts it at high risk of a money laundering or terrorist financing offence</li>
          </ul>
          <p>FINTRAC's <a href="{BOD_BOR}" rel="noopener">beneficial ownership guidance</a> says to do this when you first identify the high-risk relationship and again during ongoing monitoring. On our reading, a client that moves from medium to high risk needs the check at that point. Corporations Canada describes the duty as covering active corporations, so confirm the client's status in the database too.</p>
          <p>Beneficial ownership duties start when you have to verify an entity's identity. For an MSB, that includes <a href="{BOD_WHEN}" rel="noopener">ongoing service agreements</a> for international electronic funds transfers, remittance or foreign exchange, and service agreements to exchange or transfer virtual currency. Our <a href="msb-onboarding-file-review-checklist.html">MSB onboarding file checklist</a> shows what else belongs in that file.</p>
          <p>The database requirement in section 138(2) names only CBCA corporations. On our reading, a client incorporated under provincial or foreign law is outside the database check and the report, but you still have to obtain its ownership information and take reasonable measures to confirm it.</p>"""),
        ("material", "What counts as a material discrepancy?", f"""          <p>FINTRAC describes it as a significant inconsistency that could affect the identification of the people who own or control a corporation, or conceal them. Section 138.1(3) lists differences that do not count.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">What you find</th><th scope="col">Material discrepancy?</th></tr></thead>
            <tbody>
              <tr><th scope="row">The database lists two ISCs who indirectly and jointly hold at least 25% of the shares, and one of them is missing from your ownership information</th><td>Yes, in FINTRAC's own example</td></tr>
              <tr><th scope="row">A spelling error or minor variation in a name or address, such as "Tina Grey" and "Tina Grey Johnson" for the same person</th><td>No</td></tr>
              <tr><th scope="row">A service address in one source and a residential address in the other</th><td>No</td></tr>
              <tr><th scope="row">Information withheld from the public under a CBCA exception or exemption</th><td>No. FINTRAC's guidance describes a case where the database clearly indicates the exception or exemption</td></tr>
              <tr><th scope="row">The database covers people your beneficial ownership rules do not capture, or the reverse</th><td>No</td></tr>
            </tbody>
          </table></div>
          <p>The last row matters because the two definitions differ. An <a href="{BOD_ISC}" rel="noopener">ISC</a> can be someone with control in fact who owns no shares, while the PCMLTFR asks you for directors and for people at the 25% ownership or control level. We suggest writing down why whenever you treat a mismatch as a difference in definitions.</p>"""),
        ("report", "How do you file the report with Corporations Canada?", f"""          <p>The report goes through Corporations Canada's website, and you need two accounts before you can file. Its <a href="{BOD_CC}" rel="noopener">reporting instructions</a> set out these steps:</p>
          <ol>
            <li>Enrol in the FINTRAC Web Reporting System if you have not already. Its organization management section shows your legal name, reporting entity number, main location number and address, which the report asks for.</li>
            <li>Create a My ISED account.</li>
            <li>Search for the corporation in the federal database, open its page and select "Report an issue" at the bottom.</li>
            <li>Complete the form with your type of reporting entity, a contact person's name and telephone number, the corporation's name and number, the date you identified the discrepancy and a description of it.</li>
            <li>Check your own details before you submit. Inaccurate or incomplete reporting entity information may make the report invalid.</li>
          </ol>
          <p>Corporations Canada emails an acknowledgement to your contact person within 10 business days. The corporation must have an active status in the database for you to file.</p>"""),
        ("deadline", "How does the 30-day deadline work?", f"""          <p>The clock starts the day after you identify the discrepancy. If it is resolved within the 30 days, no report is required. You can also file straight away, and FINTRAC says you do not have to check the database again during that period to see whether the record was corrected.</p>
          <p>After filing, you still have to take reasonable measures to confirm the ownership information in your file. FINTRAC says you may use other reasonable measures to do that. If you cannot confirm it, two things are required:</p>
          <ul>
            <li>reasonable measures to verify the identity of the corporation's chief executive officer, or the person performing that role</li>
            <li>the special measures for high-risk clients, including enhanced <a href="fintrac-ongoing-monitoring-transaction-monitoring.html">ongoing monitoring</a></li>
          </ul>
          <p>The suspicious transaction report is a separate duty with its own test. Our guide to <a href="how-to-file-str-fintrac.html">filing an STR</a> explains when it applies.</p>"""),
        ("penalties", "What are the penalties for missing a report?", f"""          <p>SOR/2025-68 classifies failure to file the report and failure to keep the acknowledgement as minor violations. Those two entries do not cover a failure to consult the database, which falls under section 138(2). Under FINTRAC's <a href="{BOD_POL}" rel="noopener">penalties policy</a> for violations on or after 26 March 2026, a minor violation carries a penalty of $1 to $40,000. The policy's base ranges for a minor violation run from up to $20 for a micro exposure rating to between $5,200 and $12,000 for a very high one, and FINTRAC can then adjust the amount. An earlier policy applies to violations before 26 March 2026.</p>
          <p>FINTRAC's <a href="{BOD_CHG}" rel="noopener">changes page</a> says that in the first year after new obligations come into force it emphasizes engagement, outreach and guidance, to build understanding among new reporting entities. On our reading, an MSB should not rely on that approach for a duty that has applied since 1 October 2025.</p>"""),
        ("procedure", "What should an MSB add to its compliance program?", """          <p>These are our suggestions for building the check into your procedures:</p>
          <ol>
            <li>Record each corporate client's governing law at onboarding, so you can list your CBCA clients.</li>
            <li>Make the database check a required step whenever a CBCA client is rated high risk, and repeat it at each monitoring review.</li>
            <li>Save a dated copy of the ISC information you viewed, with the reviewer's name and conclusion.</li>
            <li>Log the date a discrepancy was identified and the date the 30 days end.</li>
            <li>Set up the My ISED account now and decide who files.</li>
            <li>Send acknowledgements to a shared mailbox and store them with the client file.</li>
            <li>Go back through CBCA clients rated high risk since 1 October 2025 and confirm the check was done.</li>
          </ol>
          <p>Because the trigger is your own rating, the <a href="fintrac-risk-assessment-msb.html">risk assessment</a> should explain why a client is or is not high risk. Our <a href="compliance-programs.html">compliance program page</a> explains what written policies and procedures include.</p>"""),
        ("own", "What if your MSB is a federal corporation?", f"""          <p>Your bank is a reporting entity too, and it runs the same comparison on you if it rates your business as high risk. Most CBCA corporations must <a href="{BOD_FILE}" rel="noopener">file ISC information</a> every year with their annual return and within 15 days of recording a change in their ISC register. Corporations Canada <a href="{BOD_ISC}" rel="noopener">excludes</a> reporting issuers, corporations listed on a designated stock exchange, Crown corporations and their wholly owned subsidiaries from the ISC register requirement. After a share sale or a new investor, we suggest checking that the filing, the register and the details you gave your bank are consistent. Our guide to <a href="fintrac-msb-change-of-ownership.html">MSB ownership changes</a> covers the FINTRAC side.</p>"""),
    ],
    faqs=[("Do we send the discrepancy report to FINTRAC?", "No. It goes to Corporations Canada through its online application. You will need the reporting entity number FINTRAC assigned to you, because a report without it is invalid."),
          ("Can we report a discrepancy on a client that is not high risk?", "Yes. Corporations Canada accepts voluntary reports on CBCA corporations that do not pose a high risk. FINTRAC's guidance gives the same option for low-risk corporations."),
          ("How long do we keep the acknowledgement?", "Five years from the day the record was created. FINTRAC notes that acknowledgements cannot be re-issued, so save the email when it arrives."),
          ("Does the rule apply to virtual currency dealers and foreign MSBs?", "Yes. FINTRAC's beneficial ownership guidance applies to all reporting entities except title insurers. The check applies to clients that are CBCA corporations rated as high risk."),
          ("What if the client says the Corporations Canada record is out of date?", "We suggest asking for evidence, such as the securities register, and asking the client to correct its filing. If the discrepancy is resolved within 30 days after the day you identified it, you do not have to report it. Otherwise, you must report it within those 30 days.")],
    sources=[("Canada Gazette, Part II, SOR/2025-68, amendments to the PCMLTFR and the penalties regulations", BOD_GAZ),
             ("FINTRAC, Beneficial ownership requirements", BOD_BOR),
             ("FINTRAC, When to verify the identity of persons and entities: money services businesses", BOD_WHEN),
             ("FINTRAC, Modernization and upcoming changes impacting reporting entities", BOD_CHG),
             ("FINTRAC, Administrative Monetary Penalties Policy", BOD_POL),
             ("Corporations Canada, Beneficial ownership discrepancy reporting", BOD_CC),
             ("Corporations Canada, Individuals with significant control", BOD_ISC),
             ("Corporations Canada, Individuals with significant control: file your information", BOD_FILE),
             ("Department of Finance, Action by the Minister of Finance and National Revenue to combat financial crime", BOD_FIN)],
    related=["msb-onboarding-file-review-checklist.html", "fintrac-risk-assessment-msb.html", "how-msbs-can-avoid-fintrac-fines.html"],
)

# ------------------------------------------------------------------ 2026-12-25 Proposed Stablecoin Regulations and the RPAA
# Update post. Facts checked 25 December 2026 against the proposed Stablecoin Regulations and their regulatory impact
# analysis statement (Canada Gazette, Part I, 24 October 2026), the Department of Finance stablecoin framework page,
# FINTRAC's changes page, the royal assent texts of Bill C-15 (45-1, ss. 601 to 606) and Bill C-30 (43-2, RPAA s. 20), and
# the RPAR as published in SOR/2023-229 (s. 15). The preparation steps are ours and labelled as such.
SCR_GAZ = "https://gazette.gc.ca/rp-pr/p1/2026/2026-10-24/html/reg1-eng.html"
SCR_FIN = "https://www.canada.ca/en/department-finance/programs/financial-sector-policy/canadas-stablecoin-framework.html"
SCR_FCHG = "https://fintrac-canafe.canada.ca/businesses-entreprises/changes-changements-eng"
SCR_C15 = "https://www.parl.ca/DocumentViewer/en/45-1/bill/C-15/royal-assent"
SCR_C30 = "https://www.parl.ca/DocumentViewer/en/43-2/bill/C-30/royal-assent"
SCR_OIC = "https://orders-in-council.canada.ca/attachment.php?attach=49376&lang=en&pc-number=2026-1165"
SCR_RPAR = "https://gazette.gc.ca/rp-pr/p2/2023/2023-11-22/html/sor-dors229-eng.html"

POSTS["stablecoin-regulations-canada-rpaa-psp.html"] = dict(
    checked="25 December 2026",
    title="Canada's Draft Stablecoin Regulations: RPAA Rules for PSPs | AML Canada",
    desc="Canada's draft Stablecoin Regulations would bring wallets, platforms and processors that handle stablecoin payments under the RPAA, with a fall 2027 target.",
    crumb="Draft Stablecoin Regulations",
    h1="Canada's draft Stablecoin Regulations: what the RPAA changes mean for PSPs",
    lede="Canada's draft Stablecoin Regulations would extend the Retail Payment Activities Act (RPAA) to payment service providers (PSPs) that perform payment functions in certain fiat-backed stablecoins. Unless exempt, those PSPs would have to be registered with the Bank of Canada, manage operational risk and safeguard the stablecoins they hold for end users. The 60-day comment period that opened on 24 October 2026 has now ended, and the government intends the rules to come into force in fall 2027.",
    label="Update · RPAA",
    service="rpaa-registration.html",
    also=["rpaa-compliance-program.html"],
    kind="update",
    date="2026-12-25",
    takeaways=["The draft would make a stablecoin a prescribed unit under the RPAA if its issuer is on the Bank of Canada's list, or is a financial institution under substantially similar law.",
               "The Department of Finance estimates that 30 more PSPs would come into scope, including platforms with custodial wallets, software wallets and crypto payment processors.",
               "PSPs that hold stablecoins for end users would get a new safeguarding option and would have to plan for the issuer's insolvency.",
               "Issuers that are not financial institutions would register with the Bank of Canada under the Stablecoin Act. FINTRAC says issuers will also have to register as money services businesses."],
    sections=[
        ("status", "Are Canada's stablecoin rules in force?", f"""          <p>No. The Stablecoin Act received royal assent in March 2026 and is waiting for an order to bring it into force. The <a href="{SCR_GAZ}" rel="noopener">proposed Stablecoin Regulations</a> appeared in the Canada Gazette, Part I, on 24 October 2026. They would fill in the detail of the Act and amend the Retail Payment Activities Regulations (RPAR) at the same time.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Step</th><th scope="col">Timing</th></tr></thead>
            <tbody>
              <tr><th scope="row">Stablecoin Act receives royal assent</th><td>March 2026</td></tr>
              <tr><th scope="row">Draft regulations published for comment</th><td>24 October 2026, for 60 days</td></tr>
              <tr><th scope="row">Final regulations in the Canada Gazette, Part II</th><td>No date given</td></tr>
              <tr><th scope="row">Bank of Canada consults on its guidelines</th><td>After the final regulations are published and before they take effect</td></tr>
              <tr><th scope="row">Act and regulations come into force</th><td>Intended for fall 2027, by order</td></tr>
            </tbody>
          </table></div>
          <p>Everything below describes the draft, which can still change before the final version.</p>"""),
        ("scope", "Which stablecoins would fall under the RPAA?", f"""          <p>The RPAA covers payment functions for electronic funds transfers in Canadian dollars, a foreign currency or a "unit that meets prescribed criteria". Draft section 1.1 of the RPAR would make a stablecoin that kind of unit. The stablecoin would have to be issued by one of these:</p>
          <ul>
            <li>an issuer on the list the Bank of Canada will keep under the Stablecoin Act</li>
            <li>a financial institution subject to another federal law, or a provincial or foreign law, that is substantially similar to the Stablecoin Act's rules on matters such as yield, redemption, reserves and custodians</li>
          </ul>
          <p>Closed-loop stablecoins are left out. Holders can use these only to buy from a specific merchant or group of merchants, and only those merchants or an affiliate of the issuer can redeem them for fiat currency. The impact statement compares them to a gift card.</p>
          <p>On our reading, a stablecoin whose issuer fits neither group would not be a prescribed unit. A PSP would therefore need to know who issues each stablecoin it supports and check that issuer's status. Bill C-43 would add a separate ban on using stablecoins from refused or prohibited issuers, which we cover in our post on <a href="bill-c-43-rpaa-pcmltfa-changes-psp-msb.html">Bill C-43's RPAA changes</a>.</p>"""),
        ("who", "Which businesses would have to register as PSPs?", f"""          <p>The impact statement published with the draft estimates that 30 PSPs outside the RPAA today would come into scope. It names three kinds of business: crypto-asset trading platforms that provide custodial wallets, software wallets, and crypto payment processors. It puts the average cost at $5,071 a year for each PSP over 10 years.</p>
          <p>More than 2,000 PSPs were already in scope as of July 2026. The statement expects no added cost for those that take up stablecoin payments, because they already meet comparable requirements for fiat.</p>
          <p>Existing exemptions would continue. Prudentially regulated financial institutions stay outside the RPAA. So do payment functions that give effect to securities transactions performed by a business that is regulated, or exempted from regulation, under Canadian securities legislation. On our reading, a platform should assess its trading activity and its payment services separately, because that exemption covers an activity and may not cover the whole business.</p>
          <p>Timing needs attention. The draft gives existing stablecoin issuers a transition period, but we found no similar period for PSPs that would be newly in scope. Section 23 of the RPAA requires a PSP to be registered before it performs any retail payment activity. Our guide on <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a> covers the other tests, and the sixth payment function, which includes <a href="rpaa-digital-wallet-payment-function-in-force.html">maintaining an end user's private key</a>, has been in force <a href="{SCR_OIC}" rel="noopener">since 1 December 2026</a>.</p>"""),
        ("safeguarding", "How would PSPs safeguard stablecoins?", f"""          <p>A PSP holds funds under the RPAA when it holds stablecoins on behalf of an end user or owes the end user those stablecoins. The impact statement says this includes digital wallet providers acting in a custodial role. The thing being safeguarded is the stablecoin itself. The reserve behind it is the issuer's responsibility.</p>
          <p>Section 20 of the <a href="{SCR_C30}" rel="noopener">RPAA</a> sets out three options: a trust account, a prescribed account or manner, or a separate account backed by insurance or a guarantee. Draft section 13.1 of the RPAR would prescribe a manner for stablecoins, with four conditions:</p>
          <ol>
            <li>The stablecoins are held with an entity whose sole purpose is holding end-user funds.</li>
            <li>That entity is a registered holder of the stablecoins on the distributed ledger, or similar technology, where they are recorded.</li>
            <li>The entity and the rights to the funds would not form part of the PSP's assets if the PSP became insolvent.</li>
            <li>A contract between the entity and the PSP ensures the funds do not belong to the PSP.</li>
          </ol>
          <p>The written framework would also have to explain how end users get their funds without delay if the stablecoin's issuer fails, including how the stablecoins would be redeemed in the reference currency. Starting to hold a new stablecoin would join the list of changes in <a href="{SCR_RPAR}" rel="noopener">RPAR section 15</a> that call for a framework review when they could materially affect safeguarding. Our guide to <a href="rpaa-safeguarding-end-user-funds.html">RPAA safeguarding</a> explains the current rules for fiat.</p>"""),
        ("reporting", "What would change in RPAA reports and applications?", f"""          <p>The draft splits fiat and stablecoin activity in the data a PSP gives the Bank of Canada:</p>
          <ul>
            <li>Annual reports would show the average value of end-user funds held in stablecoins, and the number and value of stablecoin transfers, broken down by stablecoin.</li>
            <li>Registration applications would state stablecoin transfer volumes and values, and the stablecoins in which the applicant holds or plans to hold end-user funds.</li>
            <li>The stablecoin's issuer would be added to those a PSP must notify when an incident has a material impact on them. This relies on an RPAA amendment that also needs an order to take effect.</li>
          </ul>
          <p>One change reaches every applicant, including fiat-only PSPs. The information collected for national security review would expand to cover more detail on owners, directors, senior officers and creditors, such as dates of birth and home addresses.</p>"""),
        ("issuers", "What would stablecoin issuers have to do?", f"""          <p>Issuers that are not financial institutions would register with the Bank of Canada under the Stablecoin Act. They would hold reserve assets worth at least as much as the outstanding stablecoins bought by people and businesses based in Canada, measured at the end of each day. They would redeem at par within three business days and charge no more than 1% of the redeemed amount. Paying interest or yield for holding the stablecoin would be prohibited. Penalties would run up to $1,000,000 for a serious violation and $10,000,000 for a very serious one.</p>
          <p>A business already issuing on the day before the Act takes effect would have 30 days to apply for registration and could keep issuing while its application is decided.</p>
          <p>Issuers would also have duties to FINTRAC. FINTRAC's <a href="{SCR_FCHG}" rel="noopener">list of upcoming changes</a> says they will have to register as money services businesses (MSBs) dealing in virtual currency, and the <a href="{SCR_FIN}" rel="noopener">Department of Finance</a> says issuers are subject to Canada's anti-money laundering requirements. See <a href="crypto-registration-canada.html">crypto business registration in Canada</a> for what that involves.</p>"""),
        ("prepare", "What can PSPs and crypto platforms do before fall 2027?", """          <p>The draft does not require any action yet. These are our suggestions for using the time:</p>
          <ol>
            <li>List every stablecoin you support, its issuer, and whether you hold it, send it, or only give users software to do so.</li>
            <li>Match each service to the RPAA's payment functions and note where you rely on the securities exemption.</li>
            <li>If you hold stablecoins for clients, check whose name or wallet they sit in and whether a separate entity could meet the four safeguarding conditions.</li>
            <li>Ask issuers whether they plan to register with the Bank of Canada, and read their redemption terms.</li>
            <li>Test whether your systems can report holdings and transfers by stablecoin and by end users in Canada.</li>
            <li>Watch the Canada Gazette, Part II, for the final text and the Bank of Canada's site for its draft guidelines.</li>
          </ol>"""),
    ],
    faqs=[("When will Canada's Stablecoin Regulations come into force?", "The government intends them to come into force in fall 2027, together with the Stablecoin Act, on a day or days set by order. The draft was published on 24 October 2026 for a 60-day comment period. No date has been given for the final version."),
          ("Would a crypto exchange have to register under the RPAA because it lists stablecoins?", "Listing alone does not settle it. Payment functions that give effect to securities transactions would stay exempt if the business is regulated, or exempted from regulation, under Canadian securities legislation. A platform that provides custodial wallets for stablecoin payments is one of the business types the government expects to bring into scope, so each service needs its own assessment."),
          ("We are already a registered PSP. Would we need a second registration to handle stablecoins?", "The draft does not create a separate PSP registration for stablecoins. A registered PSP must notify the Bank of Canada before it performs a new retail payment activity or makes a significant change, and its safeguarding framework and annual report would need to cover the stablecoins it handles."),
          ("Could a PSP pay interest on stablecoins?", "The prohibition in the draft is aimed at issuers. It would also stop an issuer from entering arrangements with other parties that fund interest or yield for holding its stablecoin. Rewards tied only to using a stablecoin would be allowed."),
          ("Would RPAA registration replace FINTRAC registration for a stablecoin business?", "No. The two are separate. Dealing in virtual currency is a money services business activity that requires FINTRAC registration, while the RPAA covers payment functions and is supervised by the Bank of Canada. Some businesses would need both.")],
    sources=[("Canada Gazette, Part I, Stablecoin Regulations (proposed) and impact analysis, 24 October 2026", SCR_GAZ),
             ("Department of Finance, Canada's Stablecoin Framework", SCR_FIN),
             ("FINTRAC, Modernization and upcoming changes impacting reporting entities", SCR_FCHG),
             ("Parliament of Canada, Bill C-15 (45-1), royal assent text", SCR_C15),
             ("Parliament of Canada, Bill C-30 (43-2), royal assent text, including the RPAA", SCR_C30),
             ("Canada Gazette, Part II, Retail Payment Activities Regulations, SOR/2023-229", SCR_RPAR),
             ("Order in Council P.C. 2026-1165", SCR_OIC)],
    related=["rpaa-digital-wallet-payment-function-in-force.html", "crypto-custody-canada.html", "rpaa-vs-fintrac-msb-registration.html"],
)

# ------------------------------------------------------------------ 2026-12-23 How MSBs can avoid FINTRAC fines (Leede Financial penalty)
# Update post (owner request). Facts checked 23 December 2026 against the Leede Financial Inc. public notice and news release
# of 23 December 2026 and the 12 public notices naming an MSB or foreign MSB that FINTRAC published from 6 February 2025 to
# 14 May 2026. The tally is our own count of the violations listed in those notices. The steps are ours and labelled as such.
AVF_NOTICE = "https://fintrac-canafe.canada.ca/pen/amps/pen-2026-12-23-eng"
AVF_NR = "https://fintrac-canafe.canada.ca/new-neuf/nr/2026-12-23-eng"
AVF_LIST = "https://fintrac-canafe.canada.ca/pen/4-eng"
AVF_POL = "https://fintrac-canafe.canada.ca/pen/compliance-conformite/2-eng"
AVF_OMR = "https://fintrac-canafe.canada.ca/guidance-directives/client-clientele/omr-eng"
AVF_RBA = "https://fintrac-canafe.canada.ca/guidance-directives/compliance-conformite/rba/rba-eng"
AVF_EXAM = "https://fintrac-canafe.canada.ca/guidance-directives/exam-examen/05-2005/4-eng"
AVF_VSD = "https://fintrac-canafe.canada.ca/guidance-directives/exam-examen/vsdonc/1-eng"
AVF_UPD = "https://fintrac-canafe.canada.ca/msb-esm/register-inscrire/respond-eng"
AVF_NECO = "https://fintrac-canafe.canada.ca/pen/amps/pen-2026-05-14-eng"
AVF_ICP = "https://fintrac-canafe.canada.ca/pen/amps/pen-2026-02-05-eng"
AVF_TM = "https://fintrac-canafe.canada.ca/pen/amps/pen-2026-02-05-1-eng"
AVF_MP = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-12-18-eng"
AVF_JUBA = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-12-11-eng"
AVF_GCE = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-12-02-eng"
AVF_XEL = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-10-22-eng"
AVF_KU = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-09-25-eng"
AVF_CRY = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-05-29-eng"
AVF_MAR = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-05-13-eng"
AVF_MSBG = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-02-25-eng"
AVF_CASH = "https://fintrac-canafe.canada.ca/pen/amps/pen-2025-02-06-eng"

POSTS["how-msbs-can-avoid-fintrac-fines.html"] = dict(
    checked="23 December 2026",
    title="How MSBs Can Avoid FINTRAC Fines: 2026 Lessons | AML Canada",
    desc="How MSBs can avoid FINTRAC fines: what the $163,762.50 Leede Financial penalty and 12 recent MSB notices cite most often, and what to check in your files.",
    crumb="How MSBs can avoid fines",
    h1="How MSBs can avoid FINTRAC fines: lessons from Leede Financial and 12 MSB notices",
    lede="MSBs can lower their risk of a FINTRAC fine by keeping policies and risk assessments that match the business, and by reporting suspicious transactions as soon as practicable. Those three areas account for the whole $163,762.50 penalty against Leede Financial Inc., announced on 23 December 2026. They also come up again and again in the 12 notices FINTRAC published about money services businesses (MSBs) between February 2025 and May 2026.",
    label="Update · Penalties",
    service="compliance-programs.html",
    also=["outsourced-compliance-officer.html", "effectiveness-reviews.html"],
    kind="update",
    date="2026-12-23",
    takeaways=["FINTRAC penalized Leede Financial $163,762.50 for unreported suspicious transactions, incomplete policies and an incomplete risk assessment.",
               "In the 12 MSB notices we counted, policies and procedures were cited in 9, risk assessments in 8 and suspicious transaction reports in 5.",
               "About 18% of the monitoring records FINTRAC sampled for 76 Leede clients had deficiencies, and client updates were backlogged.",
               "Some MSBs were penalized for one violation only, such as an outdated registration or documents not sent for an examination."],
    sections=[
        ("leede", "Why did FINTRAC fine Leede Financial?", f"""          <p>FINTRAC imposed a $163,762.50 administrative monetary penalty on Leede Financial Inc., a securities dealer headquartered in Calgary, for three violations found during a compliance examination. The penalty was imposed on 8 December 2026 and published on 23 December 2026. Leede has paid in full and the case is closed, according to the <a href="{AVF_NOTICE}" rel="noopener">public notice</a> and <a href="{AVF_NR}" rel="noopener">news release</a>.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Violation</th><th scope="col">Class</th><th scope="col">What FINTRAC found</th></tr></thead>
            <tbody>
              <tr><th scope="row">Suspicious transactions not reported</th><td>Very serious</td><td>Multiple transactions with indicators such as activity out of line with the client's occupation, an unclear source of funds, and a spouse who was a high-risk client suspected of illegal activity</td></tr>
              <tr><th scope="row">Policies and procedures</th><td>Serious</td><td>Incomplete documents, and ongoing monitoring that did not follow them. About 18% of the records sampled for 76 clients had deficiencies</td></tr>
              <tr><th scope="row">Risk assessment</th><td>Serious</td><td>Geography was not fully evaluated. The assessment missed the risks of some business locations and did not cover where clients were located</td></tr>
            </tbody>
          </table></div>
          <p>Leede is not an MSB, but MSBs also have to report suspicious transactions, keep written policies and procedures, and assess their risks.</p>"""),
        ("tally", "What do FINTRAC fines against MSBs cite most often?", f"""          <p>Policies and procedures come first. We read the 12 notices on <a href="{AVF_LIST}" rel="noopener">FINTRAC's public list</a> that name an MSB or foreign MSB and were published from 6 February 2025 to 14 May 2026, and counted how many cite each type of violation. No MSB notice has been added since then, as of 23 December 2026.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Violation type</th><th scope="col">MSB notices citing it (of 12)</th><th scope="col">Also cited against Leede?</th></tr></thead>
            <tbody>
              <tr><th scope="row">Policies and procedures</th><td>9</td><td>Yes</td></tr>
              <tr><th scope="row">Risk assessment</th><td>8</td><td>Yes</td></tr>
              <tr><th scope="row">Large cash, large virtual currency or electronic funds transfer reports</th><td>6</td><td>No</td></tr>
              <tr><th scope="row">Suspicious transaction reports</th><td>5</td><td>Yes</td></tr>
              <tr><th scope="row">Registration, including changes not notified</th><td>5</td><td>No</td></tr>
              <tr><th scope="row">Ministerial directive on Iran</th><td>3</td><td>No</td></tr>
              <tr><th scope="row">Prescribed records</th><td>3</td><td>No</td></tr>
              <tr><th scope="row">Two-year effectiveness review</th><td>3</td><td>No</td></tr>
              <tr><th scope="row">Training program</th><td>2</td><td>No</td></tr>
              <tr><th scope="row">Documents not provided for an examination</th><td>2</td><td>No</td></tr>
            </tbody>
          </table></div>
          <p>One notice also cited enhanced measures for high-risk clients, and one cited the compliance officer appointment. A notice can cite several types, so the counts add up to more than 12. The penalties ranged from $24,750 to $176,960,190, and seven of the 12 are listed as appealed to the Federal Court.</p>"""),
        ("program", "How do you keep policies and risk assessments off the list?", f"""          <p>Make the documents describe your business, then do what they say. Several notices fault documents that were not tailored to the business or not followed:</p>
          <ul>
            <li><a href="{AVF_NECO}" rel="noopener">Necosmart</a> required a review of 3 to 6 months of a client's activity for enhanced due diligence, but reviewed only one month in practice.</li>
            <li><a href="{AVF_JUBA}" rel="noopener">Juba Express</a> had a written risk assessment that was not tailored to its operations or updated over time.</li>
            <li><a href="{AVF_MP}" rel="noopener">MP Technology Services</a>, a MoonPay subsidiary, had policies that were not tailored to Canadian legislation.</li>
          </ul>
          <p>FINTRAC's <a href="{F_G4}" rel="noopener">compliance program guidance</a> says that if an industry association or governing body gives you generic policies, you must tailor them to your business. Its <a href="{AVF_RBA}" rel="noopener">risk assessment guidance</a> covers both where your business operates and where your clients and their transactions are located. Both were gaps at Leede.</p>
          <p>As a practical check, list every branch, agent and corridor you serve and find each one in your risk assessment. Then pick one procedure, pull ten files and see whether staff followed it. Our guide to an <a href="fintrac-risk-assessment-msb.html">MSB risk assessment</a> goes through the factors.</p>"""),
        ("monitoring", "How do you stop client reviews from falling behind?", f"""          <p>Set a review date for every business relationship and report the overdue ones to a senior officer each month. That is our suggestion. The rule behind it is that you must conduct ongoing monitoring periodically, based on your risk assessment, and FINTRAC <a href="{AVF_OMR}" rel="noopener">expects your procedures to state the frequency</a>.</p>
          <p>Leede had a backlog of client information updates for its low-risk and medium-risk clients. FINTRAC said the backlog impaired Leede's ability to identify, assess and respond to changes in client risk on a timely basis. The deficient records were missing items an MSB can test for in its own files:</p>
          <ul>
            <li>the purpose and intended nature of the business relationship</li>
            <li>updated client information</li>
            <li>an updated risk reassessment</li>
            <li>politically exposed person or head of international organization determinations</li>
          </ul>"""),
        ("str", "How do you avoid missing a suspicious transaction report?", f"""          <p>Connect what you know about related clients, and send every red flag to someone who records a decision. That is our suggestion, based on the notices. At Leede, one indicator was the client's spouse, who was rated high risk. FINTRAC also pointed to the timing, pattern and large value of transactions before and after adverse media about the spouse.</p>
          <p>Declined transactions count too. MP Technology Services gave FINTRAC a list of 261 attempted transactions it had declined because of red flags, and FINTRAC identified 4 that should have been reported. The threshold is reasonable grounds to suspect, for completed and attempted transactions alike.</p>
          <p>Check the deadline in your own procedures. Juba Express's policies allowed 30 days to file after reaching the threshold, while <a href="{F_STR}" rel="noopener">the requirement</a> is as soon as practicable. Our guide on <a href="how-to-file-str-fintrac.html">how to file an STR</a> covers the form and narrative.</p>"""),
        ("small", "Which small misses can lead to a fine on their own?", f"""          <p>Three of the 12 notices rest on a single violation, and none of the three was about a missed suspicious transaction.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">MSB</th><th scope="col">Penalty</th><th scope="col">The single violation</th><th scope="col">What to check</th></tr></thead>
            <tbody>
              <tr><th scope="row"><a href="{AVF_TM}" rel="noopener">TreasureMeta Corporation</a></th><td>$24,750</td><td>Did not update its legal name and address on its registration within 30 days</td><td>Compare your registration with your corporate records, branches, agents and services</td></tr>
              <tr><th scope="row"><a href="{AVF_MSBG}" rel="noopener">MSBG International Holdings</a></th><td>$24,750</td><td>Policies did not set out the steps for submitting reports to FINTRAC</td><td>Confirm each report type you may have to file has a written procedure</td></tr>
              <tr><th scope="row"><a href="{AVF_CASH}" rel="noopener">Cash Shop #27</a></th><td>$33,000</td><td>Did not provide any of the documents FINTRAC requested for an examination</td><td>Assign someone to send FINTRAC every requested document by the date in its notice</td></tr>
            </tbody>
          </table></div>
          <p>Records you are required to keep must be produced <a href="{AVF_EXAM}" rel="noopener">within 30 days of a request</a> by an authorized FINTRAC officer. An examination notice can also set its own date for documents, as it did for Cash Shop #27. The "what to check" column is our suggestion.</p>"""),
        ("checklist", "FINTRAC fines: a checklist for MSBs", f"""          <p>These checks are ours, based on the notices above.</p>
          <ol>
            <li>Match your <a href="{AVF_UPD}" rel="noopener">MSB registration</a> to your current name, address, branches, agents and services.</li>
            <li>Confirm the risk assessment covers every location, client region, product and delivery channel.</li>
            <li>Test ten client files against your own monitoring procedure and record the result.</li>
            <li>List overdue client reviews and set a date to clear them.</li>
            <li>Review declined transactions and closed alerts for suspicious transaction reports that were not filed.</li>
            <li>Test transactions within 24 hours that add up to $10,000 or more under the <a href="fintrac-24-hour-rule.html">24-hour rule</a>.</li>
            <li>Search for transactions to or from Iran and confirm how the ministerial directive was applied.</li>
            <li>Check that your last <a href="fintrac-effectiveness-review-checklist.html">effectiveness review</a> records its scope, period, test results and follow-up.</li>
          </ol>"""),
        ("found", "What should you do if you find a gap?", f"""          <p>Submit any outstanding reports and fix the cause without delay. FINTRAC strongly encourages a written <a href="{AVF_VSD}" rel="noopener">voluntary self-declaration of non-compliance</a>, with a plan and timelines for corrective action. It says it will work with you to resolve the issue if it does not repeat an earlier declaration and you declare it before you are notified of an upcoming assessment. It still decides each case on its circumstances.</p>
          <p>Old findings matter as well. In the <a href="{AVF_CRY}" rel="noopener">Crystal Currency Exchange</a> notice, FINTRAC said it saw no improvement in the compliance program between its 2017 and 2022 examinations. Compliance history is one of the <a href="{AVF_POL}" rel="noopener">factors in setting a penalty</a>. For violations on or after 26 March 2026, the maximum for a single very serious violation is $20 million for an entity and $4 million for an individual, and our guide to <a href="fintrac-penalties-amps.html">FINTRAC penalties</a> explains the process.</p>
          <p>No checklist can guarantee that FINTRAC will not issue a penalty. This post is general information, not legal advice.</p>"""),
    ],
    faqs=[("What is the most common reason MSBs are fined by FINTRAC?", "Incomplete or unapplied compliance policies and procedures. They were cited in 9 of the 12 MSB notices FINTRAC published from 6 February 2025 to 14 May 2026, by our count. Risk assessment violations were cited in 8."),
          ("How much was the Leede Financial FINTRAC penalty?", "$163,762.50, imposed on 8 December 2026 for three violations and published on 23 December 2026. Leede Financial is a securities dealer headquartered in Calgary. It has paid the penalty in full and the case is closed."),
          ("Can FINTRAC fine an MSB for not updating its registration?", "Yes. TreasureMeta Corporation, registered as Cappo FX Inc., was penalized $24,750 for one violation: it did not update its legal name and address within 30 days."),
          ("Does self-declaring to FINTRAC prevent a fine?", "There is no guarantee. FINTRAC says it will work with you to resolve an issue that does not repeat an earlier declaration and that you declare before being notified of an upcoming assessment. It considers the circumstances of each case when deciding what to do.")],
    sources=[("FINTRAC, Administrative monetary penalty on Leede Financial Inc.", AVF_NOTICE),
             ("FINTRAC, News release: FINTRAC imposes an administrative monetary penalty on Leede Financial Inc.", AVF_NR),
             ("FINTRAC, Public notice of administrative monetary penalties", AVF_LIST),
             ("FINTRAC, Notice: 13010431 Canada Inc. (Necosmart)", AVF_NECO),
             ("FINTRAC, Notice: Commerciale I.C. - Pacific Inc.", AVF_ICP),
             ("FINTRAC, Notice: TreasureMeta Corporation", AVF_TM),
             ("FINTRAC, Notice: MP Technology Services Ltd.", AVF_MP),
             ("FINTRAC, Notice: Juba Express Inc.", AVF_JUBA),
             ("FINTRAC, Notice: 2294235 Ontario Inc. (Global Currency Exchange)", AVF_GCE),
             ("FINTRAC, Notice: Xeltox Enterprises Ltd. (Cryptomus)", AVF_XEL),
             ("FINTRAC, Notice: Peken Global Limited (KuCoin)", AVF_KU),
             ("FINTRAC, Notice: Crystal Currency Exchange Inc.", AVF_CRY),
             ("FINTRAC, Notice: Marouf Management Inc.", AVF_MAR),
             ("FINTRAC, Notice: MSBG International Holdings Ltd.", AVF_MSBG),
             ("FINTRAC, Notice: 2147353 Ontario Inc. (Cash Shop #27)", AVF_CASH),
             ("FINTRAC, Compliance program requirements", F_G4),
             ("FINTRAC, Risk assessment guidance", AVF_RBA),
             ("FINTRAC, Ongoing monitoring requirements", AVF_OMR),
             ("FINTRAC, Reporting suspicious transactions to FINTRAC", F_STR),
             ("FINTRAC examinations: what to expect", AVF_EXAM),
             ("FINTRAC, Update or renew your MSB registration", AVF_UPD),
             ("FINTRAC, Voluntary self-declaration of non-compliance", AVF_VSD),
             ("FINTRAC, Administrative Monetary Penalties Policy: violations on or after March 26, 2026", AVF_POL)],
    related=["fintrac-penalties-amps.html", "fintrac-examination-preparation.html", "fintrac-risk-assessment-msb.html"],
)

# ------------------------------------------------------------------ 2026-12-23 FINTRAC penalty: HomeLife Miracle Realty Ltd.
# Update post (scheduled news task). Facts checked 23 December 2026 against the FINTRAC public notice and news release of
# 22 December 2026, the notices for Century 21 Heritage Group Ltd. and Norwich Real Estate Services Inc., FINTRAC's STR
# guidance, real estate and MSB indicators, assessment manual (STR 1, 5 to 7), STR harm guide (former policy), self-declaration
# and reviews and appeals pages. The "what to check" column and the self-check are ours and are labelled as such.
HLM_NOTICE = "https://fintrac-canafe.canada.ca/pen/amps/pen-2026-12-22-eng"
HLM_NR = "https://fintrac-canafe.canada.ca/new-neuf/nr/2026-12-22-eng"
HLM_C21 = "https://fintrac-canafe.canada.ca/pen/amps/pen-2026-02-10-eng"
HLM_NORWICH = "https://fintrac-canafe.canada.ca/pen/amps/pen-2023-10-27-eng"
HLM_RE_IND = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/indicators-indicateurs/real_mltf-eng"
HLM_MSB_IND = "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/indicators-indicateurs/msb_mltf-eng"
HLM_RE = "https://fintrac-canafe.canada.ca/re-ed/real-eng"
HLM_CAM = "https://fintrac-canafe.canada.ca/guidance-directives/exam-examen/cam/cams-eng"
HLM_HARM = "https://fintrac-canafe.canada.ca/pen/guides/str-eng"
HLM_LIST = "https://fintrac-canafe.canada.ca/pen/4-eng"
HLM_POL = "https://fintrac-canafe.canada.ca/pen/compliance-conformite/2-eng"
HLM_VSD = "https://fintrac-canafe.canada.ca/guidance-directives/exam-examen/vsdonc/1-eng"
HLM_APPEAL = "https://fintrac-canafe.canada.ca/raa-rea/1-eng"

POSTS["fintrac-penalty-homelife-miracle-suspicious-transaction-report.html"] = dict(
    checked="23 December 2026",
    title="FINTRAC Penalizes HomeLife Miracle $156,750: STR Lessons | AML Canada",
    desc="FINTRAC penalized HomeLife Miracle Realty $156,750, finding it failed to submit a suspicious transaction report. The appeal, the red flags and MSB lessons.",
    crumb="HomeLife Miracle penalty",
    h1="FINTRAC penalizes HomeLife Miracle Realty $156,750 over an unreported suspicious transaction",
    lede="FINTRAC imposed a $156,750 administrative monetary penalty on HomeLife Miracle Realty Ltd., an Ontario real estate brokerage, for one violation: failing to submit a suspicious transaction report on a home purchase. The brokerage has appealed to the Federal Court. The suspicious transaction rule is the same one that applies to money services businesses (MSBs), and FINTRAC's notice lists the red flags it relied on.",
    label="Update · Penalties",
    service="outsourced-compliance-officer.html",
    also=["compliance-programs.html"],
    kind="update",
    date="2026-12-23",
    takeaways=["The $156,750 penalty is for one very serious violation of section 7 of the Act, tied to one real estate purchase. HomeLife Miracle has appealed.",
               "FINTRAC listed five sets of indicators, including two business accounts funding a residential deposit and media or police links to criminal activity.",
               "Three of the five also appear in FINTRAC's indicators for MSBs.",
               "There is no dollar threshold for a suspicious transaction report. It is due as soon as practicable once you have reasonable grounds to suspect."],
    sections=[
        ("summary", "What did FINTRAC find?", f"""          <p>FINTRAC found that HomeLife Miracle Realty Ltd. did not submit a suspicious transaction report (STR) on a client's real estate purchase when it had reasonable grounds to suspect a money laundering or terrorist financing offence. The <a href="{HLM_NOTICE}" rel="noopener">public notice</a> and <a href="{HLM_NR}" rel="noopener">news release</a> are dated 22 December 2026. The brokerage represented the client, and the violation was found during a compliance examination.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Item</th><th scope="col">What the notice says</th></tr></thead>
            <tbody>
              <tr><th scope="row">Business</th><td>HomeLife Miracle Realty Ltd., a real estate brokerage with locations in Toronto, Brampton, Mississauga, Scarborough and Cambridge, Ontario</td></tr>
              <tr><th scope="row">Penalty</th><td>$156,750, imposed on 16 September 2026</td></tr>
              <tr><th scope="row">Violation</th><td>Failure to submit suspicious transaction reports (Act, section 7)</td></tr>
              <tr><th scope="row">Class</th><td>Very serious</td></tr>
              <tr><th scope="row">Status</th><td>Appealed to the Federal Court</td></tr>
            </tbody>
          </table></div>
          <p>The notice does not give the value of the purchase, the examination period or the steps used to calculate the penalty. These are FINTRAC's findings. The notice says the brokerage has appealed and does not report an outcome.</p>"""),
        ("indicators", "Which red flags did FINTRAC list?", f"""          <p>FINTRAC said "numerous" indicators were present in the purchase and listed five. Three of them also appear in <a href="{HLM_MSB_IND}" rel="noopener">FINTRAC's indicators for MSBs</a>, so an MSB could see similar warning signs in a remittance or currency exchange. The last column is our suggestion.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Indicator in the notice</th><th scope="col">In the MSB indicators?</th><th scope="col">What an MSB can check</th></tr></thead>
            <tbody>
              <tr><th scope="row">Two business accounts funded the deposit on a residential property</th><td>No direct match</td><td>Whether the account paying you belongs to the client, and why a company is paying for something personal</td></tr>
              <tr><th scope="row">Client's identity could not be confirmed, or there were questions about it</th><td>Yes</td><td>Whether the identity questions on file were resolved before the transaction went ahead</td></tr>
              <tr><th scope="row">Persons or entities identified by the media, law enforcement or intelligence agencies as linked to criminal activities</th><td>Yes</td><td>Whether name screening includes news and police releases, and who reviews a match</td></tr>
              <tr><th scope="row">Insufficient explanation for the source of funds, or third parties or legal entities used to obscure ownership</th><td>Yes, as two separate indicators</td><td>Whether the explanation is recorded and fits the client's occupation or business</td></tr>
              <tr><th scope="row">Real estate professionals, lawyers or notaries used, wittingly or unwittingly, to accept false information in a real estate deal or mortgage</th><td>No direct match, though the MSB list has related indicators on gatekeepers such as lawyers</td><td>Whether documents supplied through an intermediary agree with what the client told you</td></tr>
            </tbody>
          </table></div>
          <p>FINTRAC's <a href="{HLM_RE_IND}" rel="noopener">real estate indicators</a> include a related example for agents and developers: a client who buys personal use property through their company when that does not fit the client's ordinary business practice.</p>"""),
        ("threshold", "When do red flags become a reportable transaction?", f"""          <p>You must report once the facts, context and indicators, taken together, give you reasonable grounds to suspect that the transaction is related to money laundering or terrorist financing. FINTRAC's <a href="{F_STR}" rel="noopener">STR guidance</a> describes this as a step above simple suspicion: there is a possibility that an offence has occurred, and you do not have to prove it or verify the facts behind your suspicion.</p>
          <p>The guidance also offers a practical test. Another person with similar knowledge, experience or training should be likely to reach the same conclusion from the same information. In this case FINTRAC concluded that the indicators present gave the brokerage reasonable grounds to suspect.</p>
          <p>No dollar threshold applies, and attempted transactions count. The report is due as soon as practicable after you complete the measures that led you to the threshold. FINTRAC says you must treat it as a priority, and that a longer delay needs a better explanation. Our guide on <a href="how-to-file-str-fintrac.html">how to file an STR</a> covers the form and the narrative.</p>"""),
        ("comparison", "How does this compare with other brokerage penalties?", f"""          <p>In two earlier notices, FINTRAC also penalized a brokerage for a single violation involving one suspicious transaction report that was not submitted. The amounts were similar. The status column follows <a href="{HLM_LIST}" rel="noopener">FINTRAC's public list of penalties</a> on 23 December 2026.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Brokerage</th><th scope="col">Imposed</th><th scope="col">Penalty</th><th scope="col">Status</th></tr></thead>
            <tbody>
              <tr><th scope="row">HomeLife Miracle Realty Ltd. (Ontario)</th><td>16 September 2026</td><td>$156,750</td><td>Appealed</td></tr>
              <tr><th scope="row"><a href="{HLM_C21}" rel="noopener">Century 21 Heritage Group Ltd.</a> (Ontario)</th><td>10 December 2025</td><td>$148,912.50</td><td>Appealed</td></tr>
              <tr><th scope="row"><a href="{HLM_NORWICH}" rel="noopener">Norwich Real Estate Services Inc.</a>, also operating as RE/MAX Kelowna (British Columbia)</th><td>28 August 2023</td><td>$156,750</td><td>Appealed</td></tr>
            </tbody>
          </table></div>
          <p>FINTRAC's <a href="{HLM_HARM}" rel="noopener">harm guide for STR violations</a>, which belongs to the policy for violations before 26 March 2026, gives context for the size of these penalties. It starts at $500,000 per unreported transaction when no earlier report was made about the client, or $250,000 when a similar one was. Each major mitigating factor takes off $75,000 and each minor one $25,000. Compliance history and the non-punitive purpose of penalties are assessed in a separate step. The HomeLife Miracle notice does not say which policy applied or how the figure was reached.</p>
          <p>For violations on or after 26 March 2026, the maximum for a very serious violation by an entity is <a href="{HLM_POL}" rel="noopener">$20 million</a>. Our guides to <a href="fintrac-penalties-amps.html">FINTRAC penalties</a> and <a href="fintrac-penalty-calculation.html">how they are calculated</a> set out both sets of rules.</p>"""),
        ("examination", "How does FINTRAC test for missed reports?", f"""          <p>Examiners look for transactions you did not report as well as those you did. FINTRAC's <a href="{HLM_CAM}" rel="noopener">assessment manual</a> says that if examiners find transactions reflecting money laundering indicators in your client and transaction records, they will look at what you did about them and whether it was reasonable.</p>
          <p>The manual also covers public information such as police news releases and mainstream news. FINTRAC checks whether you take reasonable steps when you find something of interest about a client, and will ask why you did not act on it.</p>
          <p>If your policies came from an industry group or a consultant, FINTRAC verifies that you adapted them to your business, including the monitoring procedures. Our <a href="fintrac-examination-preparation.html">examination preparation guide</a> lists the records to have ready.</p>"""),
        ("checklist", "A self-check for MSBs and other reporting entities", f"""          <p>These steps are our suggestions, based on the notice and FINTRAC's guidance.</p>
          <ul>
            <li>Pull a sample of files where the payer was a company and the purpose was personal, and read the recorded explanation.</li>
            <li>Search your files for unresolved identity questions and confirm that someone reviewed the related transactions.</li>
            <li>Look at files with two or more indicators and no STR. Each should hold a dated note of what was checked, the decision and the reason.</li>
            <li>Confirm that your <a href="compliance-programs.html">compliance program</a> says who receives an internal referral and how quickly it is reviewed.</li>
            <li>Add the indicators in this notice to your next <a href="fintrac-training-requirements.html">training session</a>.</li>
          </ul>
          <p>If you find a report that should have gone to FINTRAC, it still has to be submitted. FINTRAC encourages a written <a href="{HLM_VSD}" rel="noopener">voluntary self-declaration of non-compliance</a> with a plan to submit the outstanding reports. It says it will work with you to resolve an issue that is not a repeat of an earlier declaration, as long as you declare it before you are notified of an upcoming assessment. FINTRAC still considers the circumstances of each case when it decides how to respond.</p>
          <p>A service provider, such as an <a href="outsourced-compliance-officer.html">outsourced compliance officer</a>, can submit reports for you, but the reporting entity stays legally responsible for them. This post is general information, not legal advice.</p>"""),
    ],
    faqs=[("How much was the HomeLife Miracle Realty FINTRAC penalty?", "FINTRAC imposed $156,750 on HomeLife Miracle Realty Ltd. on 16 September 2026 for one violation and published the notice on 22 December 2026. The brokerage has appealed the decision to the Federal Court."),
          ("Can FINTRAC penalize a business for one missed suspicious transaction report?", "Yes. The HomeLife Miracle notice describes one unreported real estate purchase and one violation. Failing to submit a suspicious transaction report is classified as a very serious violation."),
          ("Do real estate agents have to file suspicious transaction reports themselves?", "Yes, the duty applies to both the sales representative and the broker. FINTRAC says most other requirements fall on the broker when a sales representative acts on the broker's behalf. An employee does not need to file a duplicate when the employer is actively reporting, but is expected to report if they believe the employer has not submitted a required report."),
          ("How long does a business have to appeal a FINTRAC penalty?", "You can appeal to the Federal Court within 30 days after the Director's decision is served, or within a longer period the Court allows. A penalty for a minor violation generally cannot be appealed.")],
    sources=[("FINTRAC, Administrative monetary penalty on HomeLife Miracle Realty Ltd.", HLM_NOTICE),
             ("FINTRAC, News release: FINTRAC imposes an administrative monetary penalty on HomeLife Miracle Realty Ltd.", HLM_NR),
             ("FINTRAC, Administrative monetary penalty on Century 21 Heritage Group Ltd.", HLM_C21),
             ("FINTRAC, Administrative monetary penalty imposed on Norwich Real Estate Services Inc.", HLM_NORWICH),
             ("FINTRAC, Public notice of administrative monetary penalties", HLM_LIST),
             ("FINTRAC, Reporting suspicious transactions to FINTRAC", F_STR),
             ("FINTRAC, Money laundering and terrorist financing indicators: real estate", HLM_RE_IND),
             ("FINTRAC, Money laundering and terrorist financing indicators: money services businesses", HLM_MSB_IND),
             ("FINTRAC, Real estate brokers or sales representatives, and real estate developers", HLM_RE),
             ("FINTRAC assessment manual", HLM_CAM),
             ("FINTRAC, Guide on harm done assessment for suspicious transaction reports violations", HLM_HARM),
             ("FINTRAC, Administrative Monetary Penalties Policy: violations on or after March 26, 2026", HLM_POL),
             ("FINTRAC, Voluntary self-declaration of non-compliance", HLM_VSD),
             ("FINTRAC, Reviews and appeals", HLM_APPEAL),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA)],
    related=["how-to-file-str-fintrac.html", "fintrac-penalties-amps.html", "fintrac-penalty-necosmart-virtual-currency-msb.html"],
)

# ------------------------------------------------------------------ 2026-12-17 RPAA annual assessment fees (Bank of Canada Assessment of Fees Regulations)
# Update post (scheduled news task). Facts checked 17 December 2026 against the Bank of Canada fee bulletin and the
# supervisory policy "Fees for payment service providers" (both 16 December 2026; read in the browser pane, the site
# returns 403 to scripts), SOR/2026-255 and SOR/2026-254 with the shared RIAS in Canada Gazette, Part II of
# 16 December 2026, P.C. 2026-1166 (fixes 1 January 2027), the Bank news of 2 December 2026, and Bank of Canada Act
# s. 30.5 as enacted by Bill C-30 (royal assent text on parl.ca; Justice Laws blocked automated access). The $5,000 minimum and the worked examples are our
# arithmetic from the published tables, labelled as such in the text.
FEE_BULLETIN = "https://www.bankofcanada.ca/2026/12/fee-bulletin-regulatory-oversight/"
FEE_POLICY = "https://www.bankofcanada.ca/2026/12/fees-for-payment-service-providers/"
FEE_REGS = "https://gazette.gc.ca/rp-pr/p2/2026/2026-12-16/html/sor-dors255-eng.html"
FEE_RPAR = "https://gazette.gc.ca/rp-pr/p2/2026/2026-12-16/html/sor-dors254-eng.html"
FEE_OIC = "https://orders-in-council.canada.ca/attachment.php?attach=49377&lang=en&pc-number=2026-1166"
FEE_HUB = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/"
FEE_C30 = "https://www.parl.ca/documentviewer/en/45-1/bill/C-30/royal-assent"
FEE_NEWS = "https://www.bankofcanada.ca/2026/12/the-government-of-canada-publishes-orders-in-council-bringing-into-force-amendments-related-to-the-retail-payment-activities-act/"

# ------------------------------------------------------------------ 2026-12-18 Bank of Canada letter on post-quantum cryptography
# Update post. Facts checked 18 December 2026 against the Bank's letter to PSPs of 17 December 2026 and the operational risk
# and incident response guideline (October 2024 PDF), both read in the browser pane (bankofcanada.ca returns 403 to scripts),
# the Cyber Centre guidance of 5 December 2026 (dcterms.issued 2026-12-05), the Cyber Centre roadmap ITSM.40.001 (June 2025)
# and OSFI's letter dated 11 December 2026. "First step" suggestions are ours and are labelled as such in the text.
PQ_LETTER = "https://www.bankofcanada.ca/2026/12/letter-to-industry-preparing-for-threats-to-widely-used-cryptographic-methods/"
PQ_CYBER = "https://cyber.gc.ca/en/guidance/advances-artificial-intelligence-reinforce-need-prepare-future-cryptographic-threats"
PQ_ROADMAP = "https://www.cyber.gc.ca/en/guidance/roadmap-migration-post-quantum-cryptography-government-canada-itsm40001"
PQ_ORIR = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/operational-risk-and-incident-response.pdf"
PQ_OSFI = "https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/osfi-expects-institutions-accelerate-post-quantum-cryptography-pqc-migration"
PQ_ACT = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
PQ_RPAR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"

# ------------------------------------------------------------------ 2026-12-19 CARF becomes law (Bill C-31, Royal Assent 16 December 2026)
# Update post, CARF set page 2 (BRIEF-6, batch 1). Facts checked 19 December 2026 against LEGISinfo for C-31 (45-1), the
# royal assent text on parl.ca (S.C. 2026, c. 33; clause 99 adds Part XXI, ss. 296 to 303 of the ITA), the Library of
# Parliament legislative summary (29 May 2026) and the five CRA CARF pages (page details dated 2026-12-17 and 2026-12-18,
# read in the browser pane; canada.ca blocks scripts). The "what to do now" steps are ours and are labelled as such.
CARF2_LEGISINFO = "https://www.parl.ca/legisinfo/en/bill/45-1/c-31"
CARF2_C31 = "https://www.parl.ca/documentviewer/en/45-1/bill/C-31/royal-assent"
CARF2_LOP = "https://lop.parl.ca/en/researchpublications/legislativesummaries/451c31E"
CARF2_CRA = "https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/crypto-asset-reporting-framework.html"
CARF2_CRA_WHAT = "https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/crypto-asset-reporting-framework/what-is-crypto-asset-reporting-framework.html"
CARF2_CRA_WHO = "https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/crypto-asset-reporting-framework/who-is-affected.html"
CARF2_CRA_INFO = "https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/crypto-asset-reporting-framework/information-shared.html"
CARF2_CRA_FILE = "https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/crypto-asset-reporting-framework/filing-information-returns.html"

POSTS["carf-law-bill-c-31-crypto-platforms.html"] = dict(
    checked="19 December 2026",
    title="CARF Is Now Law: Bill C-31 and Crypto Platforms | AML Canada",
    desc="Bill C-31 received Royal Assent on 16 December 2026 and put crypto-asset reporting (CARF) into the Income Tax Act. Dates and first steps for platforms.",
    crumb="CARF is now law",
    h1="CARF is now law: what Bill C-31 means for crypto platforms",
    lede="The Crypto-Asset Reporting Framework (CARF) became Canadian law when Bill C-31 received Royal Assent on 16 December 2026. Crypto exchanges, brokers, dealers and crypto ATM operators now have tax reporting and due diligence duties for 2027 onward, and the Canada Revenue Agency (CRA) updated its CARF pages the next day.",
    label="Update · CRA",
    service="compliance-programs.html",
    also=["outsourced-compliance-officer.html"],
    kind="update",
    date="2026-12-19",
    takeaways=["Bill C-31, the Budget 2025 Implementation Act, No. 2, received Royal Assent on 16 December 2026. It adds Part XXI to the Income Tax Act.",
               "Part XXI applies from 2027. Users with a relationship as of 31 December 2026 must go through due diligence before 2028.",
               "The first Part XXI return, for 2027, is due 1 May 2028. The CRA expects to publish guidance in early 2027."],
    sections=[
        ("what-changed", "What did Bill C-31 change for crypto platforms?", f"""          <p>Bill C-31 made CARF part of the Income Tax Act (ITA). <a href="{CARF2_LEGISINFO}" rel="noopener">LEGISinfo</a> records that the bill received Royal Assent on 16 December 2026 and became Statutes of Canada 2026, chapter 33. Its short title is the Budget 2025 Implementation Act, No. 2: it implements measures from the budget tabled on 4 November 2025.</p>
          <p>CARF is one of many measures in the bill. In the <a href="{CARF2_C31}" rel="noopener">royal assent text</a>, clause 99(1) adds a new Part XXI, titled Crypto-Asset Reporting Framework, made up of sections 296 to 303. Clause 99(2) applies it to the 2027 and subsequent calendar years.</p>
          <p>Clauses 91 to 97 of the same Act amend Part XIX of the ITA, where Canada's Common Reporting Standard (CRS) rules sit. The CRA says those changes broaden the CRS and limit duplicate reporting between the two frameworks.</p>"""),
        ("cra-update", "What did the CRA publish after Royal Assent?", f"""          <p>The CRA updated its <a href="{CARF2_CRA}" rel="noopener">Crypto-Asset Reporting Framework page</a> on 17 December 2026 to confirm the new duties for reporting crypto-asset service providers (RCASPs), and said it will publish guidance and additional resources in early 2027. Its topic pages on who is affected, what information is shared and filing show dates of 17 and 18 December 2026. The CRA notes that the legislation and its published guidance prevail over these overview pages.</p>"""),
        ("who", "Who has to report under CARF?", f"""          <p>An RCASP is any individual or entity that, as a business, provides a service effectuating exchange transactions for or on behalf of customers, according to the <a href="{CARF2_CRA_WHO}" rel="noopener">CRA's "who is affected" page</a>. The CRA's <a href="{CARF2_CRA_WHAT}" rel="noopener">"What is CARF" page</a> gives crypto-asset exchanges, brokers and dealers, and operators of crypto-asset ATMs as examples, and says the list is not exhaustive.</p>
          <p>Section 297(1) applies the rules to an RCASP that is resident in Canada, organized in Canada with a duty to file tax returns or information returns here, a partnership managed from Canada, or carries on a business in Canada. Sections 297(3) to (7) relieve an RCASP of the Canadian requirements in some cases where it completes equivalent requirements in a partner jurisdiction, for example because it is resident, incorporated or managed there. One of these exceptions, for a substantially similar connection to a partner jurisdiction (section 297(7)), applies only if the RCASP notifies the CRA. The CRA says it does this by filing a Part XXI information return. Our <a href="carf-canada-crypto-asset-reporting-framework.html">CARF Canada guide</a> explains the definitions in more detail.</p>"""),
        ("timeline", "What is the CARF timeline for crypto platforms?", f"""          <p>The first year of activity covered by CARF is 2027, and the first return is due 1 May 2028. The dates below come from Part XXI and the CRA's <a href="{CARF2_CRA_INFO}" rel="noopener">information shared</a> and <a href="{CARF2_CRA_FILE}" rel="noopener">filing</a> pages.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Date</th><th scope="col">What happens</th><th scope="col">Source</th></tr></thead>
            <tbody>
              <tr><th scope="row">16 December 2026</th><td>Bill C-31 receives Royal Assent</td><td>LEGISinfo</td></tr>
              <tr><th scope="row">31 December 2026</th><td>Users with a relationship on this date are "preexisting crypto-asset users"</td><td>ITA s. 296(1)</td></tr>
              <tr><th scope="row">1 January 2027</th><td>Part XXI applies. New users go through due diligence when the relationship is established</td><td>Clause 99(2); ITA s. 299(6)</td></tr>
              <tr><th scope="row">Early 2027</th><td>CRA guidance and additional resources expected</td><td>CRA overview page</td></tr>
              <tr><th scope="row">Before 2028</th><td>Due diligence on preexisting users must be complete</td><td>ITA s. 299(6)</td></tr>
              <tr><th scope="row">1 May 2028</th><td>First Part XXI information return due, for the 2027 calendar year</td><td>CRA filing page</td></tr>
              <tr><th scope="row">End of September 2028</th><td>Scheduled exchange of 2027 records with other jurisdictions</td><td>CRA filing page</td></tr>
              <tr><th scope="row">Each year after</th><td>Return for the previous year due before 2 May</td><td>ITA s. 300(1)</td></tr>
            </tbody>
          </table></div>
          <p>For users who were already customers on 31 December 2026, section 299(6) as enacted says due diligence must be done "before 2028", and the CRA's information page says the same.</p>"""),
        ("duties", "What do RCASPs have to do under Part XXI?", f"""          <p>RCASPs must get a valid self-certification of tax residence from each crypto-asset user, check that it is reasonable against "any documentation collected under AML/KYC procedures" (section 299(2)), and report reportable users each year. Our guide to <a href="carf-self-certification.html">CARF self-certification</a> covers each step.</p>
          <p>Section 298 lists the identity details and per-crypto-asset totals that go in the return, and section 300(2) requires electronic filing. The CRA says returns are XML files sent by Internet file transfer under an RZ program account of the CARF type, as our guide to the <a href="carf-part-xxi-information-return.html">Part XXI information return</a> explains. Section 301 requires records to be kept for at least six years.</p>
          <p>The CRA says late filing costs a minimum of $100 and a maximum of $7,500. Section 303(3) sets a $500 penalty, for each failure, on a user who does not give their TIN when asked.</p>"""),
        ("fintrac", "How does CARF connect to FINTRAC compliance?", f"""          <p>CARF is a tax regime run by the CRA, and it sits alongside your duties under the Proceeds of Crime (Money Laundering) and Terrorist Financing Act. It leans on the same client files: section 299 points to AML/KYC documentation for the reasonableness check, and section 299(5) lets an RCASP rely on AML/KYC information to identify an entity's controlling persons where those procedures are consistent with the 2012 FATF Recommendations.</p>
          <p>For a crypto business registered with FINTRAC as a <a href="crypto-registration-canada.html">virtual currency dealer</a>, the KYC records behind its <a href="large-virtual-currency-transaction-report.html">large virtual currency transaction reports</a> and <a href="fintrac-travel-rule-ministerial-directives.html">travel rule</a> work are the records the CARF reasonableness check draws on. We compare the two sets of duties in <a href="carf-vs-fintrac-crypto-reporting.html">CARF vs FINTRAC</a>.</p>"""),
        ("now", "What should crypto platforms do before 1 January 2027?", f"""          <p>Before 1 January 2027, a crypto platform should confirm whether it is an RCASP and add tax residence self-certification to onboarding. The list below is our suggestion, based on the dates in the Act, and CRA guidance expected in early 2027 may add detail.</p>
          <ul>
            <li>Decide whether your business is an RCASP and which of the four connections in section 297(1) it has to Canada.</li>
            <li>Collect the self-certification from users who join on or after 1 January 2027.</li>
            <li>List users with a relationship as of 31 December 2026 and plan how you will reach them before 2028.</li>
            <li>Plan for the business number and RZ program account you will need before the first return in 2028.</li>
          </ul>
          <p>This post is general information about a new law. Check the CRA guidance due in early 2027 and get tax advice for your own situation.</p>"""),
    ],
    faqs=[("What is Bill C-31?", "Bill C-31 of the 45th Parliament, 1st session, is the Budget 2025 Implementation Act, No. 2. It implements measures from the budget tabled on 4 November 2025, and the Crypto-Asset Reporting Framework is one of its Income Tax Act changes."),
          ("When is the first CARF return due?", "The first Part XXI information return covers 2027 and is due 1 May 2028, according to the CRA. Later returns are due before 2 May of each year, under section 300(1) of the Income Tax Act."),
          ("Do existing customers need a self-certification by 1 January 2027?", "No. Section 299(6) gives RCASPs until before 2028 to complete due diligence on users whose relationship existed as of 31 December 2026. New users from 1 January 2027 are handled when the relationship is established.")],
    sources=[("Parliament of Canada, LEGISinfo: C-31 (45-1), A second Act to implement certain provisions of the budget tabled in Parliament on November 4, 2025", CARF2_LEGISINFO),
             ("Bill C-31, royal assent text (S.C. 2026, c. 33), clause 99: Part XXI of the Income Tax Act", CARF2_C31),
             ("Library of Parliament, Legislative Summary of Bill C-31 (29 May 2026)", CARF2_LOP),
             ("Canada Revenue Agency, Crypto-Asset Reporting Framework (updated 17 December 2026)", CARF2_CRA),
             ("Canada Revenue Agency, What is the Crypto-Asset Reporting Framework", CARF2_CRA_WHAT),
             ("Canada Revenue Agency, CARF: Who is affected", CARF2_CRA_WHO),
             ("Canada Revenue Agency, CARF: What information is shared", CARF2_CRA_INFO),
             ("Canada Revenue Agency, CARF: Filing information returns", CARF2_CRA_FILE)],
    related=["crypto-registration-canada.html", "large-virtual-currency-transaction-report.html", "fintrac-travel-rule-ministerial-directives.html"],
)


POSTS["bank-of-canada-post-quantum-cryptography-psp.html"] = dict(
    checked="18 December 2026",
    title="Bank of Canada Post-Quantum Cryptography Letter | AML Canada",
    desc="The Bank of Canada asked PSPs on 17 December 2026 to prepare for post-quantum cryptography. The five points it listed and how they fit the RPAA.",
    crumb="BoC post-quantum letter",
    h1="Bank of Canada post-quantum cryptography letter: what PSPs should do",
    lede="The Bank of Canada's post-quantum cryptography letter of 17 December 2026 asks payment service providers (PSPs) to prepare for threats to the encryption that protects payment systems, data and communications. The letter ties that work to the operational risk duties PSPs already have under the Retail Payment Activities Act (RPAA) and lists five points they should consider.",
    label="Update · Bank of Canada",
    service="rpaa-compliance-program.html",
    kind="update",
    date="2026-12-18",
    takeaways=["The Bank expects PSPs to know where encryption is used, identify dependencies, prioritize migrations, engage third parties and build cryptographic agility.",
               "The Bank and the Cyber Centre both say current encryption has not been shown to be broken in practice. The concern is the time migration takes and data harvested now for decryption later.",
               "2031 for high-priority systems and 2035 for the rest are Cyber Centre targets. The letter cites them and sets no RPAA deadline of its own.",
               "The work fits requirements PSPs already have: asset identification and classification, protective controls, resources and third-party risk under section 5 of the Retail Payment Activities Regulations."],
    sections=[
        ("letter", "What did the Bank of Canada's post-quantum cryptography letter say?", f"""          <p>The Bank of Canada's <a href="{PQ_LETTER}" rel="noopener">letter to industry of 17 December 2026</a> is addressed to PSPs and concerns their preparedness for emerging threats to the cryptographic methods that protect payment systems, data and communications. It says the Bank expects PSPs to understand where encryption is used across their systems, identify dependencies, prioritize migrations, engage third parties and build cryptographic agility.</p>
          <p>The Bank defines cryptographic agility as the ability to change "algorithms, keys and protocols" as standards evolve. The letter gives no deadline of its own. It links the work to the duty to manage operational risk under the RPAA, then lists five points PSPs should consider, which we go through below.</p>"""),
        ("why-now", "Why is the Bank raising post-quantum cryptography now?", f"""          <p>The Bank points to <a href="{PQ_CYBER}" rel="noopener">guidance the Canadian Centre for Cyber Security (Cyber Centre) published on 5 December 2026</a>. It says advances in frontier artificial intelligence have accelerated research into complex mathematical and cryptographic problems, and that this research could affect the security of some types of cryptography.</p>
          <p>The Cyber Centre also says there is currently no evidence that these advances have broadly compromised modern encryption. The Bank's letter repeats the caveat: the developments do not establish that current encryption has been broken in practice or that there is an immediate, widespread threat. Post-quantum cryptography is designed to withstand a future quantum computer powerful enough to break today's public-key cryptography.</p>
          <p>The Bank gives two reasons to start early. Migration is "a complex architectural effort" that requires significant time and resources, because cryptography runs through hardware, networks and applications. And encrypted data collected today could be decrypted later if technology allows, a practice known as "harvest now, decrypt later".</p>"""),
        ("deadlines", "Are 2031 and 2035 RPAA deadlines for PSPs?", f"""          <p>No. As of 18 December 2026, 2031 and 2035 are Cyber Centre targets, and the Bank's letter presents them that way. The Cyber Centre calls for the Government of Canada and organizations to migrate high-priority systems by 2031 and remaining systems by 2035, accelerating where risks warrant it.</p>
          <p>The Bank asks PSPs to keep monitoring Cyber Centre guidance, including any changes to migration timelines, and adjust their plans. The dates come from the Cyber Centre's <a href="{PQ_ROADMAP}" rel="noopener">roadmap for the Government of Canada (ITSM.40.001)</a> of June 2025, written for federal departments. Its three phases (preparation, identification and transition) still work as a template for a PSP's own plan.</p>"""),
        ("rpaa", "How does post-quantum cryptography fit a PSP's RPAA obligations?", f"""          <p>The letter says that under the RPAA, PSPs must manage operational risks, including risks to the confidentiality and integrity of their systems and information, as set out in the Bank's supervisory guideline <a href="{PQ_ORIR}" rel="noopener">Operational risk and incident response</a>. Section 17(1) of the <a href="{PQ_ACT}" rel="noopener">RPAA</a> requires the framework, and section 5 of the <a href="{PQ_RPAR}" rel="noopener">Retail Payment Activities Regulations</a> (RPAR) sets what it contains.</p>
          <p>The guideline mentions encryption only as a protective control: Appendix C lists encryption in transit and at rest, and full-disk encryption for portable media. It says nothing about post-quantum migration, so the letter is what connects the two. The table maps each of the Bank's five points to the requirement it sits under. The first steps in the last column are our suggestions, not Bank requirements.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Bank's point</th><th scope="col">Related requirement</th><th scope="col">First step (our suggestion)</th></tr></thead>
            <tbody>
              <tr><th scope="row">Inventory of cryptographic assets and dependencies</th><td>RPAR 5(1)(e): identify assets, including systems, data and information, and classify them by sensitivity and criticality</td><td>Add cryptography fields to the asset register you already keep</td></tr>
              <tr><th scope="row">Critical functions and long-lived confidential data</th><td>RPAR 5(1)(e) classification and 5(1)(f) operational risks</td><td>Rank systems by sensitivity and by how long their data must stay confidential</td></tr>
              <tr><th scope="row">Vendor and counterparty readiness</th><td>RPAR 5(3); guideline section 12 on third-party service providers</td><td>Ask each in-scope provider for its post-quantum roadmap</td></tr>
              <tr><th scope="row">Governance proportionate to size and risk</th><td>RPAR 5(1)(c) and (d): resources, roles and responsibilities</td><td>Name an executive owner and set a budget and timeline</td></tr>
              <tr><th scope="row">Migration priorities and interim measures</th><td>RPAR 5(1)(g): protective elements; guideline 5.9 on material changes</td><td>Retire weak algorithms and plan each change before it is made</td></tr>
            </tbody>
          </table></div>
          <p>Our guide to <a href="rpaa-compliance-frameworks.html">RPAA compliance frameworks</a> covers each of these requirements in full.</p>"""),
        ("five-points", "What are the five points the Bank says PSPs should consider?", f"""          <h3>1. A complete inventory of cryptographic assets and dependencies</h3>
          <p>The Bank asks PSPs to consider how complete their inventory is, "including connections with participants, financial institutions, other partners and third-party services". The guideline already treats data in transit and at rest as assets (paragraph 5.12). We suggest listing every place cryptography protects payment data or a connection, such as APIs, certificates, VPNs, key stores, databases and mobile apps. The Cyber Centre roadmap lists fields worth recording for each system, from product version to contract expiry and refresh year.</p>
          <h3>2. Priority for critical functions and long-lived data</h3>
          <p>The Bank names critical functions and information that must stay confidential over extended periods, "including data collected now for decryption later". The roadmap recommends treating systems exposed to harvest now, decrypt later as high priority, especially those protecting information in transit over public networks. A PSP can reuse its sensitivity ratings and add one question: how many years must this data stay secret?</p>
          <h3>3. Readiness of vendors and counterparties</h3>
          <p>The Bank lists the standards vendors' products will support, the timing of updates, and chances to advance testing, interoperability and cryptographic agility. Paragraph 5(3)(a) of the RPAR requires the framework to provide for assessing each third-party service provider at least once a year and before entering into, renewing, extending or substantially amending a contract (guideline paragraph 12.18), and section 87 of the RPAA makes a PSP liable for violations its providers commit in the course of their contract. Engaging or changing a provider may also be a significant change to report to the Bank (guideline paragraph 12.9). These questions fit the <a href="rpaa-outsourcing-risk-management-psp.html">third-party assessment cycle</a> you already run.</p>
          <h3>4. Governance proportionate to the PSP</h3>
          <p>The Bank asks whether governance arrangements, "including executive accountability, resourcing, budgets and implementation timelines", are proportionate to the PSP's size, complexity and risk profile. Guideline paragraph 4.1.2 already counts investment in systems and technology as part of the framework's financial resources. For many PSPs the natural owner is the <a href="rpaa-senior-officer.html">senior officer</a> responsible for the framework, with post-quantum migration added to the risk register.</p>
          <h3>5. Migration priorities and interim measures</h3>
          <p>The last point covers prioritizing migration toward post-quantum algorithms, addressing weaker algorithms where applicable, putting interim risk mitigation in place, and making sure legacy cryptography can be replaced promptly. Where post-quantum options are not yet available, the Cyber Centre says to use the algorithms it recommends at high security levels. Each migration is a change to systems, and guideline paragraph 5.9 expects PSPs to identify the risks of a material change and put mitigations in place before the change is made. Changes also belong in your <a href="rpaa-business-continuity-testing.html">testing program</a>, and a failed change that materially affects end users falls under the <a href="rpaa-incident-reporting.html">incident notification rules</a>.</p>"""),
        ("osfi", "How does this compare with OSFI's letter to banks?", f"""          <p>OSFI's <a href="{PQ_OSFI}" rel="noopener">letter of 11 December 2026</a> tells federally regulated financial institutions to immediately accelerate their transition to post-quantum cryptography, align their roadmaps with Cyber Centre milestones and show accelerated progress, which OSFI will assess through its ongoing supervision. It does not apply to PSPs. In our view, a PSP that relies on a federally regulated bank should expect its bank to ask about post-quantum readiness as part of the bank's own third-party work.</p>"""),
        ("next", "What will the Bank of Canada do next?", f"""          <p>The Bank says it will continue to monitor developments and may provide further information as appropriate. At its <a href="bank-of-canada-psp-supervision-update-november-2026.html">2 November 2026 supervision update</a>, Bank staff said an assessment starts with a request for information asking for evidence of practice, so a dated inventory and an approved plan are worth having on file.</p>
          <p>Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> includes the cyber, IT and continuity framework and the third-party documents where that inventory and plan can sit. The cryptographic engineering itself stays with your technology team and vendors.</p>"""),
    ],
    faqs=[("Does the Bank of Canada require PSPs to use post-quantum cryptography?", "The 17 December 2026 letter names no algorithm and sets no deadline. It says the Bank expects PSPs to understand where encryption is used, identify dependencies, prioritize migrations, engage third parties and build cryptographic agility, as part of managing operational risk under the RPAA."),
          ("Has current encryption been broken?", "No. The Cyber Centre says there is currently no evidence that AI advances have broadly compromised modern encryption, and the Bank says the developments do not establish that current encryption has been broken in practice or that there is an immediate, widespread threat."),
          ("What does harvest now, decrypt later mean?", "An attacker collects encrypted data today and stores it until technology exists to decrypt it. Data that must stay confidential for years is exposed even if no one can read it yet, which is why the Bank asks PSPs to prioritize it."),
          ("What is a cryptographic inventory?", "A list of where cryptography is used across your systems, connections and third-party services. The Cyber Centre roadmap suggests recording the vendor and product version, current configuration, dependencies, contract dates, refresh year and a responsible contact for each system."),
          ("What is cryptographic agility?", "The ability to change algorithms, keys and protocols as standards evolve. The Bank lists it among its expectations, and the Cyber Centre asks equipment makers to build products whose algorithms can be swapped through updates.")],
    sources=[("Bank of Canada, Letter to industry: Preparing for threats to widely used cryptographic methods (17 December 2026)", PQ_LETTER),
             ("Canadian Centre for Cyber Security, Advances in artificial intelligence reinforce the need to prepare for future cryptographic threats (5 December 2026)", PQ_CYBER),
             ("Canadian Centre for Cyber Security, Roadmap for the migration to post-quantum cryptography for the Government of Canada (ITSM.40.001, June 2025)", PQ_ROADMAP),
             ("Bank of Canada, Operational risk and incident response (supervisory guideline, October 2024)", PQ_ORIR),
             ("OSFI, OSFI expects institutions to accelerate post-quantum cryptography (PQC) migration (11 December 2026)", PQ_OSFI),
             ("Retail Payment Activities Act", PQ_ACT),
             ("Retail Payment Activities Regulations", PQ_RPAR)],
    related=["rpaa-compliance-frameworks.html", "rpaa-outsourcing-risk-management-psp.html", "rpaa-senior-officer.html"],
)


POSTS["rpaa-assessment-fees-2027-psp.html"] = dict(
    checked="17 December 2026",
    title="RPAA Assessment Fees 2027: What PSPs Will Pay | AML Canada",
    desc="From 2027, registered PSPs pay Bank of Canada assessment fees set by payment volume and value. See the fee tables, residual tiers and the 2027 billing dates.",
    crumb="RPAA assessment fees 2027",
    h1="RPAA assessment fees from 2027: what registered PSPs will pay",
    lede="Registered payment service providers (PSPs) will pay an annual Bank of Canada assessment fee from 2027, set mainly by how many electronic funds transfers they handle and what those transfers are worth. The Bank published the fee tables and its billing policy on 16 December 2026, the same day the Bank of Canada Assessment of Fees Regulations appeared in the Canada Gazette, Part II.",
    label="Update · RPAA",
    service="rpaa-compliance-program.html",
    also=["rpaa-registration.html"],
    kind="update",
    date="2026-12-17",
    takeaways=["The annual fee has a volume-based amount and a value-based amount, each from $2,500 to $175,000, plus a residual share for PSPs whose two amounts add up to $50,000 or more.",
               "The Bank uses the payment volume and value metrics from your RPAA annual report. PSPs registered on or before 30 March 2027 get their first interim invoice in spring 2027, based on the 2026 annual report.",
               "Invoices are payable within 30 days. From day 31, interest runs at an annual rate of 2% plus the prescribed rate under the Income Tax Act. A Bank request for fee information must be answered within 15 days.",
               "The one-time registration application fee rises from $2,500 to $2,600 on 1 January 2027."],
    sections=[
        ("what-changed", "What did the Bank of Canada publish on 16 December 2026?", f"""          <p>Four documents came out on 16 December 2026. The <a href="{FEE_REGS}" rel="noopener">Bank of Canada Assessment of Fees Regulations</a> (SOR/2026-255) set the formula. A companion set of <a href="{FEE_RPAR}" rel="noopener">amendments to the Retail Payment Activities Regulations</a> (SOR/2026-254) makes a failure to comply with a Bank request for fee information a violation. The Bank also published its <a href="{FEE_BULLETIN}" rel="noopener">fee bulletin</a> with the amounts in effect from 1 January 2027 and a supervisory policy, <a href="{FEE_POLICY}" rel="noopener">Fees for payment service providers</a>, which explains billing and payment.</p>
          <p><a href="{FEE_OIC}" rel="noopener">Order in Council P.C. 2026-1166</a> brings the related sections of the Spring Economic Update 2026 Implementation Act into force on 1 January 2027, and the Bank's <a href="{FEE_NEWS}" rel="noopener">2 December 2026 announcement</a> says the annual assessment fee provisions start that day. Until now the Bank has covered its supervision costs, which the regulatory impact analysis estimates at about $46 million a year, from its own revenue and registration fees. The analysis says registered PSPs will collectively pay that cost from 2027. Our <a href="rpaa-digital-wallet-payment-function-in-force.html">3 December 2026 update</a> reported the orders before the regulations were published.</p>"""),
        ("base-fee", "How is the base assessment calculated?", f"""          <p>Every registered PSP pays two base amounts. One depends on the number of electronic funds transfers (EFTs) for which it performed a retail payment activity during the calendar year. The other depends on the total dollar value of those EFTs. The Bank's fee bulletin lists these amounts for 2027:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Annual EFT volume</th><th scope="col">Volume-based amount</th><th scope="col">Annual EFT value</th><th scope="col">Value-based amount</th></tr></thead>
            <tbody>
              <tr><th scope="row">Less than 500,000</th><td>$2,500</td><td>Less than $50 million</td><td>$2,500</td></tr>
              <tr><th scope="row">500,000 to less than 10 million</th><td>$25,000</td><td>$50 million to less than $500 million</td><td>$25,000</td></tr>
              <tr><th scope="row">10 million to less than 100 million</th><td>$50,000</td><td>$500 million to less than $5 billion</td><td>$50,000</td></tr>
              <tr><th scope="row">100 million to less than 1 billion</th><td>$100,000</td><td>$5 billion to less than $10 billion</td><td>$100,000</td></tr>
              <tr><th scope="row">1 billion or more</th><td>$175,000</td><td>$10 billion or more</td><td>$175,000</td></tr>
            </tbody>
          </table></div>
          <p>Because both amounts always apply, our reading of the tables is that the smallest PSP pays $5,000 a year ($2,500 plus $2,500). The regulatory impact analysis expects about 92% of PSPs to pay the minimum fee. Amounts and thresholds are adjusted each year for inflation using the September consumer price index (all items, not seasonally adjusted) and rounded to the nearest $100, so the bands can move. The 2027 amounts match the amounts in the regulations.</p>
          <p>The volume and value figures come from the monthly metrics in your <a href="rpaa-annual-report.html">RPAA annual report</a>. The regulations point to different report lines for PSPs with and without a place of business in Canada. If the figures are wrong or missing, the Bank may use other information, including earlier annual reports. Our guide to <a href="rpaa-annual-report-section-4-metrics.html">the annual report's section 4 metrics</a> explains how those counts are built.</p>"""),
        ("residual", "Who pays the residual assessment?", f"""          <p>The base amounts cover part of the Bank's costs. The rest is shared among the larger PSPs according to the sum of their two base amounts:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Tier</th><th scope="col">Total base amount</th><th scope="col">Share of remaining costs</th></tr></thead>
            <tbody>
              <tr><th scope="row">Tier 1</th><td>$175,000 or more</td><td>55%, shared equally among tier 1 PSPs</td></tr>
              <tr><th scope="row">Tier 2</th><td>$50,000 to less than $175,000</td><td>45%, shared equally among tier 2 PSPs</td></tr>
              <tr><th scope="row">Tier 3</th><td>Less than $50,000</td><td>None</td></tr>
            </tbody>
          </table></div>
          <p>The Bank says a PSP can work out its base amount and whether a residual is likely, but the exact residual depends on overall supervision costs and how many PSPs sit in each tier. The analysis expects about 94% of PSPs to pay no residual, and the largest PSPs to pay about 100 times what the smallest pay. No cap on fees was adopted.</p>
          <p>Two examples from our own arithmetic show where the line falls. A PSP with 300,000 EFTs worth $40 million in a year pays $2,500 plus $2,500, a total of $5,000, and sits in tier 3. A PSP with 2 million EFTs worth $80 million pays $25,000 plus $25,000. Its total of $50,000 reaches the tier 2 threshold, so it also pays a residual share that it cannot calculate in advance.</p>"""),
        ("billing", "When will the first invoices arrive?", f"""          <p>Under the Bank's <a href="{FEE_POLICY}" rel="noopener">fees policy</a>, a PSP may receive an interim and a final assessment each year, or only a final one, depending on when it registered. An interim assessment is part of the final fee, invoiced early, so it does not add to the total you pay.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Registered</th><th scope="col">Interim assessment</th><th scope="col">Final assessment for 2027</th></tr></thead>
            <tbody>
              <tr><th scope="row">On or before 30 March 2027</th><td>Spring 2027, using the 2026 annual report</td><td>Spring 2028, using the 2027 annual report</td></tr>
              <tr><th scope="row">31 March to 30 September 2027</th><td>Autumn 2027, using registration information</td><td>Spring 2028, using the 2027 annual report</td></tr>
              <tr><th scope="row">1 October to 31 December 2027</th><td>None</td><td>Spring 2028 only</td></tr>
            </tbody>
          </table></div>
          <p>Invoices appear in PSP Connect, and our <a href="psp-connect-guide.html">PSP Connect guide</a> covers the portal. Payment is due within 30 days of the invoice date. The Bank accepts credit card payments of up to $5,000, as well as EFT and wire transfer. For EFT and wire payments, send the PSP name and invoice number to the Bank's accounts receivable address. From the 31st day, interest is calculated daily at an annual rate of 2% plus the prescribed rate under the Income Tax Act.</p>"""),
        ("enforcement", "What happens if a PSP does not pay or does not respond?", f"""          <p>The fees policy says an invoiced amount is final and binding, is a debt to the Bank and may be recovered in court. The regulatory impact analysis adds that the Retail Payment Activities Regulations list non-payment of assessment fees as grounds for a notice of intent to revoke registration under section 52 of the Act.</p>
          <p>The Bank can also ask in writing for information it needs to set your fee. Subsection 30.5(2) of the Bank of Canada Act, added by <a href="{FEE_C30}" rel="noopener">Bill C-30</a>, says the PSP must comply, and the new regulations set the deadline at 15 days. <a href="{FEE_RPAR}" rel="noopener">SOR/2026-254</a> makes a contravention of subsection 30.5(2) a violation and classifies it as serious. The regulatory impact analysis says the Bank may use its enforcement tools under the RPAA where a PSP does not comply. Two or more serious violations of the same provision in one notice of violation count as a single very serious violation. If you think the data behind your assessment is wrong, the Bank asks you to tell it with supporting information, and the invoice stays payable by its due date during the review.</p>"""),
        ("what-to-do", "What should registered PSPs do now?", f"""          <ol>
            <li>Pull your 2026 EFT volume and value from the data you are preparing for the annual report due by 31 March 2027, and place yourself in each base table.</li>
            <li>Budget for at least the base amounts for 2027. If your total base amount is $50,000 or more, add a margin for the residual share. The spring 2027 interim invoice is a portion of the 2027 fee, and the balance is invoiced in spring 2028.</li>
            <li>Check the volume and value figures before you file, because they now set your fee. Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> service includes the annual report.</li>
            <li>Make sure the people who watch PSP Connect can approve and pay an invoice within 30 days, and can answer a Bank information request within 15 days.</li>
            <li>If you plan to apply for registration, the application fee is $2,600 from 1 January 2027. Our <a href="rpaa-registration-guide.html">RPAA registration guide</a> covers the steps.</li>
          </ol>"""),
    ],
    faqs=[("How much is the minimum RPAA annual assessment fee?", "The lowest volume-based amount and the lowest value-based amount are each $2,500 in 2027, so by our reading the smallest registered PSP pays $5,000 a year. The regulatory impact analysis expects about 92% of PSPs to pay the minimum fee."),
          ("When do PSPs start paying RPAA assessment fees?", "The fee regulations take effect on 1 January 2027. PSPs registered on or before 30 March 2027 get an interim assessment in spring 2027 based on their 2026 annual report, and a final assessment in spring 2028 based on their 2027 annual report."),
          ("Can I calculate my exact fee in advance?", "You can work out your volume-based and value-based amounts from your own figures. If those add up to less than $50,000, that is your whole fee. If they reach $50,000 or more, you also pay a residual share that depends on the Bank's costs and the number of PSPs in your tier."),
          ("Did the RPAA registration application fee change?", "Yes. The Bank's fee bulletin shows the one-time, non-refundable application fee rising from $2,500 to $2,600 on 1 January 2027. It is exempt from GST/HST and is paid by credit card in PSP Connect."),
          ("What if the Bank asks for information about my fee?", "You must provide it within 15 days. The Bank of Canada Act requires you to comply, and the amended Retail Payment Activities Regulations classify a failure to comply as a serious violation.")],
    sources=[("Bank of Canada, Fee bulletin: Regulatory oversight (16 December 2026)", FEE_BULLETIN),
             ("Bank of Canada, Fees for payment service providers (supervisory policy, 16 December 2026)", FEE_POLICY),
             ("Canada Gazette, Part II, Bank of Canada Assessment of Fees Regulations, SOR/2026-255, with regulatory impact analysis statement", FEE_REGS),
             ("Canada Gazette, Part II, Regulations Amending the Retail Payment Activities Regulations, SOR/2026-254", FEE_RPAR),
             ("Order in Council P.C. 2026-1166 (fixes 1 January 2027)", FEE_OIC),
             ("Bank of Canada, Orders in Council bringing into force amendments related to the RPAA (2 December 2026)", FEE_NEWS),
             ("Parliament of Canada, Bill C-30 (Spring Economic Update 2026 Implementation Act), royal assent text, Bank of Canada Act s. 30.5", FEE_C30),
             ("Bank of Canada, Retail payments supervision", FEE_HUB),
             ("Retail Payment Activities Act", "https://laws-lois.justice.gc.ca/eng/acts/r-7.36/FullText.html")],
    related=["rpaa-annual-report.html", "rpaa-annual-report-section-4-metrics.html", "rpaa-registration-guide.html"],
)

# ------------------------------------------------------------------ 2026-12-15 CDB complaint handling and data sharing drafts
# Update post (scheduled news task). Facts checked 15 December 2026 against the Bank of Canada regulatory news of
# 14 December 2026, the consultation page (last updated 14 December 2026) and the two draft guidelines dated December 2026
# (complaint handling, 9 pages; data sharing, 8 pages). CDBA section numbers are as cited in those drafts; Justice Laws
# refused automated access on 15 December 2026. Accreditation pathway for PSPs from the October 2026 participating entity draft.
CD2_NEWS = "https://www.bankofcanada.ca/2026/12/bank-of-canada-launches-consultation-on-guidelines-related-to-complaint-handling-procedures-and-data-sharing-for-consumer-driven-banking/"
CD2_CONSULT = "https://www.bankofcanada.ca/regulatory-oversight/consumer-driven-banking/consultation-on-draft-supervisory-guidelines-for-consumer-driven-banking-supervision/"
CD2_COMPLAINTS = "https://www.bankofcanada.ca/wp-content/uploads/2026/12/Requirements-for-complaint-handling-procedures-under-the-Consumer-Driven-Banking-Act.pdf"
CD2_DATA = "https://www.bankofcanada.ca/wp-content/uploads/2026/12/Data-sharing-under-the-Consumer-driven-Banking-Act.pdf"
CD2_PE = "https://www.bankofcanada.ca/wp-content/uploads/2026/10/Participating-entity-accreditation-application-requirements-under-the-Consumer-Driven-Banking-Act.pdf"
CD2_DESIG = "https://gazette.gc.ca/rp-pr/p1/2026/2026-11-21/html/notice-avis-eng.html"
CD2_REGS = "https://gazette.gc.ca/rp-pr/p1/2026/2026-06-27/html/reg3-eng.html"
CD2_ACT = "https://laws-lois.justice.gc.ca/eng/acts/C-36.78/FullText.html"

# ------------------------------------------------------------------ 2026-12-16 FINTRAC AMP policy, compliance agreements and orders
# Update post. Facts checked 16 December 2026 against FINTRAC's three new pages (Date Modified 2026-12-16), the former policy
# (renamed, 2026-12-16), the transition notice (pen/3-eng, 2026-05-06), the changes page #border (2026-12-14), LEGISinfo for
# Bill C-12, and the PCMLTFA and AMP Regulations as consolidated in Justice Canada's laws-lois XML (current to 29 November 2026;
# laws-lois.justice.gc.ca refused automated access). Sections are cited by number and link to the Justice Laws full text.
FAP_POL = "https://fintrac-canafe.canada.ca/pen/compliance-conformite/2-eng"
FAP_CA = "https://fintrac-canafe.canada.ca/pen/compliance-conformite/1-eng"
FAP_CO = "https://fintrac-canafe.canada.ca/pen/compliance-conformite/3-eng"
FAP_OLD = "https://fintrac-canafe.canada.ca/pen/2-eng"
FAP_TRANS = F_AMP_NEW
FAP_CHG = F_CHANGES + "#border"
FAP_ENF = "https://fintrac-canafe.canada.ca/pen/1-eng"
FAP_C12 = "https://www.parl.ca/legisinfo/en/bill/45-1/c-12"
FAP_ACT = L_PCMLTFA
FAP_REGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-292/FullText.html"

POSTS["fintrac-amp-policy-2026.html"] = dict(
    checked="16 December 2026",
    title="FINTRAC Publishes New AMP Policy: What Changed | AML Canada",
    desc="FINTRAC published its new AMP policy and compliance agreement and order pages on 16 December 2026. What changed under S.C. 2026, c. 4 and what to do now.",
    crumb="FINTRAC AMP policy, December 2026",
    h1="FINTRAC publishes its new AMP policy for violations on or after 26 March 2026",
    lede="FINTRAC published its new AMP policy on 16 December 2026, with separate pages on compliance agreements and compliance orders, for violations on or after 26 March 2026. The policy sets penalties in four steps under the higher maximums of S.C. 2026, c. 4. Violations that occurred entirely before 26 March 2026 stay under the former policy.",
    label="Update · FINTRAC",
    service="outsourced-compliance-officer.html",
    also=["effectiveness-reviews.html"],
    kind="update",
    date="2026-12-16",
    takeaways=["FINTRAC's new AMP policy, compliance agreements page and compliance orders page apply to violations on or after 26 March 2026. The former policy covers violations that occurred entirely before that date.",
               "Under S.C. 2026, c. 4, the maximum penalty per violation is $4 million for a person and $20 million for an entity, and a cap now applies to all violations on one notice.",
               "A compliance agreement now follows every prescribed violation, and refusing or breaching one leads to a published compliance order.",
               "As of 16 December 2026, the harm assessment guides that feed Step 1 of the new method are still in development."],
    sections=[
        ("published", "What did FINTRAC publish on 16 December 2026?", f"""          <p>On 16 December 2026 FINTRAC published three pages for violations on or after 26 March 2026 and renamed its former policy to cover violations before that date.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">FINTRAC page</th><th scope="col">What it covers</th><th scope="col">Applies to</th></tr></thead>
            <tbody>
              <tr><th scope="row"><a href="{FAP_POL}" rel="noopener">Administrative Monetary Penalties Policy: violations on or after March 26, 2026</a></th><td>Four-step method, multiple violations, maximums, notice of violation</td><td>Violations on or after 26 March 2026</td></tr>
              <tr><th scope="row"><a href="{FAP_CA}" rel="noopener">Compliance agreements</a></th><td>When one is required, the six-month deadline, content, extensions, failure to comply</td><td>Prescribed violations on or after 26 March 2026</td></tr>
              <tr><th scope="row"><a href="{FAP_CO}" rel="noopener">Compliance orders</a></th><td>When one is issued, content, publication duties, penalties for breach</td><td>Prescribed violations on or after 26 March 2026</td></tr>
              <tr><th scope="row"><a href="{FAP_OLD}" rel="noopener">Administrative Monetary Penalties Policy: violations before March 26, 2026</a></th><td>Former two-step harm done method and amounts</td><td>Violations that occurred entirely before 26 March 2026</td></tr>
            </tbody>
          </table></div>
          <p>FINTRAC's <a href="{FAP_TRANS}" rel="noopener">transition notice</a> keeps the former policy and amounts only for violations that occurred "entirely" before 26 March 2026, and FINTRAC will scope examination review periods so that each falls entirely within one framework. Under sections 122 and 123 of S.C. 2026, c. 4, the former Part 4.1 of the Act continues to apply to violations alleged to have been committed before the commencement day, and the new Part 4.1 applies to violations alleged to have been committed on or after it. The word “entirely” is FINTRAC's policy wording, not the statute's.</p>"""),
        ("law", "What changed under S.C. 2026, c. 4?", f"""          <p>The <a href="{FAP_C12}" rel="noopener">Strengthening Canada's Immigration System and Borders Act</a> (Bill C-12) received Royal Assent on 26 March 2026 as S.C. 2026, c. 4. It amended the <a href="{FAP_ACT}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Act</a> and the <a href="{FAP_REGS}" rel="noopener">AMP Regulations</a>. FINTRAC's <a href="{FAP_CHG}" rel="noopener">changes page</a> lists five components:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Component</th><th scope="col">In force</th><th scope="col">What changes</th></tr></thead>
            <tbody>
              <tr><th scope="row">New administrative monetary penalties framework</th><td>26 March 2026, and in accordance with the transitional provisions</td><td>Higher maximum penalties; ability to pay added to the penalty criteria; compliance agreements whenever a penalty is imposed; compliance orders as a new tool; contravening an order becomes a violation; certain compliance program violations move from serious to very serious</td></tr>
              <tr><th scope="row">Compliance program and knowing your client</th><td>26 March 2026</td><td>Programs must be reasonably designed, risk-based and effective; clearer anonymous accounts prohibition; new definition of anonymous client</td></tr>
              <tr><th scope="row">Universal enrolment</th><td>With regulations to be published in the Canada Gazette, Part II</td><td>Businesses subject to the Act, other than those already required to register, must enrol with FINTRAC</td></tr>
              <tr><th scope="row">Commissioner of Canada Elections</th><td>26 March 2026</td><td>FINTRAC can provide financial intelligence disclosures to the Commissioner</td></tr>
              <tr><th scope="row">Financial Institutions Supervisory Committee</th><td>26 March 2026</td><td>FINTRAC's Director and CEO joins, and FINTRAC can exchange supervisory information on federally regulated financial institutions with other members</td></tr>
            </tbody>
          </table></div>
          <p>The new requirement that a compliance program be reasonably designed, risk-based and effective is s. 9.6(1.1) of the Act. In the schedule to the AMP Regulations, contraventions of PCMLTFR s. 156(1)(a) to (f), (2), (3) and (4) moved from serious to very serious, and a contravention of s. 9.6(1.1) is classed as very serious.</p>"""),
        ("old-vs-new", "Old and new AMP policy at a glance", f"""          <p>Our summary of FINTRAC's two policies and the law before and after S.C. 2026, c. 4:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Item</th><th scope="col">Violations entirely before 26 March 2026</th><th scope="col">Violations on or after 26 March 2026</th></tr></thead>
            <tbody>
              <tr><th scope="row">Maximum, minor violation</th><td>$1,000</td><td>$40,000 (AMP Regulations s. 5)</td></tr>
              <tr><th scope="row">Maximum, serious violation</th><td>$100,000</td><td>$4 million (AMP Regulations s. 5)</td></tr>
              <tr><th scope="row">Maximum, very serious violation</th><td>$100,000 for a person, $500,000 for an entity</td><td>$4 million for a person, $20 million for an entity (Act s. 73.1(2))</td></tr>
              <tr><th scope="row">Cap on all violations in one notice</th><td>None; multiple violations could exceed the per-violation limits</td><td>The greater of $4 million and 3% of gross global income for a person, or of $20 million and 3% of gross global revenue for an entity (Act s. 73.1(3))</td></tr>
              <tr><th scope="row">Compliance agreement</th><td>Optional; FINTRAC could offer to halve the penalty if the business entered into one (former s. 73.13(2)(b))</td><td>Mandatory once proceedings on a prescribed violation end; six months to enter into it (Act s. 73.16)</td></tr>
              <tr><th scope="row">Compliance order</th><td>Did not exist</td><td>Mandatory and published if a business refuses or breaches a compliance agreement (Act s. 73.17); breaching an order is a separate violation (Act s. 73.18)</td></tr>
              <tr><th scope="row">Calculation method</th><td>Two steps: harm done (a complete failure typically started at the regulatory maximum), then compliance history and a non-punitive adjustment</td><td>Four steps: harm and exposure profile, compliance history, encouraging compliance, ability to pay; base capped at 30% of the regulatory maximum</td></tr>
            </tbody>
          </table></div>
          <p>Our <a href="fintrac-compliance-agreement.html">compliance agreement guide</a> and <a href="fintrac-compliance-order.html">compliance order guide</a> cover deadlines, extensions and publication.</p>"""),
        ("four-steps", "The four steps in FINTRAC's new policy", f"""          <p>In <a href="{FAP_POL}#s5" rel="noopener">Step 1</a>, FINTRAC rates the business's exposure profile from micro to very high on locations, geographic exposure, transaction volume and transaction size, which sets the base range. For a moderate profile and a very serious violation, that range is $200,000 to $600,000.</p>
          <p>Step 2 can increase the base amount by 0% up to 60% for prior violations and by 0% up to 40% for previously cited deficiencies. Step 3 can increase it by 0% up to 100% for initiative and response and by 0% up to 50% for corrective actions. Step 4 assesses ability to pay on the cumulative amount. In exceptional circumstances FINTRAC may depart from the policy and reduce the penalty within the statutory range.</p>
          <p>Our guide to <a href="fintrac-penalty-calculation.html">how FINTRAC calculates penalties</a> sets out FINTRAC's tables with an example.</p>"""),
        ("harm-guides", "Harm assessment guides are still in development", f"""          <p>As of 16 December 2026, FINTRAC has not published the harm assessment guides that the new policy relies on. The policy says the degree of non-compliance in Step 1 is "assessed using FINTRAC's harm assessment guides (currently in development)", and the changes page lists "Harm done assessment (currently in development)".</p>
          <p>The seven harm done guides on FINTRAC's <a href="{FAP_ENF}" rel="noopener">enforcement actions page</a> belong to the former policy. Until the new guides appear, our view is that you can estimate your base range but cannot yet tell where in it a finding would land.</p>"""),
        ("next-steps", "What should reporting entities do now?", f"""          <p>The policy applies to every reporting entity, including money services businesses. These steps are our suggestions.</p>
          <ul>
            <li>Map which of your past periods fall under each policy.</li>
            <li>Rate your own exposure profile against FINTRAC's Table 1.</li>
            <li>Test your compliance program against s. 9.6(1.1) of the Act. An <a href="effectiveness-reviews.html">effectiveness review</a> gives you dated evidence.</li>
            <li>Record how you find and fix deficiencies. Step 3 counts self-identified issues and root-cause fixes as strong indicators of future compliance.</li>
            <li>Keep financial statements ready. Under s. 73.111 of the Act, if FINTRAC requests information on your ability to pay, your representations can rely only on information given before FINTRAC's deadline, with narrow exceptions.</li>
          </ul>
          <p>See our <a href="fintrac-examination-preparation.html">examination preparation guide</a>, and our <a href="fintrac-penalties-amps.html">FINTRAC penalties guide</a> for notices of violation, appeals and public naming. This post is general information, not legal advice.</p>"""),
    ],
    faqs=[("Which FINTRAC AMP policy applies to my violation?", "The new policy applies to violations on or after 26 March 2026. The former policy applies to violations that occurred entirely before that date. FINTRAC says it will scope examination review periods so that each falls entirely within one framework."),
          ("Does a compliance agreement still cut a FINTRAC penalty in half?", "No. Under the former Act, FINTRAC could offer to reduce a penalty by half if a business entered into a compliance agreement. For prescribed violations on or after 26 March 2026, s. 73.16 of the Act requires a compliance agreement once proceedings end, and the Act no longer provides that offer."),
          ("What happens if a business refuses to sign a compliance agreement?", "A business that does not enter into the agreement within six months, or a longer period FINTRAC allows, is deemed to have refused. FINTRAC's Director must then make a compliance order and make it public, and breaching the order is a separate violation."),
          ("Are FINTRAC's new harm assessment guides available?", "As of 16 December 2026, no. The new policy and FINTRAC's changes page both describe them as currently in development. The seven harm done guides on FINTRAC's site belong to the former policy.")],
    sources=[("FINTRAC, Administrative Monetary Penalties Policy: violations on or after March 26, 2026", FAP_POL),
             ("FINTRAC, Compliance agreements", FAP_CA),
             ("FINTRAC, Compliance orders", FAP_CO),
             ("FINTRAC, Administrative Monetary Penalties Policy: violations before March 26, 2026", FAP_OLD),
             ("FINTRAC, Administrative monetary penalties: changes following legislative amendments", FAP_TRANS),
             ("FINTRAC, Modernization and upcoming changes: Strengthening Canada's Immigration System and Borders Act", FAP_CHG),
             ("FINTRAC, Enforcement actions", FAP_ENF),
             ("Parliament of Canada, LEGISinfo: Bill C-12 (S.C. 2026, c. 4)", FAP_C12),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act, S.C. 2000, c. 17", FAP_ACT),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Administrative Monetary Penalties Regulations, SOR/2007-292", FAP_REGS)],
    related=["fintrac-penalties-amps.html", "fintrac-examination-preparation.html", "fintrac-compliance-program-requirements.html"],
)

POSTS["consumer-driven-banking-complaint-handling-data-sharing.html"] = dict(
    checked="15 December 2026",
    title="Consumer-Driven Banking Drafts: Complaints and Data Sharing | AML Canada",
    desc="Bank of Canada drafts for consumer-driven banking: a 56-day complaint deadline, free read-only data sharing and minimum uptime. Comments due 31 January 2027.",
    crumb="CDB complaints and data sharing",
    h1="Consumer-driven banking: draft complaint-handling and data-sharing rules",
    lede="On 14 December 2026 the Bank of Canada opened a consultation on two draft guidelines for participating entities in the consumer-driven banking framework, one on complaint handling and one on data sharing. They restate the 56-day limit to resolve or close a complaint and the ban on charges for sharing a consumer's data, and set out minimum response-time, uptime and capacity levels. Comments are due by 31 January 2027.",
    label="Update · Bank of Canada",
    service="rpaa-compliance-program.html",
    also=["rpaa-registration.html"],
    kind="update",
    date="2026-12-15",
    takeaways=["The Bank of Canada is consulting until 31 January 2027 on draft guidelines for complaint handling and data sharing under the Consumer-Driven Banking Act (CDBA).",
               "A participating entity should refer a complaint not yet resolved or closed to a Designated Employee within 14 days, and section 106 of the CDBA requires it to resolve or close the complaint within 56 days, with no pause in the clock. Complaint records would be kept for five years.",
               "Data sharing would be free, read-only and limited to verified participating entities on the Bank's registry, with a notice to the Bank whenever data is not shared.",
               "Section 36 of the CDBR requires 99.5% monthly availability, and the data-sharing draft expects 95% of requests each hour answered within 1,500 milliseconds and capacity 20% above the previous month's peak minute."],
    sections=[
        ("what-happened", "What did the Bank of Canada publish?", f"""          <p>On 14 December 2026 the Bank of Canada <a href="{CD2_NEWS}" rel="noopener">launched its second consultation</a> on supervisory guidelines for the consumer-driven banking framework. The <a href="{CD2_CONSULT}" rel="noopener">consultation page</a> links two drafts, both marked December 2026:</p>
          <ul>
            <li><a href="{CD2_COMPLAINTS}" rel="noopener">Requirements for complaint-handling procedures under the Consumer-Driven Banking Act</a>, which covers sections 105 to 112 of the CDBA.</li>
            <li><a href="{CD2_DATA}" rel="noopener">Data sharing under the Consumer-Driven Banking Act</a>, which covers section 76 of the CDBA and sections 34 to 36 of the proposed Consumer-Driven Banking Regulations (CDBR).</li>
          </ul>
          <p>Both drafts apply to participating entities. The first consultation, on accreditation, closed on 8 December 2026; see <a href="consumer-driven-banking-accreditation-psp-bank-of-canada.html">consumer-driven banking accreditation for PSPs</a>. That earlier <a href="{CD2_PE}" rel="noopener">participating entity draft</a> gives payment service providers (PSPs) registered under the Retail Payment Activities Act (RPAA) a streamlined route to accreditation. Both drafts may change if the <a href="{CD2_REGS}" rel="noopener">proposed regulations</a> are revised.</p>"""),
        ("complaints", "What would the complaint-handling draft require?", f"""          <p>A participating entity must have complaint-handling procedures that are satisfactory to the Bank. The Bank expects them to meet three principles: effectiveness, timeliness and accessibility.</p>
          <h3>People</h3>
          <p>The entity must designate an officer or employee in Canada to be responsible for implementing its procedures, called the Responsible Complaints Person. It must also designate one or more officers or employees in Canada to receive and deal with complaints, called Designated Employees. The draft forbids titles that suggest these people are independent of the entity, such as "ombudsperson". Staff who deal with complaints should get formal, ongoing training.</p>
          <h3>Root causes and redress</h3>
          <p>Procedures should let the entity identify, remedy and report to the Bank as soon as feasible any significant, recurring or systemic problems, and say how it will remediate every affected consumer. Material changes to the procedures should be approved by the Responsible Complaints Person and must be reported in the entity's annual report to the Bank.</p>
          <h3>Timelines and records</h3>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Step</th><th scope="col">What the draft says</th></tr></thead>
            <tbody>
              <tr><th scope="row">Receipt</th><td>The clock starts on the day the complaint is first communicated, through any channel. The entity acknowledges it in writing without delay.</td></tr>
              <tr><th scope="row">By day 14</th><td>A complaint not yet resolved or closed should be referred to a Designated Employee. The consumer can ask to escalate it sooner.</td></tr>
              <tr><th scope="row">By day 56</th><td>The complaint should be resolved or closed, as section 106 of the CDBA requires. The period should not be paused for any reason, and any delay beyond the entity's control should be documented.</td></tr>
              <tr><th scope="row">Final decision</th><td>A written Notice of Final Decision sets out the facts, decision, redress method and how to reach the external complaints body.</td></tr>
              <tr><th scope="row">Records</th><td>A record of each complaint is kept for five years and must be accessible to the Bank.</td></tr>
            </tbody>
          </table></div>
          <p>A consumer can take the complaint to the external complaints body once 56 days have passed or a Notice of Final Decision has been issued, whichever comes first. The Minister of Finance <a href="{CD2_DESIG}" rel="noopener">designated</a> the Ombudsman for Banking Services and Investments (OBSI) as that body. The Bank itself does not receive or resolve individual complaints. The entity must display its procedures, OBSI's contact details and the Bank's contact information at its Canadian locations and on its websites and apps, and must give OBSI all information on a complaint immediately after OBSI gives notice.</p>"""),
        ("data-sharing", "What would the data-sharing draft require?", f"""          <p>Under subsection 76(1) of the CDBA, a participating entity must share a consumer's data with another participating entity when the consumer directs it, unless the law prohibits it or an exception applies. Sharing must follow the technical standard that Financial Data Exchange Inc., the designated technical standards body, will establish.</p>
          <p>The products in scope are deposit accounts, registered and non-registered investment accounts, payment products, and lines of credit, mortgages or hypothecs and other loans. The data includes the consumer's identity, account identifiers, product terms, balances, completed, pending or pre-authorized transactions, and products offered to the consumer. A providing entity does not have to share balances, transactions or product offers from more than 24 months before the request. Derived data, meaning data enhanced to significantly increase its usefulness or commercial value, falls outside the CDBA.</p>
          <p>Before each exchange, both sides must verify the other's identity and check the Bank's registry to confirm the other is a participating entity whose accreditation is not suspended or, if suspended, carries no Bank condition that prevents the exchange. An entity must not impose conditions on another participating entity or charge for sharing, including for obtaining, renewing or withdrawing consent. A charge that was imposed must be credited or refunded with interest at the Bank's overnight rate. Access must be read-only, so the receiving entity cannot create, replace, update or delete data on the provider's servers.</p>"""),
        ("exceptions", "When can a participating entity refuse to share?", f"""          <p>Section 35 of the CDBR allows an entity not to share in three cases. The first is reasonable grounds to believe sharing would cause the consumer physical, psychological or financial harm, for example signs that the request was made under duress or that the consumer is the target of a scam. The second is reasonable grounds to believe sharing would adversely affect the security, integrity or stability of the framework or an entity's systems, such as compromised credentials, anomalous bulk extraction or traffic resembling a denial-of-service attack. The third is a blocked or suspended account.</p>
          <p>A receiving entity that is required to renew the consumer's express consent must immediately stop receiving data until it is renewed, for example when the consent period ends or the consumer's authentication information has been stolen. Non-sharing should be limited to the data, request and period affected. Unless the law prohibits it, the entity must notify the Bank each time data is not shared, and the draft expects that notice to name the entities involved, when it happened and why. In section 35 and subsection 44(1) consent-renewal cases it must also tell the other participating entity why, and the Bank expects this without delay. The Bank will specify how notices are given; our guide to <a href="rpaa-incident-reporting.html">RPAA incident reporting</a> covers how PSPs report incidents to the Bank today.</p>"""),
        ("service-levels", "What service levels would apply?", f"""          <p>Section 36 of the CDBR sets minimum service levels for performance, availability and capacity.</p>
          <p>At least 95% of data-sharing requests in each hour should be processed within 1,500 milliseconds. If the entity's own app or online banking answers faster, sharing should be just as fast.</p>
          <p>Each system used for sharing must be operational at least 99.5% of the time in a calendar month, excluding planned outages. An outage counts as planned only if the Bank was told at least one week ahead (or as soon as feasible for a critical service or security fix) and its duration and frequency are in line with outages of the entity's consumer-facing systems. An endpoint that answers a ping but cannot process requests is not operational.</p>
          <p>Capacity should cover at least 20% more than the highest one-minute request volume of the previous month. Rate-limiting and throttling must be proportionate and non-discriminatory, and used only as needed for stability or security.</p>
          <p>Our guide to <a href="rpaa-business-continuity-testing.html">RPAA business continuity testing</a> covers how PSPs plan and test operational resilience under the RPAA.</p>"""),
        ("checklist", "What can a PSP do now?", f"""          <p>These points are AML Canada's reading of the drafts for a registered PSP that is thinking about accreditation.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Area</th><th scope="col">What to check</th></tr></thead>
            <tbody>
              <tr><th scope="row">Complaints staff</th><td>Who in Canada could act as the Responsible Complaints Person and as Designated Employees, and what their titles would be.</td></tr>
              <tr><th scope="row">Complaint workflow</th><td>Whether your current process can track the 14-day referral and 56-day limit across every channel and keep records for five years.</td></tr>
              <tr><th scope="row">Fees</th><td>Whether any planned pricing or partner terms would charge for sharing or consent, or add conditions on other participating entities, which the draft says are not allowed.</td></tr>
              <tr><th scope="row">Systems</th><td>Response times, uptime and peak-minute volumes of the interfaces that would serve sharing requests.</td></tr>
              <tr><th scope="row">Notices</th><td>How you would log and report each refusal to share and each planned outage to the Bank.</td></tr>
              <tr><th scope="row">Feedback</th><td>Send comments <a href="{CD2_CONSULT}" rel="noopener">by email</a> by 31 January 2027, naming the section each comment relates to.</td></tr>
            </tbody>
          </table></div>
          <p>Our <a href="rpaa-compliance-program.html">RPAA compliance program service</a> covers the operational risk and incident frameworks that a PSP would build on.</p>"""),
    ],
    faqs=[("When is the deadline to comment on the consumer-driven banking complaint and data-sharing drafts?", "The consultation runs from 14 December 2026 to 31 January 2027. Comments go to the Bank of Canada by email with the subject line \"Consumer-driven banking draft supervisory guidelines: complaint handling and data sharing\". The Bank asks respondents to name the section each comment relates to and to label any confidential information."),
          ("How long would a participating entity have to deal with a complaint?", "The draft says complaints should be resolved or closed within 56 days, as section 106 of the CDBA requires. The 56 days start when the complaint is first communicated, through any channel, and should not be paused. A complaint not yet resolved or closed should go to a Designated Employee no later than day 14."),
          ("Can a participating entity charge for sharing a consumer's data?", "No. The data-sharing draft says a participating entity must not charge for sharing, including for obtaining, renewing or withdrawing consent. If it imposes a charge, it must credit or refund the amount with interest at the Bank of Canada's overnight rate from the day the charge was imposed."),
          ("Do these rules apply to my PSP today?", "This is general information. The rules would apply to participating entities in the consumer-driven banking framework, and the drafts are not final. A PSP registered under the RPAA would be covered only after it is accredited as a participating entity, and the Bank's pages do not give a start date."),
          ("Where does a consumer go if a participating entity does not resolve a complaint?", "The consumer can refer the complaint to the external complaints body, the Ombudsman for Banking Services and Investments, once 56 days have passed or the entity has issued a Notice of Final Decision. The Bank of Canada does not resolve individual complaints.")],
    sources=[("Bank of Canada, Bank of Canada launches consultation on guidelines related to complaint-handling procedures and data sharing for consumer-driven banking (14 December 2026)", CD2_NEWS),
             ("Bank of Canada, Consultation on draft supervisory guidelines for consumer-driven banking", CD2_CONSULT),
             ("Bank of Canada, Requirements for complaint-handling procedures under the CDBA (draft, December 2026)", CD2_COMPLAINTS),
             ("Bank of Canada, Data sharing under the CDBA (draft, December 2026)", CD2_DATA),
             ("Bank of Canada, Participating entity accreditation application requirements under the CDBA (draft, October 2026)", CD2_PE),
             ("Canada Gazette, Part I, Government notices: FDX and OBSI designations (21 November 2026)", CD2_DESIG),
             ("Canada Gazette, Part I, Proposed Consumer-Driven Banking Regulations (27 June 2026)", CD2_REGS),
             ("Consumer-Driven Banking Act", CD2_ACT)],
    related=["consumer-driven-banking-accreditation-psp-bank-of-canada.html", "rpaa-incident-reporting.html", "rpaa-business-continuity-testing.html"],
)

# ------------------------------------------------------------------ 2026-12-11 Bill C-43 RPAA and PCMLTFA changes
# Update post (scheduled news task). Facts checked 11 December 2026 against the Department of Finance news release of
# 26 November 2026, LEGISinfo for C-43 (45-1), the first reading text of Bill C-43 (Part 3, Division 12, ss. 245-259, and
# Division 43, ss. 546-589), the RPAA on Justice Laws (current to 2026-11-29), RPAR s. 15, PCMLTFA ss. 62 and 63.1
# (current to 2026-11-29), Interpretation Act s. 5, P.C. 2026-1166 and the Bank of Canada retail payments page.
# Start dates: s. 259 of the bill gives dates only for its ss. 251, 256 and 257; s. 589 lists the Division 43 provisions
# that need an order in council, and 556(1) and 558(1) are not on it, so they take effect on royal assent (I-21 s. 5(4)).
C43_NR = "https://www.canada.ca/en/department-finance/news/2026/11/minister-champagne-introduces-legislation-to-implement-budget-2026-masters-of-our-destiny.html"
C43_LEGIS = "https://www.parl.ca/legisinfo/en/bill/45-1/c-43"
C43_TEXT = "https://www.parl.ca/DocumentViewer/en/45-1/bill/C-43/first-reading"
C43_RPAA = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
C43_RPAR15 = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/section-15.html"
C43_P62 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-62.html"
C43_P631 = "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/section-63.1.html"
C43_INTERP = "https://laws-lois.justice.gc.ca/eng/acts/I-21/section-5.html"
C43_OIC1166 = "https://orders-in-council.canada.ca/attachment.php?attach=49377&lang=en&pc-number=2026-1166"
C43_BOC = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/"

POSTS["bill-c-43-rpaa-pcmltfa-changes-psp-msb.html"] = dict(
    checked="11 December 2026",
    title="Bill C-43: RPAA and FINTRAC Changes for PSPs and MSBs | AML Canada",
    desc="Bill C-43 would write the RPAA safeguarding framework into the Act, let the Bank of Canada assess it, and let FINTRAC examine or demand records at any time.",
    crumb="Bill C-43 and PSPs",
    h1="Bill C-43: what the Budget 2026 Implementation Act changes for PSPs and MSBs",
    lede="Bill C-43, the Budget 2026 Implementation Act, No. 1, would amend the Retail Payment Activities Act (RPAA) and the Proceeds of Crime (Money Laundering) and Terrorist Financing Act (PCMLTFA). Payment service providers (PSPs) that hold end-user funds would have a safeguarding framework duty in the Act itself, which the Bank of Canada could assess, and FINTRAC could examine records or demand information from MSBs and other reporting entities at any time.",
    label="Update · Regulation",
    service="rpaa-compliance-program.html",
    also=["rpaa-registration.html", "compliance-programs.html"],
    kind="update",
    date="2026-12-11",
    takeaways=["Bill C-43 passed second reading in the House of Commons on 7 December 2026 and is before the Standing Committee on Finance. It is not law yet.",
               "A PSP that holds end-user funds would need a safeguarding framework under a new section 20.1 of the RPAA. The Bank of Canada could assess it and give the PSP a list of corrective measures.",
               "The Bank could publish notices of violation that come with a compliance agreement offer, notices of default and compliance orders, and PSPs could not use stablecoins from refused or prohibited issuers.",
               "FINTRAC could examine records and serve information demands at any time, and an information demand would no longer need to be part of an examination. Entry to premises would still be limited to any reasonable time."],
    sections=[
        ("what", "What is Bill C-43?", f"""          <p>Bill C-43 is the first bill to implement Budget 2026. The Minister of Finance and National Revenue, Fran&ccedil;ois-Philippe Champagne, <a href="{C43_NR}" rel="noopener">introduced it on 26 November 2026</a>. The Department of Finance says it would strengthen Canada's ability to combat money laundering and terrorist financing "through measures that strengthen federal oversight and information sharing and broaden anti-money laundering and anti-terrorist financing coverage of the gambling sector."</p>
          <p>Division 12 of Part 3 of the <a href="{C43_TEXT}" rel="noopener">bill</a> amends the RPAA and the Bank of Canada Act, and Division 43 amends the PCMLTFA.</p>
          <p>According to <a href="{C43_LEGIS}" rel="noopener">LEGISinfo</a>, the House of Commons agreed to second reading on 7 December 2026 and referred the bill to the Standing Committee on Finance. Committee study, report stage, third reading, every Senate stage and royal assent are still ahead, and the text can change on the way.</p>"""),
        ("safeguarding", "How would the safeguarding rules change?", f"""          <p>Section 20 of the RPAA already requires a PSP that holds end-user funds to keep them in a trust account, in a prescribed account or manner, or in a dedicated account covered by insurance or a guarantee. The framework itself comes from the regulations. Section 15 of the <a href="{C43_RPAR15}" rel="noopener">Retail Payment Activities Regulations</a> requires a PSP that holds end-user funds to keep a written safeguarding-of-funds framework. It must aim to give end users reliable access to their funds without delay and to pay those funds to end users as soon as feasible after an insolvency event.</p>
          <p>Clause 245 of the bill adds section 20.1 to the <a href="{C43_RPAA}" rel="noopener">RPAA</a>. It repeats the duty in the Act with the same two objectives, to be met in accordance with the regulations. It then adds an assessment power aimed at safeguarding:</p>
          <ul>
            <li>The Bank, or a person it designates, may assess all or part of the framework, or any other measure the PSP uses to safeguard end-user funds. The Bank may then give the PSP a list of corrective measures it considers appropriate.</li>
            <li>The PSP must give all assistance reasonably required for that assessment and provide any documents, information and access to data that the Bank or its designate specifies. The RPAA already uses the same wording for special audits in subsection 67(2).</li>
          </ul>
          <p>Our guide to <a href="rpaa-safeguarding-end-user-funds.html">RPAA safeguarding of end-user funds</a> covers what the framework has to contain today.</p>"""),
        ("reporting", "What would PSPs report about their finances?", f"""          <p>Two clauses bring a PSP's annual financial statements into the RPAA. Clause 246 adds to section 21 that the annual report must include any prescribed information contained in the PSP's annual financial statements. Clause 248 adds the same item to what an application for registration must include under subsection 29(1).</p>
          <p>Which information is prescribed will come from regulations. Our guide to the <a href="rpaa-annual-report.html">RPAA annual report</a> covers what the report contains now.</p>"""),
        ("enforcement", "How would Bank of Canada enforcement and publication change?", f"""          <p>Section 93 of the RPAA already requires the Bank to publish a violation once a PSP is deemed to have committed it or a notice of decision is served. The bill adds two publication powers:</p>
          <ul>
            <li>New section 93.1: if a PSP is served with a notice of violation that comes with an offer to halve the penalty under a compliance agreement, or with a notice of default under subsection 82(1), the Bank may make public the nature of the violation, the PSP's name and any penalty. It may include its reasons, facts and analysis.</li>
            <li>New section 94.1: if the Governor makes a compliance order or a temporary order under section 94, the Bank may make public the act committed, the PSP's name, the remedy or content of the order and, for a temporary order, its duration.</li>
          </ul>
          <p>Section 78 would be split so that the notice of the right to appeal to the Federal Court goes only with a notice of decision made after representations. Today subsection 78(4) also attaches it to the notice of a penalty owed when the recipient neither pays nor makes representations. Paragraph 52(f), a ground for a notice of intent to revoke when a section 24 applicant acquires control of the PSP, would be repealed. Our post on <a href="bank-of-canada-rpaa-review-decisions-notice-of-violation.html">the Bank's RPAA review decisions</a> shows how notices of violation are published now.</p>
          <p>The bill also amends the Bank of Canada Act so the Governor can certify the unpaid amount of a fee assessment or interim assessment, which subsection 30.4(2) of that Act makes a debt due to the Bank. Registering the certificate in the Federal Court has the same effect as a judgment of that Court.</p>"""),
        ("stablecoins", "Which stablecoins could PSPs not use?", f"""          <p>New section 75.1 says a PSP must not perform a retail payment activity using a stablecoin issued by a person whose application was refused under section 28 of the Stablecoin Act, or by an issuer prohibited from issuing a stablecoin under section 74 of that Act. The prohibition applies only to stablecoins from those two groups of issuers. It would start on the later of royal assent and the day section 28 of the Stablecoin Act comes into force.</p>"""),
        ("fintrac", "What changes for MSBs and FINTRAC examinations?", f"""          <p>Under subsection 62(1) of the <a href="{C43_P62}" rel="noopener">PCMLTFA</a>, a FINTRAC authorized person may examine records and inquire into the business of a reporting entity "from time to time". Clause 556 changes this to "at any time" and extends the power to any person or entity that the authorized person believes on reasonable grounds is a reporting entity. Paragraph 62(1)(a) would still limit entry to premises to "any reasonable time".</p>
          <p>Under subsection 63.1(1) of the <a href="{C43_P631}" rel="noopener">PCMLTFA</a>, FINTRAC can serve a notice requiring documents or information only "for an examination under subsection 62(1)". Clause 558 removes that link. FINTRAC could serve an information demand at any time, for the purpose of ensuring compliance with Part 1 or 1.1, on any reporting entity. Unlike the new subsection 62(1), the information demand would not extend to a business FINTRAC only believes is a reporting entity.</p>
          <p>The rest of Division 43 mostly concerns other sectors. It would bring certain lottery schemes in permanent establishments not held out to be casinos, and certain pari-mutuel betting, under Part 1 of the Act where bets or payments exceed $1,000, subject to prescribed exceptions. It would make the Superintendent of Financial Institutions responsible for ensuring that federal financial institutions comply with Parts 1 and 1.1, and let FINTRAC share information with the Superintendent. Our <a href="fintrac-examination-preparation.html">FINTRAC examination preparation guide</a> covers what an examination involves.</p>"""),
        ("timeline", "When would the changes apply?", f"""          <p>Under <a href="{C43_INTERP}" rel="noopener">subsection 5(4) of the Interpretation Act</a>, provisions without their own start date come into force on royal assent.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">When</th><th scope="col">What starts</th></tr></thead>
            <tbody>
              <tr><th scope="row">Royal assent</th><td>RPAA safeguarding framework and Bank assessment (s. 20.1), financial statement information, new publication powers, appeal notice, repeal of s. 52(f); PCMLTFA examinations and information demands at any time; FINTRAC disclosure to the Superintendent (new s. 53.8)</td></tr>
              <tr><th scope="row">Later of royal assent and s. 28 of the Stablecoin Act</th><td>Ban on stablecoins from refused or prohibited issuers (s. 75.1)</td></tr>
              <tr><th scope="row">Later of royal assent and s. 20(1) of the Spring Economic Update 2026 Implementation Act</th><td>Fee certificates registered in the Federal Court. <a href="{C43_OIC1166}" rel="noopener">P.C. 2026-1166</a> brings s. 20(1) into force on 1 January 2027.</td></tr>
              <tr><th scope="row">Order in council</th><td>Gambling coverage, FINTRAC disclosure to the Superintendent on request (new s. 53.9), Superintendent supervision of federal financial institutions and related PCMLTFA changes</td></tr>
            </tbody>
          </table></div>"""),
        ("prepare", "What can PSPs and MSBs do now?", """          <p>These steps are AML Canada's reading of the bill as introduced, which may still be amended.</p>
          <ul>
            <li>If you hold end-user funds, check that your written framework meets section 15 of the regulations and that the evidence behind it, such as your daily ledger and the records of each annual review, can be produced quickly.</li>
            <li>Decide who in your business would answer a Bank of Canada request for documents, information or data access.</li>
            <li>List any stablecoins you use in retail payment activities and who issues them.</li>
            <li>If you are an MSB, keep your compliance program, risk assessment and transaction records ready to send to FINTRAC without waiting for an examination notice.</li>
          </ul>
          <p>Our <a href="rpaa-compliance-program.html">RPAA compliance program</a> service covers safeguarding frameworks, and our <a href="compliance-programs.html">AML compliance program</a> service covers FINTRAC documentation.</p>"""),
    ],
    faqs=[("Is Bill C-43 law yet?", "No. As of 11 December 2026, the House of Commons has passed it at second reading, on 7 December 2026, and referred it to the Standing Committee on Finance. It still needs committee study, report stage, third reading, all Senate stages and royal assent."),
          ("Do PSPs already need a safeguarding framework?", "Yes. Section 15 of the Retail Payment Activities Regulations already requires a PSP that holds end-user funds to keep a written safeguarding-of-funds framework, and the Bank of Canada says PSPs have had to have one since September 8, 2025. Bill C-43 would add the duty to the RPAA itself and let the Bank assess the framework and suggest corrective measures."),
          ("Could the Bank of Canada publish a notice of violation earlier?", "Yes, for two kinds of notice. Under proposed section 93.1, the Bank may make public a notice of violation that comes with an offer to halve the penalty under a compliance agreement, or a notice of default, including the nature of the violation, the PSP's name, any penalty and its reasons. Other notices of violation would still be published under section 93, once a violation is deemed committed or a notice of decision is served."),
          ("Does Bill C-43 change FINTRAC examinations for MSBs?", "It would let a FINTRAC authorized person examine records at any time, including at a business it believes on reasonable grounds is a reporting entity, and serve an information demand at any time without starting an examination. Both changes would take effect on royal assent."),
          ("Does Bill C-43 stop PSPs from using stablecoins?", "Only stablecoins issued by a person refused under section 28 of the Stablecoin Act or by an issuer prohibited under section 74 of that Act. That rule would start on the later of royal assent and the day section 28 of the Stablecoin Act comes into force.")],
    sources=[("Department of Finance Canada, Minister Champagne introduces legislation to implement Budget 2026 (26 November 2026)", C43_NR),
             ("LEGISinfo, C-43 (45-1), Budget 2026 Implementation Act, No. 1 (read 11 December 2026)", C43_LEGIS),
             ("Bill C-43, first reading text, Part 3, Divisions 12 and 43", C43_TEXT),
             ("Retail Payment Activities Act (current to 2026-11-29)", C43_RPAA),
             ("Retail Payment Activities Regulations, section 15", C43_RPAR15),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act, section 62", C43_P62),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act, section 63.1", C43_P631),
             ("Interpretation Act, section 5", C43_INTERP),
             ("Order in Council P.C. 2026-1166 (27 November 2026)", C43_OIC1166),
             ("Bank of Canada, Retail payments", C43_BOC)],
    related=["rpaa-safeguarding-end-user-funds.html", "bill-s-8-msb-registration-changes-canada.html", "bank-of-canada-rpaa-review-decisions-notice-of-violation.html"],
)

# ------------------------------------------------------------------ 2026-12-09 FINTRAC not accepting new MSB applications
# Update post (owner request). Facts checked 9 December 2026 against FINTRAC's "Register your MSB" page and its
# "Answer clarification requests, Update, Renew or Cancel" page (both dated 2026-12-01), FINTRAC's What's new page,
# and FINTRAC's public statement of 6 November 2026. That FINTRAC is not taking new applications is the owner's statement;
# the page evidence is that step 1 names the pre-registration form without linking it, while the change, renewal and
# cessation forms are still linked. No FINTRAC notice explains the change; don't speculate beyond that.
# Owner statement (not on FINTRAC's site): Canada Post Connect came first, secure links later. Verify r1 FAIL fixed 2026-12-09.
FP_REG = "https://fintrac-canafe.canada.ca/msb-esm/register-inscrire/reg-ins-eng"
FP_RESPOND = "https://fintrac-canafe.canada.ca/msb-esm/register-inscrire/respond-eng"
FP_NEWS = "https://fintrac-canafe.canada.ca/new-neuf/1-eng"
FP_STMT = "https://fintrac-canafe.canada.ca/new-neuf/statement-declaration-2026-11-06-eng"
FIN_MSB_PAUSE = "https://www.canada.ca/en/department-finance/programs/financial-sector-policy/action-minister-finance-national-revenue-combat-financial-crime.html"

POSTS["fintrac-not-accepting-new-msb-applications.html"] = dict(
    checked="11 December 2026",
    modified="2026-12-11",
    title="FINTRAC Not Accepting New MSB Applications: What Now? | AML Canada",
    desc="The Minister of Finance has directed FINTRAC to stop adding new MSBs to its registry for now. Why, what still works for registered MSBs, and your options.",
    crumb="New MSB applications paused",
    h1="FINTRAC is not accepting new MSB registration applications for now",
    lede="FINTRAC has temporarily stopped adding new money services businesses (MSBs) to its registry. On 7 December 2026, the Minister of Finance and National Revenue instructed FINTRAC to do so and to focus its supervisory resources on the risks in the registry and on identifying non-compliant MSBs and revoking their registrations. Registered MSBs can still renew and update their registrations. Updated 11 December 2026.",
    label="Update · FINTRAC",
    service="msb-registration.html",
    also=["msb-for-sale.html", "how-to-register-msb-canada.html"],
    kind="update",
    date="2026-12-09",
    takeaways=["On 7 December 2026, the Minister of Finance and National Revenue instructed FINTRAC to temporarily stop adding new MSBs to the registry.",
               "FINTRAC is to focus on the risks in the registry and on identifying non-compliant MSBs and revoking their registrations.",
               "MSBs that are already registered can still renew their registrations and update their information.",
               "Neither the Department of Finance nor FINTRAC has said when new registrations will resume.",
               "An MSB must be registered before it starts operating. Buying a company that is already registered is one way to start without waiting for new applications to reopen."],
    sections=[
        ("what", "What has changed?", f"""          <p>On 7 December 2026, the Minister of Finance and National Revenue, Fran&ccedil;ois-Philippe Champagne, instructed FINTRAC to temporarily cease adding new MSB registrations to the registry. The <a href="{FIN_MSB_PAUSE}" rel="noopener">Department of Finance notice</a> calls it an immediate and temporary measure.</p>
          <p>FINTRAC's <a href="{FP_REG}" rel="noopener">registration page</a> now opens with a notice that it has temporarily ceased adding new MSBs to the registry in line with the Minister's direction. The page still describes the pre-registration form as step 1, but no longer links to it.</p>
          <p>Registered businesses are treated differently. FINTRAC says MSBs with existing registrations may continue to renew their registrations or modify their information, and its page for <a href="{FP_RESPOND}" rel="noopener">updating, renewing or cancelling a registration</a> still links to its change, renewal and cessation forms.</p>"""),
        ("why", "Why has the Minister paused new registrations?", f"""          <p>According to the Department of Finance, the pause frees FINTRAC's supervisory resources to understand the underlying risks and vulnerabilities in the registry, and to identify non-compliant MSBs and revoke their registrations. The notice says recent FINTRAC enforcement has highlighted ongoing compliance concerns in the MSB sector, and that the measure aims to protect Canadians, national security and the integrity of the financial system from the increasing criminal abuse of MSBs.</p>
          <p>Renewals continue, the notice says, so that Canadians can still use registered providers.</p>"""),
        ("how-long", "How long will the pause last?", f"""          <p>Neither the Department of Finance nor FINTRAC has given an end date. Both describe the measure as temporary. We'll update this page when either publishes more.</p>"""),
        ("now", "What you can do now", f"""          <ul>
            <li><strong>If you have already applied,</strong> the direction is to stop adding new MSBs to the registry, and neither notice says what happens to applications already in progress. FINTRAC asks applicants not to submit more than one application for the same business, and says it will contact you if it needs more information.</li>
            <li><strong>If you were about to apply,</strong> keep your documents ready. Criminal record checks must be issued no more than 6 months before the application is submitted, so a long wait can mean ordering new ones.</li>
            <li><strong>Don't operate while you wait.</strong> MSBs must register with FINTRAC before they begin to operate. In a <a href="{FP_STMT}" rel="noopener">statement of 6 November 2026</a>, FINTRAC said the maximum penalty on conviction on indictment for operating without a valid MSB registration is now a fine of up to $5,000,000, up to five years in prison, or both.</li>
            <li><strong>If timing matters,</strong> consider buying a company that is already registered. The FINTRAC registration stays with the company when its shares are sold, and the changes are reported to FINTRAC within 30 days. With FINTRAC now focused on finding non-compliant MSBs and revoking their registrations, check the company's compliance record closely before you buy. See our <a href="msb-for-sale.html">ready-made MSBs for sale</a> and the <a href="buying-an-msb-canada.html">checks to make before you buy</a>.</li>
          </ul>"""),
        ("help", "How we can help", """          <p>We can check your application file for gaps, keep it ready for when new registrations resume, review a registered MSB's compliance program while FINTRAC's focus is on non-compliant businesses, or take you through buying a registered MSB, from due diligence to the FINTRAC updates afterwards. <a href="contact.html">Contact us</a> to talk it through.</p>"""),
    ],
    faqs=[("Is FINTRAC accepting MSB registration applications?", "Not at the moment. On 7 December 2026, the Minister of Finance and National Revenue instructed FINTRAC to temporarily stop adding new MSBs to the registry, and FINTRAC's registration page now says it has temporarily ceased adding them."),
          ("Why did FINTRAC stop adding new MSBs?", "The Department of Finance says FINTRAC is to focus on the risks in the registry and on identifying non-compliant MSBs and revoking their registrations, after recent enforcement highlighted ongoing compliance concerns in the MSB sector."),
          ("When will new MSB registrations resume?", "No date has been given. The Department of Finance and FINTRAC both describe the measure as temporary."),
          ("Can a registered MSB still update or renew its registration?", "Yes. FINTRAC says MSBs with existing registrations may continue to renew their registrations or modify their information. Changes to registration information must be reported within 30 days."),
          ("Can I start operating while new applications are paused?", "No. An MSB must be registered with FINTRAC before it begins to operate, and operating without a valid registration is an offence."),
          ("Is buying an existing MSB an alternative?", "It can be. The registration belongs to the company, so buying its shares keeps the registration in place, subject to due diligence, the new owners' eligibility and reporting the changes to FINTRAC within 30 days.")],
    sources=[("Department of Finance Canada, Action by the Minister of Finance and National Revenue to combat financial crime (modified 10 December 2026)", FIN_MSB_PAUSE),
             ("FINTRAC, Register your money services business or your foreign money services business (read 11 December 2026)", FP_REG),
             ("FINTRAC, Answer clarification requests, update, renew or cancel your registration (modified 1 December 2026)", FP_RESPOND),
             ("FINTRAC, What's new", FP_NEWS),
             ("FINTRAC, Public statement: Sanctions on Canadian money services businesses (6 November 2026)", FP_STMT)],
    related=["buying-an-msb-canada.html", "fintrac-msb-change-of-ownership.html", "how-to-register-msb-canada.html"],
)


# ------------------------------------------------------------------ 2026-12-07 Real-Time Rail launch and Bank of Canada designation
# Update post. Facts checked 7 December 2026 against the Bank of Canada news release of 9 November 2026 (RTR designated a
# prominent payment system), the Canada Gazette, Part I notice of 21 November 2026, the Bank's page on oversight of designated
# clearing and settlement systems, Payments Canada's launch release of 9 November 2026, its RTR testing and launch page and PSP
# participation page (all read 7 December 2026), the Payment Clearing and Settlement Act and Canadian Payments Act on Justice
# Laws (current to 2026-11-12), the RPAA and PCMLTFA on Justice Laws, PCMLTFR s. 156(2), FINTRAC's STR guidance and the Bank's retail payments page.
RTR_BOC_NEWS = "https://www.bankofcanada.ca/2026/11/bank-of-canada-designates-rtr-as-a-prominent-payment-system/"
RTR_GAZ = "https://gazette.gc.ca/rp-pr/p1/2026/2026-11-21/html/notice-avis-eng.html"
RTR_BOC_FMI = "https://www.bankofcanada.ca/regulatory-oversight/financial-market-infrastructures/oversight-designated-clearing-settlement-systems/"
RTR_PC_NEWS = "https://www.payments.ca/canada-launches-real-time-rail-bringing-247-payment-infrastructure-national-economy"
RTR_PC_LAUNCH = "https://www.payments.ca/systems-services/payment-systems/real-time-rail-payment-system/testing-and-launch"
RTR_PC_PSP = "https://www.payments.ca/connect/membership/payment-service-provider-participation"
RTR_PCSA = "https://laws-lois.justice.gc.ca/eng/acts/P-4.4/FullText.html"
RTR_CPA = "https://laws-lois.justice.gc.ca/eng/acts/C-21/FullText.html"
RTR_RPAA = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
RTR_PCMLTFR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-184/FullText.html"
RTR_BOC_RP = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/"

POSTS["real-time-rail-launch-prominent-payment-system-psp.html"] = dict(
    checked="7 December 2026",
    title="Real-Time Rail Launch: What PSPs and MSBs Should Know | AML Canada",
    desc="Canada's Real-Time Rail went live on 9 November 2026 as a Bank of Canada prominent payment system. What it means for PSPs, MSBs, fraud controls and FINTRAC.",
    crumb="Real-Time Rail launch",
    h1="Real-Time Rail launch and Bank of Canada designation: what PSPs and MSBs should know",
    lede="Payments Canada launched the Real-Time Rail (RTR) on 9 November 2026, a day after the Bank of Canada designated it a prominent payment system under the Payment Clearing and Settlement Act. For payment service providers (PSPs) and money services businesses (MSBs), the rail moves payments in real time, 24 hours a day, with mandatory centralized fraud services.",
    label="Update · Bank of Canada",
    service="rpaa-compliance-program.html",
    also=["rpaa-registration.html", "compliance-programs.html"],
    kind="update",
    date="2026-12-07",
    takeaways=["The Bank of Canada designated the RTR a prominent payment system effective 8 November 2026, and Payments Canada launched it on 9 November 2026, listing eight participants in its initial cohort.",
               "Designation brings the RTR under Bank oversight, its risk-management standards and its resolution regime. The Bank's oversight role does not extend to consumer protection.",
               "Four centralized fraud services are mandatory at launch, including confirmation of payee for consumer accounts. Payments Canada says they work alongside each participant's own controls.",
               "RPAA registration is the prerequisite for a PSP's Payments Canada membership, and a FINTRAC reporting entity must assess and document the risk of a new development or technology that may affect its products, services or delivery channels before introducing it."],
    sections=[
        ("what-happened", "What happened on 8 and 9 November 2026?", f"""          <p>Governor Tiff Macklem designated the RTR, which Payments Canada operates, as a prominent payment system effective 8 November 2026, according to the <a href="{RTR_BOC_NEWS}" rel="noopener">Bank of Canada's news release</a>. Payments Canada <a href="{RTR_PC_NEWS}" rel="noopener">announced the launch</a> the next day. It says the RTR lets participating financial institutions, credit unions and PSPs exchange, clear and settle payments in real time, 24 hours a day, every day of the year.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Date</th><th scope="col">Event</th><th scope="col">Source</th></tr></thead>
            <tbody>
              <tr><th scope="row">8 November 2026</th><td>RTR designated under subsection 4(1) of the Payment Clearing and Settlement Act</td><td><a href="{RTR_GAZ}" rel="noopener">Canada Gazette, Part I notice</a></td></tr>
              <tr><th scope="row">9 November 2026</th><td>Payments Canada announced the launch, with an initial cohort of active participants</td><td><a href="{RTR_PC_NEWS}" rel="noopener">Payments Canada release</a></td></tr>
              <tr><th scope="row">21 November 2026</th><td>Designation notice published in the Canada Gazette, Part I</td><td><a href="{RTR_GAZ}" rel="noopener">Canada Gazette</a></td></tr>
              <tr><th scope="row">Q1 2027 (target)</th><td>Initial Interac e-Transfer clearing and settlement migration participants</td><td><a href="{RTR_PC_LAUNCH}" rel="noopener">Payments Canada launch page</a></td></tr>
              <tr><th scope="row">Q2 2027 (target)</th><td>Additional e-Transfer migration participants</td><td><a href="{RTR_PC_LAUNCH}" rel="noopener">Payments Canada launch page</a></td></tr>
              <tr><th scope="row">Q3 2027 (target)</th><td>All participants in the initial launch phases at full transaction volumes</td><td><a href="{RTR_PC_LAUNCH}" rel="noopener">Payments Canada launch page</a></td></tr>
            </tbody>
          </table></div>
          <p>Payments Canada listed eight active participants in its initial cohort: Wealthsimple, Questbank, Peoples Trust Company, Paramount Commerce, KOHO, DoBusiness.com, Digital Commerce Bank and Bank of America. In the same release, Paramount Commerce described itself as one of Payments Canada's first PSP members. Payments Canada expects the RTR to be available to more than nine in 10 Canadians within the first year after launch.</p>"""),
        ("designation", "What does a prominent payment system designation mean?", f"""          <p>Subsection 4(1) of the <a href="{RTR_PCSA}" rel="noopener">Payment Clearing and Settlement Act</a> (PCSA) lets the Governor designate a clearing and settlement system that could be operated in a manner that poses systemic risk or payments system risk, if the Minister of Finance considers designation to be in the public interest. The Act defines payments system risk as the risk that a disruption or failure of a system could cause a significant adverse effect on economic activity in Canada, either by impairing the ability to make payments or by producing a general loss of confidence in the Canadian payments system.</p>
          <p>In the <a href="{RTR_GAZ}" rel="noopener">Gazette notice</a>, the Governor pointed to the RTR's future role as the clearing and settlement system for Interac e-Transfer, itself a prominent payment system. A disruption or failure of the RTR, the notice says, could impair the ability of individuals and businesses to make payments and could adversely affect confidence in the Canadian payments system.</p>
          <p>The Bank's release lists three effects of the designation:</p>
          <ul>
            <li>The RTR comes under formal Bank of Canada oversight.</li>
            <li>Payments Canada must ensure the RTR adheres to the Bank's risk-management standards, including controls that support its safety and resilience.</li>
            <li>The RTR falls within the Bank's resolution regime, which supports the continuity of critical services if the system ever becomes non-viable.</li>
          </ul>
          <p>The RTR now sits on the Bank's <a href="{RTR_BOC_FMI}" rel="noopener">list of prominent payment systems</a> with Payments Canada's ACSS, Interac e-Transfer, Interac's Inter-Member Network, VisaNet and Mastercard's GCMS and SMS. The Bank says these systems are critical for economic activity in Canada. It does not class them as systemically important.</p>"""),
        ("psps", "Does Bank of Canada oversight under the PCSA reach PSPs?", f"""          <p>The PCSA's tools are aimed at the system and its operator first. Under section 6, the Governor can direct the clearing house of a designated system, here Payments Canada, to take corrective measures and to have participants take them. A directive can go straight to a participant only in three cases: the clearing house fails to comply with a directive, there is no clearing house located in Canada, or the risk comes from a participant's act that the system's by-laws and rules do not cover.</p>
          <p>Subsection 6(3) also sets limits. A directive cannot be made about capital adequacy, investments, corporate governance, ownership structure, relations with customers who are not participants, or any matter not directly related to participation in the system.</p>
          <p>A PSP's own conduct is supervised under other laws. The Bank supervises PSPs under the <a href="{RTR_RPAA}" rel="noopener">Retail Payment Activities Act</a> (RPAA), which requires them to <a href="{RTR_BOC_RP}" rel="noopener">manage operational risks, respond to incidents and protect end-user funds</a>. MSBs and other reporting entities have separate obligations under the <a href="{L_PCMLTFA}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Act</a> (PCMLTFA), which FINTRAC supervises. The Bank's release adds that its oversight role does not extend to consumer protection. It expects designated systems to take appropriate measures to prevent fraud, and it tells fraud victims to report to their financial institution and alert the Canadian Anti-Fraud Centre.</p>"""),
        ("fraud", "Which fraud controls are mandatory on the RTR?", f"""          <p>Payments Canada says Canada is the first G7 country to deploy a real-time payment system with mandatory centralized fraud services for use at launch. Its <a href="{RTR_PC_NEWS}" rel="noopener">launch release</a> lists four controls that work alongside participants' existing fraud controls. Confirmation of payee is available for consumer accounts from day one.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Centralized control at launch</th><th scope="col">Questions for your own program</th></tr></thead>
            <tbody>
              <tr><th scope="row">Confirmation of payee</th><td>Do your customer records hold account names in a form that will match? Who decides what happens when a name doesn't match?</td></tr>
              <tr><th scope="row">A fraud transaction "safety" score</th><td>Who reviews payments with a poor score, and is the decision to release or stop each one recorded?</td></tr>
              <tr><th scope="row">A risk list or repository of fraud risks and indicators</th><td>Does a match lead to a review under your suspicious transaction procedures, as well as a fraud check?</td></tr>
              <tr><th scope="row">A fraud reporting and intelligence platform</th><td>Who reports confirmed fraud, and does what you learn feed your risk assessment?</td></tr>
            </tbody>
          </table></div>
          <p>Payments Canada's <a href="{RTR_PC_PSP}" rel="noopener">PSP participation page</a> says RTR payments are final and irrevocable, except in circumstances set out in the RTR rules, and that there are no chargebacks or reversals.</p>
          <p>A payment can pass every centralized fraud check and still give you reasonable grounds to suspect money laundering or terrorist financing. FINTRAC's <a href="{F_STR}" rel="noopener">suspicious transaction report guidance</a> says there is no monetary threshold, and the report is due as soon as practicable after you complete the measures that establish reasonable grounds to suspect.</p>"""),
        ("checklist", "What should PSPs and MSBs check now?", f"""          <ol>
            <li>Confirm your RPAA registration. Payments Canada lists it as the prerequisite for a PSP's membership application, and paragraph 4(2)(i) of the <a href="{RTR_CPA}" rel="noopener">Canadian Payments Act</a> entitles a PSP that performs retail payment activities to membership if it meets the requirements in the regulations and by-laws. Our <a href="rpaa-registration-guide.html">RPAA registration guide</a> covers the application, and our <a href="real-time-rail-rpaa-digital-wallets.html">guide to Real-Time Rail access</a> sets out the membership, participation and settlement steps that follow.</li>
            <li>If you are a FINTRAC reporting entity, subsection 156(2) of the <a href="{RTR_PCMLTFR}" rel="noopener">PCMLTFR</a> requires you to assess and document the risk of a new development or technology that may affect your clients, business relationships, products, services or delivery channels before you introduce it. Offering RTR payments to your customers is the kind of change this provision addresses, so document the assessment before go-live.</li>
            <li>Check that your <a href="fintrac-ongoing-monitoring-transaction-monitoring.html">ongoing and transaction monitoring</a> works on weekends and overnight, because the rail keeps moving money when your office is closed.</li>
            <li>Review your <a href="rpaa-incident-reporting.html">incident response plan</a> and <a href="rpaa-business-continuity-testing.html">business continuity testing</a> for 24/7 operation, and check that your <a href="rpaa-safeguarding-end-user-funds.html">safeguarding of end-user funds</a> still matches how quickly money now arrives and leaves.</li>
          </ol>
          <p>Our pages on the <a href="rpaa-compliance-program.html">RPAA compliance program</a> and the <a href="compliance-programs.html">FINTRAC compliance program</a> cover the elements each program includes.</p>"""),
    ],
    faqs=[
        ("Is the Real-Time Rail the same as Interac e-Transfer?",
         "No. The RTR is a clearing and settlement system owned and operated by Payments Canada. Interac e-Transfer is a separate system that the Bank of Canada lists as a prominent payment system. The Bank of Canada says the RTR will also clear and settle payments exchanged through Interac e-Transfer, and Payments Canada targets the first e-Transfer migration participants for Q1 2027."),
        ("Can a Real-Time Rail payment be reversed?",
         "Payments Canada's PSP participation page says RTR payments are final and irrevocable, except in circumstances specified in the RTR rules, and that there are no chargebacks or reversals."),
        ("Does the designation mean the Bank of Canada oversees my business under the PCSA?",
         "Generally no. The designation applies to the RTR and to Payments Canada as its clearing house. The Governor can direct a participant only in the cases set out in subsection 6(2) of the PCSA, and subsection 6(3) rules out matters such as a participant's relations with customers who are not participants. Registered PSPs remain supervised by the Bank under the RPAA."),
        ("Do the RTR's fraud services replace FINTRAC suspicious transaction reporting?",
         "No. Payments Canada says its centralized fraud services work alongside participants' own fraud controls. A reporting entity must still submit a suspicious transaction report to FINTRAC as soon as practicable once it has reasonable grounds to suspect, and there is no monetary threshold for that report."),
    ],
    sources=[("Bank of Canada: Bank of Canada designates RTR as a prominent payment system (9 November 2026)", RTR_BOC_NEWS),
             ("Canada Gazette, Part I: Notice of designation to the Canadian Payments Association (21 November 2026)", RTR_GAZ),
             ("Bank of Canada: Regulatory oversight of designated clearing and settlement systems", RTR_BOC_FMI),
             ("Payments Canada: Canada launches the Real-Time Rail (9 November 2026)", RTR_PC_NEWS),
             ("Payments Canada: RTR testing and launch", RTR_PC_LAUNCH),
             ("Payments Canada: Payment service provider participation", RTR_PC_PSP),
             ("Payment Clearing and Settlement Act", RTR_PCSA),
             ("Canadian Payments Act", RTR_CPA),
             ("Retail Payment Activities Act", RTR_RPAA),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations, s. 156(2)", RTR_PCMLTFR),
             ("FINTRAC: Reporting suspicious transactions to FINTRAC", F_STR),
             ("Bank of Canada: Retail payments supervision", RTR_BOC_RP)],
    related=["real-time-rail-rpaa-digital-wallets.html", "rpaa-incident-reporting.html", "rpaa-registration-guide.html"],
)

# ------------------------------------------------------------------ 2026-12-05 Bank of Canada RPAA review decisions
# Update post. Facts checked 5 December 2026 against the Bank of Canada enforcement decisions list and prescribed review
# decisions list (both read 5 December 2026), review decisions GRF0001000 (Equals Money PLC, 11 August 2026) and
# GRF-0001002 (Canada Xchange Group Inc., 25 November 2026), the Bank's supervisory policies "Reviews and appeals" and
# "Issuing public notice of decisions", its 12 June 2026 regulatory news item, and the RPAA and RPAR on Justice Laws
# (current to 2026-11-12).
RD_ENF = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/enforcement-decisions/"
RD_REVIEWS = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/enforcement-decisions/prescribed-review-decisions/"
RD_CX = "https://www.bankofcanada.ca/rps-api/cif2/registry-decisions/RD0001014/grf-0001002--canada-xchange-group-inc.--decision-for-publication--en.pdf"
RD_EQ = "https://www.bankofcanada.ca/rps-api/cif2/registry-decisions/RD0001003/grf0001000--decision--equals--for-web-publication.pdf"
RD_POLICY = "https://www.bankofcanada.ca/2025/01/reviews-and-appeals/"
RD_NOTICE = "https://www.bankofcanada.ca/2024/06/issuing-public-notice-of-decisions/"
RD_NEWS = "https://www.bankofcanada.ca/2026/06/bank-canada-begin-publishing-notices-violation-payment-service-providers/"
RD_RPAA = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
RD_RPAR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"

POSTS["bank-of-canada-rpaa-review-decisions-notice-of-violation.html"] = dict(
    checked="5 December 2026",
    title="Bank of Canada RPAA Review Decisions: Lessons for PSPs | AML Canada",
    desc="Two Bank of Canada RPAA review decisions refused to replace a $0 notice of violation with a warning letter or to skip publication in return for undertakings.",
    crumb="RPAA review decisions",
    h1="Bank of Canada RPAA review decisions: why $0 notices of violation still get published",
    lede="The Bank of Canada has published two review decisions on Retail Payment Activities Act (RPAA) notices of violation, and both reach the same result. A payment service provider (PSP) that admits it operated before registering cannot use a review to swap its notice for a warning letter, or to keep it off the Bank's website in return for undertakings.",
    label="Update · RPAA",
    service="rpaa-registration.html",
    also=["rpaa-compliance-program.html"],
    kind="update",
    date="2026-12-05",
    takeaways=["On review, the Governor's delegate can only decide whether the violation happened and whether to impose the penalty in the notice, a lesser one or none (RPAA subsection 78(2)).",
               "Section 93 of the RPAA requires the Bank to make public the nature of the violation, the PSP's name and the penalty amount, even when the penalty is $0.",
               "Not knowing the law, holding no end-user funds and stopping activity later did not change the outcome. The delegate said the mitigating factors were already reflected in the $0 amount, which is also published.",
               "As of 5 December 2026, the Bank's list shows 15 notices of violation, all under section 23 for operating before registration and all with a $0 penalty."],
    sections=[
        ("decisions", "What did the two Bank of Canada review decisions decide?", f"""          <p>Both cases started with a notice of violation (NOV) under section 23 of the <a href="{RD_RPAA}" rel="noopener">RPAA</a>, which says a PSP must be registered with the Bank before it performs any retail payment activities. Each NOV carried an administrative monetary penalty (AMP) of $0. Each PSP made representations, which triggered a review by the Governor under subsection 78(2). Ron Morrow, the Bank's Executive Director of Payments and Regulatory Oversight, decided both as the Governor's delegate. Neither PSP disputed the violation or the $0 amount.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Point</th><th scope="col">Equals Money PLC</th><th scope="col">Canada Xchange Group Inc.</th></tr></thead>
            <tbody>
              <tr><th scope="row">Location</th><td>United Kingdom</td><td>Coquitlam, British Columbia</td></tr>
              <tr><th scope="row">Applied for registration</th><td>13 January 2026</td><td>27 March 2026</td></tr>
              <tr><th scope="row">NOV issued</th><td>13 May 2026, AMP $0</td><td>30 July 2026, AMP $0</td></tr>
              <tr><th scope="row">What it asked for</th><td>Withdraw the NOV and issue a warning letter</td><td>Do not publish the NOV; accept undertakings</td></tr>
              <tr><th scope="row">Decision</th><td><a href="{RD_EQ}" rel="noopener">GRF0001000</a>, 11 August 2026: no authority, and would refuse anyway</td><td><a href="{RD_CX}" rel="noopener">GRF-0001002</a>, 25 November 2026: no authority, and would refuse anyway</td></tr>
              <tr><th scope="row">Posted by the Bank</th><td>18 August 2026 (updated 29 September 2026)</td><td>4 December 2026</td></tr>
            </tbody>
          </table></div>
          <p>Both are posted on the Bank's <a href="{RD_REVIEWS}" rel="noopener">prescribed review decisions</a> page and linked from its <a href="{RD_ENF}" rel="noopener">enforcement decisions</a> list.</p>"""),
        ("authority", "What can a PSP ask for when it makes representations?", f"""          <p>Once a PSP makes representations under paragraph 77(1)(b), subsection 78(2) says the Governor must decide, on a balance of probabilities, whether the violation was committed and, if so, may impose the penalty set out in the notice, a lesser penalty or no penalty.</p>
          <p>The delegate read that wording as limiting his authority to those two questions. In the Equals decision, he added that the Bank is not required to issue an NOV for every violation, and that it is best placed to choose the enforcement tool at the enforcement stage. Subsection 76(2) lets the Bank issue an NOV, or an NOV with an offer to halve the penalty under a compliance agreement, and the RPAA also provides for revocation of registration.</p>
          <p>The Canada Xchange decision applied the same reasoning to publication: nothing in subsection 78(2) lets the reviewer stop it in return for undertakings. On the reasoning in both decisions, a review can change the finding or the penalty, and it cannot stop publication of a violation that stands.</p>"""),
        ("publication", "Why is a $0 notice of violation still published?", f"""          <p>Subsection 93(1) of the RPAA requires the Bank, as soon as feasible after a violation is deemed or decided, to make public the nature of the violation, the name of the PSP and the amount of any penalty. Subsection 93(2) lets it add the reasons. In the Canada Xchange decision, the delegate said the word "must" imposes an obligation on the Bank.</p>
          <p>The Bank's <a href="{RD_NOTICE}" rel="noopener">public notice policy</a> lists what it publishes after an NOV: the PSP's name, the nature of the violation, the AMP amount, a brief description of the reasons and any compliance agreement. Its <a href="{RD_NEWS}" rel="noopener">12 June 2026 announcement</a> says an NOV is published once the period for making representations has expired, and that the violation is also noted on the PSP's entry in the Registry of PSPs. The enforcement page says decisions stay online for five years. Our guide on <a href="check-bank-of-canada-psp-registration.html">checking a PSP's Bank of Canada registration</a> shows where those entries appear.</p>
          <p>Canada Xchange argued that being publicly named was disproportionate, and Equals argued that the NOV would cause serious and lasting reputational harm out of proportion to the violation. In both decisions, the delegate said the mitigating factors the PSP raised are reflected in the AMP amount, which is also published.</p>"""),
        ("arguments", "Which arguments did the Bank reject, and why?", f"""          <p>Both decisions note that from 8 September 2025, performing retail payment activities without being registered became a designated violation. The delegate found his lack of authority enough to decide each case, but addressed the arguments in case he was wrong.</p>
          <ul>
            <li>Equals said it did not know the RPAA applied until it engaged a law firm in July 2025, and that technical difficulties delayed its application. The decision says ignorance of the law is not a defence, and that Equals, a sophisticated entity that chose the Canadian market, had to understand its obligations. Even accepting that it would have applied by 20 November 2025 without those difficulties, it gave no satisfactory reason for not applying between July and 8 September 2025.</li>
            <li>Both PSPs said no end users were harmed, and Canada Xchange said it held no end-user funds. The delegate said performing retail payment activities before registering has the potential to cause harm, and that the <a href="{RD_RPAR}" rel="noopener">Retail Payment Activities Regulations</a> classify it as a very serious violation. The Equals decision says that classification reflects the fact that consumers cannot benefit from many RPAA protections if a PSP is not registered. Under RPAR paragraph 48(1)(b), a very serious violation carries a penalty of up to $10,000,000.</li>
            <li>Canada Xchange said it stopped retail payment activities on 6 March 2026, though its application of 27 March 2026 said it was in operation, and it gave no evidence for the stop date. Even accepting the date, later compliance did not reduce its responsibility for the period from 8 September 2025 to 6 March 2026.</li>
            <li>Canada Xchange offered undertakings, such as not performing retail payment activities until registered. The delegate said those were promises to do what the law already requires, and could not excuse past non-compliance.</li>
            <li>The Bank had already issued Equals a warning letter, and Canada Xchange a warning, for violating section 104, which required PSPs performing or planning to perform retail payment activities during the transition period to apply within the prescribed period. The delegate called the section 23 violation distinct and more serious, so an NOV was appropriate for that separate violation.</li>
          </ul>"""),
        ("deadlines", "What are the deadlines after an RPAA notice of violation?", f"""          <p>The Bank's <a href="{RD_POLICY}" rel="noopener">reviews and appeals policy</a> says review requests are made through forms in PSP Connect, and that a PSP that has paid the full AMP for a violation can't get a review of that violation.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Step</th><th scope="col">Rule</th><th scope="col">RPAA</th></tr></thead>
            <tbody>
              <tr><th scope="row">Pay or make representations</th><td>Within 30 days after service, or a longer period the Bank specifies</td><td>77(1)(b)</td></tr>
              <tr><th scope="row">Pay the penalty</th><td>Deemed to have committed the violation; proceedings end</td><td>78(1)</td></tr>
              <tr><th scope="row">Do nothing</th><td>Deemed to have committed the violation and liable for the penalty</td><td>78(3)</td></tr>
              <tr><th scope="row">Appeal a review decision</th><td>To the Federal Court within 30 days after the decision is served, or a longer period the Court allows</td><td>84(1)</td></tr>
              <tr><th scope="row">No decision served within 90 days after representations</th><td>Appeal the penalty to the Federal Court within the following 30 days</td><td>84(2)</td></tr>
            </tbody>
          </table></div>
          <p>Our guide to <a href="fintrac-penalties-amps.html">FINTRAC penalties</a> covers FINTRAC's penalty process under the PCMLTFA. Our <a href="psp-connect-guide.html">PSP Connect guide</a> explains the portal where Bank of Canada notices and review forms are handled.</p>"""),
        ("lessons", "What should PSPs and applicants do now?", f"""          <p>Both decisions come from performing retail payment activities before registration, so the main lesson is about timing. Points for any business offering payment services in Canada:</p>
          <ul>
            <li>Confirm whether the RPAA applies, including if you are outside Canada and direct retail payment activities at end users here. Our guide on <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a> walks through the tests.</li>
            <li>Section 23 bars retail payment activities until the Bank registers a PSP, and both NOVs covered periods of activity before registration. If you are in scope and not yet registered, get advice on your own facts about whether any activity can continue while an application is pending. Our <a href="rpaa-registration-guide.html">RPAA registration guide</a> covers the application.</li>
            <li>Keep dated evidence of when you stopped, such as offboarding records and the last payment instruction accepted. Canada Xchange's stop date was not backed by evidence, and it acknowledged its website and apps still described its services, though it said those platforms had since largely been removed.</li>
            <li>If you receive an NOV, the 30-day window for paying or making representations starts on service, unless the Bank specifies a longer period. The delegate found that requests for a warning letter or for no publication fall outside subsection 78(2).</li>
            <li>Equals told the Bank it would have to disclose the NOV to the UK Financial Conduct Authority and in future regulatory applications, so check what your other regulators and banking partners require.</li>
          </ul>"""),
    ],
    faqs=[("Can a PSP stop the Bank of Canada from publishing an RPAA notice of violation?", "Not by offering undertakings. Once a PSP is deemed to have committed a violation, or a review decides it did, section 93 of the RPAA requires the Bank to make public the nature of the violation, the PSP's name and the penalty amount. In the Canada Xchange decision, the Governor's delegate found that a review under subsection 78(2) gives no power to prevent that in return for undertakings."),
          ("Can the Bank of Canada replace a notice of violation with a warning letter on review?", "Not according to the Equals Money decision of 11 August 2026, in which the delegate found that subsection 78(2) only allows a decision on whether the violation was committed and on the penalty: the amount in the notice, a lesser amount or none."),
          ("What happens if a PSP pays the penalty in an RPAA notice of violation?", "Under subsection 78(1) of the RPAA, the PSP is deemed to have committed the violation and the proceedings end. The Bank's reviews and appeals policy says a PSP that has paid the full penalty for a violation is not eligible for a review of it."),
          ("Can a PSP appeal a Bank of Canada review decision?", "Yes. Subsection 84(1) of the RPAA allows an appeal to the Federal Court within 30 days after the notice of decision is served, or within a longer period the Court allows."),
          ("How many RPAA notices of violation has the Bank of Canada published?", "As of 5 December 2026, its enforcement decisions page lists 15 notices of violation. Each is for performing retail payment activities before registration under section 23, and each carries a $0 penalty.")],
    sources=[("Bank of Canada, Enforcement decisions", RD_ENF),
             ("Bank of Canada, Prescribed review decisions", RD_REVIEWS),
             ("Bank of Canada, Review decision GRF-0001002, Canada Xchange Group Inc. (25 November 2026)", RD_CX),
             ("Bank of Canada, Review decision GRF0001000, Equals Money PLC (11 August 2026)", RD_EQ),
             ("Bank of Canada, Reviews and appeals (supervisory policy)", RD_POLICY),
             ("Bank of Canada, Issuing public notice of decisions (supervisory policy)", RD_NOTICE),
             ("Bank of Canada, Bank of Canada to begin publishing Notices of Violation by Payment Service Providers (12 June 2026)", RD_NEWS),
             ("Retail Payment Activities Act", RD_RPAA),
             ("Retail Payment Activities Regulations", RD_RPAR)],
    related=["rpaa-registration-guide.html", "who-must-register-psp-rpaa.html", "check-bank-of-canada-psp-registration.html"],
)

# ------------------------------------------------------------------ 2026-12-03 RPAA digital wallet payment function in force
# Update post. Facts checked 3 December 2026 against the Bank of Canada regulatory news item of 2 December 2026,
# Orders in Council P.C. 2026-1165 to 2026-1168 (27 November 2026), the Bank's supervisory policy "Mobile wallets under
# the RPAA" (2 December 2026), "Criteria for registering payment service providers" (updated 2 December 2026), the RPAA
# and RPAR on Justice Laws, the Bank's enforcement decisions list and the Canada Gazette, Part II index of 2 December 2026.
DW_NEWS = "https://www.bankofcanada.ca/2026/12/the-government-of-canada-publishes-orders-in-council-bringing-into-force-amendments-related-to-the-retail-payment-activities-act/"
DW_WALLET = "https://www.bankofcanada.ca/2026/12/mobile-wallets-under-the-retail-payment-activities-act/"
DW_CRIT = "https://www.bankofcanada.ca/2026/12/criteria-for-registering-payment-service-providers/"
DW_NOTICE = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/Notice-of-significant-change-or-new-activity.pdf"
DW_OIC1165 = "https://orders-in-council.canada.ca/attachment.php?attach=49376&lang=en&pc-number=2026-1165"
DW_OIC1166 = "https://orders-in-council.canada.ca/attachment.php?attach=49377&lang=en&pc-number=2026-1166"
DW_OIC1167 = "https://orders-in-council.canada.ca/attachment.php?attach=49378&lang=en&pc-number=2026-1167"
DW_OIC1168 = "https://orders-in-council.canada.ca/attachment.php?attach=49379&lang=en&pc-number=2026-1168"
DW_RPAA = "https://laws-lois.justice.gc.ca/eng/acts/r-7.36/FullText.html"
DW_RPAR = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"
DW_ENF = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/enforcement-decisions/"
DW_HUB = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/"
DW_GAZ = "https://gazette.gc.ca/rp-pr/p2/2026/2026-12-02/html/index-eng.html"
DW_CRYPTO = "https://www.bankofcanada.ca/2024/10/case-scenarios-about-providers-of-services-backed-by-cryptocurrencies/"

POSTS["rpaa-digital-wallet-payment-function-in-force.html"] = dict(
    checked="3 December 2026",
    title="RPAA Digital Wallet Rule in Force: What PSPs Should Check | AML Canada",
    desc="The RPAA's sixth payment function, covering encrypted or tokenized payment instruments and private keys, took effect 1 December 2026. Fees start 1 January 2027.",
    crumb="RPAA digital wallet rule in force",
    h1="RPAA digital wallet payment function in force from 1 December 2026: what PSPs should check",
    lede="Since 1 December 2026, the Retail Payment Activities Act (RPAA) has a sixth payment function: the transmission or maintenance of an end user's encrypted or tokenized payment instrument or private key. The Bank of Canada says this covers activities commonly performed by mobile and digital wallets, and its new policy says mobile wallet providers are payment service providers (PSPs) when they receive, transmit or store information that lets end users make electronic funds transfers. The Bank may take enforcement action against PSPs that fail to apply for registration. Separately, the RPAA assessment fee provisions come into force on 1 January 2027.",
    label="Update · RPAA",
    service="rpaa-registration.html",
    also=["rpaa-compliance-program.html"],
    kind="update",
    date="2026-12-03",
    takeaways=["Order in Council P.C. 2026-1165 brought section 604 of the Budget 2025 Implementation Act, No. 1 into force on 1 December 2026, adding the tokenized instrument and private key payment function to the RPAA.",
               "The Bank of Canada's 2 December 2026 policy says mobile wallet providers that receive, transmit or store payment information for end users are PSPs, and that it may take enforcement action against PSPs that fail to apply for registration.",
               "The Bank's updated registration criteria list four yes-or-no questions on tokens and encryption. One yes means you are likely performing the new function.",
               "Annual assessment fee provisions start on 1 January 2027 and the Bank will collect fees in 2027. The fee regulations were not in the 2 December 2026 issue of the Canada Gazette, Part II."],
    sections=[
        ("what-changed", "What changed on 1 December 2026?", f"""          <p>On 27 November 2026, the Governor in Council made four orders on the RPAA and Bank of Canada fees. The Bank of Canada <a href="{DW_NEWS}" rel="noopener">announced them on 2 December 2026</a>. The table sets out each one.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Order</th><th scope="col">What it does</th><th scope="col">Date</th></tr></thead>
            <tbody>
              <tr><th scope="row"><a href="{DW_OIC1165}" rel="noopener">P.C. 2026-1165</a></th><td>Brings into force section 604 of the Budget 2025 Implementation Act, No. 1 (S.C. 2026, c. 3), which adds the sixth payment function</td><td>1 December 2026</td></tr>
              <tr><th scope="row"><a href="{DW_OIC1166}" rel="noopener">P.C. 2026-1166</a></th><td>Brings into force subsection 20(1) and sections 21 and 23 to 25 of the Spring Economic Update 2026 Implementation Act (S.C. 2026, c. 22)</td><td>1 January 2027</td></tr>
              <tr><th scope="row"><a href="{DW_OIC1167}" rel="noopener">P.C. 2026-1167</a></th><td>Makes Regulations Amending the Retail Payment Activities Regulations</td><td>Made 27 November 2026</td></tr>
              <tr><th scope="row"><a href="{DW_OIC1168}" rel="noopener">P.C. 2026-1168</a></th><td>Makes the Bank of Canada Assessment of Fees Regulations</td><td>Made 27 November 2026</td></tr>
            </tbody>
          </table></div>
          <p>The text of the two sets of regulations was not in the <a href="{DW_GAZ}" rel="noopener">2 December 2026 issue of the Canada Gazette, Part II</a>. The Bank says it will explain the fee requirements once the amendments are published there. As of 3 December 2026, the Justice Laws <a href="{DW_RPAA}" rel="noopener">consolidation of the RPAA</a> still lists five payment functions and shows the new paragraph among amendments not yet in force, so read the order together with the Act until the consolidation catches up.</p>"""),
        ("new-function", "What is the sixth RPAA payment function?", f"""          <p>Section 604 adds paragraph (f) to the definition of "payment function" in section 2 of the RPAA: "the transmission or maintenance of an end user's encrypted or tokenized payment instrument or an end user's private key, whether or not the private key is encrypted or tokenized."</p>
          <p>The Bank's <a href="{DW_CRIT}" rel="noopener">registration criteria</a>, updated on 2 December 2026, split it into two elements: tokenized or encrypted payment instruments, and private keys. You transmit or maintain a tokenized or encrypted payment instrument if you send, receive, store or otherwise facilitate the use of payment credentials and related payment information in an encrypted or tokenized format. The Bank says it may address private keys in future guidance.</p>
          <p>Order P.C. 2026-1165 names section 604 only. Section 605 of the same Act, which would add prescribed recipients for some incident notices, was not brought into force by it.</p>
          <p>The RPAA still applies only to a business that performs a payment function as a service that is not incidental to another business, for an electronic funds transfer in Canadian dollars, another fiat currency or a prescribed unit, within the Act's geographic scope. Our guide on <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a> works through those other tests.</p>"""),
        ("four-questions", "How do you know if you perform the new payment function?", f"""          <p>The Bank's criteria give four assessment questions. If you answer yes to any of them, the Bank says you are likely maintaining or transmitting tokenized or encrypted payment instruments.</p>
          <ol>
            <li>Do you store information or perform activities that support the use of a tokenized payment credential? Examples include generating a token, vaulting the credentials, keeping a table of correspondence, token resolution, detokenizing, and managing keys or cryptograms for the token.</li>
            <li>Do you send, receive or otherwise facilitate the transmission of a token or related information, such as a cryptogram or decryption key, through APIs, iframes, mobile SDKs, a network or another interface?</li>
            <li>Do you encrypt or decrypt payment credentials, or store encrypted credentials or related information to enable future electronic funds transfers?</li>
            <li>Do you send, receive or otherwise facilitate the transmission of encrypted payment credentials or related information, including through the encrypted channel where payment data is first captured?</li>
          </ol>
          <p>The Bank adds that a business maintaining tokenized instruments likely also maintains an account for end users, and one transmitting them likely also facilitates instructions for electronic funds transfers. Your scoping memo may therefore need to cover more than one function.</p>"""),
        ("mobile-wallets", "What does the Bank of Canada say about mobile wallets?", f"""          <p>The Bank's supervisory policy <a href="{DW_WALLET}" rel="noopener">Mobile wallets under the Retail Payment Activities Act</a> (2 December 2026) states its position that mobile wallet providers are PSPs when they receive, transmit or store information that enables end users to make electronic funds transfers, including in tokenized or encrypted form. This applies even when a third-party PSP initiates the transaction.</p>
          <p>The policy describes two stages:</p>
          <ul>
            <li>When a user adds a card, the provider takes part in getting the token issued and delivered, which is the new sixth function. If it keeps an ongoing role in storing the token, it may also maintain an account for the end user.</li>
            <li>When a user pays online or a merchant charges a stored token, the provider makes the credential available and passes payment data, which the Bank treats as the authorization or transmission of an electronic funds transfer instruction as well as the sixth function.</li>
          </ul>
          <p>The Bank's view is that a mobile wallet is not incidental to another service. It says the wallet is a distinct payment service, marketed as a payment method, and not needed to run a phone or device. The policy asks providers of smartphones and other connected devices to assess their payment offerings, says the Bank intends to monitor this segment, and warns that it may take enforcement action against PSPs that fail to apply for registration.</p>"""),
        ("business-models", "Which business models could the sixth function cover?", f"""          <p>The table below is our reading of the Bank's criteria and mobile wallet policy, not a list published by the Bank. It names business models, not companies. Being on it does not mean a business must register: each one still has to pass the incidental test, the currency test and the geographic scope, and some, such as banks, credit unions and agents acting for a registered PSP, are excluded.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Business model</th><th scope="col">Why the sixth function may apply</th></tr></thead>
            <tbody>
              <tr><th scope="row">Mobile and device wallets</th><td>The Bank's policy says wallet providers take part in getting a card token issued and delivered, and pass payment data when the user pays. It counts the wallet app and its supporting software, hardware and APIs.</td></tr>
              <tr><th scope="row">Payment gateways and processors that tokenize cards</th><td>Generating tokens, vaulting card details for card-on-file or recurring billing, and resolving tokens to authorize a payment are all on the Bank's first assessment question.</td></tr>
              <tr><th scope="row">Standalone token vaults and tokenization services</th><td>Storing payment credentials or the table of correspondence between tokens and card numbers is one of the Bank's examples of maintaining a tokenized instrument.</td></tr>
              <tr><th scope="row">Token service providers, including card network token services</th><td>The Bank's wallet policy describes the card network issuing the payment token. Generating a token and managing its cryptograms and keys fall under the first question.</td></tr>
              <tr><th scope="row">Checkout SDKs, hosted payment fields and payment APIs</th><td>The second and fourth questions cover passing tokens or encrypted card data through APIs, iframes, mobile SDKs or other interfaces.</td></tr>
              <tr><th scope="row">Point-of-sale and terminal providers with encrypted card capture</th><td>The fourth question names the encrypted channel where payment data is first captured.</td></tr>
              <tr><th scope="row">Custodial crypto wallets and key management services</th><td>The private key element can apply, but only to a payment function tied to a transfer in Canadian dollars, a foreign currency or a prescribed unit. See the note below.</td></tr>
            </tbody>
          </table></div>
          <p><strong>A note on crypto and private keys.</strong> The new function names private keys, but it does not change the RPAA's currency test. In its <a href="{DW_CRYPTO}" rel="noopener">case scenarios on services backed by cryptocurrencies</a>, the Bank found that an exchange dealing only in cryptocurrencies performs no retail payment activity and does not need to register, and that a crypto exchange's fiat functions can be incidental or excluded as securities-related. A crypto business that offers payments in Canadian dollars or a foreign currency, such as a crypto-backed prepaid card, was found to be a PSP. The Bank says it may address private keys in future guidance. The current Retail Payment Activities Regulations prescribe no unit, and the 27 November 2026 amendments have not been published yet, so check them when they appear. The Bank has not said anything about self-custody wallets where the provider never holds or sends the user's key.</p>"""),
        ("what-to-do", "What should PSPs and fintechs do now?", f"""          <p>Section 23 of the <a href="{DW_RPAA}" rel="noopener">RPAA</a> requires a PSP to be registered before it performs any retail payment activities. The Bank's <a href="{DW_ENF}" rel="noopener">enforcement decisions list</a> includes a recent section 23 case. On 1 December 2026 it published a notice of violation issued to Sentvia Services Ltd. on 23 October 2026, under section 23, with a total penalty of $0 because the company had applied for registration. Every notice on the list as of 3 December 2026 is for section 23.</p>
          <p>A practical order of work:</p>
          <ol>
            <li>List every product feature that creates, stores, resolves or passes tokens or encrypted card data for end users, including SDKs, iframes and APIs you supply to merchants.</li>
            <li>Run each feature through the four questions and the incidental test. Record the result, the date and the Bank documents you relied on.</li>
            <li>If you are not registered and the answer is yes, prepare an application in <a href="{DW_HUB}" rel="noopener">PSP Connect</a>, the Bank's online portal. Our <a href="rpaa-registration-guide.html">RPAA registration guide</a> covers the steps.</li>
            <li>If you are already registered, check whether you are adding a new retail payment activity. RPAA subsection 22(1) requires notice before you perform one, and section 20 of the <a href="{DW_RPAR}" rel="noopener">Retail Payment Activities Regulations</a> requires it at least five business days ahead through the Bank's electronic system. The Bank's announcement links its <a href="{DW_NOTICE}" rel="noopener">notice of significant change or new activity</a> form.</li>
            <li>Bring token vaults, key management and the third parties behind them into your <a href="rpaa-compliance-frameworks.html">risk management and incident response framework</a>.</li>
          </ol>
          <p>Wallet features and Real-Time Rail access are covered together in our earlier guide on <a href="real-time-rail-rpaa-digital-wallets.html">RTR access and the digital wallet amendment</a>, written before this order was made.</p>"""),
        ("fees", "When will PSPs pay RPAA assessment fees?", f"""          <p>The Bank's 2 December 2026 announcement says provisions on annual assessment fees for registered PSPs come into force on 1 January 2027, with consequential amendments to the Bank of Canada Act and the Bank of Canada Assessment of Fees Regulations, and that the Bank will collect assessment fees in 2027.</p>
          <p>The fee regulations were made by P.C. 2026-1168 on 27 November 2026 and were not in the 2 December 2026 issue of the Canada Gazette, Part II. Registered PSPs should plan for assessment fees in 2027. The next <a href="rpaa-annual-report.html">RPAA annual report</a> is due by 31 March 2027, under section 18 of the regulations.</p>"""),
    ],
    faqs=[("Is the RPAA digital wallet amendment in force?", "Yes. Order in Council P.C. 2026-1165 fixed 1 December 2026 as the day section 604 of the Budget 2025 Implementation Act, No. 1 came into force. It adds the transmission or maintenance of an end user's encrypted or tokenized payment instrument or private key as a sixth payment function."),
          ("Do mobile wallet providers need to register with the Bank of Canada?", "The Bank's 2 December 2026 policy says mobile wallet providers are PSPs when they receive, transmit or store information that enables end users to make electronic funds transfers, and that it may take enforcement action against PSPs that fail to apply for registration. Each provider still has to apply the Act's tests to its own services."),
          ("Does a payment gateway that tokenizes card data now need RPAA registration?", "It may. Under the Bank's updated criteria, generating, vaulting or passing tokens or encrypted credentials for end users points to the new function. Registration also depends on the incidental test and the RPAA's geographic scope."),
          ("Does the private key element bring crypto wallets under the RPAA?", "Only where the payment function relates to a transfer in Canadian dollars, a foreign currency or a prescribed unit. The Bank's case scenarios say an exchange dealing only in cryptocurrencies performs no retail payment activity, and no unit is prescribed in the current regulations. The Bank says it may address private keys in future guidance."),
          ("We are already a registered PSP. Do we need to tell the Bank about the new function?", "If you will perform a new retail payment activity, RPAA subsection 22(1) requires notice before you start, and the regulations set at least five business days through the Bank's electronic system. The Bank's 2 December 2026 announcement links its notice of significant change or new activity form."),
          ("When do RPAA assessment fees start?", "The fee provisions come into force on 1 January 2027 and the Bank says it will collect assessment fees in 2027. The fee regulations were not in the 2 December 2026 issue of the Canada Gazette, Part II.")],
    sources=[("Bank of Canada, Orders in Council bringing into force amendments related to the RPAA (2 December 2026)", DW_NEWS),
             ("Bank of Canada, Mobile wallets under the Retail Payment Activities Act", DW_WALLET),
             ("Bank of Canada, Criteria for registering payment service providers (updated 2 December 2026)", DW_CRIT),
             ("Bank of Canada, Case scenarios about providers of services backed by cryptocurrencies", DW_CRYPTO),
             ("Bank of Canada, Notice of significant change or new activity (form)", DW_NOTICE),
             ("Order in Council P.C. 2026-1165", DW_OIC1165),
             ("Order in Council P.C. 2026-1166", DW_OIC1166),
             ("Order in Council P.C. 2026-1167", DW_OIC1167),
             ("Order in Council P.C. 2026-1168", DW_OIC1168),
             ("Retail Payment Activities Act", DW_RPAA),
             ("Retail Payment Activities Regulations", DW_RPAR),
             ("Bank of Canada, Enforcement decisions", DW_ENF),
             ("Bank of Canada, Retail payments supervision (PSP Connect)", DW_HUB),
             ("Canada Gazette, Part II, 2 December 2026 index", DW_GAZ)],
    related=["who-must-register-psp-rpaa.html", "real-time-rail-rpaa-digital-wallets.html", "rpaa-registration-guide.html"],
)

# ------------------------------------------------------------------ 2026-12-01 Bill S-8 (Combatting Financial Crimes and Drug Trafficking Act)
# Update post. Facts checked 1 December 2026 against the Department of Finance news release and backgrounder of
# 3 November 2026, LEGISinfo for Bill S-8 (45-1), the first reading text of Bill S-8, the PCMLTFA (current to
# 2026-11-12) and the Interpretation Act s. 5(4).
S8_NR = "https://www.canada.ca/en/department-finance/news/2026/11/canada-minister-champagne-table-legislation-cracking-down-on-financial-crime-and-the-illicit-use-of-mail.html"
S8_BG = "https://www.canada.ca/en/department-finance/news/2026/11/protecting-canadians-from-financial-crimes-and-safeguarding-the-integrity-of-the-financial-and-postal-systems.html"
S8_LEGIS = "https://www.parl.ca/legisinfo/en/bill/45-1/s-8"
S8_TEXT = "https://www.parl.ca/documentviewer/en/45-1/bill/S-8/first-reading"
S8_REGREG = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-121/FullText.html"
S8_INTERP = "https://laws-lois.justice.gc.ca/eng/acts/I-21/page-1.html"

POSTS["bill-s-8-msb-registration-changes-canada.html"] = dict(
    checked="1 December 2026",
    title="Bill S-8: What Canada's New AML Bill Means for MSBs | AML Canada",
    desc="Bill S-8 would add FINTRAC refusal grounds, a 90-day start-up filing, ministerial review powers and criminal record checks for 5% owners of Canadian MSBs.",
    crumb="Bill S-8 and MSBs",
    h1="Bill S-8: what the Combatting Financial Crimes and Drug Trafficking Act means for MSBs",
    lede="Bill S-8, the Combatting Financial Crimes and Drug Trafficking Act, would tighten FINTRAC registration for money services businesses (MSBs). It adds new grounds to refuse or revoke a registration, requires newly registered MSBs to tell FINTRAC within 90 days whether they have started operating and which accounts they use, gives the Minister of Finance power to review registrations, and lowers the ownership threshold for criminal record checks from 20% to 5%. The government introduced the bill in the Senate on 3 November 2026. As of 1 December 2026 it is at committee stage in the Senate and is not yet law.",
    label="Update · Regulation",
    service="msb-registration.html",
    also=["compliance-programs.html", "outsourced-compliance-officer.html"],
    kind="update",
    date="2026-12-01",
    takeaways=["Bill S-8 had first reading in the Senate on 3 November 2026 and went to the Standing Senate Committee on Banking, Commerce and the Economy on 26 November 2026. It has not reached the House of Commons.",
               "FINTRAC would have to deny an application or revoke a registration if it has reasonable grounds to believe an MSB gave false or misleading information, including by omission.",
               "A newly registered MSB would have 90 days to tell FINTRAC whether it has started any registered activity and to list the accounts it uses for MSB services. If by then it has not started any registered activity or has not given the account details, it is deemed to have ceased all of its registered activities.",
               "Criminal record checks would cover anyone who owns or controls 5% or more of an MSB, down from 20%. That change and the 90-day filing would start 90 days after royal assent."],
    sections=[
        ("what", "What is Bill S-8?", f"""          <p>Bill S-8 is a Senate government bill. Its short title is the Combatting Financial Crimes and Drug Trafficking Act. The Department of Finance <a href="{S8_NR}" rel="noopener">announced the bill on 3 November 2026</a>, the day it received first reading in the Senate.</p>
          <p>Part 1 of the <a href="{S8_TEXT}" rel="noopener">bill</a> amends the Proceeds of Crime (Money Laundering) and Terrorist Financing Act (PCMLTFA) and three sets of regulations made under it. The Department's <a href="{S8_BG}" rel="noopener">backgrounder</a> lists five measures, covering MSBs, crypto ATMs, large cash transactions, the mail system and information sharing.</p>
          <p>The backgrounder says Canada's 2025 National Risk Assessment finds MSBs "highly vulnerable" to money laundering and terrorist financing.</p>
          <p>According to <a href="{S8_LEGIS}" rel="noopener">LEGISinfo</a>, the Senate completed second reading on 26 November 2026 and referred the bill to the Standing Senate Committee on Banking, Commerce and the Economy the same day. Report stage, third reading and every House of Commons stage are still ahead, and the bill can be amended at any of them.</p>"""),
        ("registration", "How would Bill S-8 change FINTRAC registration?", f"""          <p>Section 11.11 of the <a href="{L_PCMLTFA}" rel="noopener">PCMLTFA</a> lists who is not eligible to register with FINTRAC. Clause 11 of the bill adds five grounds:</p>
          <ul>
            <li>a person or entity named in a ministerial directive under new section 11.206 that, if reviewed, the Minister has confirmed;</li>
            <li>a payment service provider refused or revoked under the Retail Payment Activities Act for national security reasons;</li>
            <li>a person or entity subject to a compliance order under subsection 73.17(1) of the PCMLTFA that is not making substantial progress in meeting its terms;</li>
            <li>a person or entity whose application was denied, or whose registration was revoked, and that has not remedied the reason;</li>
            <li>a person or entity acting on behalf of, or in concert with, someone in the previous group.</li>
          </ul>
          <p>The backgrounder says the goal of these changes is to prevent "the registration and re-registration of non-compliant and criminal MSBs". The bill also says FINTRAC shall deny an application, or revoke a registration, if it has reasonable grounds to believe the applicant gave false or misleading information, including by omission. Our guide on <a href="msb-registration-refused-revoked.html">MSB registration refusals and revocations</a> explains how the current process works.</p>
          <p>The bill adds an item to Schedule 1 of the <a href="{S8_REGREG}" rel="noopener">Registration Regulations</a>. Applicants would give any licence, registration or authorization number issued to them by a federal or provincial body that supervises, regulates or licenses them.</p>"""),
        ("start-up", "What would newly registered MSBs have to tell FINTRAC?", f"""          <p>New sections 11.191 to 11.193 add duties after registration:</p>
          <ul>
            <li>Within 90 days after registration, confirm whether you have started any of the activities you registered for.</li>
            <li>Within the same 90 days, give the name, address, account number and branch or transit number of every financial entity, and every entity outside Canada that provides financial services, where you hold an account used to provide MSB services.</li>
            <li>Within 90 days, give FINTRAC a list of the registered activities you are carrying out.</li>
            <li>At least 30 days before you start an activity that requires registration but is not in your registration, notify FINTRAC.</li>
          </ul>
          <p>If an MSB has not started any registered activity, or has not given the account details, by the deadline, it is deemed to have ceased all of its registered activities. FINTRAC can extend the deadline if it is satisfied that the business is making substantial progress towards starting. False or misleading information in these filings, or in a change filed under section 11.2, would lead to revocation.</p>
          <p>Under the amended AMP Regulations, missing the 90-day confirmation or account details would be a serious violation, and the activity list and 30-day notice would be minor ones. Our guide on <a href="how-to-register-msb-canada.html">how to register an MSB</a> covers the steps up to registration.</p>"""),
        ("minister", "What new powers would the Minister of Finance have?", f"""          <p>New section 11.202 lets the Minister review an application or a registration "for reasons related to national security or to safeguarding the integrity of Canada's financial system". The amended Registration Regulations would set the review period at 180 days, which the Minister can extend by further 180-day periods. The Minister could also:</p>
          <ul>
            <li>require more information from an applicant or registered MSB;</li>
            <li>require undertakings, impose conditions, or direct a business to take or stop taking measures, including by temporary order;</li>
            <li>direct FINTRAC that a person or entity is not eligible for registration;</li>
            <li>direct FINTRAC to suspend consideration of all registration and renewal applications, or those from a specified class, for a set period.</li>
          </ul>
          <p>A business refused or revoked because of a ministerial directive could apply to the Minister for a review within 30 days. A refusal tied to the Retail Payment Activities Act ground would have neither review, and refusals on other grounds would still go to FINTRAC's Director. People designated by the Minister could examine records, and enter places where they believe relevant records are kept, to check compliance with undertakings, conditions and orders.</p>
          <p>The backgrounder says the bill would also let the Minister require enhanced due diligence on, or limit or prohibit, certain domestic transactions in prescribed circumstances. Our guide to <a href="fintrac-travel-rule-ministerial-directives.html">ministerial directives</a> covers the ones in force.</p>"""),
        ("ownership", "What changes for owners and criminal record checks?", f"""          <p>Today an MSB entity applying for registration must file criminal record documents for its chief executive officer, president, directors and each person who owns or controls, directly or indirectly, 20% or more of the entity or its shares (PCMLTFA paragraph 11.12(1)(c)). Clause 35 of the bill replaces "20%" with "5%" in that paragraph, in the ineligibility ground in paragraph 11.11(1)(e) and in the agent checks in paragraph 9.93(2)(b). Clause 42 makes the same change in the Registration Regulations.</p>
          <p>An MSB with several minority investors would need documents for more people, and so would an MSB that reviews the owners of its agents. Our guide on <a href="fintrac-msb-change-of-ownership.html">FINTRAC MSB change of ownership</a> covers how ownership changes are reported now.</p>"""),
        ("cash-atm", "How do the cash and crypto ATM measures affect MSBs?", f"""          <p>New section 77.5 would make it an offence for a person or entity engaged in a business to accept a cash payment, donation or deposit of $10,000 or more in a single transaction or in a prescribed series of related transactions. The exceptions cover banks, credit unions, trust and loan companies, certain government entities, and anything prescribed by regulation. MSBs are not on that list, so their position will depend on the regulations. MSBs file <a href="large-cash-transaction-report-canada.html">large cash transaction reports</a> for cash of $10,000 or more today.</p>
          <p>Anyone operating a crypto ATM would have to keep records and verify identity for each transaction, except in prescribed circumstances, cap each person or entity at $1,000 per machine in 24 consecutive hours, report each machine transaction to FINTRAC within 15 days, and give FINTRAC details of each machine, such as its location and the source of its cash. Operating a crypto ATM without a licence from the province where it is located, or knowingly hosting one or loading or collecting its cash, would become an offence 18 months after royal assent, with fines of up to $5,000,000 and up to five years in prison on indictment.</p>"""),
        ("timeline", "When would the changes apply?", f"""          <p>Section 51 of the bill staggers the start dates. Under <a href="{S8_INTERP}" rel="noopener">subsection 5(4) of the Interpretation Act</a>, provisions without a later date take effect on royal assent.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">When</th><th scope="col">What starts</th></tr></thead>
            <tbody>
              <tr><th scope="row">Royal assent</th><td>New ineligibility grounds, ministerial powers, denial for false information</td></tr>
              <tr><th scope="row">90 days after</th><td>Start-up filings, 30-day notice, 5% threshold, licence numbers, crypto ATM records, identity checks and $1,000 limit</td></tr>
              <tr><th scope="row">180 days after</th><td>Crypto ATM transaction reports and machine details</td></tr>
              <tr><th scope="row">18 months after</th><td>Unlicensed crypto ATM offence</td></tr>
              <tr><th scope="row">Order in council</th><td>$10,000 cash offence and third-party cash deposit ban</td></tr>
            </tbody>
          </table></div>"""),
        ("prepare", "What can MSBs do now?", """          <p>These steps are AML Canada's reading of the bill as introduced, which may still be amended.</p>
          <ul>
            <li>Map your ownership chain down to 5% and identify who would need a criminal record document.</li>
            <li>Check that your FINTRAC registration details are complete and current, since an omission could become a ground for revocation.</li>
            <li>If you are registering, plan to start a registered activity and have your MSB account details ready within 90 days.</li>
            <li>If you accept cash of $10,000 or more, watch for the regulations under section 77.5.</li>
          </ul>
          <p>Our <a href="msb-registration.html">MSB registration service</a> covers FINTRAC applications and change filings.</p>"""),
    ],
    faqs=[("Is Bill S-8 law yet?", "No. As of 1 December 2026, Bill S-8 has passed second reading in the Senate and is before the Standing Senate Committee on Banking, Commerce and the Economy. It still needs report stage and third reading in the Senate, all stages in the House of Commons, and royal assent."),
          ("Would Bill S-8 ban MSBs from accepting $10,000 or more in cash?", "The bill makes it an offence for a person or entity engaged in a business to accept a cash payment, donation or deposit of $10,000 or more. The exceptions name banks, credit unions, trust and loan companies and certain government entities, not MSBs, but regulations can exempt other persons, entities or classes of payment. The offence starts on a date set by order in council."),
          ("Who would need a criminal record check under Bill S-8?", "For an MSB entity, the chief executive officer, the president, the directors and each person who owns or controls, directly or indirectly, 5% or more of the entity or its shares. The current threshold is 20%."),
          ("What happens if a new MSB does not start operating within 90 days?", "Under proposed section 11.191, an MSB that has not started any registered activity, or has not given FINTRAC the details of the accounts it uses for MSB services, within 90 days after registration is deemed to have ceased all registered activities. FINTRAC can extend the deadline if the business is making substantial progress."),
          ("Could the Minister of Finance cancel an MSB's registration?", "Not directly. The Minister could issue a directive that makes a person or entity ineligible for registration for reasons related to national security or the integrity of Canada's financial system, for failing to comply with an information request, undertaking, condition or order, or for giving the Minister false or misleading information. FINTRAC would then deny the application or revoke the registration, and the business could ask the Minister for a review within 30 days.")],
    sources=[("Department of Finance Canada, news release on Bill S-8 (3 November 2026)", S8_NR),
             ("Department of Finance Canada, Backgrounder: Protecting Canadians from financial crimes (3 November 2026)", S8_BG),
             ("Parliament of Canada, LEGISinfo: Bill S-8 (45th Parliament, 1st session)", S8_LEGIS),
             ("Bill S-8, first reading text (3 November 2026)", S8_TEXT),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations", L_PCMLTFR),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Registration Regulations", S8_REGREG),
             ("Interpretation Act, section 5", S8_INTERP)],
    related=["msb-registration-refused-revoked.html", "fintrac-msb-change-of-ownership.html", "fintrac-travel-rule-ministerial-directives.html"],
)

# ------------------------------------------------------------------ 2026-11-29 Consumer-driven banking accreditation (Bank of Canada drafts)
# Update post. Facts checked 29 November 2026 against the Bank of Canada news item of 2 November 2026, its consultation
# page, the two draft accreditation guidelines (October 2026 PDFs), the proposed Consumer-Driven Banking Regulations
# (Canada Gazette, Part I, 27 June 2026) and the Department of Finance designations (Canada Gazette, Part I, 21 November 2026).
CD_NEWS = "https://www.bankofcanada.ca/2026/11/bank-of-canada-launches-consultation-on-draft-supervisory-guidelines-related-to-accreditation/"
CD_CONSULT = "https://www.bankofcanada.ca/regulatory-oversight/consumer-driven-banking/consultation-on-draft-supervisory-guidelines-for-consumer-driven-banking-supervision/"
CD_HUB = "https://www.bankofcanada.ca/regulatory-oversight/consumer-driven-banking/"
CD_PE = "https://www.bankofcanada.ca/wp-content/uploads/2026/10/Participating-entity-accreditation-application-requirements-under-the-Consumer-Driven-Banking-Act.pdf"
CD_TPSP = "https://www.bankofcanada.ca/wp-content/uploads/2026/10/Third-party-service-provider-accreditation-application-requirements-under-the-Consumer-Driven-Banking-Act.pdf"
CD_REGS = "https://gazette.gc.ca/rp-pr/p1/2026/2026-06-27/html/reg3-eng.html"
CD_DESIG = "https://gazette.gc.ca/rp-pr/p1/2026/2026-11-21/html/notice-avis-eng.html"
CD_ACT = "https://laws-lois.justice.gc.ca/eng/acts/C-36.78/FullText.html"

POSTS["consumer-driven-banking-accreditation-psp-bank-of-canada.html"] = dict(
    checked="29 November 2026",
    title="Consumer-Driven Banking Accreditation for PSPs | AML Canada",
    desc="Bank of Canada draft consumer-driven banking accreditation guidelines: the PSP pathway, security, insurance and good-character checks. Comments due 8 Dec 2026.",
    crumb="Consumer-driven banking accreditation",
    h1="Consumer-driven banking accreditation: what registered PSPs need to know",
    lede="Payment service providers (PSPs) registered under the Retail Payment Activities Act (RPAA) can apply to join Canada's consumer-driven banking framework through a streamlined route under section 17 of the Consumer-Driven Banking Act. The Bank of Canada described that route in draft guidelines it published for consultation on 2 November 2026. A PSP that applies would still need an independent security confirmation, compliance with the technical standard, insurance or a comparable guarantee, and a policy for assessing the integrity and good character of the people with significant responsibility for its consumer-driven banking activities. Comments are due by 8 December 2026.",
    label="Update · Bank of Canada",
    service="rpaa-compliance-program.html",
    also=["rpaa-registration.html"],
    kind="update",
    date="2026-11-29",
    takeaways=["The Bank of Canada is consulting on two draft accreditation guidelines under the Consumer-Driven Banking Act until 8 December 2026.",
               "PSPs registered under the RPAA can apply through a streamlined pathway and must remain registered PSPs once accredited.",
               "Applicants need a place of business in Canada, an independent third party's confirmation of their security safeguards, compliance with the technical standard, insurance or a comparable guarantee, and an integrity and good character policy.",
               "On 13 November 2026 the Minister of Finance designated FDX, acting through its FDX Canada Council, as the technical standards body and OBSI as the external complaints body."],
    sections=[
        ("what-happened", "What did the Bank of Canada publish?", f"""          <p>On 2 November 2026 the Bank of Canada <a href="{CD_NEWS}" rel="noopener">launched a consultation</a> on draft supervisory guidelines related to accreditation under the <a href="{CD_ACT}" rel="noopener">Consumer-Driven Banking Act</a> (CDBA). The Bank says more draft guidelines will follow.</p>
          <p>The <a href="{CD_CONSULT}" rel="noopener">consultation page</a> links two drafts, both dated October 2026:</p>
          <ul>
            <li><a href="{CD_PE}" rel="noopener">Participating entity accreditation application requirements</a>, which covers financial institutions, registered PSPs and other entities such as corporations, trusts, partnerships and funds.</li>
            <li><a href="{CD_TPSP}" rel="noopener">Third-party service provider accreditation application requirements</a>, which covers providers that work for a participating entity.</li>
          </ul>
          <p>The CDBA received royal assent in March 2026, and the Department of Finance published <a href="{CD_REGS}" rel="noopener">proposed Consumer-Driven Banking Regulations</a> (CDBR) in the Canada Gazette, Part I, on 27 June 2026. The framework lets individuals and businesses share their financial data with accredited service providers they choose. The regulatory impact statement says about nine million Canadians now share their banking credentials through screen scraping. The framework is meant to address the risks of that practice.</p>"""),
        ("pathways", "Which accreditation pathway applies to a PSP?", f"""          <p>The participating entity draft sets out three pathways, and third-party service providers have a separate accreditation under their own draft. A PSP registered under the RPAA uses the streamlined pathway in section 17 of the CDBA and sections 4 and 5 of the CDBR.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Applicant</th><th scope="col">Pathway</th><th scope="col">Legal basis</th></tr></thead>
            <tbody>
              <tr><th scope="row">PSP registered under the RPAA</th><td>Streamlined accreditation for registered PSPs</td><td>CDBA s. 17; CDBR ss. 4 and 5</td></tr>
              <tr><th scope="row">Federal financial institution not listed in the Schedule to the CDBA, or a provincial financial institution</th><td>Streamlined accreditation for financial institutions</td><td>CDBA s. 15; CDBR s. 3</td></tr>
              <tr><th scope="row">Other entity, such as a corporation, trust, partnership or fund</th><td>Standard (non-streamlined) accreditation</td><td>CDBA s. 19; CDBR ss. 6 and 7</td></tr>
              <tr><th scope="row">Third-party service provider</th><td>Separate accreditation as an accredited third-party service provider (ATPSP)</td><td>CDBA s. 32(1); CDBR s. 14(1)</td></tr>
            </tbody>
          </table></div>
          <p>The PSP pathway depends on your RPAA status. Once accredited, a registered PSP must continue to be a registered PSP and keep meeting the requirements in paragraphs 5(1)(a), (d) and (e) of the CDBR. If you are not yet registered, start with our <a href="rpaa-registration.html">RPAA registration service</a> or the guide on <a href="who-must-register-psp-rpaa.html">who must register as a PSP</a>.</p>
          <p>A third-party service provider must be accredited if it obtains or manages consumer consent, confirms or manages consumer authentication, or provides or receives consumer data on behalf of a participating entity.</p>"""),
        ("requirements", "What does a PSP need to show to be accredited?", f"""          <p>The draft lists five requirements for the streamlined pathway, and each needs supporting evidence in the application.</p>
          <h3>Place of business in Canada</h3>
          <p>You declare that you have a place of business in Canada and give its civic address. The Bank may treat any of these as enough: a physical location in Canada, which can be a home office; incorporation under federal or provincial law; or employees, agents or mandataries in Canada.</p>
          <h3>Security safeguards confirmed by an independent third party</h3>
          <p>A sufficiently skilled independent third party must confirm that you have implemented the security safeguards in section 37 of the CDBR. That party should be recognized by an established industry or professional body to perform cyber security assessments. The confirmation should rest on an assessment completed within the 12 months before you apply. For each section 37 requirement it should name the standard or method used, describe the scope, list material limitations and state whether the requirement is met. The draft says ISO 27001 certifications, SOC reports and assessments based on the NIST Cybersecurity Framework may provide evidence for certain safeguards.</p>
          <h3>Technical standard</h3>
          <p>You must show that you comply with the technical standard referred to in section 125 of the CDBA. The draft was written before a technical standards body was designated, and the Bank says it will add guidance on this requirement once one is designated. The designation was made on 13 November 2026, as set out below.</p>
          <h3>Insurance or a comparable guarantee</h3>
          <p>The Bank expects professional indemnity insurance and cyber insurance, or comparable guarantees with equivalent protection. Coverage should not exclude privacy or data-related incidents or losses from your consumer-driven banking activities. You are expected to document a methodology for setting the coverage amount, review it periodically, and file a copy of the policy with a written statement explaining why the coverage is enough.</p>
          <h3>Integrity and good character policy</h3>
          <p>An entity applicant needs a policy, approved by senior management, to assess and regularly reassess the integrity and good character of the individuals with significant responsibility for its consumer-driven banking activities. These generally include senior executives and board members. They generally also include the individuals designated under section 80 of the CDBA for security safeguards and under paragraph 105(1)(b) for complaint handling. At a minimum the policy should consider criminal history, professional disciplinary history, regulatory or government investigations, and insolvency or bankruptcy history, and it must require those individuals to report changes in their circumstances.</p>"""),
        ("process", "How will the application process work?", f"""          <p>Applications go through a consumer-driven banking web application with an accreditation fee. The proposed regulations set the fee at $2,500, adjusted for inflation each year and rounded to the nearest $100. The draft guidelines set out these steps and time limits:</p>
          <ol>
            <li>The Bank checks that the application is complete, sends a copy to the Minister of Finance and starts its review.</li>
            <li>The Minister has 60 days to decide whether a national security review is needed, and may extend that by further 60-day periods. The Bank cannot accredit you in the meantime.</li>
            <li>A national security review must finish within 180 days, with possible 180-day extensions. You have 30 days to answer the Minister's information requests.</li>
            <li>If the Bank refuses accreditation, you have 30 days to request a review. The Governor's delegate decides within 120 days, and that decision can be appealed to the Federal Court.</li>
          </ol>
          <p>Accredited applicants are added to a public registry. The regulations would come into force in stages fixed by the Governor in Council, starting with accreditation.</p>"""),
        ("designations", "Who are the technical standards and complaints bodies?", f"""          <p>The <a href="{CD_DESIG}" rel="noopener">Canada Gazette, Part I, of 21 November 2026</a> published two designations made by the Minister of Finance on 13 November 2026:</p>
          <ul>
            <li>Financial Data Exchange Inc., acting through its FDX Canada Council, is the technical standards body responsible for the technical standard used for data sharing under the CDBA.</li>
            <li>The Ombudsman for Banking Services and Investments (OBSI) is the external complaints body under subsection 114(1) of the CDBA.</li>
          </ul>
          <p>As of 29 November 2026, the Bank's consultation page lists only the two accreditation drafts.</p>"""),
        ("checklist", "What can a PSP prepare now?", f"""          <p>These steps are AML Canada's reading of the drafts for a registered PSP that is considering accreditation. The requirements may change when the guidelines and regulations are final.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Area</th><th scope="col">Basis in the draft</th><th scope="col">What to do</th></tr></thead>
            <tbody>
              <tr><th scope="row">RPAA status</th><td>Ongoing requirement to remain a registered PSP</td><td>Confirm your registration and keep your <a href="rpaa-compliance-frameworks.html">risk management and safeguarding frameworks</a> current.</td></tr>
              <tr><th scope="row">Security evidence</th><td>CDBR s. 37; confirmation within 12 months</td><td>Map your current ISO 27001, SOC or NIST work to each section 37 safeguard and plan when an independent assessor would sign off.</td></tr>
              <tr><th scope="row">Technical standard</th><td>CDBA s. 125</td><td>Follow the technical standard from FDX Canada Council and the Bank's guidance on how to show compliance.</td></tr>
              <tr><th scope="row">Insurance</th><td>Professional indemnity and cyber cover</td><td>Check your policies for privacy or data exclusions and write down how you would size the coverage.</td></tr>
              <tr><th scope="row">People</th><td>Integrity and good character policy</td><td>List who would have significant responsibility, including the security and complaints designates, and draft the assessment and reassessment process.</td></tr>
              <tr><th scope="row">Vendors</th><td>ATPSP accreditation</td><td>Identify any provider that would handle consent, authentication or data for you, as it would need its own accreditation. Our guide on <a href="rpaa-outsourcing-risk-management-psp.html">RPAA outsourcing risk</a> covers how to manage third parties now.</td></tr>
              <tr><th scope="row">Feedback</th><td>Consultation closes 8 December 2026</td><td>Send comments by email with the subject line "Consumer-driven banking draft supervisory guidelines related to accreditation consultation" and name the section of the draft each comment relates to.</td></tr>
            </tbody>
          </table></div>
          <p>Our <a href="rpaa-compliance-program.html">RPAA compliance program service</a> covers the RPAA frameworks the streamlined pathway relies on.</p>"""),
    ],
    faqs=[("Do RPAA-registered PSPs have to join the consumer-driven banking framework?", "This is general information. The draft guidelines describe accreditation as something entities choose to apply for, and the Bank's consultation asks whether anything in the drafts could discourage voluntary participation. A registered PSP that wants to take part can use the streamlined pathway."),
          ("How much will consumer-driven banking accreditation cost?", "The proposed Consumer-Driven Banking Regulations set a one-time accreditation fee of $2,500 per application, adjusted for inflation each year and rounded to the nearest $100. Participating entities would also pay a separate annual assessment fee. The Bank says more information on fees is forthcoming."),
          ("Can a PSP apply for accreditation now?", "The Bank's pages and the proposed regulations give no date. The regulations would come into force when the relevant parts of the CDBA are brought into force by order of the Governor in Council, starting with the accreditation requirements. The Bank says details of the application process are forthcoming."),
          ("Does an ISO 27001 certificate meet the security requirement?", "Not by itself, on the draft's wording. The draft says ISO 27001 certifications, SOC reports and NIST-based assessments may provide evidence for certain safeguards. The independent third party's confirmation should still address each requirement in section 37 of the CDBR and, where it relies on another framework, explain why that is a sufficient basis."),
          ("Who sets the technical standard for consumer-driven banking in Canada?", "On 13 November 2026 the Minister of Finance designated Financial Data Exchange Inc., acting through its FDX Canada Council, as the technical standards body under section 125 of the CDBA. The notice appeared in the Canada Gazette, Part I, on 21 November 2026.")],
    sources=[("Bank of Canada, Consultation on draft supervisory guidelines related to accreditation (2 November 2026)", CD_NEWS),
             ("Bank of Canada, Consultation on draft supervisory guidelines for consumer-driven banking supervision", CD_CONSULT),
             ("Bank of Canada, Participating entity accreditation application requirements under the CDBA (draft, October 2026)", CD_PE),
             ("Bank of Canada, Third-party service provider accreditation application requirements under the CDBA (draft, October 2026)", CD_TPSP),
             ("Bank of Canada, Consumer-driven banking", CD_HUB),
             ("Canada Gazette, Part I, Proposed Consumer-Driven Banking Regulations (27 June 2026)", CD_REGS),
             ("Canada Gazette, Part I, Government notices: FDX and OBSI designations (21 November 2026)", CD_DESIG),
             ("Consumer-Driven Banking Act", CD_ACT)],
    related=["rpaa-compliance-frameworks.html", "rpaa-outsourcing-risk-management-psp.html", "bank-of-canada-psp-supervision-update-november-2026.html"],
)

# ------------------------------------------------------------------ 2026-11-28 FINTRAC FATF advisory (October 2026 plenary)
# Update post. Facts checked 28 November 2026 against FINTRAC's advisory of 27 November 2026, the FATF statements of
# 30 October 2026 and 19 June 2026, FINTRAC's directive, sanctions evasion and LPEPR guidance, and Justice Laws.
FG_ADV = "https://fintrac-canafe.canada.ca/notices-avis/avs/2026-11-27-eng"
FG_CFA = "https://www.fatf-gafi.org/en/publications/High-risk-and-other-monitored-jurisdictions/call-for-action-october-2026.html"
FG_IM = "https://www.fatf-gafi.org/en/publications/High-risk-and-other-monitored-jurisdictions/increased-monitoring-october-2026.html"
FG_IM_JUN = "https://www.fatf-gafi.org/en/publications/High-risk-and-other-monitored-jurisdictions/increased-monitoring-june-2026.html"
FG_DPRK = "https://fintrac-canafe.canada.ca/obligations/dir-dprk-eng"
FG_IRI = "https://fintrac-canafe.canada.ca/obligations/dir-iri-eng"
FG_RUS = "https://fintrac-canafe.canada.ca/obligations/dir-rus-eng"
FG_SANC = F_SANCTIONS
FG_LPEP = F_LPEP
FG_ACT = L_PCMLTFA
FG_REGS = L_PCMLTFR
FG_SEMA_DPRK = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2011-167/FullText.html"
FG_SEMA_IRAN = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-165/FullText.html"
FG_SEMA_RUS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2014-58/FullText.html"
FG_SEMA_MYA = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2007-285/FullText.html"

POSTS["fatf-grey-list-october-2026-fintrac-advisory-msb.html"] = dict(
    checked="28 November 2026",
    title="FATF Grey List October 2026: FINTRAC Advisory | AML Canada",
    desc="FINTRAC's FATF advisory of 27 November 2026: the grey list of 18, the four countries removed, and what the DPRK, Iran and Russia directives require of MSBs.",
    crumb="FINTRAC FATF advisory, November 2026",
    h1="FATF grey list October 2026: FINTRAC's advisory and the directives MSBs must follow",
    lede="FINTRAC's FATF advisory of 27 November 2026 follows the 30 October 2026 FATF plenary, which cut the FATF grey list to 18 jurisdictions by removing Bulgaria, Côte d'Ivoire, the Democratic Republic of the Congo and Monaco, and added none. For money services businesses (MSBs), the most specific obligations come from the Minister of Finance's directives on the DPRK, Iran and Russia, which make every transaction to or from those countries high risk at any amount. This post compares the three directives and lists the checks to run now.",
    label="Update · Regulation",
    service="compliance-programs.html",
    also=["outsourced-compliance-officer.html", "training.html"],
    kind="update",
    date="2026-11-28",
    takeaways=["As of 28 November 2026, the FATF grey list has 18 jurisdictions. Bulgaria, Côte d'Ivoire, the Democratic Republic of the Congo and Monaco were removed on 30 October 2026, and none was added.",
               "The DPRK and Iran remain subject to FATF countermeasures, and Myanmar to enhanced due diligence.",
               "The DPRK, Iran and Russia directives require high-risk treatment, identity verification, due diligence and records at any amount. Only the Iran directive adds reporting to FINTRAC for every such transaction.",
               "The FATF does not call for enhanced due diligence on grey-list jurisdictions. PCMLTFR s. 156(1)(c)(iii) still requires your risk assessment to consider the geographic location of your activities."],
    sections=[
        ("advisory", "What did FINTRAC's FATF advisory of 27 November 2026 say?", f"""          <p>FINTRAC's <a href="{FG_ADV}" rel="noopener">advisory on financial transactions related to countries identified by the FATF</a> follows the FATF plenary of 30 October 2026. FINTRAC issues one after every FATF plenary. It points reporting entities to the FATF's two statements of that date: the <a href="{FG_CFA}" rel="noopener">high-risk jurisdictions subject to a call for action</a>, often called the black list, and the <a href="{FG_IM}" rel="noopener">jurisdictions under increased monitoring</a>, often called the grey list.</p>
          <p>The advisory contains three kinds of text, and they carry different weight:</p>
          <ul>
            <li>Ministerial directives on the DPRK, Iran and Russia, issued by the Minister of Finance under s. 11.42 of the <a href="{FG_ACT}" rel="noopener">Proceeds of Crime (Money Laundering) and Terrorist Financing Act</a>. They bind you, and FINTRAC says it assesses compliance with them.</li>
            <li>Reminders of duties already in law, such as suspicious transaction reports (STRs) and Listed Person or Entity Property Reports (LPEPRs).</li>
            <li>Encouragements, such as enhanced customer due diligence for Myanmar. These are guidance.</li>
          </ul>"""),
        ("black-list", "Which countries are on the FATF black list?", f"""          <p>As of 28 November 2026, three jurisdictions are on the FATF list of high-risk jurisdictions subject to a call for action: the Democratic People's Republic of Korea (DPRK), Iran and Myanmar. The FATF calls for countermeasures on the DPRK and Iran and for enhanced due diligence on Myanmar. FINTRAC's advisory says the FATF maintained its position on Iran and Myanmar and reiterated its concerns about the DPRK.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Jurisdiction</th><th scope="col">FATF call (30 October 2026)</th><th scope="col">What applies in Canada</th></tr></thead>
            <tbody>
              <tr><th scope="row">DPRK</th><td>Countermeasures: terminate correspondent relationships with DPRK banks, close their subsidiaries or branches, and limit business relationships and financial transactions with DPRK persons.</td><td>Ministerial directive, first in force 9 December 2017; current directive in force since 22 March 2025</td></tr>
              <tr><th scope="row">Iran</th><td>Countermeasures, including limiting business relationships or financial transactions with Iran on a risk basis, virtual asset transactions included, and prohibiting new correspondent relationships.</td><td>Ministerial directive, first in force 25 July 2020 and amended 15 February 2024; current directive in force since 15 November 2025</td></tr>
              <tr><th scope="row">Myanmar</th><td>Enhanced due diligence proportionate to the risk, including more monitoring of the business relationship. The FATF will consider countermeasures if no further progress is made by February 2027.</td><td>No directive. The advisory sets STR, risk assessment and due diligence expectations.</td></tr>
            </tbody>
          </table></div>
          <p>Russia is on neither FATF list, and its FATF membership has been suspended since 24 February 2023. <a href="{FG_RUS}" rel="noopener">FINTRAC's Russia guidance</a> says the Russia directive, first issued on 24 February 2024 and reissued in force since 22 March 2025, rests on findings that Russia's measures are ineffective and insufficient, and on the risk that Russia may be facilitating sanctions evasion.</p>"""),
        ("grey-list", "Which countries are on the FATF grey list after October 2026?", f"""          <p>As of 28 November 2026, the FATF grey list has 18 jurisdictions. The <a href="{FG_IM}" rel="noopener">30 October 2026 statement</a> removed Bulgaria, Côte d'Ivoire, the Democratic Republic of the Congo and Monaco and named no new jurisdiction. Its list is the <a href="{FG_IM_JUN}" rel="noopener">19 June 2026 list</a> without those four. The dates below are when each jurisdiction made its high-level political commitment to work with the FATF.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Jurisdiction</th><th scope="col">High-level political commitment</th></tr></thead>
            <tbody>
              <tr><th scope="row">Angola</th><td>October 2024</td></tr>
              <tr><th scope="row">Bolivia</th><td>June 2025</td></tr>
              <tr><th scope="row">Bosnia and Herzegovina</th><td>June 2026</td></tr>
              <tr><th scope="row">Cameroon</th><td>June 2023</td></tr>
              <tr><th scope="row">Haiti</th><td>June 2021</td></tr>
              <tr><th scope="row">Iraq</th><td>June 2026</td></tr>
              <tr><th scope="row">Kenya</th><td>February 2024</td></tr>
              <tr><th scope="row">Kuwait</th><td>February 2026</td></tr>
              <tr><th scope="row">Lao PDR</th><td>February 2025</td></tr>
              <tr><th scope="row">Lebanon</th><td>October 2024</td></tr>
              <tr><th scope="row">Nepal</th><td>February 2025</td></tr>
              <tr><th scope="row">Papua New Guinea</th><td>February 2026</td></tr>
              <tr><th scope="row">South Sudan</th><td>June 2021</td></tr>
              <tr><th scope="row">Syria</th><td>February 2010</td></tr>
              <tr><th scope="row">Venezuela</th><td>June 2024</td></tr>
              <tr><th scope="row">Vietnam</th><td>June 2023</td></tr>
              <tr><th scope="row">Virgin Islands (UK)</th><td>June 2025</td></tr>
              <tr><th scope="row">Yemen</th><td>February 2010</td></tr>
            </tbody>
          </table></div>
          <p>All action plan deadlines have expired for Cameroon, Haiti and South Sudan. Vietnam's deadlines expired in May 2025, and the FATF expects tangible improvements from it in February 2027.</p>
          <p>FINTRAC's advisory lists the same 18, naming the Virgin Islands (UK) as the British Virgin Islands.</p>
          <h3>Which countries were removed from the FATF grey list?</h3>
          <p>The FATF removed four jurisdictions on 30 October 2026 because they had met the commitments in their action plans.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Jurisdiction</th><th scope="col">Deficiencies identified by the FATF</th><th scope="col">Continues to work with</th></tr></thead>
            <tbody>
              <tr><th scope="row">Bulgaria</th><td>October 2023</td><td>MONEYVAL</td></tr>
              <tr><th scope="row">Côte d'Ivoire</th><td>October 2024</td><td>GIABA</td></tr>
              <tr><th scope="row">Democratic Republic of the Congo</th><td>October 2022</td><td>GABAC and ESAAMLG</td></tr>
              <tr><th scope="row">Monaco</th><td>June 2024</td><td>MONEYVAL</td></tr>
            </tbody>
          </table></div>"""),
        ("directives", "The DPRK, Iran and Russia directives compared", f"""          <p>Each directive applies to every person or entity referred to in s. 5 of the Act, which includes MSBs under paragraphs 5(h) and 5(h.1). Each requires you to treat every financial transaction originating from or bound for the country as high risk, whatever its amount, and to verify identity, apply due diligence and keep records. Only the Iran directive also requires you to report all such transactions to FINTRAC.</p>
          <p>The directives do not prohibit transactions. Sanctions law does: s. 5 of the <a href="{FG_SEMA_DPRK}" rel="noopener">Special Economic Measures (DPRK) Regulations</a> bars financial services to, from or for the benefit of the DPRK or any person in the DPRK, subject to the exceptions in s. 11. Those exceptions include non-commercial remittances of less than $1,000 where a record is kept. Section 3 of the <a href="{FG_SEMA_IRAN}" rel="noopener">Iran</a>, <a href="{FG_SEMA_RUS}" rel="noopener">Russia</a> and <a href="{FG_SEMA_MYA}" rel="noopener">Myanmar</a> regulations bars dealings with, and financial services to, listed persons.</p>
          <p>The three directives compare as follows:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Measure</th><th scope="col">DPRK</th><th scope="col">Iran</th><th scope="col">Russia</th></tr></thead>
            <tbody>
              <tr><th scope="row">Treat every transaction originating from or bound for the country, regardless of amount, as high risk for the purposes of s. 9.6(3) of the Act</th><td>Yes</td><td>Yes</td><td>Yes</td></tr>
              <tr><th scope="row">Verify the identity of any person or entity requesting or benefiting from the transaction under Part 3 of the Regulations</th><td>Yes, regardless of amount</td><td>Yes, regardless of amount (the advisory says 'any client (person or entity)')</td><td>Yes, regardless of amount</td></tr>
              <tr><th scope="row">Customer due diligence with particular attention to sanctions evasion: source of funds or virtual currency, purpose, beneficial ownership or control</th><td>Yes</td><td>Yes</td><td>Yes</td></tr>
              <tr><th scope="row">Keep and retain a record, regardless of amount</th><td>Yes</td><td>Yes</td><td>Yes</td></tr>
              <tr><th scope="row">Report all such transactions to FINTRAC</th><td>No</td><td>Yes</td><td>No</td></tr>
              <tr><th scope="row">Compliance program policies and procedures to assess the sanctions evasion risk tied to the country, before any transaction originating from or bound for a foreign state, foreign entity or 5(e.1) entity</th><td>Yes</td><td>Yes</td><td>Not listed</td></tr>
              <tr><th scope="row">Correspondent banking measures for entities in s. 9.4(1) of the Act</th><td>Yes</td><td>Yes</td><td>Not listed</td></tr>
            </tbody>
          </table></div>
          <p>The compliance program measure sits in the part of the DPRK and Iran directives that applies to every s. 5 person or entity, so it applies to MSBs. The correspondent banking measures apply to the entities that s. 9.4(1) names, such as banks, credit unions and trust companies, and to those prescribed in <a href="{FG_REGS}" rel="noopener">PCMLTFR</a> s. 16(1). MSBs are not among them.</p>
          <p>FINTRAC's <a href="{FG_IRI}" rel="noopener">Iran</a> and <a href="{FG_RUS}" rel="noopener">Russia</a> guidance gives examples of a connection, such as a transaction involving the rial or the ruble. A client's Iranian or Russian passport alone does not bring a transaction within a directive, and the <a href="{FG_DPRK}" rel="noopener">DPRK guidance</a> says that directive does not apply without a suspicion or explicit connection. For Iran, a below-threshold electronic funds transfer or virtual currency receipt goes on an EFTR or LVCTR with "IR2020" in the Ministerial Directive field. Our post on the <a href="ofac-sanctions-canadian-msbs-iran-fintrac.html">OFAC sanctions on eight Canadian MSBs</a> and our <a href="fintrac-travel-rule-ministerial-directives.html">ministerial directives guide</a> cover the Iran rules in more detail.</p>
          <p>FINTRAC's Iran and Russia guidance says failure to comply with a ministerial directive "is a very serious offence" and could result in a penalty.</p>"""),
        ("myanmar", "What does the advisory require for Myanmar?", f"""          <p>Myanmar has no ministerial directive. FINTRAC's advisory says you must be aware of the risks of doing business with persons and entities based in or connected to Myanmar. You must determine whether to file an STR for transactions or attempted transactions to or from Myanmar, and consider the geographic location of a person's or entity's activities in your risk assessment. FINTRAC also encourages enhanced due diligence, including asking the reasons for intended transactions.</p>
          <p>The <a href="{FG_CFA}" rel="noopener">FATF's statement</a> says that, as part of enhanced due diligence, financial institutions should increase the degree and nature of monitoring of the business relationship to find transactions that appear unusual or suspicious. It says fraud and cyber scam activities in Myanmar remain extensive, and it asks that enhanced due diligence not disrupt or discourage remittances, humanitarian assistance or legitimate non-profit activity.</p>
          <p>AML Canada's view: if you serve Myanmar corridors, write down the monitoring rules, the extra questions staff ask and who reviews the alerts. Our guide to <a href="fintrac-ongoing-monitoring-transaction-monitoring.html">transaction monitoring for MSBs</a> covers rule design.</p>"""),
        ("grey-list-risk", "Do FATF grey list countries need enhanced due diligence?", f"""          <p>The FATF does not call for enhanced due diligence on grey-list jurisdictions. Its 30 October 2026 statement says the FATF Standards "do not envisage derisking" and asks jurisdictions to use the information in their risk analysis. It also says flows of funds for humanitarian assistance, legitimate non-profit activity and remittances should be neither disrupted nor discouraged. FINTRAC's advisory lists the grey-list countries and sets no measures for them.</p>
          <p>Canadian law already treats geography as a risk factor. <a href="{FG_REGS}" rel="noopener">PCMLTFR</a> s. 156(1)(c)(iii) requires your risk assessment to consider the geographic location of your activities, and s. 9.6(3) of the Act requires special measures whenever you consider the risk high. PCMLTFR s. 157 defines them as written policies and procedures for enhanced identity verification and other enhanced measures, such as more frequent ongoing monitoring.</p>
          <p>AML Canada's view: record each grey-list country you send to or receive from as a geographic factor and rate it together with the client, product and channel factors. Apply the s. 157 measures where the combined rating is high. For Bulgaria, Côte d'Ivoire, the Democratic Republic of the Congo and Monaco, change the rating after you have reviewed your own transaction data for those corridors. Our guide to the <a href="fintrac-risk-assessment-msb.html">FINTRAC risk assessment for MSBs</a> shows how to document these factors.</p>"""),
        ("sanctions", "Sanctions evasion and LPEPR duties the advisory repeats", f"""          <p>The advisory repeats that, since 19 August 2024, you must report to FINTRAC transactions suspected to be related to sanctions evasion, in addition to your existing reporting obligations. <a href="{FG_SANC}" rel="noopener">FINTRAC's sanctions evasion guidance</a> defines the offence by reference to orders and regulations under the United Nations Act, the Special Economic Measures Act and the Sergei Magnitsky Law, and says these reports go on an STR.</p>
          <p><a href="{FG_LPEP}" rel="noopener">FINTRAC's LPEPR guidance</a> says you must send FINTRAC a Listed Person or Entity Property Report immediately when you are required to make a disclosure. The disclosure duties it lists are in s. 83.1 of the Criminal Code, orders and regulations under the United Nations Act and the Special Economic Measures Act, and s. 7(2) of the Sergei Magnitsky Law. The advisory notes that the Terrorist Property Report was renamed on 2 March 2025.</p>
          <p>The advisory also asks you to consider STRs for transactions involving areas under Islamic State control, Afghanistan and the Middle East.</p>"""),
        ("checklist", "Checklist for MSBs after the advisory", f"""          <p>These steps are AML Canada's view of how to apply the advisory. The second column names the law or guidance each step rests on.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Area</th><th scope="col">Basis</th><th scope="col">What to do</th></tr></thead>
            <tbody>
              <tr><th scope="row">Geographic risk factors</th><td>PCMLTFR s. 156(1)(c)(iii)</td><td>Update the country list in your business-wide risk assessment to the 30 October 2026 FATF statements, record the date, and re-rate the four removed jurisdictions on your own data.</td></tr>
              <tr><th scope="row">Directive detection</th><td>FINTRAC Iran and Russia guidance</td><td>Flag addresses, the rial or ruble, sender, beneficiary or third-party details and, for Iran, IP geolocation that show a transaction originates from or is bound for one of the three countries. A passport or nationality alone does not bring a transaction within a directive.</td></tr>
              <tr><th scope="row">Screening</th><td>Sanctions evasion STRs; LPEPRs</td><td>Screen clients and counterparties against the Consolidated Canadian Autonomous Sanctions List and the UN Security Council list, which FINTRAC points to, and rescreen when they change.</td></tr>
              <tr><th scope="row">Transaction monitoring</th><td>FATF call on Myanmar; Act s. 9.6(3)</td><td>Add scenarios for Myanmar-linked transfers and fraud and cyber scam patterns, and monitor business relationships with Myanmar exposure more often.</td></tr>
              <tr><th scope="row">Reporting</th><td>Iran directive; FINTRAC sanctions and LPEPR guidance</td><td>Report Iran-connected transactions at any amount; for below-threshold EFTs and virtual currency receipts, select "IR2020" in the EFTR or LVCTR Ministerial Directive field. Report sanctions evasion suspicions on an STR and send LPEPRs immediately.</td></tr>
              <tr><th scope="row">Record keeping</th><td>Directives; FINTRAC Iran and Russia guidance</td><td>Keep directive records at any amount, with source of funds or virtual currency and purpose, for at least five years.</td></tr>
              <tr><th scope="row">Training</th><td>PCMLTFR s. 156(1)(d)</td><td>Brief staff and agents on the three directives, the Myanmar expectations and the updated grey list.</td></tr>
              <tr><th scope="row">Policies</th><td>FINTRAC directive guidance</td><td>Say how you learn of new directives and FATF statements and who updates the program after each FATF plenary. The FATF has named February 2027 as its next checkpoint for Myanmar and Vietnam.</td></tr>
            </tbody>
          </table></div>
          <p>The documents in our <a href="compliance-programs.html">compliance program service</a> include a Ministerial Directive Compliance Policy and a Business-Wide Risk Assessment.</p>"""),
    ],
    faqs=[("Which countries are on the FATF grey list?", "As of 28 November 2026, the grey list has 18 jurisdictions: Angola, Bolivia, Bosnia and Herzegovina, Cameroon, Haiti, Iraq, Kenya, Kuwait, Lao PDR, Lebanon, Nepal, Papua New Guinea, South Sudan, Syria, Venezuela, Vietnam, the Virgin Islands (UK) and Yemen."),
          ("Which country was recently removed from the FATF grey list?", "On 30 October 2026 the FATF removed Bulgaria, Côte d'Ivoire, the Democratic Republic of the Congo and Monaco from the grey list. At the June 2026 plenary it removed Algeria and Namibia. No jurisdiction was added in October 2026."),
          ("Do Canadian MSBs have to report transactions with Iran to FINTRAC?", "Yes. The Ministerial Directive on Iran requires MSBs and other reporting entities to report all transactions originating from or bound for Iran to FINTRAC, whatever the amount. The DPRK and Russia directives do not."),
          ("Can an MSB still onboard customers from these jurisdictions or send payments there?", "This is general information. The advisory and the directives do not prohibit transactions; they require high-risk treatment, checks and records, and Iran transactions must be reported. Prohibitions come from sanctions law, covered above. For grey-list countries, the FATF says its standards \"do not envisage derisking.\" AML Canada's view: banks and payment partners may set stricter rules.")],
    sources=[("FINTRAC, Advisory: Financial transactions related to countries identified by the FATF (27 November 2026)", FG_ADV),
             ("FATF, High-Risk Jurisdictions subject to a Call for Action (30 October 2026)", FG_CFA),
             ("FATF, Jurisdictions under Increased Monitoring (30 October 2026)", FG_IM),
             ("FATF, Jurisdictions under Increased Monitoring (19 June 2026)", FG_IM_JUN),
             ("FINTRAC, Guidance on the Ministerial Directive on the DPRK", FG_DPRK),
             ("FINTRAC, Guidance on the Ministerial Directive on Iran", FG_IRI),
             ("FINTRAC, Guidance on the Ministerial Directive on Russia", FG_RUS),
             ("FINTRAC, Report suspected sanctions evasion", FG_SANC),
             ("FINTRAC, Reporting listed person or entity property", FG_LPEP),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act, S.C. 2000, c. 17", FG_ACT),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations, SOR/2002-184", FG_REGS),
             ("Special Economic Measures (Democratic People's Republic of Korea) Regulations, SOR/2011-167", FG_SEMA_DPRK),
             ("Special Economic Measures (Iran) Regulations, SOR/2010-165", FG_SEMA_IRAN),
             ("Special Economic Measures (Russia) Regulations, SOR/2014-58", FG_SEMA_RUS),
             ("Special Economic Measures (Myanmar) Regulations, SOR/2007-285", FG_SEMA_MYA)],
    related=["fintrac-travel-rule-ministerial-directives.html", "fintrac-risk-assessment-msb.html", "fintrac-ongoing-monitoring-transaction-monitoring.html"],
)

# ------------------------------------------------------------------ 2026-11-27 FINTRAC supervision priorities (Matos speech)
# Update post. Facts checked 27 November 2026 against FINTRAC's speaking notes of 9 October 2026,
# FINTRAC's FATF statement of 29 September 2026, the FINTRAC modernization page and the AMP changes page.
SP_MATOS = "https://fintrac-canafe.canada.ca/new-neuf/ps-pa/2026-10-09-eng"
SP_RBA = "https://fintrac-canafe.canada.ca/guidance-directives/compliance-conformite/rba/rba-eng"
SP_FATF = "https://fintrac-canafe.canada.ca/new-neuf/statementfatf-declarationgafi-eng"
SP_VSD = "https://fintrac-canafe.canada.ca/guidance-directives/exam-examen/vsdonc/1-eng"
SP_NUMBERS = "https://fintrac-canafe.canada.ca/publications/ar/2025-2026-info-eng"
SP_C4 = "https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2026_4/FullText.html"

POSTS["fintrac-supervision-priorities-2026-msb.html"] = dict(
    checked="27 November 2026",
    title="FINTRAC Supervision Priorities 2026: What MSBs Can Expect | AML Canada",
    desc="FINTRAC's deputy director of supervision on the $85M funding envelope, deeper virtual currency supervision and risk-based programs. What MSBs should check.",
    crumb="FINTRAC supervision priorities",
    h1="FINTRAC supervision priorities after the FATF evaluation: what MSBs can expect",
    lede="FINTRAC plans to put more of its supervision effort into higher-risk sectors, including virtual currencies, and expects every business it supervises to show a clear link between its documented risks and its controls. Tina Matos, FINTRAC's Deputy Director of Supervision and Chief Compliance Officer, set out these priorities in a speech to The Assembly Canada (ACAMS) in Toronto on 9 October 2026. This post explains what she said and what money services businesses (MSBs) should check.",
    label="Update · Regulation",
    service="compliance-programs.html",
    also=["outsourced-compliance-officer.html", "effectiveness-reviews.html"],
    kind="update",
    date="2026-11-27",
    takeaways=["FINTRAC's overall cost-recovered envelope, which Ms. Matos discussed in relation to supervision, is rising by about $25 million this fiscal year to $85 million, and virtual currencies are one of the sectors named for deeper supervision.",
               "Risk will decide where FINTRAC looks, how closely and how it responds, from guidance for lower-risk businesses to stronger enforcement for significant or persistent non-compliance.",
               "FINTRAC wants each business to show a documented link between the risks it has identified and the measures it uses to manage them.",
               "Universal enrolment and the new penalty framework under the Strengthening Canada's Immigration System and Borders Act are part of the plan. Enrolment still depends on regulations that have not been published."],
    sections=[
        ("speech", "What did FINTRAC say about supervision in October 2026?", f"""          <p>On 29 September 2026, FINTRAC published a <a href="{SP_FATF}" rel="noopener">statement</a> on the Financial Action Task Force (FATF) evaluation of Canada's anti-money laundering regime. FINTRAC said the evaluation found it has a strong research and analytics capability and a good understanding of sector vulnerabilities, and that it had recently finalized a new Supervision Framework.</p>
          <p>On 9 October 2026, Tina Matos spoke about what the evaluation means for supervision. Her <a href="{SP_MATOS}" rel="noopener">speaking notes</a>, published by FINTRAC, cover three topics: FINTRAC's main takeaways from the evaluation, how they are shaping its approach to risk-based supervision, and what reporting entities should expect. She said FINTRAC will use the findings to "accelerate and guide" its modernization.</p>
          <p>A speech does not change the law. Your obligations still come from the Proceeds of Crime (Money Laundering) and Terrorist Financing Act and its regulations. The speech is useful because it tells you how the supervisor plans to check them.</p>"""),
        ("funding", "How is FINTRAC's supervision funding changing?", f"""          <p>The Minister of Finance and National Revenue approved an increase in FINTRAC's cost-recovered envelope, which Ms. Matos discussed in relation to supervision. These are the figures FINTRAC has published:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Measure</th><th scope="col">Figure</th><th scope="col">Source</th></tr></thead>
            <tbody>
              <tr><th scope="row">Cost-recovered envelope, 2025-26 base</th><td>Roughly $60 million</td><td><a href="{SP_MATOS}" rel="noopener">Speaking notes</a></td></tr>
              <tr><th scope="row">Increase this fiscal year</th><td>About $25 million, to an overall envelope of $85 million</td><td><a href="{SP_MATOS}" rel="noopener">Speaking notes</a></td></tr>
              <tr><th scope="row">Supervision-related resources over the next two years</th><td>Up 60% ($37 million)</td><td><a href="{SP_FATF}" rel="noopener">FATF statement</a></td></tr>
              <tr><th scope="row">Businesses subject to the Act</th><td>38,000</td><td><a href="{SP_FATF}" rel="noopener">FATF statement</a></td></tr>
            </tbody>
          </table></div>
          <p>The speaking notes give this fiscal year's increase in the cost-recovered envelope. The FATF statement gives the increase in supervision-related resources over two years.</p>
          <p>According to the speaking notes, the increase will be used to:</p>
          <ul>
            <li>deepen supervision in sectors such as financial institutions, virtual currencies and online gaming;</li>
            <li>supervise newer sectors, such as mortgage lenders, leasing and financing companies, and factoring companies;</li>
            <li>implement the new administrative monetary penalty framework and a universal enrolment program;</li>
            <li>support the expansion with a modernized IT platform.</li>
          </ul>
          <p>Ms. Matos said her intention is to focus on key vulnerabilities in higher-risk areas. In 2025-26, more than 55% of FINTRAC's assessment activities focused on MSBs, according to its <a href="{SP_NUMBERS}" rel="noopener">results by the numbers</a> page. Our post on <a href="fintrac-annual-report-2025-26-msb-supervision.html">FINTRAC's 2025-26 annual report</a> has the full figures.</p>"""),
        ("risk-based", "How will FINTRAC decide which businesses to supervise?", f"""          <p>Ms. Matos said FINTRAC will use technology and data to build a fuller picture of risk across all the businesses it supervises. She listed the information it plans to bring together:</p>
          <ul>
            <li>what it learns through examinations;</li>
            <li>the effectiveness of a business's compliance controls;</li>
            <li>reporting and data-quality concerns;</li>
            <li>enforcement history;</li>
            <li>voluntary disclosures of non-compliance;</li>
            <li>intelligence and information from its partners.</li>
          </ul>
          <p>The response will scale with risk. Where risk is lower, FINTRAC may focus on compliance promotion, guidance or monitoring. As risk rises, supervision goes deeper. Where it finds significant or persistent non-compliance, it will use stronger enforcement tools. FINTRAC wants to be "predictable, transparent and fair," according to the speech, and it must be firm when it finds non-compliance.</p>
          <p>Examiners will keep using professional judgement, she said, and will weigh the evidence and the circumstances of each business. Our guide to <a href="fintrac-examination-preparation.html">preparing for a FINTRAC examination</a> covers what examiners usually ask for.</p>"""),
        ("expectations", "What does FINTRAC expect from MSBs?", f"""          <p>Her main request to businesses concerned the risk assessment. Ms. Matos asked every business to know its risks, document them clearly and make sure they drive the compliance program. She said a risk assessment should reflect the realities of the business and be supported by the information available to it.</p>
          <p>She said that businesses in the same sector can have very different risk profiles because of their products, customers, geographic exposure, delivery channels and business models. FINTRAC expects a business to show a "clear and defensible connection" between the risks it has identified and the measures it has put in place, and to update its program as the business and its risks change.</p>
          <p>This matches a change in the law. Since 26 March 2026, the Act has required compliance programs to be reasonably designed, risk-based and effective, according to FINTRAC's <a href="{F_CHANGES}" rel="noopener">modernization page</a>. FINTRAC says it will update its guidance on these expectations. Its current <a href="{SP_RBA}" rel="noopener">risk assessment guidance</a> and <a href="{F_G4}" rel="noopener">compliance program guidance</a> are still published. Our guides explain <a href="fintrac-risk-assessment-msb.html">how to do a FINTRAC risk assessment</a> and the <a href="fintrac-compliance-program-requirements.html">five parts of a compliance program</a>.</p>"""),
        ("enforcement", "What changes with universal enrolment and the new penalties?", f"""          <p>Ms. Matos said universal enrolment "will be a game changer" for FINTRAC. FINTRAC's <a href="{F_CHANGES}" rel="noopener">modernization page</a> says it will require businesses subject to the Act, other than those already required to register, to enrol with FINTRAC. MSBs already register, so the new requirement is aimed at other sectors. It will come into force in line with regulations to be published in the Canada Gazette, Part II, and FINTRAC says it will share details as they become available.</p>
          <p>The new penalty framework is already in force for violations after 26 March 2026. FINTRAC's <a href="{F_AMP_NEW}" rel="noopener">page on the changes</a> lists:</p>
          <ul>
            <li>maximum penalties up to 40 times the previous limits;</li>
            <li>ability to pay as a factor in setting a penalty;</li>
            <li>mandatory compliance agreements for prescribed violations;</li>
            <li>compliance orders as a new enforcement tool.</li>
          </ul>
          <p>FINTRAC will scope each examination's review period so that it falls entirely before or entirely after 26 March 2026, and will apply one set of rules to the whole period. Our <a href="fintrac-penalties-amps.html">guide to FINTRAC penalties</a> explains how amounts are set.</p>"""),
        ("checklist", "What should an MSB check now?", f"""          <p>You can test each point in the speech against your own program:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">What FINTRAC said</th><th scope="col">What to check</th></tr></thead>
            <tbody>
              <tr><th scope="row">The risk assessment should reflect the realities of the business</th><td>It names your actual products, client types, countries, delivery channels and agents, and it was updated when you last added a service.</td></tr>
              <tr><th scope="row">A defensible link between risks and measures</th><td>Each higher-risk factor points to a specific control, such as enhanced due diligence, a monitoring rule or a transaction limit, and you can show the evidence.</td></tr>
              <tr><th scope="row">The program should change as the business changes</th><td>Policies and the risk assessment carry review dates, and changes are recorded with the reason.</td></tr>
              <tr><th scope="row">Data-quality concerns and voluntary disclosures feed FINTRAC's risk picture</th><td>You check your reports for errors and late filing, and you have a process to decide on a <a href="{SP_VSD}" rel="noopener">voluntary self-declaration</a>.</td></tr>
              <tr><th scope="row">Deeper supervision of virtual currencies</th><td>If you deal in virtual currency, your effectiveness review tests your virtual currency reporting and record keeping.</td></tr>
              <tr><th scope="row">Mandatory compliance agreements under the new penalty framework</th><td>Open findings from your last <a href="effectiveness-reviews.html">effectiveness review</a> are fixed and tested before an examiner finds them.</td></tr>
            </tbody>
          </table></div>
          <p>If your risk assessment has not been reviewed since it was written, review it first. Our <a href="compliance-programs.html">compliance program service</a> covers writing and updating these documents for MSBs.</p>"""),
    ],
    faqs=[("Who is Tina Matos?", "Tina Matos is FINTRAC's Deputy Director of Supervision and Chief Compliance Officer. She spoke about FINTRAC's supervision priorities at The Assembly Canada (ACAMS) in Toronto on 9 October 2026, and FINTRAC published her speaking notes."),
          ("How much funding does FINTRAC have for supervision?", "According to the speaking notes, FINTRAC's cost-recovered envelope, discussed in relation to supervision, was roughly $60 million in 2025-26 and rises by about $25 million this fiscal year, to an envelope of $85 million. FINTRAC's FATF statement says supervision-related resources will rise by 60% ($37 million) over the next two years."),
          ("What is FINTRAC universal enrolment?", "Universal enrolment is a requirement added by the Strengthening Canada's Immigration System and Borders Act for businesses subject to the Act, other than those already required to register, to enrol with FINTRAC. MSBs already register. It comes into force in line with regulations still to be published in the Canada Gazette, Part II."),
          ("Does the speech change what MSBs must do?", "No. A speech does not change the law. MSB obligations come from the Proceeds of Crime (Money Laundering) and Terrorist Financing Act and its regulations, which since 26 March 2026 require compliance programs to be reasonably designed, risk-based and effective. The speech explains how FINTRAC plans to supervise those obligations."),
          ("Which sectors will FINTRAC supervise more closely?", "The speaking notes name financial institutions, virtual currencies and online gaming as sectors for deeper supervision, and mortgage lenders, leasing and financing companies and factoring companies as newer sectors FINTRAC will supervise.")],
    sources=[("FINTRAC, Speaking notes for Tina Matos at The Assembly Canada (ACAMS), 9 October 2026", SP_MATOS),
             ("FINTRAC, Statement on the FATF evaluation (29 September 2026)", SP_FATF),
             ("FINTRAC, Results by the numbers 2025-26", SP_NUMBERS),
             ("Strengthening Canada's Immigration System and Borders Act, S.C. 2026, c. 4", SP_C4),
             ("FINTRAC, Modernization and upcoming changes impacting reporting entities", F_CHANGES),
             ("FINTRAC, Administrative monetary penalties: changes following legislative amendments", F_AMP_NEW),
             ("FINTRAC, Risk assessment guidance", SP_RBA),
             ("FINTRAC, Compliance program requirements", F_G4),
             ("FINTRAC, Voluntary self-declaration of non-compliance", SP_VSD)],
    related=["fintrac-annual-report-2025-26-msb-supervision.html", "fintrac-risk-assessment-msb.html", "fintrac-penalties-amps.html"],
)


# ------------------------------------------------------------------ 2026-11-25 Auditor General audit of FINTRAC
# Update post. Facts checked 25 November 2026 against the OAG report (HTML summary and full PDF),
# the OAG news release, FINTRAC's statement of 29 October 2026 and the FINTRAC pages below.
OG_REPORT = "https://www.canada.ca/en/auditor-general/our-work/audit-reports/21-auditor-general-202610-fintrac-activities-combat-money-laundering.html"
OG_PDF = "https://www.canada.ca/content/dam/oag-bvg/audit-reports/documents/21-ag-202610-fintrac-activities-combat-money-laundering.PDF"
OG_NR = "https://www.canada.ca/en/auditor-general/media-room/news-release-weak-oversight-slow-financial-intelligence-limited-fintrac-effectiveness.html"
OG_STMT = "https://fintrac-canafe.canada.ca/new-neuf/statement-declaration-26-10-29-eng"
OG_RENEW = "https://fintrac-canafe.canada.ca/msb-esm/register-inscrire/respond-eng"
OG_STR = F_STR

POSTS["auditor-general-fintrac-audit-2026-msb-lessons.html"] = dict(
    checked="25 November 2026",
    title="Auditor General Audit of FINTRAC: What MSBs Should Know | AML Canada",
    desc="The Auditor General's audit of FINTRAC found weak oversight and about 2,500 MSB registration requests waiting. What it means for MSBs and what to check now.",
    crumb="Auditor General audit of FINTRAC",
    h1="Auditor General audit of FINTRAC: what MSBs should know",
    lede="The Auditor General of Canada tabled an audit of FINTRAC on 29 October 2026 that found weak compliance oversight, slow financial intelligence and about 2,500 money services business registration requests still waiting to be processed. FINTRAC agreed with every recommendation. This post sets out the findings that affect MSBs and the checks they point to.",
    label="Update · Regulation",
    service="outsourced-compliance-officer.html",
    also=["msb-registration.html", "compliance-programs.html"],
    kind="update",
    date="2026-11-25",
    takeaways=["The audit concluded that FINTRAC did not effectively oversee compliance or produce financial intelligence during the period from 1 January 2023 to 28 February 2026.",
               "About 2,500 MSB registration requests were waiting at publication, and FINTRAC's new registration system is expected in 2027-28.",
               "FINTRAC agreed to build procedures to verify what businesses in higher-risk sectors report in self-attestations and risk questionnaires.",
               "FINTRAC plans to publish guidance on avoiding stereotypes and implicit bias in suspicious transaction reports in 2027-28."],
    sections=[
        ("findings", "What did the Auditor General find in its audit of FINTRAC?", f"""          <p>Auditor General Karen Hogan's report, <a href="{OG_REPORT}" rel="noopener">FINTRAC's Activities to Combat Money Laundering</a>, was tabled in the House of Commons on 29 October 2026. It concludes that FINTRAC "did not effectively carry out its role in overseeing compliance with Canada's anti-money laundering laws or in producing financial intelligence." The audit covered 1 January 2023 to 28 February 2026.</p>
          <p>These are the main findings, as set out in the report and the <a href="{OG_NR}" rel="noopener">OAG news release</a>:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Area</th><th scope="col">Finding</th></tr></thead>
            <tbody>
              <tr><th scope="row">Financial intelligence</th><td>FINTRAC took an average of about 4 months to provide intelligence when law enforcement flagged a concern. Half of surveyed recipients said it arrived too late to be useful.</td></tr>
              <tr><th scope="row">Proactive intelligence</th><td>The share FINTRAC generated on its own initiative fell from 38% in 2021-22 to 23% in 2024-25.</td></tr>
              <tr><th scope="row">Supervision</th><td>About 36,000 reporting entities were under FINTRAC's supervision by the end of the audit period. FINTRAC relied more on light-touch assessments, which gave lower assurance of compliance.</td></tr>
              <tr><th scope="row">MSB registration</th><td>About 2,500 registration, renewal and other MSB requests were waiting at publication, two years after a cyber-incident took the system offline.</td></tr>
              <tr><th scope="row">Public reporting</th><td>FINTRAC's reporting focused on activities and outputs, with little on outcomes, which made it hard to tell whether FINTRAC was achieving its mandate.</td></tr>
            </tbody>
          </table></div>
          <p>The audit also found that FINTRAC had a "formal, well-organized approach" to its supervision work.</p>"""),
        ("registration", "What does the audit say about the MSB registration backlog?", f"""          <p>After the March 2024 cyber-incident, FINTRAC had no backup system to speed up a return to normal operations, so it relied on a temporary process that needed much more manual work. The <a href="{OG_PDF}" rel="noopener">full report</a> gives this timeline:</p>
          <ul>
            <li>17 May 2024, 10 weeks after the incident: FINTRAC began offering workarounds for MSB registration.</li>
            <li>April 2025: a temporary measure let businesses with expired registrations keep operating if they had applied for renewal. The auditors note this also meant some businesses kept operating that may no longer meet the rules.</li>
            <li>August 2025, 17 months after the incident: FINTRAC set up a special team to clear the backlog.</li>
            <li>At publication: about 2,500 MSB requests were waiting, and FINTRAC was resolving about 150 cases a week.</li>
          </ul>
          <p>The auditors note that new businesses could not register and that renewal delays caused problems for banks that check an MSB's registry status before opening a business account. FINTRAC is building a new permanent system, expected in the 2027-28 fiscal year. The report also mentions the universal enrolment of all reporting entities that the government signalled in its 2024 Fall Economic Statement, and says MSB registration would continue to apply alongside it.</p>
          <p>FINTRAC's <a href="{OG_RENEW}" rel="noopener">renewal page</a> still says you must renew before the expiry date and that "the majority of complete applications are processed within three months." Neither the report nor FINTRAC's renewal page says whether the April 2025 measure is still in place, so do not rely on it. File early and keep proof of what you sent and when. Our guides cover <a href="msb-registration-renewal-canada.html">MSB registration renewal</a>, <a href="check-fintrac-msb-registration.html">how to check a registration</a> and <a href="msb-bank-account-canada.html">what banks check before opening an MSB account</a>.</p>"""),
        ("self-attestations", "Why do self-attestations and risk questionnaires matter more now?", f"""          <p>As the number of supervised businesses grew, FINTRAC did more self-attestations and risk questionnaires. The auditors say these "relied largely on reporting entities providing accurate and honest information" and that FINTRAC had limited ability to verify the answers without a deeper assessment. In the report, a self-attestation gives FINTRAC low confidence that a business complies. A resource-intensive examination gives high confidence.</p>
          <p>The auditors recommended that FINTRAC develop procedures to verify information from businesses in higher-risk sectors. FINTRAC agreed. Its response says answers to self-assessments, risk questionnaires and information demands, "including responses that deviate from expectations or demonstrate other red flags," already inform decisions on risk, follow-up supervision or enforcement. It says it will strengthen its existing approach, including a formal procedure to standardize these verification activities.</p>
          <p>For an MSB, every answer on a questionnaire should match a document you could produce. That means a current compliance program, risk assessment, training records and the last effectiveness review. Our guide to <a href="fintrac-examination-preparation.html">preparing for a FINTRAC examination</a> lists what examiners ask for.</p>"""),
        ("scorecards", "FINTRAC reporting scorecards", f"""          <p>The report says FINTRAC introduced scorecards in 2025. They are generated automatically from the transaction reports a business has submitted and give feedback on whether the information was complete and accurate. The auditors found that the scorecards did not clearly explain what needed fixing. In one case, a business with more than 210 flagged reports could not understand the error codes. When it asked, FINTRAC said it was aware that issues had been incorrectly flagged.</p>
          <p>FINTRAC agreed to check scorecards before sending them and to explain any non-compliance it identifies. Its response says the scorecards were a pilot and that most businesses made corrections or started changes before meeting a FINTRAC official. If you receive one, check each flagged report against your records, ask FINTRAC about any code you cannot match and keep a record of the corrections you make. Our <a href="fintrac-reporting-requirements.html">FINTRAC reporting guide</a> covers the report types and deadlines.</p>"""),
        ("str", "What does the audit mean for suspicious transaction reports?", f"""          <p>The auditors found that FINTRAC gave reporting entities indicators for spotting suspicious transactions but no specific guidance on avoiding stereotypes or implicit bias when they file suspicious transaction reports. They point out that Canada's National Risk Assessment identified this risk in 2023 and again in 2025. FINTRAC agreed. Its response says it will look at where guidance may be updated to discourage overreporting of suspicious transaction reports, such as those that contain stereotypes and implicit bias, and that guidance would be published in the 2027-28 fiscal year.</p>
          <p>Until then, FINTRAC's <a href="{OG_STR}" rel="noopener">STR guidance</a> sets the test. It asks for a "holistic assessment of facts, context" and indicators, and it says a fact "cannot be an opinion." Your grounds for suspicion should be explained so that another person with similar knowledge would likely reach the same conclusion from the same information. Build that test into your STR review step, and keep the review short enough that reports still go in "as soon as practicable," as the guidance requires.</p>"""),
        ("response", "FINTRAC's response to the audit", f"""          <p>In a <a href="{OG_STMT}" rel="noopener">statement on 29 October 2026</a>, FINTRAC pointed to the recent FATF evaluation. It quoted the FATF finding that its intelligence was used in 94% of law enforcement investigations into money laundering and criminal possession offences, and that 40% of urgent cases led to a disclosure in less than 10 days. It said it produced 7,214 disclosure packages from 3,007 unique disclosures in 2025-26, and that a $37 million increase in supervision-related resources over two years will strengthen its oversight of the 38,000 businesses subject to the Act. The audit's figure of about 36,000 is a count at the end of its audit period, 28 February 2026.</p>
          <p>Our post on the <a href="fintrac-annual-report-2025-26-msb-supervision.html">FINTRAC 2025-26 annual report</a> covers its supervision and penalty figures for the same year.</p>"""),
        ("checklist", "What should an MSB check after the audit?", f"""          <p>Each finding points to a control an MSB can test now.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Audit finding</th><th scope="col">What to check</th></tr></thead>
            <tbody>
              <tr><th scope="row">About 2,500 MSB requests waiting</th><td>Renewals and changes are filed early, with proof of submission on file for your bank.</td></tr>
              <tr><th scope="row">Self-reported answers to be verified</th><td>Every questionnaire answer is backed by a current document.</td></tr>
              <tr><th scope="row">Scorecards on report quality</th><td>Someone owns scorecard follow-up and logs each correction.</td></tr>
              <tr><th scope="row">STR bias guidance coming in 2027-28</th><td>STR narratives rest on facts, context and indicators, and a reviewer checks them without delaying filing past "as soon as practicable."</td></tr>
            </tbody>
          </table></div>
          <p>The compliance officer appointed under your compliance program should own each of these checks and record when each was done. Businesses without in-house compliance staff can fill that role with an <a href="outsourced-compliance-officer.html">outsourced compliance officer</a>.</p>"""),
    ],
    faqs=[("When was the Auditor General's audit of FINTRAC published?", "The Auditor General of Canada tabled FINTRAC's Activities to Combat Money Laundering in the House of Commons on 29 October 2026. The audit covered 1 January 2023 to 28 February 2026."),
          ("How many MSB registration requests are waiting at FINTRAC?", "The audit says about 2,500 registration, renewal and other requests from money services businesses were waiting to be processed at publication, and that FINTRAC was resolving about 150 cases a week."),
          ("When will FINTRAC's new MSB registration system be ready?", "FINTRAC expects to implement its new MSB registration system in the 2027-28 fiscal year and says it will look for ways to speed up development. In the meantime it has deployed an updated secure document transfer system."),
          ("Did FINTRAC accept the Auditor General's recommendations?", "Yes. FINTRAC agreed with all eight recommendations, including verifying self-reported information from higher-risk sectors, checking scorecards before sending them and publishing guidance on bias in suspicious transaction reports."),
          ("Should an MSB still renew its registration before the expiry date?", "Yes. FINTRAC's renewal page says you must renew before the expiry date and that it is your responsibility to renew on time. Most complete applications are processed within three months.")],
    sources=[("Office of the Auditor General of Canada, FINTRAC's Activities to Combat Money Laundering (29 October 2026)", OG_REPORT),
             ("Office of the Auditor General of Canada, full report (PDF)", OG_PDF),
             ("Office of the Auditor General of Canada, News release (29 October 2026)", OG_NR),
             ("FINTRAC, Statement on the Office of the Auditor General audit (29 October 2026)", OG_STMT),
             ("FINTRAC, Answer clarification requests, update, renew or cancel your registration", OG_RENEW),
             ("FINTRAC, Reporting suspicious transactions to FINTRAC", OG_STR)],
    related=["msb-registration-renewal-canada.html", "fintrac-examination-preparation.html", "fintrac-annual-report-2025-26-msb-supervision.html"],
)

# ------------------------------------------------------------------ 2026-11-23 FINTRAC 2025-26 annual report
# Update post. Facts checked 23 November 2026 against the FINTRAC pages below.
AR_REPORT = "https://fintrac-canafe.canada.ca/publications/ar/2026/1-eng"
AR_NUMBERS = "https://fintrac-canafe.canada.ca/publications/ar/2025-2026-info-eng"
AR_NR = "https://fintrac-canafe.canada.ca/new-neuf/nr/2026-10-26-eng"
AR_OAG = "https://fintrac-canafe.canada.ca/new-neuf/statement-declaration-26-10-29-eng"
AR_FATF = "https://fintrac-canafe.canada.ca/new-neuf/statementfatf-declarationgafi-eng"
AR_VSD = "https://fintrac-canafe.canada.ca/guidance-directives/exam-examen/vsdonc/1-eng"
AR_EXAM = "https://fintrac-canafe.canada.ca/guidance-directives/exam-examen/1-eng"
AR_AMP_POL = "https://fintrac-canafe.canada.ca/pen/2-eng"

POSTS["fintrac-annual-report-2025-26-msb-supervision.html"] = dict(
    checked="23 November 2026",
    title="FINTRAC Annual Report 2025-26: What It Means for MSBs | AML Canada",
    desc="FINTRAC's 2025-26 annual report: 433 MSB examinations and information demands, 82 revocations and $198M+ in MSB penalties. What MSBs should check now.",
    crumb="FINTRAC 2025-26 annual report",
    h1="FINTRAC's 2025-26 annual report: what the supervision figures mean for MSBs",
    lede="FINTRAC published its 2025-26 annual report on 26 October 2026. In the year to 31 March 2026, money services businesses received more than 55% of its assessment activity, 433 targeted examinations and information demands, and 82 registration revocations. This post sets out the supervision and enforcement figures that matter to MSBs and the compliance checks they point to.",
    label="Update · Regulation",
    service="outsourced-compliance-officer.html",
    also=["compliance-programs.html", "effectiveness-reviews.html", "msb-registration.html"],
    kind="update",
    date="2026-11-23",
    takeaways=["More than 55% of FINTRAC's 4,874 assessment and monitoring activities in 2025-26 were directed at money services businesses.",
               "FINTRAC ran 625 targeted examinations and information demands, and 433 of them were on MSBs.",
               "It revoked 82 MSB registrations, up from 12 the year before, and penalized nine MSBs for more than $198 million.",
               "FINTRAC received 294 voluntary self-declarations of non-compliance, many about late reporting caused by human error or systems issues."],
    sections=[
        ("figures", "What does FINTRAC's 2025-26 annual report say about supervision?", f"""          <p>FINTRAC published its <a href="{AR_REPORT}" rel="noopener">2025-26 Annual Report, Safe Canadians, Secure Economy</a> on 26 October 2026. The report covers the year to 31 March 2026. Its supervision chapter describes a new Supervision Framework that FINTRAC finalized, implemented and published during the year, and a focus on higher-risk businesses. The <a href="{AR_NR}" rel="noopener">news release</a> calls the 4,874 assessment and monitoring activities a record.</p>
          <p>These are the supervision figures FINTRAC reports in its <a href="{AR_NUMBERS}" rel="noopener">results by the numbers</a> page and in the report itself:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Measure (2025-26)</th><th scope="col">Figure</th></tr></thead>
            <tbody>
              <tr><th scope="row">Assessment and monitoring activities, all sectors</th><td>4,874</td></tr>
              <tr><th scope="row">Share of activities focused on MSBs</th><td>More than 55%</td></tr>
              <tr><th scope="row">Targeted examinations and information demands</th><td>625, including 433 on MSBs, 129 on financial entities and 26 on casinos</td></tr>
              <tr><th scope="row">Full-scope examinations</th><td>89, mostly dealers in precious metals and stones (34), real estate (29) and mortgage brokers (9)</td></tr>
              <tr><th scope="row">Self-attestations processed</th><td>812</td></tr>
              <tr><th scope="row">Risk questionnaires administered</th><td>984</td></tr>
              <tr><th scope="row">Voluntary self-declarations of non-compliance received</th><td>294</td></tr>
              <tr><th scope="row">MSB registrations revoked</th><td>82, up from 12 the previous year</td></tr>
              <tr><th scope="row">Notices of violation, all sectors</th><td>35, for more than $247 million</td></tr>
              <tr><th scope="row">Non-compliance cases disclosed to law enforcement</th><td>31, of which 28 involved MSBs</td></tr>
            </tbody>
          </table></div>"""),
        ("msb-focus", "Why did MSBs get most of FINTRAC's attention?", f"""          <p>The report says the 2025 Assessment of Money Laundering and Terrorist Financing Risks in Canada rated MSBs as having very high vulnerability, so FINTRAC "focused significant resources" on the sector, particularly on virtual asset service providers. The MSB work included:</p>
          <ul>
            <li>full-scope examinations of larger, more traditional MSBs;</li>
            <li>targeted assessments of crowdfunding platforms and payment service providers;</li>
            <li>information demands on high-risk virtual asset service providers.</li>
          </ul>
          <p>FINTRAC also says that, when it assessed virtual currency dealers, it found instances of exposure to dark markets related to the buying, selling and distribution of illegal fentanyl.</p>
          <p>The report describes a move from an audit approach to an assessment approach, with "more complex, lengthy and in-depth examinations" of larger businesses in higher-risk sectors. After an examination, FINTRAC monitors the business's action plan, and an action item closes only once the business can show it has taken all appropriate corrective measures. Our guide to <a href="fintrac-examination-preparation.html">preparing for a FINTRAC examination</a> covers what examiners ask for.</p>"""),
        ("registry", "What happened to MSB registrations in 2025-26?", f"""          <p>The registry grew in 2025-26 even as revocations rose. According to the annual report, 1,401 new MSBs registered and 625 renewed in 2025-26. FINTRAC denied 23 new registrations, 91 businesses ceased their registrations and 605 registrations expired, a figure that includes registrations that expired and were then renewed. As of 31 March 2026, 3,396 MSBs were registered, up from 2,778 a year earlier.</p>
          <p>FINTRAC revoked 82 registrations. The report says MSBs must respond in a timely manner to FINTRAC's demands for information "or their registrations are revoked," and that people convicted of certain offences are ineligible to register. FINTRAC publishes the names of revoked MSBs.</p>
          <p>The 82 figure covers the fiscal year. FINTRAC's 6 November 2026 statement gave a separate count of 161 revocations since the start of calendar year 2026, which we covered in our post on the <a href="ofac-sanctions-canadian-msbs-iran-fintrac.html">OFAC sanctions on Canadian MSBs</a>. Our guide to <a href="msb-registration-refused-revoked.html">refused and revoked MSB registrations</a> explains the process.</p>"""),
        ("penalties", "How large were FINTRAC's penalties?", f"""          <p>FINTRAC issued 35 notices of violation in 2025-26, up 52% from the previous year, for more than $247 million. The report calls it "by far the largest amount in FINTRAC's history." By number of notices of violation, the most penalized sectors were financial entities (12), MSBs (8), casinos (5) and real estate (5). FINTRAC's <a href="{AR_NUMBERS}" rel="noopener">results by the numbers</a> page compares the last five fiscal years:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Fiscal year</th><th scope="col">Notices of violation</th><th scope="col">Amount</th></tr></thead>
            <tbody>
              <tr><th scope="row">2025-26</th><td>35</td><td>More than $247 million</td></tr>
              <tr><th scope="row">2024-25</th><td>23</td><td>$25 million</td></tr>
              <tr><th scope="row">2023-24</th><td>12</td><td>$26 million</td></tr>
              <tr><th scope="row">2022-23</th><td>6</td><td>$1 million</td></tr>
              <tr><th scope="row">2021-22</th><td>15</td><td>$3.5 million</td></tr>
            </tbody>
          </table></div>
          <p>In its section on MSBs, the report says nine MSBs were penalized for more than $198 million, for violations that include compliance program deficiencies, failing to register and failing to report large virtual currency transactions. The report does not explain why this differs from the eight MSBs in its count of most penalized sectors. It names three MSB cases:</p>
          <ul>
            <li>Xeltox Enterprises Ltd. (operating as Cryptomus) received a $176 million penalty in October 2025, the largest in FINTRAC's history. Among other violations, FINTRAC found it failed to submit suspicious transaction reports where there were reasonable grounds to suspect links to trafficking in child sexual abuse material, fraud, ransomware payments and sanctions evasion.</li>
            <li>Peken Global Limited (also operating as KuCoin), a foreign MSB, received a $19,552,000 penalty in July 2025 for failing to register, failing to report large virtual currency transactions on 2,952 occasions and failing to report suspicious transactions on 33 occasions.</li>
            <li>MP Technology Services Ltd., a subsidiary of MoonPay Inc. and a foreign MSB, received a $536,853.35 penalty in November 2025 for four violations, including failing to report suspicious transactions with direct or indirect exposure to darknet marketplaces, sanctioned entities and child sexual abuse material.</li>
          </ul>
          <p>The report adds that the Strengthening Canada's Immigration System and Borders Act, passed in March 2026, raised penalties by up to 40 times and gave FINTRAC power to issue compliance orders. Failing to comply with an order can bring a penalty of up to $30 million or 3% of the business's global revenues. Our <a href="fintrac-penalties-amps.html">guide to FINTRAC penalties</a> explains how amounts are set under the <a href="{AR_AMP_POL}" rel="noopener">AMP policy</a>.</p>"""),
        ("self-declaration", "What is a voluntary self-declaration of non-compliance?", f"""          <p>A business that finds its own gaps can tell FINTRAC in writing. FINTRAC received 294 of these declarations in 2025-26. The report says many related to late reporting caused by human error or systems issues, or to fixing past non-compliance in recently onboarded sectors.</p>
          <p>FINTRAC's <a href="{AR_VSD}" rel="noopener">self-declaration page</a> says a declaration should include the business's name and contact details, the number and type of reports affected and the period involved, the reason for the problem, and a plan with measures and timelines to fix it and submit any outstanding reports. FINTRAC says it will work with the business to resolve the issue when the problem is not a repeat of an earlier declaration and the declaration was not made after the business was notified of an upcoming assessment activity.</p>"""),
        ("checklist", "What should an MSB check after reading the report?", f"""          <p>The report shows where FINTRAC spent its supervision effort in 2025-26. Here is a control an MSB can test against each finding.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">What the report shows</th><th scope="col">What to check</th></tr></thead>
            <tbody>
              <tr><th scope="row">433 targeted examinations and information demands on MSBs</th><td>Your compliance program documents, risk assessment, training records and last effectiveness review are current and can be produced quickly.</td></tr>
              <tr><th scope="row">Registrations revoked when MSBs do not answer information demands in time</th><td>Someone monitors the email address on your registration and answers FINTRAC by the deadline. Our <a href="fintrac-revocation-response-plan.html">revocation response plan</a> sets out the steps.</td></tr>
              <tr><th scope="row">Penalties for unreported suspicious and large virtual currency transactions</th><td>Your monitoring flags exposure to darknet markets, sanctioned entities and fraud, and your reports are filed on time.</td></tr>
              <tr><th scope="row">Failure to register was among the MSB violations</th><td>Every service you offer, including virtual currency and payment services, is covered by your registration.</td></tr>
              <tr><th scope="row">Action plan items close only when corrective measures are shown</th><td>Past examination findings have documented fixes and evidence that the fixes work.</td></tr>
              <tr><th scope="row">294 self-declarations, many about late reporting</th><td>You have a process to find reporting errors and decide whether to self-declare before an assessment is announced.</td></tr>
            </tbody>
          </table></div>
          <p>If your business has no dedicated compliance staff, an <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> can run these checks and handle FINTRAC correspondence. FINTRAC's <a href="{AR_EXAM}" rel="noopener">examination pages</a> describe what to expect if you are selected.</p>"""),
        ("outlook", "What comes next for FINTRAC supervision?", f"""          <p>In its <a href="{AR_FATF}" rel="noopener">statement on the FATF evaluation</a> of 29 September 2026, FINTRAC said its supervision-related resources will rise by 60% ($37 million) over the next two years, to strengthen oversight of the 38,000 businesses subject to the Act. In its <a href="{AR_OAG}" rel="noopener">statement on the Auditor General's audit</a> of 29 October 2026, FINTRAC said it will use the recommendations of the Office of the Auditor General and the FATF evaluation to strengthen its supervision.</p>
          <p>The annual report also says FINTRAC is strengthening its penalty framework to implement the higher amounts and compliance orders.</p>"""),
    ],
    faqs=[("When did FINTRAC publish its 2025-26 annual report?", "FINTRAC published its 2025-26 Annual Report, Safe Canadians, Secure Economy, on 26 October 2026. It covers the fiscal year that ended on 31 March 2026."),
          ("How many MSB registrations did FINTRAC revoke in 2025-26?", "FINTRAC revoked 82 money services business registrations in 2025-26, up from 12 the previous year. It publishes the names of revoked MSBs."),
          ("How many FINTRAC examinations focused on MSBs?", "Of the 625 targeted examinations and information demands FINTRAC carried out in 2025-26, 433 were on money services businesses. More than 55% of all its assessment activities were directed at MSBs."),
          ("How much did FINTRAC penalize MSBs in 2025-26?", "FINTRAC imposed administrative monetary penalties on nine money services businesses for more than $198 million, for violations including compliance program deficiencies, failing to register and failing to report large virtual currency transactions."),
          ("How many MSBs were registered with FINTRAC at 31 March 2026?", "FINTRAC's annual report says 3,396 money services businesses were registered as of 31 March 2026, up from 2,778 a year earlier.")],
    sources=[("FINTRAC, 2025-26 Annual Report, Safe Canadians, Secure Economy", AR_REPORT),
             ("FINTRAC, Results by the numbers 2025-26", AR_NUMBERS),
             ("FINTRAC, News release: 2025-26 Annual Report (26 October 2026)", AR_NR),
             ("FINTRAC, Statement on the FATF evaluation (29 September 2026)", AR_FATF),
             ("FINTRAC, Statement on the Office of the Auditor General audit (29 October 2026)", AR_OAG),
             ("FINTRAC, Voluntary self-declaration of non-compliance", AR_VSD),
             ("FINTRAC, Administrative monetary penalties policy", AR_AMP_POL),
             ("FINTRAC, Examinations", AR_EXAM)],
    related=["fintrac-examination-preparation.html", "msb-registration-refused-revoked.html", "fintrac-penalties-amps.html"],
)


# ------------------------------------------------------------------ 2026-11-21 OFAC sanctions on 8 Canadian MSBs
# Update post. Facts checked 21 November 2026 against the FINTRAC, OFAC and US Treasury pages below.
OS_STMT = "https://fintrac-canafe.canada.ca/new-neuf/statement-declaration-2026-11-06-eng"
OS_OFAC = "https://ofac.treasury.gov/recent-actions/20261106"
OS_PR = "https://home.treasury.gov/news/press-releases/sb0686"
OS_SANC = F_SANCTIONS
OS_IRI = "https://fintrac-canafe.canada.ca/obligations/dir-iri-eng"
OS_LPEP = F_LPEP
F_AMP_LIST = "https://fintrac-canafe.canada.ca/pen/4-eng"

POSTS["ofac-sanctions-canadian-msbs-iran-fintrac.html"] = dict(
    checked="21 November 2026",
    title="OFAC Sanctions 8 Canadian MSBs: Compliance Lessons | AML Canada",
    desc="US Treasury sanctioned eight Canadian MSBs on 6 November 2026 in coordination with FINTRAC. What happened, the Iran directive and what MSBs should check.",
    crumb="OFAC sanctions on Canadian MSBs",
    h1="OFAC sanctions eight Canadian MSBs: what money services businesses should check",
    lede="On 6 November 2026, the US Treasury's Office of Foreign Assets Control (OFAC) designated eight money services businesses based in Canada under its Iran sanctions, and FINTRAC said it coordinated with OFAC and FinCEN on the action. For Canadian MSBs, it is a reason to recheck sanctions screening and how Iran-connected transactions are identified and reported.",
    label="Update · Sanctions",
    service="compliance-programs.html",
    also=["outsourced-compliance-officer.html", "effectiveness-reviews.html"],
    kind="update",
    date="2026-11-21",
    takeaways=["OFAC added eight Canadian MSBs in Ontario and British Columbia to its SDN List under Executive Order 13902, for operating in the digital asset sector of the Iranian economy.",
               "The SDN entries list aliases, addresses, Canadian MSB registration numbers and, for four entities, TRX digital currency addresses, so screening on legal names alone can miss a match.",
               "FINTRAC says it has revoked 161 MSB registrations since the start of 2026 and imposed penalties totalling more than $198 million on nine MSBs over the past year.",
               "Canada's Iran ministerial directive already treats every transaction originating from or bound for Iran as high risk and requires it to be reported to FINTRAC."],
    sections=[
        ("what-happened", "What did OFAC and FINTRAC announce on 6 November 2026?", f"""          <p>OFAC designated eight Canadian money services businesses under Executive Order 13902 "for operating in the digital asset sector of the Iranian economy," according to the <a href="{OS_PR}" rel="noopener">US Treasury press release</a>. The action is part of Treasury's Operation Economic Outcast. Treasury says the businesses facilitate the exchange of Iranian rials and other currencies for digital assets, and that the action was coordinated with FinCEN and FINTRAC.</p>
          <p>The same day, FINTRAC published a <a href="{OS_STMT}" rel="noopener">public statement</a> confirming it had coordinated with OFAC and FinCEN "in the imposition of sanctions against eight Canadian money services businesses." FINTRAC added that, under the Proceeds of Crime (Money Laundering) and Terrorist Financing Act, it cannot disclose compliance actions against specific businesses except through a public notice of an administrative monetary penalty.</p>
          <p>The <a href="{OS_OFAC}" rel="noopener">OFAC recent actions notice</a> lists the eight entities added to the Specially Designated Nationals (SDN) List:</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Legal name in the SDN entry</th><th scope="col">Also known as (selected)</th><th scope="col">Province</th></tr></thead>
            <tbody>
              <tr><th scope="row">1380079 BC LTD</th><td>Amin Exchange Vancouver; Sarafi Amin</td><td>British Columbia</td></tr>
              <tr><th scope="row">2397639 ONTARIO LTD</th><td>Farah Exchange</td><td>Ontario</td></tr>
              <tr><th scope="row">B GALAXY INC</th><td>Cryptoyal; C Exchange</td><td>Ontario</td></tr>
              <tr><th scope="row">CCC INC</th><td>Ccurrency Exchange; Sarafi C; Parsis Exchange; Salam Exchange</td><td>Ontario</td></tr>
              <tr><th scope="row">DARVISH EXCHANGE</th><td>Kanata MD Inc; Canada Exchange</td><td>Ontario</td></tr>
              <tr><th scope="row">DIVERSE TRADE INC</th><td>Million Exchange; Millionex</td><td>Ontario</td></tr>
              <tr><th scope="row">NIA NATIONS CURRENCY LTD</th><td>NIA Exchange</td><td>British Columbia</td></tr>
              <tr><th scope="row">TOP PC TECHNICIAN INC</th><td>2840711 Ontario Inc; Amin Exchange Toronto</td><td>Ontario</td></tr>
            </tbody>
          </table></div>
          <p>The entries for 1380079 BC LTD and DIVERSE TRADE INC also give addresses in Montreal, Quebec. Each entry lists a Canadian MSB registration number.</p>"""),
        ("treasury-findings", "What does Treasury say these businesses did?", f"""          <p>Treasury says digital asset addresses linked to several of the businesses transacted with sanctioned Iranian exchanges, including Nobitex, Wallex, Ramzinex, Bitpin, Aban Tether Exchange and Shelbit, or with addresses associated with Iran's Islamic Revolutionary Guard Corps.</p>
          <p>Treasury also says several of the businesses worked with an OFAC-sanctioned Canadian drug trafficker, who used couriers to bring bulk cash to money exchange businesses in the Vancouver and Toronto areas that converted it into digital assets to send abroad. It adds that several of the businesses "have changed their business names and addresses in an attempt to evade detection and enforcement actions."</p>
          <p>Treasury's account describes the exchange of rials for virtual currency, cash converted to virtual currency for transfer abroad, and changes of business name and address. These are Treasury's statements. FINTRAC's statement does not describe the conduct of any of the eight businesses, and none of them appears on FINTRAC's <a href="{F_AMP_LIST}" rel="noopener">public notice list of penalties</a> as of 21 November 2026.</p>"""),
        ("fintrac-numbers", "What did FINTRAC say about MSB enforcement?", f"""          <p>FINTRAC's statement gave these figures, which go beyond the eight businesses:</p>
          <ul>
            <li>Since the beginning of 2026, FINTRAC has revoked the registrations of 161 money services businesses, "more than the last three years combined."</li>
            <li>Over the past year, it imposed administrative monetary penalties on nine MSBs for more than $198 million, for violations that include failing to register and failing to report large virtual currency transactions.</li>
            <li>Over the past year, it disclosed 28 cases of MSB non-compliance to law enforcement.</li>
            <li>Since Bill C-12 passed in March 2026, operating without a valid MSB registration can bring, on conviction on indictment, a fine of up to $5,000,000, up to five years in prison, or both.</li>
          </ul>
          <p>Our guides on <a href="fintrac-penalties-amps.html">FINTRAC penalties</a> and <a href="msb-registration-refused-revoked.html">refused and revoked MSB registrations</a> explain how penalties and revocations work.</p>"""),
        ("canadian-rules", "Which Canadian rules apply to Iran-connected transactions?", f"""          <p>An OFAC designation is a US measure. Your obligations to FINTRAC come from Canadian law. The sanctions evasion and listed property reports below depend on Canadian sanctions laws and lists, so a match on the SDN List alone does not trigger them. The Iran directive and suspicious transaction reporting for money laundering or terrorist financing can still apply.</p>
          <h3>The ministerial directive on Iran</h3>
          <p>The directive came into force on July 25, 2020 and was amended on February 15, 2024 and November 15, 2025, according to <a href="{OS_IRI}" rel="noopener">FINTRAC's Iran directive guidance</a>. For every transaction originating from or bound for Iran, whatever the amount, you must treat it as high risk and verify the identity of the client who requests or benefits from it. Your due diligence must establish the source of the funds or virtual currency, the purpose of the transaction and the beneficial ownership or control of any entity involved. You must also keep a record and report the transaction to FINTRAC. FINTRAC's examples of a connection include virtual currency or currency exchange transactions involving the Iranian rial, and online transactions traced to an IP address geolocated in Iran. Our <a href="fintrac-travel-rule-ministerial-directives.html">ministerial directives guide</a> covers the "IR2020" reporting field.</p>
          <h3>Suspicious transaction reports for sanctions evasion</h3>
          <p>You must report completed and attempted transactions when there are reasonable grounds to suspect they relate to a sanctions evasion offence, according to <a href="{OS_SANC}" rel="noopener">FINTRAC's sanctions evasion guidance</a>. FINTRAC defines that offence by reference to orders and regulations under the United Nations Act, the Special Economic Measures Act and the Sergei Magnitsky Law, and points to the Consolidated Canadian Autonomous Sanctions List and the UN Security Council list. Suspicions of money laundering or terrorist financing are reportable on their own terms; see our <a href="fintrac-reporting-requirements.html">FINTRAC reporting guide</a>.</p>
          <h3>Listed person or entity property reports</h3>
          <p>If you must disclose property of a listed person or entity under the Criminal Code, the United Nations Act, the Special Economic Measures Act or the Sergei Magnitsky Law, you must also send FINTRAC a Listed Person or Entity Property Report immediately, according to <a href="{OS_LPEP}" rel="noopener">FINTRAC's guidance</a>. Property includes virtual currency.</p>"""),
        ("checklist", "What should an MSB check in its program now?", f"""          <p>Your risk assessment sets how far each of these checks needs to go.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">What the case shows</th><th scope="col">What to check</th></tr></thead>
            <tbody>
              <tr><th scope="row">SDN entries list aliases, addresses, MSB registration numbers and, for four entities, TRX addresses</th><td>If you screen against the SDN List, for example because of US banking or counterparty exposure, your tool matches on all of these identifiers, is updated when lists change, and covers TRX addresses if you support that network.</td></tr>
              <tr><th scope="row">Exchange of rials for virtual currency</th><td>Staff can spot an Iran connection, and every such transaction gets the directive's identification, due diligence, record keeping and reporting steps.</td></tr>
              <tr><th scope="row">Bulk cash converted to virtual currency for transfer abroad</th><td>Your monitoring flags cash-to-virtual-currency patterns, and your large cash and large virtual currency transaction reports are filed on time.</td></tr>
              <tr><th scope="row">Name and address changes</th><td>Know-your-client and counterparty files are refreshed, and changes to a business client's name, address or ownership trigger a new review.</td></tr>
              <tr><th scope="row">FINTRAC's guidance covers sanctions evasion risk</th><td>Your written risk assessment covers sanctions evasion risk, as <a href="{F_G4}" rel="noopener">FINTRAC's compliance program guidance</a> expects.</td></tr>
            </tbody>
          </table></div>
          <p>Our guide to the <a href="fintrac-risk-assessment-msb.html">MSB risk assessment</a> explains the risk factors FINTRAC expects you to document. A <a href="compliance-programs.html">compliance program review</a> can test whether these controls work in practice.</p>"""),
        ("us-exposure", "Why does a US designation matter to a Canadian MSB?", f"""          <p>Treasury's press release says US persons are generally prohibited from dealing with designated persons, and that entities owned 50% or more by blocked persons are also blocked. It adds that non-US persons are prohibited from causing US persons to violate US sanctions, and that financial institutions and others "may risk exposure to sanctions" for certain transactions with designated persons. Each SDN entry also notes "secondary sanctions risk" under section 2 of Executive Order 13902.</p>
          <p>If your business uses US banks, US dollar settlement or US-based service providers, those providers may be US persons subject to these prohibitions. Whether and how US sanctions apply to a specific business is a legal question, so get advice from a sanctions lawyer if any of your clients or counterparties appear on the SDN List. This post is general information, not legal advice.</p>"""),
    ],
    faqs=[("Which Canadian MSBs did OFAC sanction in November 2026?", "On 6 November 2026, OFAC added 1380079 BC Ltd, 2397639 Ontario Ltd, B Galaxy Inc, CCC Inc, Darvish Exchange, Diverse Trade Inc, NIA Nations Currency Ltd and Top PC Technician Inc to its SDN List under Executive Order 13902."),
          ("Did FINTRAC take part in the OFAC sanctions?", "FINTRAC said in a public statement on 6 November 2026 that it coordinated with OFAC and FinCEN in the imposition of sanctions against eight Canadian money services businesses."),
          ("Do Canadian MSBs have to report transactions connected to Iran?", "Yes. Under the ministerial directive on Iran, every transaction originating from or bound for Iran must be treated as high risk and reported to FINTRAC, whatever the amount."),
          ("Do MSBs have to report suspected sanctions evasion to FINTRAC?", "Yes. FINTRAC requires a suspicious transaction report when there are reasonable grounds to suspect a transaction relates to a sanctions evasion offence under Canada's United Nations Act, Special Economic Measures Act or Sergei Magnitsky Law."),
          ("How many MSB registrations has FINTRAC revoked in 2026?", "FINTRAC said on 6 November 2026 that it had revoked the registrations of 161 money services businesses since the beginning of 2026, more than the previous three years combined.")],
    sources=[("FINTRAC, Public Statement: Sanctions on Canadian Money Services Businesses (6 November 2026)", OS_STMT),
             ("OFAC, Recent actions: Iran-related designations (6 November 2026)", OS_OFAC),
             ("US Treasury, Operation Economic Outcast press release (6 November 2026)", OS_PR),
             ("FINTRAC, Report suspected sanctions evasion", OS_SANC),
             ("FINTRAC, Guidance on the Ministerial Directive on Iran", OS_IRI),
             ("FINTRAC, Reporting listed person or entity property", OS_LPEP),
             ("FINTRAC, Compliance program requirements (Guide 4)", F_G4),
             ("FINTRAC, Public notice of administrative monetary penalties", F_AMP_LIST)],
    related=["fintrac-travel-rule-ministerial-directives.html", "fintrac-risk-assessment-msb.html", "msb-registration-refused-revoked.html"],
)



# ------------------------------------------------------------------ 2026-11-03 Bank of Canada supervision update
# ------------------------------------------------------------------ 2026-11-03 BoC PSP supervision update recap
# Update post. Facts checked 3 November 2026 against the sources below; session remarks are attributed in the text.
BU1_ACT = "https://laws-lois.justice.gc.ca/eng/acts/R-7.36/FullText.html"
BU1_REGS = "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2023-229/FullText.html"
BU1_MILE = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/retail-payments-supervision-key-milestones/"
BU1_ORIR = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/operational-risk-and-incident-response.pdf"
BU1_INC = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/Incident-notification.pdf"
BU1_SG = "https://www.bankofcanada.ca/wp-content/uploads/2024/02/safeguarding-end-user-funds.pdf"
BU1_SAT = "https://www.bankofcanada.ca/wp-content/uploads/2026/10/safeguarding-end-user-funds_self-assessment-tool.pdf"
BU1_FAQ = "https://www.bankofcanada.ca/2026/11/frequently-asked-questions-about-retail-payments-supervision/"
BU1_ENF = "https://www.bankofcanada.ca/regulatory-oversight/retail-payments/enforcement-decisions/"
BU1_NOV = "https://www.bankofcanada.ca/2026/06/bank-canada-begin-publishing-notices-violation-payment-service-providers/"
BU1_REVIEW = "https://www.bankofcanada.ca/2025/01/reviews-and-appeals/"
BU1_AR = "https://www.bankofcanada.ca/2024/10/annual-reporting/"
BU1_METRICS = "https://www.bankofcanada.ca/2024/10/annual-reporting-of-retail-payment-activity-metrics/"
BU1_CRIT = "https://www.bankofcanada.ca/2026/12/criteria-for-registering-payment-service-providers/"
BU1_ACQ = "https://www.bankofcanada.ca/2024/08/acquisitions-of-control-and-prescribed-changes/"
BU1_CHG = "https://www.bankofcanada.ca/2026/06/reporting-changes-to-registration-information/"
BU1_C3 = "https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2026_3/FullText.html"
BU1_C30 = "https://www.parl.ca/legisinfo/en/bill/45-1/c-30"
BU1_STABLE = "https://gazette.gc.ca/rp-pr/p1/2026/2026-10-24/html/reg1-eng.html"
BU1_CDB = "https://gazette.gc.ca/rp-pr/p1/2026/2026-06-27/html/reg3-eng.html"
BU1_PC = "https://www.payments.ca/connect/membership/payment-service-provider-participation"

POSTS["bank-of-canada-psp-supervision-update-november-2026.html"] = dict(
    checked="3 November 2026",
    title="Bank of Canada PSP Supervision Update, 2 Nov 2026 | AML Canada",
    desc="What PSPs heard at the Bank of Canada PSP supervision update on 2 November 2026: priorities, safeguarding, enforcement, AI, fees, policy and 14 audience Q&As.",
    crumb="BoC supervision update, Nov 2026",
    h1="Bank of Canada PSP supervision update, 2 November 2026: what PSPs heard",
    lede="At its Bank of Canada PSP supervision update on 2 November 2026, the Bank told payment service providers (PSPs) that it expects full compliance with the Retail Payment Activities Act (RPAA) now, after its first year of supervision. Staff covered assessments, safeguarding, enforcement, AI risk, PSP Connect, annual reporting, cost recovery and policy, then answered 14 audience questions.",
    label="Update · RPAA",
    service="rpaa-compliance-program.html",
    kind="update",
    date="2026-11-03",
    takeaways=["Bank staff said every PSP should already comply, and an assessment starts with a request for information that asks for evidence of practice.",
               "As of 3 November 2026, all 13 published RPAA notices of violation carry a $0 penalty and concern late registration. Staff said penalties with amounts will follow.",
               "The next annual report is due March 31, 2027 for the 2026 calendar year, and staff signalled stricter enforcement for late filers.",
               "Assessment fees and the new digital wallet payment function were not in force on 3 November 2026. Bank staff said they expect fees to start in 2027."],
    sections=[
        ("glance", "What did the Bank of Canada cover at its 2 November 2026 PSP supervision update?", f"""          <p>The Bank of Canada held a virtual RPAA supervision update for PSPs on 2 November 2026, a little over a year after the operational risk, safeguarding and reporting requirements took effect on September 8, 2025, according to its <a href="{BU1_MILE}" rel="noopener">supervision milestones page</a>. Statuses below are as of 3 November 2026.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">Segment</th><th scope="col">Main point</th><th scope="col">Next step or date</th></tr></thead>
            <tbody>
              <tr><th scope="row">Supervision priorities</th><td>Six recurring framework gaps</td><td>Assessments open with a request for information</td></tr>
              <tr><th scope="row">Safeguarding</th><td>Evidence for each account and a traceable ledger</td><td>Self-assessment tool, October 2026</td></tr>
              <tr><th scope="row">Enforcement</th><td>13 notices of violation, all $0, all for late registration</td><td>Penalties with amounts to be published</td></tr>
              <tr><th scope="row">AI</th><td>No new rules</td><td>Map AI use to your framework</td></tr>
              <tr><th scope="row">PSP Connect</th><td>Shared messages, several admins</td><td>New metrics screens</td></tr>
              <tr><th scope="row">Annual reporting</th><td>92% filed; section 4 errors</td><td>Due March 31, 2027</td></tr>
              <tr><th scope="row">Cost recovery</th><td>Fees not in force</td><td>Interim bill expected spring 2027</td></tr>
              <tr><th scope="row">Policy</th><td>Digital wallets, stablecoins, consumer-driven banking, Real-Time Rail</td><td>Finance Canada sets timing</td></tr>
            </tbody>
          </table></div>"""),
        ("priorities", "What are the Bank of Canada's supervision priorities for PSPs?", """          <p>Bank staff said every PSP should already comply with the operational risk and incident response requirements, and that supervision is risk-based and centred on end-user impact. Staff listed six areas where some PSPs fell short:</p>
          <ul>
            <li>yearly framework approval by the senior officer and any board (RPAR section 5);</li>
            <li>indicators for each integrity, confidentiality and availability objective;</li>
            <li>a yearly assessment of every third-party provider that supports a payment function;</li>
            <li>prescribed incident plan items, such as escalation and transaction status;</li>
            <li>monitoring for anomalous events;</li>
            <li>procedures another person could repeat.</li>
          </ul>
          <p>Staff walked through the assessment cycle: document request, review and questions, then findings in writing and a wrap-up meeting. Staff said "assessment readiness starts before an assessment begins." Our guide to <a href="rpaa-compliance-frameworks.html">RPAA compliance frameworks</a> covers each requirement.</p>"""),
        ("safeguarding", "What did the Bank say about safeguarding end-user funds?", f"""          <p>Bank staff said a safeguarding account holds end-user funds only, and a PSP should have evidence for each account that no right of set-off or compensation applies. Other points:</p>
          <ul>
            <li>Trust arrangements need trust documents and a legal opinion, described in the Bank's <a href="{BU1_FAQ}" rel="noopener">supervision FAQ</a>.</li>
            <li>Insurance or guarantee cover still requires segregation.</li>
            <li>Funds not placed on receipt are logged as a shortfall, under paragraphs 2.7 and 4.8 of the <a href="{BU1_SG}" rel="noopener">safeguarding guideline</a>.</li>
            <li>Staff called daily shortfall checks a best practice.</li>
          </ul>
          <p>The Bank's October 2026 <a href="{BU1_SAT}" rel="noopener">self-assessment tool</a> says it is voluntary and that completing it does not show compliance. Our <a href="rpaa-safeguarding-end-user-funds.html">safeguarding guide</a> explains the rules.</p>"""),
        ("enforcement", "How is the Bank of Canada enforcing the RPAA?", f"""          <p>Bank staff described a graduated approach that usually starts with supervision and escalates when that fails or a case is serious. As of 3 November 2026, the Bank's <a href="{BU1_ENF}" rel="noopener">enforcement decisions list</a> shows 13 notices of violation, each with a $0 penalty, all for operating before registering as RPAA section 23 requires.</p>
          <p>Warning letters stay private. Under RPAA paragraph 76(2)(b), a compliance agreement can halve a penalty, and section 101 lets the regulations set penalties of up to $10 million per violation. According to staff, future notices will sometimes carry a dollar penalty, and those will be posted too. Late 2026 annual reports drew warning letters, and staff said the 2027 cycle will likely involve different tools.</p>"""),
        ("ai", "Are there AI-specific RPAA requirements for PSPs?", """          <p>No. Bank staff said existing RPAA and RPAR expectations continue to apply as AI evolves, so AI use sits inside the risk management and incident response framework a PSP already has. Staff named shadow AI, prompt injection, AI-made impersonation and shared model providers as risks. They stressed a named owner for each use case, narrow permissions, human reviewers who can stop an action, and logs that can reconstruct events.</p>"""),
        ("psp-connect", "What has changed in PSP Connect?", """          <p>Bank staff said portal messages are now visible to all of a PSP's authorized users, while automated messages still go to the primary contact. A PSP can have more than one organization admin to add and remove users. A bug that blocked registration information change submissions is fixed, and a fix for copying earlier answers into a change report is in progress.</p>"""),
        ("annual-report", "What did the first RPAA annual report cycle show?", f"""          <p>The first annual report drew filings from 92% of PSPs registered by late March 2026, Bank staff said, and the Bank followed up with the other 8% because not filing is a violation. Most errors were in section 4: blank fields, all-end-user totals lower than Canadian-only totals, and a misread electronic funds transfer definition.</p>
          <p>Under RPAR section 18, the 2026 report must reach the Bank by March 31, 2027. Staff said the new form flags incomplete or inconsistent entries and accepts figures pasted in bulk from a spreadsheet such as Excel. One staff member said: "The value of the information really depends on it being complete and accurate." See the Bank's <a href="{BU1_METRICS}" rel="noopener">metrics guidance</a> and our <a href="rpaa-annual-report.html">RPAA annual report guide</a>.</p>"""),
        ("fees", "When will PSPs pay RPAA assessment fees?", f"""          <p>Not yet. As of 3 November 2026, the RPAA's assessment fee sections (99 and 100) are not in force, and Bank staff said they expect cost recovery to start in 2027, subject to change. The <a href="{BU1_C30}" rel="noopener">Spring Economic Update 2026 Implementation Act</a>, which received Royal Assent on June 18, 2026, moves these powers into the Bank of Canada Act on a date to be set by order.</p>
          <p>On staff's timeline, a first invoice in spring 2027 would use the 2026 annual report figures, and its amount would come off the spring 2028 invoice. Staff did not say which figures will set the bill.</p>"""),
        ("policy", "Which policy changes affect PSPs next?", f"""          <p>Bank staff said the Department of Finance leads legislation and timing. Status as of 3 November 2026:</p>
          <ul>
            <li><strong>Digital wallets.</strong> The <a href="{BU1_C3}" rel="noopener">Budget 2025 Implementation Act, No. 1</a> (S.C. 2026, c. 3, s. 604) would add a payment function for maintaining an end user's tokenized payment instrument or private key. It was not in force then. It came into force on 1 December 2026, as our <a href="rpaa-digital-wallet-payment-function-in-force.html">post on the change</a> explains.</li>
            <li><strong>Stablecoins.</strong> Proposed <a href="{BU1_STABLE}" rel="noopener">Stablecoin Regulations</a> appeared in the Canada Gazette, Part I, on October 24, 2026.</li>
            <li><strong>Consumer-driven banking.</strong> Proposed <a href="{BU1_CDB}" rel="noopener">regulations</a> appeared on June 27, 2026, for a framework overseen by the Bank.</li>
            <li><strong>Real-Time Rail.</strong> Payments Canada requires RPAA registration for <a href="{BU1_PC}" rel="noopener">PSP membership</a>. Staff said the rail should launch soon, phased through 2027.</li>
          </ul>"""),
        ("questions", "What did PSPs ask the Bank, and what did staff answer?", f"""          <p>These are the audience questions as read out, with light grammar cleanup.</p>
          <h3>When can we expect all applicants to be reviewed?</h3>
          <p>There is no set timeline, staff said, since each file passes to the Department of Finance, which coordinates the national security review, once the Bank is done. Sending a complete file the first time cuts delays.</p>
          <h3>What happens if PSPs that should be registered don't register? Is there any action the Bank of Canada can take? What should PSPs do if they see competitors in their vertical not registered as a PSP?</h3>
          <p>Staff said operating unregistered is a very serious violation and has drawn notices of violation. Concerns can go through the Bank's general inquiries form, though the Bank won't report back.</p>
          <h3>What operational threshold constitutes a material impact that requires an immediate incident report to the Bank?</h3>
          <p>Staff said an incident is reportable when it materially affects an end user, another PSP or a clearing house, whatever the root cause, and the <a href="{BU1_INC}" rel="noopener">incident notification guideline</a> gives examples. Notify the Bank and affected parties within 48 hours; see our <a href="rpaa-incident-reporting.html">incident reporting guide</a>.</p>
          <h3>As PSPs increasingly adopt AI for fraud detection, AML monitoring and risk management, how does the Bank view the balance between innovation, model risk, data protection and regulatory oversight?</h3>
          <p>Staff said the RPAA aims to support responsible innovation, while a PSP using AI stays answerable for the results. The Bank looks at outcomes and does not prescribe technologies.</p>
          <h3>What is the review and appeals process following a refusal of a registration application?</h3>
          <p>Request a review within 30 days after service, and appeal the review decision to the Federal Court within 30 days, according to the Bank's <a href="{BU1_REVIEW}" rel="noopener">reviews and appeals page</a>.</p>
          <h3>How does the Bank plan to align RPAA requirements with other Canadian regimes, such as FINTRAC and provincial money services business rules, to avoid duplicate obligations?</h3>
          <p>Staff said the mandates differ, and talks with FINTRAC and others have started, possibly toward a memorandum of understanding. Our <a href="rpaa-vs-fintrac-msb-registration.html">RPAA vs FINTRAC guide</a> compares them.</p>
          <h3>What are the biggest lessons that the Bank has learned so far? Have there been any surprises?</h3>
          <p>Staff said early compliance problems came as no surprise. They added that registration is activity-based and does not mean a PSP showed compliance before it was registered.</p>
          <h3>What will be the significant changes in oversight and regulation over the next 12 months?</h3>
          <p>Staff expect no major RPAA shifts, and named the assessment fee formula as the main new item.</p>
          <h3>Are there any examples, templates or best practice formats that the Bank of Canada recommends for documenting annual testing plans and procedures?</h3>
          <p>No. Staff said one format wouldn't suit every business model, so PSPs should follow the <a href="{BU1_ORIR}" rel="noopener">operational risk guideline</a>.</p>
          <h3>Is a payment facilitator between a merchant and acquirer subject to holding funds requirements if it settles to the merchant immediately? What if settlement occurs the next business day or once a week?</h3>
          <p>Staff said it depends on the facts: funds sent on with an immediate transfer instruction are generally not held, while funds kept for a predetermined future settlement date typically are. The Bank's <a href="{BU1_CRIT}" rel="noopener">registration criteria</a> explain the test.</p>
          <h3>How should PSPs handle changes in control, new owners or new key persons, and does the Bank need advance notice or approval?</h3>
          <p>An acquisition of control needs registration under a new application before closing (<a href="{BU1_ACQ}" rel="noopener">Bank policy</a>). Staff said new key persons need advance notice through PSP Connect and no approval.</p>
          <h3>What level of detail does the Bank expect in an incident report, and how does it want post-incident reviews handled?</h3>
          <p>Staff said to notify within 48 hours, add interim notices, and finish with a final notice giving the root cause and fixes. Staff expect a post-incident review.</p>
          <h3>For smaller or less complex PSPs, what would the Bank of Canada consider sufficient evidence to demonstrate compliance with the annual RPAA testing requirement?</h3>
          <p>Staff said scope and frequency can be proportionate and risk-based, and smaller PSPs still need thorough, documented testing.</p>
          <h3>What are the biggest challenges in moving from policy objectives on paper to operational frameworks that work in practice for both incumbents and innovators? How do you ensure that oversight supports innovation rather than slowing it down?</h3>
          <p>Staff said the two can coexist when rules stay workable, and the Bank coordinates with Finance and other regulators to limit duplication.</p>"""),
    ],
    faqs=[("What did the Bank of Canada say at its November 2026 PSP supervision update?", "At its 2 November 2026 update, the Bank said PSPs should already comply with the RPAA. Staff covered framework gaps, safeguarding, enforcement, AI, PSP Connect, annual reports, assessment fees and policy."),
          ("Has the Bank of Canada fined any PSPs under the RPAA?", "As of 3 November 2026, the Bank had published 13 notices of violation, all with a $0 penalty for late registration. Staff said penalties with amounts will follow."),
          ("When is the next RPAA annual report due?", "The 2026 report is due by March 31, 2027, under section 18 of the Retail Payment Activities Regulations."),
          ("Do PSPs pay RPAA assessment fees yet?", "No, not as of 3 November 2026. Bank staff said they expect fees from 2027, with interim bills in spring 2027, subject to change."),
          ("Is a registered PSP considered compliant by the Bank of Canada?", "No. Bank staff said registration brings a PSP into supervision. Compliance is checked afterwards through reporting and assessments.")],
    sources=[("Bank of Canada, Retail payments supervision key milestones", BU1_MILE),
             ("Bank of Canada, Operational risk and incident response guideline", BU1_ORIR),
             ("Bank of Canada, Incident notification guideline", BU1_INC),
             ("Bank of Canada, Safeguarding end-user funds guideline", BU1_SG),
             ("Bank of Canada, Safeguarding end-user funds: self-assessment tool", BU1_SAT),
             ("Bank of Canada, Retail payments supervision FAQ", BU1_FAQ),
             ("Bank of Canada, Enforcement decisions", BU1_ENF),
             ("Bank of Canada, Publishing notices of violation", BU1_NOV),
             ("Bank of Canada, Reviews and appeals", BU1_REVIEW),
             ("Bank of Canada, Annual reporting (supervisory policy)", BU1_AR),
             ("Bank of Canada, Annual reporting of retail payment activity metrics", BU1_METRICS),
             ("Bank of Canada, Criteria for registering payment service providers", BU1_CRIT),
             ("Bank of Canada, Acquisitions of control and prescribed changes", BU1_ACQ),
             ("Bank of Canada, Reporting changes to registration information", BU1_CHG),
             ("Retail Payment Activities Act", BU1_ACT),
             ("Retail Payment Activities Regulations", BU1_REGS),
             ("Budget 2025 Implementation Act, No. 1, S.C. 2026, c. 3", BU1_C3),
             ("Parliament of Canada, Bill C-30 (Spring Economic Update 2026 Implementation Act)", BU1_C30),
             ("Canada Gazette, Part I, Proposed Stablecoin Regulations", BU1_STABLE),
             ("Canada Gazette, Part I, Proposed Consumer-Driven Banking Regulations", BU1_CDB),
             ("Payments Canada, Payment service provider participation", BU1_PC)],
    related=["rpaa-compliance-frameworks.html", "rpaa-annual-report.html", "rpaa-safeguarding-end-user-funds.html"],
)


# ------------------------------------------------------------------ 2026-10-30 Necosmart penalty
P_NECO = "https://fintrac-canafe.canada.ca/pen/amps/pen-2026-05-14-eng"
P_NECO_NR = "https://fintrac-canafe.canada.ca/new-neuf/nr/2026-05-14-eng"
POSTS["fintrac-penalty-necosmart-virtual-currency-msb.html"] = dict(
    checked="30 October 2026",
    title="FINTRAC Penalizes Necosmart $693,742.50: MSB Lessons | AML Canada",
    desc="FINTRAC penalized Edmonton MSB Necosmart $693,742.50 for missed suspicious transaction reports, unapplied EDD and record gaps. Crypto MSB lessons.",
    crumb="Necosmart penalty",
    h1="FINTRAC penalizes Necosmart $693,742.50: what virtual currency MSBs can learn",
    lede="FINTRAC imposed a $693,742.50 administrative monetary penalty on 13010431 Canada Inc., also operating as Necosmart, a money services business in Edmonton, Alberta, for 5 violations found during a compliance examination. Two of the violations involve controls the business had written down but did not carry out.",
    label="Update · Penalties",
    service="compliance-programs.html",
    also=["outsourced-compliance-officer.html", "effectiveness-reviews.html"],
    date="2026-10-30",
    takeaways=["Necosmart failed to submit 4 suspicious transaction reports. In 3 of them it had spotted some indicators but did not take further measures, such as a holistic review.",
               "FINTRAC found that enhanced due diligence steps and risk mitigation measures in its documents were not carried out in practice.",
               "Its policies and procedures were incomplete and not tailored to how the business operated.",
               "FINTRAC counted 94 record keeping deficiencies in its virtual currency exchange transaction tickets."],
    sections=[
        ("summary", "What FINTRAC found", f"""          <p>FINTRAC published the <a href="{P_NECO}" rel="noopener">public notice</a> on May 14, 2026. It says FINTRAC imposed a penalty of $693,742.50 on 13010431 Canada Inc., also operating as Necosmart, a money services business in Edmonton, Alberta, on March 27, 2026, for 5 violations found during a compliance examination. The <a href="{P_NECO_NR}" rel="noopener">news release</a> refers to the business's virtual currency exchange transaction tickets, so the lessons are most relevant to MSBs that deal in virtual currency.</p>
          <div class="table-wrap"><table>
            <thead><tr><th scope="col">#</th><th scope="col">Violation</th><th scope="col">Provision</th><th scope="col">Class</th></tr></thead>
            <tbody>
              <tr><th scope="row">1</th><td>Failure to submit 4 suspicious transaction reports</td><td>Act, section 7</td><td>Very serious</td></tr>
              <tr><th scope="row">2</th><td>Written compliance policies and procedures inadequate, incomplete and not tailored to operations</td><td>Act, subsection 9.6(1); Regulations, paragraph 156(1)(b)</td><td>Serious</td></tr>
              <tr><th scope="row">3</th><td>Enhanced measures for high-risk clients not adequately developed and applied</td><td>Act, subsection 9.6(3); Regulations, section 157</td><td>Serious</td></tr>
              <tr><th scope="row">4</th><td>Risk assessment did not adequately assess and document inherent risks</td><td>Act, subsection 9.6(2); Regulations, paragraph 156(1)(c)</td><td>Serious</td></tr>
              <tr><th scope="row">5</th><td>Prescribed records not kept: 94 deficiencies in virtual currency exchange transaction tickets</td><td>Act, section 6; Regulations, paragraph 36(j)</td><td>Minor</td></tr>
            </tbody>
          </table></div>
          <p>The notice does not break the total down by violation. It also does not say whether the penalty has been paid or appealed.</p>"""),
        ("str", "Spotting a red flag starts the review", f"""          <p>FINTRAC found that Necosmart failed to submit 4 suspicious transaction reports despite indicators of potential money laundering or terrorist financing. The indicators listed in the notice include:</p>
          <ul>
            <li>activity inconsistent with the client's financial standing, usual pattern or occupation (the notice gives student and unemployed as examples)</li>
            <li>transactions of an atypical size or type for the client</li>
            <li>an unknown source of funds for large virtual currency purchases</li>
            <li>transactions that were unnecessarily complex for their stated purpose</li>
            <li>inconsistent identification documents or identifiers</li>
            <li>activity involving locations of concern</li>
          </ul>
          <p>In 3 of the 4 cases, Necosmart had identified some of these indicators. According to FINTRAC, it then failed to take additional measures, including a holistic review of the activity, to decide whether the reasonable grounds to suspect threshold had been reached.</p>
          <p>FINTRAC's <a href="{F_STR}" rel="noopener">suspicious transaction report guidance</a> says indicators can bring suspicious activity to light, and that your holistic assessment of facts, context and indicators is what lets you decide whether you have reasonable grounds to suspect. Once you reach that threshold, you must submit the report as soon as practicable. There is no dollar threshold. FINTRAC also publishes <a href="{F_VC_IND}" rel="noopener">indicators for virtual currency transactions</a>, including an unknown source of funds used to buy large amounts of virtual currency.</p>
          <p>Each alert that names an indicator should lead to a documented follow-up: what you checked, what you concluded and why. When the answer is yes, the report goes to FINTRAC. Our guide to <a href="fintrac-reporting-requirements.html">FINTRAC reporting requirements</a> covers the timing for each report type. If no one on staff owns this review, an <a href="outsourced-compliance-officer.html">outsourced compliance officer</a> can take it on.</p>"""),
        ("practice", "Written controls have to happen in practice", f"""          <p>Two of the violations concern measures that were documented and then not performed. On enhanced measures, FINTRAC gave three examples:</p>
          <ul>
            <li>Necosmart's mandatory enhanced due diligence for higher-risk clients included confirming the address with proof from the last three months. This was not evidenced in the client files FINTRAC reviewed.</li>
            <li>Its enhanced due diligence reviews were meant to cover the client's previous 3 to 6 months of transactions. FINTRAC found it reviewed only the previous month.</li>
            <li>Measures it had documented, such as scanning crypto wallets, were not being carried out.</li>
          </ul>
          <p>On the risk assessment, FINTRAC found that Necosmart did not adequately assess all inherent risks, such as those tied to high-risk jurisdictions and occupations, and that certain documented mitigating measures were not carried out.</p>
          <p><a href="{F_G4}" rel="noopener">FINTRAC's compliance program guidance</a> says your written enhanced measures must include the extra steps you will take to verify identity, keep client and beneficial ownership information updated, and conduct ongoing monitoring at a frequency suited to the risk. Your risk assessment must consider your clients and their activity patterns and locations, your products, services and delivery channels, and where you operate.</p>
          <p>One simple test is to take each enhanced measure in your manual and pull a high-risk client file that shows it was done. If a step is not realistic for your team, update the procedure and the risk assessment together, check that the remaining measures still address the risk, and have the change approved. Our <a href="compliance-programs.html">compliance program service</a> writes procedures around the steps your staff will carry out.</p>"""),
        ("policies", "Policies have to fit the business you run", """          <p>FINTRAC found that Necosmart's policies and procedures were inadequate, incomplete and not tailored to its operations in practice. It named deficiencies in five areas: suspicious transaction reporting, client identification and know your client processes, ongoing monitoring of business relationships, third party determination, and record keeping.</p>
          <p>The Regulations require written compliance policies and procedures that are kept up to date and, for an entity, approved by a senior officer. A manual written for a different business model may not cover what a virtual currency business needs, such as how wallets are screened, how exchange tickets are recorded and how alerts are escalated. Our guide to <a href="fintrac-compliance-program-requirements.html">FINTRAC compliance program requirements</a> walks through each element.</p>"""),
        ("records", "Virtual currency exchange tickets need every field", f"""          <p>FINTRAC reviewed Necosmart's virtual currency exchange transaction tickets for the examination period and found 94 record keeping deficiencies. The news release describes this as a failure to keep a record of sufficient occupation and transactional information.</p>
          <p>FINTRAC's <a href="{F_REC_MSB}" rel="noopener">MSB record keeping guidance</a> says you must keep a ticket for every virtual currency exchange transaction, whatever the amount. Each ticket includes the date. For transactions equivalent to $1,000 or more, it also includes the requester's name and address and, for a person, their date of birth and occupation. Every ticket records the amounts and types of funds and virtual currencies involved, the payment method, the exchange rates used and their source, details of every account involved, reference numbers, transaction identifiers such as a hash, and every sending and receiving address. You keep these records for at least five years.</p>
          <p>The guidance also asks for descriptive occupation entries, such as "retail clothing store manager" instead of "manager". A vague occupation field makes it harder to judge whether activity fits the client, and activity inconsistent with occupation was one of the indicators in Necosmart's unreported cases.</p>"""),
        ("checklist", "A self-check for virtual currency MSBs", """          <ul>
            <li>Every alert that names an indicator has a dated written review and a decision.</li>
            <li>Suspicious transaction reports go to FINTRAC as soon as practicable once the threshold is reached.</li>
            <li>Each enhanced due diligence step in the manual appears in a sample of high-risk client files.</li>
            <li>The risk assessment covers high-risk jurisdictions and occupations, and every mitigating measure it lists is in use.</li>
            <li>Policies describe the business as it runs today and carry a senior officer's approval.</li>
            <li>A sample of exchange tickets has every required field, including occupation, transaction hash and wallet addresses.</li>
          </ul>
          <p>An independent <a href="effectiveness-reviews.html">effectiveness review</a> runs tests like these against real files. Our <a href="fintrac-examination-preparation.html">examination preparation guide</a> explains what examiners usually ask for.</p>"""),
        ("context", "Where this penalty fits", f"""          <p>The penalty was imposed on March 27, 2026, the day after amendments raising FINTRAC's maximum penalties came into force. FINTRAC's <a href="{F_AMP_NEW}" rel="noopener">notice on the changes</a> says the regime that applies depends on the examination period and the date each violation occurred, and that the former policy and amounts continue for violations that occurred entirely before March 26, 2026. The Necosmart notice does not state the examination period.</p>
          <p>Our guide to <a href="fintrac-penalties-amps.html">FINTRAC penalties</a> explains the violation classes, the amounts and the appeal process. This post is general information, not legal advice.</p>"""),
    ],
    faqs=[("How much was the Necosmart FINTRAC penalty?", "FINTRAC imposed $693,742.50 on 13010431 Canada Inc., also operating as Necosmart, on March 27, 2026, for 5 violations found during a compliance examination. FINTRAC published the notice on May 14, 2026."),
          ("Which of Necosmart's violations was the most serious?", "The most serious was the failure to submit suspicious transaction reports under section 7 of the Act, which FINTRAC's notice says the regulations classify as very serious. Three violations were serious and the record keeping violation was minor."),
          ("Is spotting a red flag enough to file a suspicious transaction report?", "An indicator on its own does not settle it. FINTRAC expects a holistic assessment of the facts, context and indicators to decide whether you have reasonable grounds to suspect. Once you do, you must submit the report as soon as practicable, and there is no dollar threshold."),
          ("What is a virtual currency exchange transaction ticket?", "It is a record an MSB must keep for every virtual currency exchange transaction, whatever the amount. It covers the date, the funds and virtual currencies involved, exchange rates, transaction identifiers and sending and receiving addresses, plus client details such as occupation for transactions of $1,000 or more.")],
    sources=[("FINTRAC, Administrative monetary penalty on 13010431 Canada Inc.", P_NECO),
             ("FINTRAC, News release: FINTRAC imposes an administrative monetary penalty on 13010431 Canada Inc.", P_NECO_NR),
             ("FINTRAC, Reporting suspicious transactions to FINTRAC", F_STR),
             ("FINTRAC, Money laundering and terrorist financing indicators: virtual currency transactions", F_VC_IND),
             ("FINTRAC, Compliance program requirements", F_G4),
             ("FINTRAC, Record keeping requirements for money services businesses", F_REC_MSB),
             ("FINTRAC, Administrative monetary penalties: changes following legislative amendments", F_AMP_NEW),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Act", L_PCMLTFA),
             ("Proceeds of Crime (Money Laundering) and Terrorist Financing Regulations", L_PCMLTFR)],
    related=["fintrac-penalties-amps.html", "crypto-registration-canada.html", "fintrac-compliance-program-requirements.html"],
)
