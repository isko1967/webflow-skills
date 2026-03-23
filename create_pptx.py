from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import copy

# ── Brand colours ──────────────────────────────────────────────────────────────
HELVETIA_RED   = RGBColor(0xC8, 0x10, 0x2D)   # Helvetia red
BALOISE_BLUE   = RGBColor(0x00, 0x3D, 0x7A)   # Baloise blue
WHITE          = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY     = RGBColor(0xF4, 0xF4, 0xF4)
DARK_GRAY      = RGBColor(0x2D, 0x2D, 0x2D)
MID_GRAY       = RGBColor(0x6B, 0x6B, 0x6B)
ACCENT_GOLD    = RGBColor(0xE8, 0xA0, 0x00)

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

BLANK = prs.slide_layouts[6]   # completely blank layout


# ── Helper utilities ───────────────────────────────────────────────────────────

def add_rect(slide, left, top, width, height, fill_rgb=None, line_rgb=None, line_width=None):
    shape = slide.shapes.add_shape(1, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.line.fill.background()
    if fill_rgb:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_rgb
    else:
        shape.fill.background()
    if line_rgb:
        shape.line.color.rgb = line_rgb
        if line_width:
            shape.line.width = line_width
    else:
        shape.line.fill.background()
    return shape


def add_textbox(slide, text, left, top, width, height,
                font_size=18, bold=False, color=DARK_GRAY,
                align=PP_ALIGN.LEFT, italic=False, wrap=True):
    txb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    txb.word_wrap = wrap
    tf = txb.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return txb


def add_bullet_slide(slide, title_text, bullets,
                     title_color=WHITE, bg_color=DARK_GRAY,
                     bullet_color=WHITE, accent=HELVETIA_RED,
                     subtitle=None):
    """Standard content slide: coloured header bar + bullet list."""
    W, H = 13.33, 7.5

    # Background
    add_rect(slide, 0, 0, W, H, fill_rgb=LIGHT_GRAY)

    # Top header bar
    add_rect(slide, 0, 0, W, 1.55, fill_rgb=bg_color)

    # Accent stripe at very top
    add_rect(slide, 0, 0, W, 0.12, fill_rgb=accent)

    # Title
    add_textbox(slide, title_text, 0.45, 0.22, 12.0, 1.1,
                font_size=28, bold=True, color=title_color, align=PP_ALIGN.LEFT)

    if subtitle:
        add_textbox(slide, subtitle, 0.45, 0.88, 12.0, 0.55,
                    font_size=14, bold=False, color=RGBColor(0xCC, 0xCC, 0xCC),
                    align=PP_ALIGN.LEFT, italic=True)

    # Content card
    add_rect(slide, 0.35, 1.75, 12.63, 5.45, fill_rgb=WHITE)

    # Bullets
    for i, bullet in enumerate(bullets):
        top = 1.95 + i * 0.95
        # bullet dot
        dot = slide.shapes.add_shape(9,   # oval
                                     Inches(0.55), Inches(top + 0.18),
                                     Inches(0.18), Inches(0.18))
        dot.fill.solid()
        dot.fill.fore_color.rgb = accent
        dot.line.fill.background()
        # text
        add_textbox(slide, bullet, 0.88, top, 12.0, 0.88,
                    font_size=17, bold=False, color=DARK_GRAY)

    return slide


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 1 — TITLE
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
W, H = 13.33, 7.5

# Split background: left red, right blue
add_rect(sl, 0,        0, W * 0.5, H, fill_rgb=HELVETIA_RED)
add_rect(sl, W * 0.5,  0, W * 0.5, H, fill_rgb=BALOISE_BLUE)

# Diagonal accent line (thin gold stripe)
add_rect(sl, W * 0.5 - 0.06, 0, 0.12, H, fill_rgb=ACCENT_GOLD)

# Workshop label
add_textbox(sl, "AI USE CASE WORKSHOP", 0.7, 0.6, 5.8, 0.7,
            font_size=13, bold=True, color=RGBColor(0xFF, 0xCC, 0xCC),
            align=PP_ALIGN.LEFT)

# Main title
add_textbox(sl, "Think Before\nYou Automate", 0.7, 1.2, 5.6, 2.8,
            font_size=44, bold=True, color=WHITE, align=PP_ALIGN.LEFT)

# Subtitle
add_textbox(sl, "Identifying & Prioritising AI Use Cases\nThat Actually Deliver Value",
            0.7, 4.1, 5.6, 1.2,
            font_size=18, bold=False, color=WHITE, align=PP_ALIGN.LEFT)

# Right side — company + date
add_textbox(sl, "Helvetia | Baloise", 7.1, 1.5, 5.5, 0.7,
            font_size=30, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
add_textbox(sl, "Better Together · Smarter by Design",
            7.1, 2.3, 5.5, 0.5,
            font_size=15, bold=False, color=RGBColor(0xAA, 0xCC, 0xFF),
            align=PP_ALIGN.LEFT, italic=True)
add_textbox(sl, "[Date]  ·  [Location]  ·  [Facilitator]",
            7.1, 6.5, 5.5, 0.5,
            font_size=13, bold=False, color=RGBColor(0xBB, 0xCC, 0xDD),
            align=PP_ALIGN.LEFT)

# Provocative quote at bottom
add_textbox(sl,
    "\"The best AI projects don't start with AI — they start with a real problem.\"",
    0.7, 6.3, 11.8, 0.7,
    font_size=13, bold=False, color=RGBColor(0xEE, 0xEE, 0xEE),
    align=PP_ALIGN.CENTER, italic=True)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 2 — WHY AI MATTERS
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
add_bullet_slide(
    sl,
    "Why AI Matters — For Us, Right Now",
    [
        "Insurers using AI in claims handling cut processing time by up to 70 % — not someday, today",
        "Customers expect responses in minutes, not days (Amazon & Netflix set the bar)",
        "Competitors are quietly automating underwriting decisions, fraud detection, and renewals",
        "Every manual process we keep is a choice we're making consciously — is it the right one?",
        "The question isn't whether AI will change insurance — it's who shapes that change",
    ],
    bg_color=HELVETIA_RED,
    accent=BALOISE_BLUE,
    subtitle="The industry is moving."
)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 3 — WHAT MAKES A GOOD USE CASE
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
add_bullet_slide(
    sl,
    "What Makes a Good AI Use Case",
    [
        "REPETITIVE — the task happens frequently and follows recognisable patterns",
        "DATA-RICH — enough historical data exists to learn from (documents, records, decisions)",
        "HIGH-VOLUME or HIGH-STAKES — the effort to automate is justified by scale or risk reduction",
        "HUMAN-AUGMENTING — AI handles the grunt work, humans handle judgement and exceptions",
        "Red flag: if you can't say what data the AI would use, the use case isn't ready yet",
    ],
    bg_color=BALOISE_BLUE,
    accent=HELVETIA_RED,
    subtitle="Not every problem needs AI — but some really do."
)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 4 — REAL USE CASES IN INSURANCE
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
add_bullet_slide(
    sl,
    "Real AI Use Cases in Insurance",
    [
        "Claims triage: AI reads incoming documents, routes simple claims to auto-process, complex to specialists",
        "Underwriting support: AI pre-scores applications using loss history, flags outliers for human review",
        "Customer service: AI handles 60–80 % of FAQ queries 24/7 — agents tackle emotional/complex cases",
        "Fraud detection: pattern recognition across claims to flag suspicious clusters before payment",
        "Renewal outreach: AI identifies high-churn customers and triggers personalised retention offers",
    ],
    bg_color=DARK_GRAY,
    accent=ACCENT_GOLD,
    subtitle="Concrete > hypothetical."
)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 5 — MYTHS
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
add_bullet_slide(
    sl,
    "Common Myths About AI",
    [
        "MYTH: AI needs to be perfect → Reality: 80 % accuracy + human review still beats the status quo",
        "MYTH: You need a massive IT project → Reality: many wins start with tools you already have",
        "MYTH: AI will replace our team → Reality: AI replaces tasks, not roles — it frees up smarter work",
        "MYTH: Our data isn't good enough → Reality: start with what you have; perfect data = no action",
        "Biggest AI risk? Not moving too fast — it's spending two years in committees while rivals ship",
    ],
    bg_color=HELVETIA_RED,
    accent=ACCENT_GOLD,
    subtitle="Let's clear the air."
)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 6 — MERGER ANALOGY
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
W, H = 13.33, 7.5
add_rect(sl, 0, 0, W, H, fill_rgb=LIGHT_GRAY)
add_rect(sl, 0, 0, W, 1.55, fill_rgb=BALOISE_BLUE)
add_rect(sl, 0, 0, W, 0.12, fill_rgb=HELVETIA_RED)

add_textbox(sl, "The Merger Analogy — Integration Over Replacement",
            0.45, 0.22, 12.0, 1.1,
            font_size=26, bold=True, color=WHITE)
add_textbox(sl, "A blueprint for AI adoption.",
            0.45, 0.9, 12.0, 0.5,
            font_size=14, bold=False, color=RGBColor(0xAA, 0xCC, 0xFF), italic=True)

# Two cards
card_bullets_left = [
    "Helvetia's customer intimacy",
    "+ Baloise's digital scale",
    "= Something neither could build alone",
    "Hybrid branding: strengths stack, they don't cancel",
]
card_bullets_right = [
    "Don't replace your underwriter with an algorithm",
    "Give them an AI co-pilot for the data crunching",
    "They focus on the decision — AI handles the noise",
    "Respectful of what works · honest about what must change",
]

for j, (header, bullets, col) in enumerate([
    ("Helvetia + Baloise Merger", card_bullets_left,  HELVETIA_RED),
    ("Apply This to AI Adoption", card_bullets_right, BALOISE_BLUE),
]):
    x = 0.4 + j * 6.5
    add_rect(sl, x, 1.75, 6.1, 5.35, fill_rgb=WHITE)
    add_rect(sl, x, 1.75, 6.1, 0.5, fill_rgb=col)
    add_textbox(sl, header, x + 0.15, 1.8, 5.8, 0.4,
                font_size=14, bold=True, color=WHITE)
    for i, b in enumerate(bullets):
        top = 2.45 + i * 0.95
        dot = sl.shapes.add_shape(9, Inches(x + 0.2), Inches(top + 0.18),
                                  Inches(0.16), Inches(0.16))
        dot.fill.solid(); dot.fill.fore_color.rgb = col
        dot.line.fill.background()
        add_textbox(sl, b, x + 0.5, top, 5.5, 0.85,
                    font_size=15, color=DARK_GRAY)

add_textbox(sl,
    "\"AI adoption done right looks like the merger: respectful of what works, honest about what needs to change.\"",
    0.5, 7.05, 12.3, 0.38,
    font_size=12, italic=True, color=MID_GRAY, align=PP_ALIGN.CENTER)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 7 — PARTICIPANT INSTRUCTIONS
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
add_bullet_slide(
    sl,
    "Your Mission Today",
    [
        "Think like a problem owner, not a tech buyer — start with the pain, not the solution",
        "Identify 1–2 processes in your area that are repetitive, frustrating, or error-prone",
        "Frame each idea using the template (next slide) — plain language, no jargon",
        "Be honest about data: what exists today? Where does it live? Who owns it?",
        "End goal: each group presents their top use case — we vote, prioritise, leave with a shortlist",
    ],
    bg_color=DARK_GRAY,
    accent=HELVETIA_RED,
    subtitle="What we're asking you to do."
)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 8 — USE CASE TEMPLATE
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
W, H = 13.33, 7.5
add_rect(sl, 0, 0, W, H, fill_rgb=LIGHT_GRAY)
add_rect(sl, 0, 0, W, 1.55, fill_rgb=HELVETIA_RED)
add_rect(sl, 0, 0, W, 0.12, fill_rgb=BALOISE_BLUE)

add_textbox(sl, "Use Case Template — One Page, Four Questions",
            0.45, 0.22, 12.0, 1.1, font_size=26, bold=True, color=WHITE)
add_textbox(sl, "Clarity beats completeness at this stage.",
            0.45, 0.9, 12.0, 0.5,
            font_size=14, italic=True, color=RGBColor(0xFF, 0xCC, 0xCC))

rows = [
    (HELVETIA_RED,  "PROBLEM",         "What's the pain? Who feels it? How often does it occur?"),
    (BALOISE_BLUE,  "CURRENT PROCESS", "How is it done today — manually, with which tools, how many people?"),
    (DARK_GRAY,     "AI OPPORTUNITY",  "What could AI do here? (classify, predict, generate, route, summarise…)"),
    (ACCENT_GOLD,   "EXPECTED VALUE",  "Faster? Cheaper? Better quality? Less risk? Estimate if you can."),
]

for i, (col, label, desc) in enumerate(rows):
    top = 1.8 + i * 1.3
    add_rect(sl, 0.35, top, 2.1, 1.15, fill_rgb=col)
    add_textbox(sl, label, 0.45, top + 0.3, 1.9, 0.55,
                font_size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_rect(sl, 2.45, top, 10.5, 1.15, fill_rgb=WHITE)
    add_textbox(sl, desc, 2.6, top + 0.18, 10.2, 0.78,
                font_size=15, color=DARK_GRAY)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 9 — GROUP EXERCISE
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
W, H = 13.33, 7.5
add_rect(sl, 0, 0, W, H, fill_rgb=BALOISE_BLUE)
add_rect(sl, 0, 0, W, 0.12, fill_rgb=HELVETIA_RED)

add_textbox(sl, "Group Exercise — 45 Minutes", 0.5, 0.25, 12.0, 0.9,
            font_size=32, bold=True, color=WHITE)

# Timer badge
add_rect(sl, 10.8, 0.2, 2.15, 0.95, fill_rgb=HELVETIA_RED)
add_textbox(sl, "⏱  45 min", 10.85, 0.3, 2.05, 0.75,
            font_size=18, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

tasks = [
    ("YOUR TASK", [
        "In groups of 4–5, brainstorm use cases from your own work area",
        "Use the template to document your top 2 ideas in plain language",
        "Assign roles: Timekeeper · Scribe · Devil's Advocate · Presenter",
    ], 1.35, HELVETIA_RED),
    ("GUIDING QUESTIONS", [
        "What do you copy-paste, reformat, or re-enter constantly?",
        "Where do decisions get delayed because someone is waiting for data?",
        "What do customers ask repeatedly that always has the same answer?",
    ], 4.25, ACCENT_GOLD),
]

for title, bullets, top, col in tasks:
    add_rect(sl, 0.35, top, 12.63, 0.45, fill_rgb=col)
    add_textbox(sl, title, 0.5, top + 0.06, 12.0, 0.35,
                font_size=14, bold=True, color=WHITE)
    for i, b in enumerate(bullets):
        bt = top + 0.6 + i * 0.72
        dot = sl.shapes.add_shape(9, Inches(0.55), Inches(bt + 0.16),
                                  Inches(0.16), Inches(0.16))
        dot.fill.solid(); dot.fill.fore_color.rgb = col
        dot.line.fill.background()
        add_textbox(sl, b, 0.85, bt, 12.0, 0.65, font_size=16, color=WHITE)

add_textbox(sl, "Present back in: [X] minutes  ·  Max 3 minutes per group",
            0.5, 7.1, 12.3, 0.35,
            font_size=13, italic=True, color=RGBColor(0xBB, 0xCC, 0xFF),
            align=PP_ALIGN.CENTER)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 10 — PRIORITISATION MATRIX
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
W, H = 13.33, 7.5
add_rect(sl, 0, 0, W, H, fill_rgb=LIGHT_GRAY)
add_rect(sl, 0, 0, W, 1.4, fill_rgb=DARK_GRAY)
add_rect(sl, 0, 0, W, 0.12, fill_rgb=ACCENT_GOLD)

add_textbox(sl, "How We'll Prioritise — Impact vs. Effort",
            0.45, 0.2, 12.0, 1.0, font_size=26, bold=True, color=WHITE)

# Matrix grid  (4 quadrants)
mx, my, mw, mh = 0.5, 1.6, 6.5, 5.6
add_rect(sl, mx,          my,          mw/2, mh/2, fill_rgb=RGBColor(0xFF, 0xF0, 0xF0), line_rgb=MID_GRAY, line_width=12000)
add_rect(sl, mx + mw/2,   my,          mw/2, mh/2, fill_rgb=RGBColor(0xE8, 0xF4, 0xE8), line_rgb=MID_GRAY, line_width=12000)
add_rect(sl, mx,          my + mh/2,   mw/2, mh/2, fill_rgb=RGBColor(0xF8, 0xF8, 0xF8), line_rgb=MID_GRAY, line_width=12000)
add_rect(sl, mx + mw/2,   my + mh/2,   mw/2, mh/2, fill_rgb=RGBColor(0xF0, 0xF5, 0xFF), line_rgb=MID_GRAY, line_width=12000)

# Quadrant labels
q_labels = [
    (mx + 0.15,        my + 0.15,  HELVETIA_RED,  "QUICK WINS ✓",   "High Impact · Low Effort\nStart here — builds momentum"),
    (mx + mw/2 + 0.15, my + 0.15,  BALOISE_BLUE,  "BIG BETS 🎯",    "High Impact · High Effort\nNeeds business case + sponsor"),
    (mx + 0.15,        my+mh/2+0.15, MID_GRAY,    "DON'T BOTHER",   "Low Impact · Low Effort\nChallenge why this exists"),
    (mx + mw/2 + 0.15, my+mh/2+0.15, ACCENT_GOLD, "THINK TWICE",    "Low Impact · High Effort\nDrop it or rethink the scope"),
]
for qx, qy, col, name, desc in q_labels:
    add_textbox(sl, name, qx, qy, mw/2 - 0.3, 0.5,
                font_size=16, bold=True, color=col)
    add_textbox(sl, desc, qx, qy + 0.5, mw/2 - 0.3, 0.8,
                font_size=13, color=DARK_GRAY)

# Axis labels
add_textbox(sl, "▲  HIGH IMPACT", mx - 0.1, my + 0.1, 0.5, 2.5,
            font_size=11, bold=True, color=MID_GRAY)
add_textbox(sl, "▼  LOW IMPACT",  mx - 0.1, my + mh/2 + 0.5, 0.5, 2.5,
            font_size=11, bold=True, color=MID_GRAY)
add_textbox(sl, "◄ LOW EFFORT",   mx + 0.2, my + mh + 0.1, 2.5, 0.35,
            font_size=11, bold=True, color=MID_GRAY)
add_textbox(sl, "HIGH EFFORT ►",  mx + mw/2 + 0.2, my + mh + 0.1, 2.5, 0.35,
            font_size=11, bold=True, color=MID_GRAY)

# Right panel — voting instructions
add_rect(sl, 7.3, 1.6, 5.65, 5.6, fill_rgb=WHITE)
add_rect(sl, 7.3, 1.6, 5.65, 0.5, fill_rgb=DARK_GRAY)
add_textbox(sl, "Voting Method", 7.45, 1.65, 5.4, 0.4,
            font_size=15, bold=True, color=WHITE)

vote_text = [
    "Each participant gets 3 sticky dots",
    "Vote for what you BELIEVE IN,\nnot what sounds impressive",
    "Quick Wins get priority for\nthe first sprint",
    "Big Bets need a named owner\nbefore leaving the room",
    "Undiscussed = not prioritised",
]
for i, t in enumerate(vote_text):
    top = 2.25 + i * 0.95
    dot = sl.shapes.add_shape(9, Inches(7.5), Inches(top + 0.16),
                              Inches(0.16), Inches(0.16))
    dot.fill.solid(); dot.fill.fore_color.rgb = HELVETIA_RED
    dot.line.fill.background()
    add_textbox(sl, t, 7.8, top, 5.0, 0.85, font_size=14, color=DARK_GRAY)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 11 — WRAP-UP
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
add_bullet_slide(
    sl,
    "Wrap-Up — What We're Walking Away With",
    [
        "A shortlist of 3–5 prioritised AI use cases with named owners",
        "A shared language for evaluating AI opportunities — no jargon required",
        "At least one use case ready for a 2-week discovery sprint",
        "Next step: owners validate data availability and define success metrics within 2 weeks",
        "Checkpoint in 4–6 weeks: which ideas moved forward, which didn't, and why",
    ],
    bg_color=BALOISE_BLUE,
    accent=HELVETIA_RED,
    subtitle="From ideas to action."
)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 12 — CLOSING
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(BLANK)
W, H = 13.33, 7.5
add_rect(sl, 0, 0, W, H, fill_rgb=DARK_GRAY)
add_rect(sl, 0, 0, W, 0.12, fill_rgb=ACCENT_GOLD)

# Large decorative quote mark
add_textbox(sl, "\u201c", 0.3, 0.5, 2.0, 2.5,
            font_size=160, bold=True, color=RGBColor(0x44, 0x44, 0x44),
            align=PP_ALIGN.LEFT)

add_textbox(sl,
    "The companies that win with AI aren't the ones\nwith the most data or the biggest budgets —\nthey're the ones who ask the right questions first.",
    1.2, 1.4, 10.5, 2.5,
    font_size=28, bold=False, italic=True, color=WHITE, align=PP_ALIGN.LEFT)

add_textbox(sl, "Thank You", 1.2, 4.4, 10.5, 0.85,
            font_size=36, bold=True, color=HELVETIA_RED, align=PP_ALIGN.LEFT)

add_textbox(sl, "Questions · Follow-ups · New ideas after the workshop:",
            1.2, 5.35, 10.5, 0.45, font_size=15, color=RGBColor(0xCC, 0xCC, 0xCC))
add_textbox(sl, "[Facilitator email]  ·  [Internal AI hub link]",
            1.2, 5.85, 10.5, 0.45, font_size=15, bold=True,
            color=RGBColor(0x88, 0xBB, 0xFF))

add_textbox(sl, "Helvetia | Baloise  —  Better Together · Smarter by Design",
            1.2, 6.85, 10.5, 0.45,
            font_size=13, italic=True, color=MID_GRAY, align=PP_ALIGN.LEFT)


# ── Save ───────────────────────────────────────────────────────────────────────
output = "/home/user/webflow-skills/Helvetia_Baloise_AI_Workshop.pptx"
prs.save(output)
print(f"Saved: {output}")
