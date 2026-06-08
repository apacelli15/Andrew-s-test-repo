from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

OUTPUT = "/home/user/Andrew-s-test-repo/Market_Review_2026-06-08.pdf"

NAVY   = colors.HexColor("#0D1B3E")
GOLD   = colors.HexColor("#C9A84C")
LIGHT  = colors.HexColor("#F5F7FA")
MID    = colors.HexColor("#DDE3EC")
RED    = colors.HexColor("#C0392B")
GREEN  = colors.HexColor("#1A6B3C")
ORANGE = colors.HexColor("#D35400")

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=letter,
    rightMargin=0.65*inch,
    leftMargin=0.65*inch,
    topMargin=0.7*inch,
    bottomMargin=0.7*inch,
)

base = getSampleStyleSheet()

title_style = ParagraphStyle("title", parent=base["Normal"],
    fontSize=20, leading=26, textColor=NAVY, spaceAfter=4,
    fontName="Helvetica-Bold", alignment=TA_CENTER)

subtitle_style = ParagraphStyle("subtitle", parent=base["Normal"],
    fontSize=11, leading=14, textColor=GOLD, spaceAfter=14,
    fontName="Helvetica", alignment=TA_CENTER)

section_style = ParagraphStyle("section", parent=base["Normal"],
    fontSize=11, leading=14, textColor=colors.white, spaceAfter=0,
    spaceBefore=14, fontName="Helvetica-Bold", alignment=TA_LEFT,
    leftIndent=6, backColor=NAVY)

subsection_style = ParagraphStyle("subsection", parent=base["Normal"],
    fontSize=9.5, leading=12, textColor=NAVY, spaceAfter=4,
    spaceBefore=10, fontName="Helvetica-Bold")

body_style = ParagraphStyle("body", parent=base["Normal"],
    fontSize=8.5, leading=12, textColor=colors.HexColor("#1A1A2E"),
    spaceAfter=6, fontName="Helvetica")

bullet_style = ParagraphStyle("bullet", parent=body_style,
    leftIndent=12, bulletIndent=0, spaceAfter=3)

action_title_style = ParagraphStyle("actiontitle", parent=base["Normal"],
    fontSize=9, leading=12, textColor=NAVY, fontName="Helvetica-Bold",
    spaceAfter=2, spaceBefore=8)

action_body_style = ParagraphStyle("actionbody", parent=body_style,
    leftIndent=14, spaceAfter=6)

source_style = ParagraphStyle("source", parent=body_style,
    fontSize=7.5, textColor=colors.HexColor("#555555"), spaceAfter=2)

def section_header(text):
    return [
        Spacer(1, 6),
        Table([[Paragraph(text, section_style)]], colWidths=["100%"],
              style=TableStyle([
                  ("BACKGROUND", (0,0), (-1,-1), NAVY),
                  ("TOPPADDING",    (0,0), (-1,-1), 5),
                  ("BOTTOMPADDING", (0,0), (-1,-1), 5),
                  ("LEFTPADDING",   (0,0), (-1,-1), 8),
              ])),
        Spacer(1, 4),
    ]

def holdings_table(rows, col_widths=None):
    if col_widths is None:
        col_widths = [0.85*inch, 0.85*inch, 5.55*inch]
    header = ["Holding", "Signal", "Notes"]
    data = [header] + rows
    cell_style = ParagraphStyle("cell", parent=body_style, fontSize=7.8, leading=10.5, spaceAfter=0)
    hdr_style  = ParagraphStyle("hdr",  parent=cell_style, fontName="Helvetica-Bold", textColor=colors.white)
    table_data = []
    for i, row in enumerate(data):
        if i == 0:
            table_data.append([Paragraph(c, hdr_style) for c in row])
        else:
            table_data.append([Paragraph(c, cell_style) for c in row])

    t = Table(table_data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), NAVY),
        ("BACKGROUND",    (0,1), (-1,-1), colors.white),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [colors.white, LIGHT]),
        ("GRID",          (0,0), (-1,-1), 0.4, MID),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
        ("TOPPADDING",    (0,0), (-1,-1), 4),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
        ("LEFTPADDING",   (0,0), (-1,-1), 5),
        ("RIGHTPADDING",  (0,0), (-1,-1), 5),
    ]))
    return t

story = []

# ── Title ──────────────────────────────────────────────────────────────────
story.append(Spacer(1, 4))
story.append(Paragraph("Morning Market Review", title_style))
story.append(Paragraph("June 8, 2026", subtitle_style))
story.append(HRFlowable(width="100%", thickness=2, color=GOLD, spaceAfter=10))

