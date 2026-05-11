from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER
import os

DATE = "May 11, 2026"
FILENAME = "Market_Review_2026-05-11.pdf"
OUTPUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), FILENAME)

ACCENT = colors.HexColor("#00529B")
LIGHT_ACCENT = colors.HexColor("#E8F0F8")
DARK = colors.HexColor("#1E1E1E")
LIGHT_GRAY = colors.HexColor("#F5F5F5")
MID_GRAY = colors.HexColor("#888888")
GREEN = colors.HexColor("#006400")
RED = colors.HexColor("#B40000")
ORANGE = colors.HexColor("#C86400")
TEAL = colors.HexColor("#006444")

SIGNAL_COLORS = {
    "Bullish": GREEN,
    "Neutral/Bullish": TEAL,
    "Neutral": ORANGE,
    "Bearish": RED,
    "⚠ Verify Maturity": RED,
}

styles = getSampleStyleSheet()

title_style = ParagraphStyle("Title", fontName="Helvetica-Bold", fontSize=20,
                              textColor=colors.white, leading=24, alignment=TA_CENTER)
section_style = ParagraphStyle("Section", fontName="Helvetica-Bold", fontSize=11,
                                textColor=colors.white, leading=14, spaceAfter=4)
sub_section_style = ParagraphStyle("SubSection", fontName="Helvetica-Bold", fontSize=9,
                                    textColor=ACCENT, leading=12, spaceBefore=6, spaceAfter=2)
body_style = ParagraphStyle("Body", fontName="Helvetica", fontSize=9,
                             textColor=DARK, leading=13, spaceAfter=6)
small_style = ParagraphStyle("Small", fontName="Helvetica", fontSize=8,
                              textColor=DARK, leading=11)
small_bold_style = ParagraphStyle("SmallBold", fontName="Helvetica-Bold", fontSize=8,
                                   textColor=DARK, leading=11)
action_title_style = ParagraphStyle("ActionTitle", fontName="Helvetica-Bold", fontSize=9,
                                     textColor=ACCENT, leading=12, spaceBefore=4)
action_body_style = ParagraphStyle("ActionBody", fontName="Helvetica", fontSize=9,
                                    textColor=DARK, leading=13, leftIndent=12, spaceAfter=6)
footer_style = ParagraphStyle("Footer", fontName="Helvetica-Oblique", fontSize=7,
                               textColor=MID_GRAY, alignment=TA_CENTER)
bullet_style = ParagraphStyle("Bullet", fontName="Helvetica", fontSize=8.5,
                               textColor=DARK, leading=12, leftIndent=12,
                               firstLineIndent=-12, spaceAfter=3)


def section_header(title):
    tbl = Table([[Paragraph(f"  {title}", section_style)]], colWidths=[7.5 * inch])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ACCENT),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ]))
    return tbl


def holdings_table(rows):
    header_row = [
        Paragraph("<b>Holding</b>", small_bold_style),
        Paragraph("<b>Signal</b>", small_bold_style),
        Paragraph("<b>Notes</b>", small_bold_style),
    ]
    table_data = [header_row]
    for r in rows:
        signal_text = r[1]
        sig_color = SIGNAL_COLORS.get(signal_text, DARK)
        sig_para = Paragraph(f"<b>{signal_text}</b>",
                             ParagraphStyle("Sig", fontName="Helvetica-Bold", fontSize=8,
                                            textColor=sig_color, leading=11))
        table_data.append([
            Paragraph(f"<b>{r[0]}</b>", small_bold_style),
            sig_para,
            Paragraph(r[2], small_style),
        ])

    col_widths = [0.65 * inch, 1.1 * inch, 5.75 * inch]
    tbl = Table(table_data, colWidths=col_widths, repeatRows=1)
    style = TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("GRID", (0, 0), (-1, -1), 0.3, MID_GRAY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ])
    for i in range(1, len(table_data)):
        bg = LIGHT_GRAY if i % 2 == 1 else colors.white
        style.add("BACKGROUND", (0, i), (-1, i), bg)
    tbl.setStyle(style)
    return tbl


# ── BUILD DOCUMENT ────────────────────────────────────────────────────────────
story = []

# Title block
title_tbl = Table(
    [[Paragraph(f"Morning Market Review — {DATE}", title_style)]],
    colWidths=[7.5 * inch]
)
title_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), ACCENT),
    ("TOPPADDING", (0, 0), (-1, -1), 14),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
]))
story.append(title_tbl)
story.append(Spacer(1, 0.18 * inch))

# ── MARKET OVERVIEW ───────────────────────────────────────────────────────────
story.append(section_header("MARKET OVERVIEW"))
story.append(Spacer(1, 0.06 * inch))
story.append(Paragraph(
    "U.S. equities posted modest gains Monday as semiconductor and energy stocks powered fresh "
    "all-time highs for the S&P 500 and Nasdaq, despite rising oil prices and escalating geopolitical "
    "tension. The <b>S&P 500</b> closed at <b>7,412.84 (+0.19%)</b>, the <b>Nasdaq</b> at <b>26,274.13 "
    "(+0.10%)</b>, the <b>Dow Jones</b> at <b>49,704.47 (+0.19%)</b>, and the <b>Russell 2000</b> at "
    "<b>2,868.58 (+0.26%)</b>. Rally breadth was thin — only ~38% of U.S. issues advanced — as gains "
    "concentrated in semiconductors (top sector leader) and energy (+1.10%), while Communications "
    "Services (–1.00%), Consumer Cyclical (–0.97%), and Consumer Defensive (–0.92%) sold off. "
    "Key macro drivers: Trump rejected Iran's latest peace proposal over the weekend, sending WTI crude "
    "to ~$98/bbl (+3%); Trump's upcoming China visit (technology and rare-earths on agenda) introduces "
    "binary trade-policy risk. <b>Wildcard risk to watch:</b> further Iran escalation or China trade "
    "friction could rapidly reverse today's narrow rally.",
    body_style
))
story.append(Spacer(1, 0.1 * inch))

# ── HOLDINGS ─────────────────────────────────────────────────────────────────
story.append(section_header("YOUR HOLDINGS AT A GLANCE"))
story.append(Spacer(1, 0.06 * inch))

story.append(Paragraph("SEMICONDUCTORS / TECH CORE", sub_section_style))
semi_rows = [
    ("NVDA", "Bullish",
     "Trading $213–$222 intraday (~$221.98). Q1 FY27 earnings due May 20 — key near-term catalyst. "
     "Strong Buy consensus (37 analysts); avg 12-mo target ~$265–$275 (+25% implied upside). "
     "AI memory supercycle narrative intact; Wall Street getting increasingly bullish into earnings."),
    ("SMH", "Bullish",
     "Intraday range $547–$569; YTD +57.38%, 12-month +142.64%. Semis leading market today. "
     "NVDA May 20 earnings are the next major ETF-level catalyst. $58–64B AUM; 0.35% ER."),
    ("AAPL", "Bullish",
     "Buy consensus (28 analysts); Wedbush's Dan Ives raised target to $400 (Street high), "
     "calling Apple 'sleeping tech giant about to see a major inflection point.' Q2 FY26 revenue "
     "$111B (+17% YoY); iPhone +22%; Services all-time high $31B. WWDC June 8 AI strategy reveal "
     "is the key near-term catalyst. CEO transition to John Ternus announced for later in 2026."),
    ("TSLA", "Neutral",
     "Opened $420.84 (–1.75%). Avg analyst target ~$405 — slightly below current price, "
     "suggesting limited near-term upside at this level. China-made EV sales +36% YoY in April "
     "(6th consecutive month of gains). U.S. recall of 218,868 vehicles (delayed rearview camera) "
     "adds headline risk. Valuation stretched relative to consensus."),
]
story.append(holdings_table(semi_rows))
story.append(Spacer(1, 0.08 * inch))

story.append(Paragraph("BROAD MARKET EXPOSURE", sub_section_style))
broad_rows = [
    ("FXAIX", "Bullish",
     "NAV ~$257.23 (+0.86% today). S&P 500 at record highs. 1-year return +31.03%; YTD +5.70%. "
     "Thin breadth is a risk — index gains masking weakness in most individual names. 0.015% ER; "
     "most cost-efficient S&P 500 exposure available."),
    ("SFLNX", "Neutral",
     "Schwab Fundamental US Large Company Index (RAFI/value tilt). YTD ~+2.7% vs. FXAIX +5.70%. "
     "Value tilt is a structural headwind in the AI/growth-led market. 1.63% yield provides income "
     "support. Consider consolidating into FXAIX if position is redundant."),
    ("ROP", "Neutral",
     "Buy consensus; avg target ~$492 (~+50% implied upside from current levels). $3B buyback "
     "expansion and raised FY earnings guidance are positives; AI-driven software demand supporting "
     "outlook. Bear case: organic growth cooling; mixed analyst views (Piper $540 Overweight, "
     "Barclays $373 Underweight). Hold posture; no catalyst to add today."),
]
story.append(holdings_table(broad_rows))
story.append(Spacer(1, 0.08 * inch))