# ── Market Overview ─────────────────────────────────────────────────────────
story += section_header("MARKET OVERVIEW")
story.append(Paragraph(
    "U.S. equity markets posted their worst session since April 2025 on Friday (June 5), with the Nasdaq shedding "
    "<b>4.18%</b> and the S&amp;P 500 losing <b>2.64%</b> to close at <b>7,383.74</b> — erasing the historic "
    "above-7,600 milestone reached just days earlier on June 2. The Dow Jones Industrial Average fell "
    "<b>1.35%</b> and the Russell 2000 declined <b>3.47%</b>, as a synchronized semiconductor-driven selloff "
    "wiped an estimated $1 trillion in market value. This morning (June 8), futures are attempting a modest "
    "recovery — Nasdaq +0.6%, S&amp;P 500 +0.2%, Russell 2000 +0.7% — though intraday momentum has faded with "
    "NVDA already sliding below its open. The dominant drivers are: (1) Friday's catastrophic semiconductor "
    "rout, (2) a weekend Middle East escalation — Iran launched a direct missile barrage at Israel breaking the "
    "fragile April ceasefire, sending Brent crude spiking 4.4% to $97.15/bbl and WTI above $94 — and "
    "(3) a pending Supreme Court ruling on the administration's Reciprocal Tariff executive orders. Energy is "
    "today's top-performing sector on the oil spike; Technology is the primary laggard. "
    "<b>Wildcard risk:</b> further Iran-Israel escalation into Strait of Hormuz disruption could push oil "
    "toward $110+ and add stagflationary pressure just as May CPI data and University of Michigan inflation "
    "expectations are due this week.",
    body_style))

# ── Holdings ────────────────────────────────────────────────────────────────
story += section_header("YOUR HOLDINGS AT A GLANCE")

story.append(Paragraph("SEMICONDUCTORS / TECH CORE", subsection_style))
story.append(holdings_table([
    ["NVDA", "Bullish",
     "Intraday ~$204 (opened $214.87, range $204–$215). 38 analysts rate Strong Buy; avg target ~$301 (+47% upside). "
     "Jensen Huang announced LG Group partnership today for humanoid robots and data center architecture — reinforcing long-term AI/physical AI thesis. "
     "FY2026 revenue $215.94B (+65% YoY). Watch $200 as key support."],
    ["SMH", "Bullish",
     "Was at $569.99 as of June 5; down sharply from 52-week high of $632 after the rout. YTD still +58%, 1-year +150%. "
     "NVDA (~25% of ETF) amplifies near-term drawdowns. Semiconductor AI capex demand structurally intact. "
     "Pullback may be a long-term re-entry opportunity."],
    ["AAPL", "Bullish",
     "Trading $312–$315 today (opened $312.99). Buy consensus; avg target $310.51. BofA raised to $380 (from $330). "
     "WWDC 2026 is the key near-term catalyst: revamped Siri via Google Gemini. "
     "Morgan Stanley sees $365–$440 upside if Apple delivers on AI/Agentic platform."],
    ["TSLA", "Neutral",
     "Intraday $389–$425, currently ~$391. Q1 2026 beat: EPS $0.41 vs. $0.39 est.; revenue $22.39B (+16% YoY); China +40%. "
     "J.P. Morgan upgraded to Neutral, target $475. SpaceX merger speculation intensifying (CNBC + S-1 filing). "
     "Avg analyst target ~$420. High valuation and merger uncertainty = neutral stance."],
]))
story.append(Spacer(1, 8))

story.append(Paragraph("BROAD MARKET EXPOSURE", subsection_style))
story.append(holdings_table([
    ["FXAIX", "Bullish",
     "Tracks the S&amp;P 500; reflects Friday's 2.64% decline. Long-term positioning sound; provides portfolio ballast. No specific action needed."],
    ["SFLNX", "⚠ ACTION ITEM",
     "SFLNX (Schwab Fundamental US Large Company Index Fund) shows post-liquidation status as of 02/28/2026. "
     "The fund appears to have been wound down. Log into Schwab immediately to confirm proceeds location and amount, "
     "and determine redeployment strategy. Do NOT treat as active until verified."],
    ["ROP",   "Bullish",
     "Trading ~$331, YTD -25.6%, well below 52-week high of $576.49. Q1 2026: EPS $4.88 (+58% YoY), revenue $2.10B (+11%). "
     "DCF intrinsic value ~$617 — 46% discount at current price. Analyst consensus: Moderate Buy. Next earnings: July 17, 2026. "
     "Clearest value opportunity in the portfolio."],
]))
story.append(Spacer(1, 8))