story.append(Paragraph("HIGH-UPSIDE / SPECULATIVE", sub_section_style))
spec_rows = [
    ("CLOV", "Neutral/Bullish",
     "Trading ~$3.18 today ($3.05–$3.29 range). Q1 2026 earnings (May 6): revenue +44.7% YoY; "
     "Medicare Advantage PPO membership +53% YoY (~153,000 members). First full-year GAAP net "
     "income profitability expected in 2026 — a potential inflection point. CMS 4.0 Star payment "
     "and favorable CMS rate update are structural tailwinds. Speculative; binary risk on "
     "profitability delivery."),
]
story.append(holdings_table(spec_rows))
story.append(Spacer(1, 0.08 * inch))

story.append(Paragraph("FIXED INCOME", sub_section_style))
fi_rows = [
    ("CD 88413QJT6", "⚠ Verify Maturity",
     "CUSIP prefix 88413Q = Synchrony Financial brokered CD. Specific maturity date NOT confirmed "
     "via public sources — this is an ACTION ITEM. Log into your brokerage account today to verify "
     "the maturity date. If <30 days remaining, begin redeployment planning immediately: new 6–12 "
     "month brokered CDs are yielding ~3.5–4.5%; alternatively, add to FXAIX on any dip or park in "
     "money market as a temporary holding."),
    ("Cash/Money Mkt", "Neutral",
     "Current yields: Fidelity Gov't Cash Reserves ~3.35% (7-day); institutional gov't funds "
     "~3.54–3.59%. Fed funds held at 3.50–3.75%; no near-term rate cuts expected. Competitive "
     "real return, but significantly trailing the equity rally. Avoid overweighting cash at "
     "record equity highs unless deliberately rebalancing for risk."),
]
story.append(holdings_table(fi_rows))
story.append(Spacer(1, 0.1 * inch))

# ── KEY ACTIONS ───────────────────────────────────────────────────────────────
story.append(section_header("KEY ACTIONS TO CONSIDER"))
story.append(Spacer(1, 0.06 * inch))

actions = [
    ("1. Position Ahead of NVDA May 20 Earnings",
     "NVDA reports Q1 FY27 on May 20 — the single biggest near-term catalyst for this portfolio, "
     "directly impacting both NVDA and SMH. Analyst targets range up to $360 with avg ~$270. "
     "Evaluate whether your current NVDA/SMH allocation is sized for the upside and downside scenario "
     "before the report. A beat could accelerate both positions materially; a miss could pull the "
     "entire semiconductor complex lower."),
    ("2. Verify CD 88413QJT6 Maturity Date Immediately",
     "Public data sources cannot confirm this CD's maturity date. Log into your brokerage account "
     "today. If maturity falls within the next 30 days, finalize a redeployment plan now: new "
     "6–12 month brokered CDs (~3.5–4.5% yield), FXAIX on any dip, or temporary money market hold."),
    ("3. Monitor TSLA — Valuation Risk at Current Levels",
     "At $420.84, TSLA is trading above the Street's avg 12-month price target of ~$405. The China "
     "growth story and AI/robotics narrative are intact, but upside from here requires multiple "
     "expansion beyond consensus. The active recall (218,868 vehicles) is a recurring headline risk. "
     "Consider whether your current position size is appropriate or whether trimming into strength "
     "makes sense."),
    ("4. Watch Oil — Energy Tailwind vs. Macro Risk",
     "WTI crude near $98/bbl (+3%) reflects a real geopolitical risk premium. Trump's rejection of "
     "Iran's peace proposal and upcoming China visit could escalate macro volatility. While your "
     "portfolio has no direct energy exposure, a sustained oil spike would pressure Consumer Cyclical "
     "and risk-asset sentiment broadly. Monitor geopolitical headlines closely this week."),
    ("5. Consider Consolidating SFLNX into FXAIX",
     "SFLNX's value tilt has underperformed FXAIX by ~3 percentage points YTD (+2.7% vs. +5.70%). "
     "In an AI/semiconductor-led market, RAFI methodology structurally underweights the "
     "highest-momentum names. If this position is redundant with FXAIX, consolidating would simplify "
     "exposure and better align with current market leadership."),
]
for title, body in actions:
    story.append(KeepTogether([
        Paragraph(title, action_title_style),
        Paragraph(body, action_body_style),
    ]))

story.append(Spacer(1, 0.1 * inch))

# ── OUTLOOKS ──────────────────────────────────────────────────────────────────
story.append(section_header("SHORT-TERM OUTLOOK (1–4 weeks)"))
story.append(Spacer(1, 0.06 * inch))
story.append(Paragraph(
    "The next two weeks are high-stakes for this portfolio. NVDA's May 20 earnings are the linchpin — "
    "a beat validates the AI supercycle and could push SMH and NVDA materially higher; a miss exposes "
    "the semiconductor concentration risk. The U.S.–Iran conflict and oil near $100/bbl add macro "
    "volatility that could flip sentiment quickly. Market breadth is thin (~38% of issues advancing "
    "at new index highs), historically signaling fragility. Trump's China visit introduces binary "
    "risk on technology and trade policy. Overall posture: <b>cautiously bullish</b>. Maintain core "
    "positions, size NVDA/SMH appropriately into earnings, and keep CD maturity monitoring current.",
    body_style
))
story.append(Spacer(1, 0.08 * inch))

story.append(section_header("LONG-TERM OUTLOOK (6–18 months)"))
story.append(Spacer(1, 0.06 * inch))
story.append(Paragraph(
    "The structural AI and semiconductor buildout underpinning NVDA and SMH remains the dominant "
    "investment theme of this cycle, and the portfolio's concentration here is well-positioned if "
    "the supercycle narrative holds. Apple's WWDC AI reveal in June could unlock a meaningful "
    "re-rating, making AAPL a compelling hold into that event. CLOV's path to first full-year GAAP "
    "profitability in 2026 is the make-or-break thesis — member growth (+53%) and revenue momentum "
    "(+44.7%) are genuine signals, but execution risk remains high. Primary medium-term risks: a Fed "
    "policy reversal, geopolitical escalation spiking inflation and compressing multiples, or "
    "semiconductor over-supply as the AI buildout matures. FXAIX and ROP provide durable, lower-beta "
    "ballast. Overall construction is growth-tilted and appropriate for a bullish macro backdrop, "
    "but semiconductor concentration warrants periodic rebalancing attention.",
    body_style
))
story.append(Spacer(1, 0.1 * inch))

# ── SOURCES ───────────────────────────────────────────────────────────────────
story.append(section_header("SOURCES"))
story.append(Spacer(1, 0.06 * inch))
sources = [
    "TheStreet — Stock Market Today May 11, 2026: Stocks post modest gains, S&P 500/Russell 2000 set records",
    "Yahoo Finance / Motley Fool — Stock Market Today May 11: Chipmakers Drive Midday Gains Despite Oil Concerns",
    "STL News — Global Markets Open Cautiously Monday, May 11, 2026",
    "Motley Fool — Is Apple Stock Headed to $400? Wedbush 'Sleeping Giant' analysis (May 8, 2026)",
    "Motley Fool — Should You Buy Apple Stock Before June 8? (May 11, 2026)",
    "MarketBeat — NVDA Analyst Forecast & Price Targets 2026",
    "MarketBeat — ROP Analyst Forecast & Price Targets 2026",
    "StockTitan / AOL — Clover Health Q1 2026 Earnings Transcript (May 6, 2026)",
    "StockAnalysis — FXAIX Mutual Fund Overview & Performance",
    "Schwab Asset Management — SFLNX Schwab Fundamental US Large Company Index Fund",
    "Bankrate — Best Money Market Account Rates May 2026",
    "RobotFX — Market Deep-Dive May 2026 Macroeconomic and Geopolitical Analysis",
    "AOL / MarketBeat — Buy, Hold or Sell Tesla Stock Below $400 in May 2026",
]
for s in sources:
    story.append(Paragraph(f"• {s}", bullet_style))

story.append(Spacer(1, 0.15 * inch))
story.append(HRFlowable(width="100%", thickness=0.5, color=MID_GRAY))
story.append(Spacer(1, 0.04 * inch))
story.append(Paragraph(
    f"Morning Market Review — {DATE}  |  For informational purposes only. Not financial advice.",
    footer_style
))

# Build PDF
doc = SimpleDocTemplate(
    OUTPUT_PATH,
    pagesize=letter,
    rightMargin=0.75 * inch,
    leftMargin=0.75 * inch,
    topMargin=0.6 * inch,
    bottomMargin=0.75 * inch,
    title=f"Morning Market Review — {DATE}",
    author="Daily Market Review Bot",
)
doc.build(story)
print(f"PDF saved: {OUTPUT_PATH}")