story.append(Paragraph("HIGH-UPSIDE / SPECULATIVE", subsection_style))
story.append(holdings_table([
    ["CLOV", "Bullish",
     "Trading $3.79–$4.00 (June 7). Q1 2026: 51% membership growth, 62% revenue growth YoY, $27M GAAP net income. "
     "EPS $0.073 beat $0.069 est. Canaccord raised target to $4.20 (from $3.20). "
     "Court win against CMS: judge ordered recalculation of 2026 Medicare star rating — material positive for reimbursement rates. Monitor insider selling."],
]))
story.append(Spacer(1, 8))

story.append(Paragraph("FIXED INCOME", subsection_style))
story.append(holdings_table([
    ["CD 88413QJT6", "Verify Maturity",
     "CUSIP-specific maturity data unavailable via public sources. Log into brokerage to confirm exact maturity date and days remaining. "
     "If within 30 days, plan redeployment now — ROP at a 46% discount to intrinsic value is the top candidate."],
    ["Cash / Money Mkt", "Neutral",
     "Elevated yields provide adequate return short-term. SFLNX proceeds (if confirmed) sitting here should be earmarked for redeployment. Consider ROP on continued weakness."],
], col_widths=[1.1*inch, 0.85*inch, 5.3*inch]))

# ── Key Actions ─────────────────────────────────────────────────────────────
story += section_header("KEY ACTIONS TO CONSIDER")

actions = [
    ("1. CRITICAL — Verify SFLNX Liquidation Proceeds",
     "SFLNX shows post-liquidation status as of 02/28/2026, meaning the fund was wound down months ago. "
     "Log into Schwab today to confirm whether proceeds arrived in your cash or money market account, and the exact amount. "
     "Undeployed capital sitting idle for months is a missed compounding opportunity — especially with ROP trading at a steep discount to fair value."),
    ("2. Verify CD 88413QJT6 Maturity Date",
     "Log into your brokerage to pull the exact maturity date for CUSIP 88413QJT6. If it matures within the next 30 days, "
     "plan redeployment now. With Brent crude at $97+ and geopolitical risk elevated, determine whether to roll into another CD "
     "at current rates or deploy into equities — ROP is the strongest equity candidate given its 46% DCF discount."),
    ("3. Consider Adding to ROP on Weakness",
     "Roper Technologies is trading at ~$331 against an estimated DCF intrinsic value of ~$617 — a 46% discount. "
     "Q1 2026 was strong: EPS +58% YoY, revenue +11%, full-year guidance raised. The 25.6% YTD decline appears sentiment-driven. "
     "Next earnings on July 17 provide a clear near-term catalyst. SFLNX proceeds would find a natural home here."),
    ("4. Monitor NVDA at the $200 Support Level",
     "NVDA is trading at ~$204 after Friday's rout that wiped $1T in market value. Jensen Huang announced an LG Group "
     "humanoid robotics partnership today — a signal that the physical AI narrative is expanding. The $200 level is key "
     "technical and psychological support. Wait for stabilization before adding; the fundamental case (FY2026 revenue +65%, $5T market cap) remains intact."),
    ("5. Position for AAPL's WWDC 2026 Catalyst",
     "WWDC 2026 is the most important near-term catalyst for AAPL — Apple will unveil a revamped Siri via Google Gemini and "
     "a broader Agentic AI platform. BofA's target is $380 vs. today's ~$313 = 21% upside. Morgan Stanley sees $365–$440 "
     "in an upside scenario. Consider sizing relative to this binary event risk."),
]

for title_text, body_text in actions:
    story.append(KeepTogether([
        Paragraph(title_text, action_title_style),
        Paragraph(body_text, action_body_style),
    ]))

# ── Short-Term Outlook ───────────────────────────────────────────────────────
story += section_header("SHORT-TERM OUTLOOK (1–4 WEEKS)")
story.append(Paragraph(
    "The near-term backdrop is volatile and event-driven. The Iran-Israel exchange over the weekend is the most "
    "acute risk factor — Iran launched missiles at Israel, breaking the April ceasefire, and Brent crude has spiked "
    "4.4% to $97.15/bbl. If conflict escalates into Strait of Hormuz disruption, oil could push toward $110+, adding "
    "stagflationary pressure at exactly the wrong time for the Fed. On the positive side, today's futures bounce "
    "(Nasdaq +0.6%, S&amp;P 500 +0.2%) suggests markets are not pricing in a full risk-off spiral, and this week's "
    "May CPI data could provide relief if benign. Key events: (1) Supreme Court ruling on Reciprocal Tariffs, "
    "(2) May CPI release, (3) Apple WWDC (expected mid-June), (4) ROP Q2 earnings July 17. "
    "<b>Overall posture: cautiously bullish</b> — hold core positions; avoid aggressive additions until Iran-Israel "
    "stabilizes and CPI clears.",
    body_style))

# ── Long-Term Outlook ────────────────────────────────────────────────────────
story += section_header("LONG-TERM OUTLOOK (6–18 MONTHS)")
story.append(Paragraph(
    "The structural AI buildout thesis remains one of the most powerful multi-year investment cycles in history, "
    "directly supporting NVDA, SMH, and tech broadly. NVDA's FY2026 revenue of $215.94B (+65% YoY) and a $5 trillion "
    "market cap signal that the market views AI infrastructure spending as durable — not cyclical — and today's LG Group "
    "humanoid robotics announcement signals the next leg (physical AI) is just beginning. AAPL's AI services thesis, if "
    "validated at WWDC, could re-rate the stock toward $380–$440. TSLA's 'forefront of Physical AI' positioning (J.P. Morgan) "
    "and 40% China growth provide long-term optionality; SpaceX merger speculation adds both upside and structural uncertainty. "
    "ROP is the most obvious value opportunity — trading at a 46% discount to DCF fair value with strong Q1 results and a "
    "July catalyst. CLOV remains high-upside but high-risk; continued membership growth and legal wins are encouraging, but "
    "sizing discipline is paramount. Key macro risks over 6–18 months: entrenched Middle East conflict, tariff policy "
    "uncertainty, and the Fed's rate path if energy-driven inflation re-accelerates.",
    body_style))

# ── Sources ──────────────────────────────────────────────────────────────────
story += section_header("SOURCES")
sources = [
    "Yahoo Finance — NVDA, AAPL, TSLA, CLOV, ROP, SMH, FXAIX, SFLNX intraday and historical data",
    "TheStreet — 'Stock Market Today (June 5, 2026): Nasdaq falls 4% as semiconductor slide wipes $1T from markets'",
    "TheStreet — 'Stock Market Today (June 2, 2026): S&P 500 finishes above 7,600 for the first time'",
    "FX Leaders — 'S&P 500, Dow Jones, Nasdaq Index Push to Fresh Highs, While Russell 2000 Lags' (June 1, 2026)",
    "Bloomberg — 'Oil Jumps as Iran's Attacks on Israel Put Ceasefire at Risk' (June 7–8, 2026)",
    "OilPrice.com — 'Oil Prices Spike After Iran and Israel Exchange Missile Attacks'",
    "NPR — 'Israel says Iran launched a missile at it, in a first during fragile ceasefire' (June 7, 2026)",
    "Britannica/Wikipedia — '2026 Iran war' and 'Economic impact of the 2026 Iran war'",
    "StockTwits — 'Nasdaq, S&P 500, Dow Futures Mixed As Iran-Israel Escalation Lifts Oil Prices'",
    "MarketBeat — NVDA, TSLA, ROP analyst ratings and price targets",
    "StockTwits/Morgan Stanley — 'Apple WWDC 2026 Key Catalyst for AAPL Stock'",
    "Capital.com — 'Tesla Stock Forecast; SpaceX Merger Speculation' (June 3, 2026)",
    "Simply Wall St — 'Clover Health (CLOV) Up 12.1% After Court-Ordered Medicare Star Recalculation'",
    "Ad-Hoc News / Yahoo Finance — Roper Technologies DCF valuation and Q1 2026 results",
    "Schwab Wallst / Morningstar — SFLNX post-liquidation status (as of 02/28/2026)",
    "VanEck — SMH ETF performance data ($65.06B AUM, YTD +58%, 1-year +150%)",
    "J.P. Morgan — Iran-US tensions market impact; Tesla upgrade to Neutral ($475 target)",
    "LiteFinance — Gold price at $4,324.77 (June 8, 2026)",
    "StockAnalysis.com — NVDA, TSLA, ROP, CLOV fundamentals and overview",
]
for s in sources:
    story.append(Paragraph(f"• {s}", source_style))

story.append(Spacer(1, 10))
story.append(HRFlowable(width="100%", thickness=1, color=GOLD, spaceAfter=4))
story.append(Paragraph(
    "Generated by Claude Code · Morning Market Review Routine · June 8, 2026",
    ParagraphStyle("footer", parent=source_style, alignment=TA_CENTER, textColor=colors.HexColor("#888888"))))

doc.build(story)
print(f"PDF generated: {OUTPUT}")
