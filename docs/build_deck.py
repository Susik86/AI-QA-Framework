#!/usr/bin/env python3
"""Build the AI-QA-Framework executive deck: PPTX (editable, native shapes + speaker notes),
PDF (sharing), and SVG diagrams. Single source of truth = content model below (aligned to the repo).
Run:  python3 docs/build_deck.py   (outputs into docs/)"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

HERE = os.path.dirname(os.path.abspath(__file__))
DIAG = os.path.join(HERE, "diagrams")
os.makedirs(DIAG, exist_ok=True)

# ---------- palette / type ----------
NAVY=RGBColor(0x0B,0x25,0x45); TEAL=RGBColor(0x12,0xB5,0xA5); AMBER=RGBColor(0xF4,0xA6,0x2A)
SLATE=RGBColor(0x5A,0x6B,0x7B); BLUE=RGBColor(0x1B,0x6C,0xA8); GREEN=RGBColor(0x3E,0x8E,0x7E)
INK=RGBColor(0x2E,0x3B,0x45); PAPER=RGBColor(0xF5,0xF7,0xFA); WHITE=RGBColor(0xFF,0xFF,0xFF)
MUTE=RGBColor(0x8A,0x97,0xA3); ROADBG=RGBColor(0xFB,0xEE,0xD8)
FONT="Calibri"
EMU_W, EMU_H = Inches(13.333), Inches(7.5)

# ---------- helpers ----------
def _set(tf, text, size, color, bold=False, align=PP_ALIGN.LEFT, font=FONT):
    tf.word_wrap=True
    p=tf.paragraphs[0]; p.alignment=align
    r=p.add_run(); r.text=text
    r.font.size=Pt(size); r.font.bold=bold; r.font.name=font; r.font.color.rgb=color
    return p

def text(slide,l,t,w,h,s,size,color,bold=False,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP):
    tb=slide.shapes.add_textbox(l,t,w,h); tf=tb.text_frame; tf.vertical_anchor=anchor
    _set(tf,s,size,color,bold,align); return tb

def bullets(slide,l,t,w,h,items,size=15,color=INK,gap=6):
    tb=slide.shapes.add_textbox(l,t,w,h); tf=tb.text_frame; tf.word_wrap=True
    for i,(lead,rest) in enumerate(items):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.space_after=Pt(gap)
        r=p.add_run(); r.text="▸ "; r.font.size=Pt(size); r.font.color.rgb=TEAL; r.font.name=FONT; r.font.bold=True
        r=p.add_run(); r.text=lead; r.font.size=Pt(size); r.font.bold=True; r.font.name=FONT; r.font.color.rgb=NAVY
        if rest:
            r=p.add_run(); r.text=" — "+rest; r.font.size=Pt(size); r.font.name=FONT; r.font.color.rgb=color
    return tb

def rrect(slide,l,t,w,h,fill,line=None,shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    sp=slide.shapes.add_shape(shape,l,t,w,h)
    sp.fill.solid(); sp.fill.fore_color.rgb=fill
    if line is None: sp.line.fill.background()
    else: sp.line.color.rgb=line; sp.line.width=Pt(1)
    sp.shadow.inherit=False
    return sp

def tile(slide,l,t,w,h,title,sub,fill,tcolor=WHITE,tsize=13,ssize=10):
    sp=rrect(slide,l,t,w,h,fill); tf=sp.text_frame; tf.word_wrap=True
    tf.vertical_anchor=MSO_ANCHOR.MIDDLE; tf.margin_left=Pt(8); tf.margin_right=Pt(8)
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
    r=p.add_run(); r.text=title; r.font.size=Pt(tsize); r.font.bold=True; r.font.name=FONT; r.font.color.rgb=tcolor
    if sub:
        p2=tf.add_paragraph(); p2.alignment=PP_ALIGN.CENTER
        r=p2.add_run(); r.text=sub; r.font.size=Pt(ssize); r.font.name=FONT; r.font.color.rgb=tcolor
    return sp

def arrow(slide,l,t,w,h,fill=SLATE,shape=MSO_SHAPE.RIGHT_ARROW):
    return rrect(slide,l,t,w,h,fill,shape=shape)

def notes(slide,txt):
    slide.notes_slide.notes_text_frame.text=txt

def base(prs,eyebrow,title,message=None,roadmap=False):
    s=prs.slides.add_slide(prs.slide_layouts[6])
    rrect(s,0,0,EMU_W,Inches(0.16),AMBER if roadmap else TEAL)          # top accent
    rrect(s,0,Inches(7.18),EMU_W,Inches(0.32),NAVY)                     # footer band
    text(s,Inches(0.5),Inches(7.16),Inches(9),Inches(0.34),
         "AI-QA-Framework · Executive Briefing",10,WHITE,anchor=MSO_ANCHOR.MIDDLE)
    text(s,Inches(11.4),Inches(7.16),Inches(1.5),Inches(0.34),
         "Confidential",10,RGBColor(0xBF,0xCD,0xD9),align=PP_ALIGN.RIGHT,anchor=MSO_ANCHOR.MIDDLE)
    if eyebrow: text(s,Inches(0.5),Inches(0.35),Inches(12),Inches(0.3),eyebrow.upper(),12,TEAL,bold=True)
    text(s,Inches(0.5),Inches(0.62),Inches(12.3),Inches(0.9),title,30,NAVY,bold=True)
    if message:
        b=rrect(s,Inches(0.5),Inches(1.5),Inches(12.33),Inches(0.72),PAPER)
        tf=b.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
        tf.margin_left=Pt(12)
        p=tf.paragraphs[0]; r=p.add_run(); r.text=message
        r.font.size=Pt(14); r.font.italic=True; r.font.name=FONT; r.font.color.rgb=INK
    return s

# ============================================================ DECK
prs=Presentation(); prs.slide_width=EMU_W; prs.slide_height=EMU_H

# ---- Slide 1: Title ----
s=prs.slides.add_slide(prs.slide_layouts[6])
rrect(s,0,0,EMU_W,EMU_H,NAVY)
rrect(s,0,0,Inches(0.28),EMU_H,TEAL)
text(s,Inches(0.9),Inches(2.2),Inches(11),Inches(0.4),"AI QUALITY-ENGINEERING OPERATING SYSTEM",14,TEAL,bold=True)
text(s,Inches(0.9),Inches(2.7),Inches(11.5),Inches(1.4),"AI-QA-Framework",54,WHITE,bold=True)
text(s,Inches(0.9),Inches(4.0),Inches(11),Inches(0.6),
     "Senior-QA capability across the full lifecycle — one reusable, governed core.",18,RGBColor(0xC9,0xD6,0xE0))
# metric strip
strip=[("13","AI Skills"),("15","Workflow stages"),("9","Tool integrations"),("1","Reusable core")]
x=Inches(0.9)
for n,l in strip:
    t_=rrect(s,x,Inches(5.1),Inches(2.6),Inches(1.1),RGBColor(0x11,0x33,0x59))
    tf=t_.text_frame; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
    r=p.add_run(); r.text=n; r.font.size=Pt(28); r.font.bold=True; r.font.name=FONT; r.font.color.rgb=TEAL
    p2=tf.add_paragraph(); p2.alignment=PP_ALIGN.CENTER
    r=p2.add_run(); r.text=l; r.font.size=Pt(11); r.font.name=FONT; r.font.color.rgb=WHITE
    x=Emu(int(x)+int(Inches(2.9)))
text(s,Inches(0.9),Inches(6.5),Inches(11),Inches(0.4),
     "Executive Briefing · 20–30 min · Source of truth: the framework in this repository",12,MUTE)
notes(s,"Not a chatbot, not a demo — a production-grade framework: 125 files, 13 specialized AI agents, a "
        "governed 15-stage workflow, validated against a worked client example. Today: what it is, why it "
        "matters commercially, how it works, and where it goes next. Every number on screen is verified "
        "against the repository.")

# ---- Slide 2: Problem ----
s=base(prs,"Why we built it","QA does not scale the way delivery demands",
       "QA is slow, inconsistent, non-reusable across projects, and hard to staff at senior level — driving release risk and cost.")
pains=[("Slow","Every project re-invents strategy, cases, reporting"),
       ("Inconsistent","Senior QA judgment is scarce and uneven"),
       ("Non-reusable","Nothing carries across clients/projects"),
       ("Recurring defects","Knowledge evaporates between releases")]
x=Inches(0.5)
for i,(t_,d) in enumerate(pains):
    tile(s,x,Inches(2.6),Inches(2.95),Inches(2.2),t_,d,SLATE,tsize=16,ssize=11)
    x=Emu(int(x)+int(Inches(3.1)))
arrow(s,Inches(5.2),Inches(5.1),Inches(2.9),Inches(0.7),NAVY)
text(s,Inches(5.2),Inches(5.15),Inches(2.9),Inches(0.6),"RELEASE RISK & COST",13,WHITE,bold=True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
notes(s,"Every project re-invents test strategy, cases, and reporting. Senior judgment is scarce and uneven. "
        "Knowledge evaporates between releases, so defects recur. Ad-hoc AI tools help but aren't governed, "
        "reusable, or auditable — a liability in enterprise QA. The net effect is release risk and cost.")

# ---- Slide 3: Solution ----
s=base(prs,"What we built","One reusable AI QA operating system — governed, not improvised",
       "AI acts as a Senior QA Engineer across 15 stages, under hard governance; onboarding a client changes only configuration — never the core.")
core=rrect(s,Inches(5.15),Inches(3.1),Inches(3.0),Inches(1.3),NAVY)
tf=core.text_frame; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
r=p.add_run(); r.text="AI-QA-Framework"; r.font.size=Pt(15); r.font.bold=True; r.font.color.rgb=WHITE; r.font.name=FONT
p2=tf.add_paragraph(); p2.alignment=PP_ALIGN.CENTER
r=p2.add_run(); r.text="reusable core"; r.font.size=Pt(11); r.font.color.rgb=TEAL; r.font.name=FONT
for i,(cx,cy) in enumerate([(1.2,2.7),(1.2,4.6),(10.9,2.7),(10.9,4.6)]):
    tile(s,Inches(cx),Inches(cy),Inches(1.7),Inches(0.9),f"Client {chr(65+i)}","context + config",TEAL,tsize=12,ssize=9)
for a in [(3.0,3.55,2.1),(9.0,3.55,-2.1)]:
    arrow(s,Inches(a[0] if a[2]>0 else 8.15),Inches(3.5),Inches(1.0),Inches(0.5),SLATE,
          shape=MSO_SHAPE.RIGHT_ARROW if a[2]>0 else MSO_SHAPE.LEFT_ARROW)
text(s,Inches(0.5),Inches(6.0),Inches(12.3),Inches(0.9),
     "Two enterprise commitments:  ● Evidence-driven (every claim labeled + confidence-rated; never fabricates)   "
     "● Human-governed (AI recommends, humans approve; never approves a release)",13,GREEN,bold=True)
notes(s,"Two design commitments make this enterprise-grade: evidence-driven (every claim is labeled Observed/"
        "Evidence/Recommendation/Assumption/Unknown and confidence-rated; it never fabricates) and human-governed "
        "(AI recommends, humans approve; it never approves a release). And it is reusable — the core is identical "
        "for every client; only the client folder changes.")

# ---- Slide 4: Snapshot / inventory ----
s=base(prs,"What exists today","Delivered: a complete, specified framework",
       "Fully architected and specified end-to-end — every layer present, proven by a worked example. Honest readiness: 78/100.")
inv=[("13","Skills (11 agents + Orchestrator + Bootstrap)"),("12","Output templates"),
     ("9","MCP tool adapters"),("22","Knowledge categories (RAG)"),
     ("6","Documentation guides"),("1","Worked example client")]
x=Inches(0.5); y=Inches(2.55)
for i,(n,l) in enumerate(inv):
    col=i%3; row=i//3
    cx=Emu(int(Inches(0.5))+col*int(Inches(4.2))); cy=Emu(int(Inches(2.55))+row*int(Inches(1.6)))
    t_=rrect(s,cx,cy,Inches(3.95),Inches(1.4),PAPER)
    text(s,cx,Emu(int(cy)+int(Inches(0.12))),Inches(3.95),Inches(0.6),n,30,TEAL,bold=True,align=PP_ALIGN.CENTER)
    text(s,cx,Emu(int(cy)+int(Inches(0.78))),Inches(3.95),Inches(0.5),l,11,INK,align=PP_ALIGN.CENTER)
text(s,Inches(0.5),Inches(6.1),Inches(12),Inches(0.5),
     "8 build phases complete · 125 framework files · v1 candidate (see Slide 13 for current vs roadmap)",12,SLATE,bold=True)
notes(s,"These are real repository artifacts, not aspirations: 13 skills, 12 templates, 9 adapters, a 22-category "
        "knowledge base, six documentation guides, and a fictional example client. Readiness is an honest 78/100 "
        "from our own architecture review — I'll show precisely what's production-complete vs roadmap on Slide 13.")

# ---- Slide 5: Architecture (six layers) ----
s=base(prs,"Technical architecture","Six layers, one-directional dependencies",
       "Governance constrains all; orchestration sequences agents; agents use knowledge + integrations; execution is deterministic.")
layers=[("LAYER 6 · GOVERNANCE","CLAUDE.md — evidence classes · gates · never-approve",NAVY),
        ("LAYER 5 · ORCHESTRATION","QA Orchestrator — the 15-stage workflow",TEAL),
        ("LAYER 4 · AGENTS","11 specialized QA Skills",BLUE),
        ("LAYER 3 · KNOWLEDGE","RAG — retrieve · ingest · promote",GREEN),
        ("LAYER 2 · INTEGRATION","9 MCP adapters — capability, not vendor",SLATE),
        ("LAYER 1 · EXECUTION","Maestro · Playwright · Proxy · Crash · CI",INK)]
y=Inches(2.5)
for name,desc,col in layers:
    b=rrect(s,Inches(0.5),y,Inches(10.6),Inches(0.64),col)
    tf=b.text_frame; tf.vertical_anchor=MSO_ANCHOR.MIDDLE; tf.margin_left=Pt(12)
    p=tf.paragraphs[0]
    r=p.add_run(); r.text=name+"   "; r.font.size=Pt(12); r.font.bold=True; r.font.color.rgb=WHITE; r.font.name=FONT
    r=p.add_run(); r.text=desc; r.font.size=Pt(11); r.font.color.rgb=RGBColor(0xDD,0xE6,0xEC); r.font.name=FONT
    y=Emu(int(y)+int(Inches(0.72)))
rrect(s,Inches(11.3),Inches(2.5),Inches(1.55),Inches(3.86),AMBER)
text(s,Inches(11.32),Inches(2.5),Inches(1.5),Inches(3.86),
     "CONFIG\nclients/<name>/\nbinds every\nlayer per client",11,NAVY,bold=True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
notes(s,"Top layer is governance (CLAUDE.md). Below it: the orchestrator, then the 11 agents, then the RAG "
        "knowledge base, then the vendor-independent integration layer, then execution tools. Dependencies point "
        "downward only — that's why we can swap a vendor or add an agent without touching the rest. The amber rail "
        "is configuration: a client binds the layers without editing any of them.")

# ---- Slide 6: 13 Skills ----
s=base(prs,"The agents","Eleven QA agents + Orchestrator + Bootstrap",
       "Each quality activity is a separate, reusable, governed agent on one identical contract — so they compose into one system.")
agents=["Requirement\nAnalysis","Git Impact","Design\nReview","Test\nStrategy","Test Case\nGeneration",
        "Automation\nEngineer","Execution\nAnalysis","Proxy\nAnalysis","Crash\nAnalysis","Bug\nReporting","Release\nQuality"]
cols=4; cw=Inches(2.9); ch=Inches(0.82); gx=Inches(0.18); gy=Inches(0.16)
x0=Inches(0.5); y0=Inches(2.5)
for i,a in enumerate(agents):
    c=i%cols; rr=i//cols
    cx=Emu(int(x0)+c*(int(cw)+int(gx))); cy=Emu(int(y0)+rr*(int(ch)+int(gy)))
    tile(s,cx,cy,cw,ch,a,None,BLUE,tsize=12)
# hub tile in last grid cell area (row3 col4 & col4 row? ) place orchestrator+bootstrap on the right of row3
tile(s,Emu(int(x0)+3*(int(cw)+int(gx))),Emu(int(y0)+2*(int(ch)+int(gy))),cw,ch,"QA Orchestrator","runs the workflow",TEAL,tsize=12,ssize=9)
tile(s,Inches(0.5),Emu(int(y0)+3*(int(ch)+int(gy))),Inches(12.33),Inches(0.7),
     "Project Bootstrap — onboard any client in hours, zero framework edits","",NAVY,tsize=13)
notes(s,"Eleven specialist agents cover the lifecycle, plus the Orchestrator that runs them and Bootstrap that "
        "onboards clients. Every agent declares the same 17-section contract — purpose, when to use / not use, "
        "inputs, dependencies, MCP rules, workflow, guardrails, confidence reporting, extension points — so they "
        "behave as one coherent product, not a bag of prompts.")

# ---- Slide 7: Workflow ----
s=base(prs,"Workflow transformation","From ad-hoc testing to a governed 15-stage pipeline",
       "Each stage is owned by an agent, uses the right tool, and produces a traceable artifact. The Orchestrator selects the stages that fit the change.")
stages=["1 Requirement","2 Git Impact","3 Design","4 Gap","5 Risk","6 Strategy","7 Test Cases",
        "8 Autom. Rec.","9 Autom. Gen.","10 Execution","11 Proxy","12 Crash","13 RCA","14 Bug","15 Release"]
gates={8,13,14}  # amber (index of stages needing gate) 9 Autom.Gen(8),14 Bug(13),15 Release(14)
per=5; bw=Inches(2.3); bh=Inches(0.8); gx=Inches(0.15); gy=Inches(0.55)
x0=Inches(0.5); y0=Inches(2.55)
for i,st in enumerate(stages):
    c=i%per; rr=i//per
    cx=Emu(int(x0)+c*(int(bw)+int(gx))); cy=Emu(int(y0)+rr*(int(bh)+int(gy)))
    col=AMBER if i in gates else (TEAL if i==14 else BLUE)
    tc=NAVY if i in gates else WHITE
    tile(s,cx,cy,bw,bh,st,None,col,tcolor=tc,tsize=12)
    if c<per-1:
        arrow(s,Emu(int(cx)+int(bw)+int(Emu(10000))),Emu(int(cy)+int(Inches(0.25))),Inches(0.13),Inches(0.3),SLATE)
text(s,Inches(0.5),Inches(6.35),Inches(12.3),Inches(0.5),
     "● Amber = human-approval gate    ● Execution runs in CI with no AI in the loop    ● Release recommends; the human decides",11,SLATE,bold=True)
notes(s,"This is the heart of the value. The Orchestrator picks the stages that fit the change: a typo fix runs a "
        "short path; a new feature runs the full path. Automation is authored once by AI and then run by CI with "
        "no AI in the loop — that's the cost model. Amber stages pause for human approval; release is a "
        "recommendation, never an approval.")

# ---- Slide 8: Governance ----
s=base(prs,"Governance & trust","Evidence-driven, human-approved",
       "The AI labels every claim, reports confidence, never fabricates, and never approves a release — humans decide at every outward action.")
flow=[("AI ANALYZES","labels claims + confidence",BLUE),("HUMAN GATE","approves outward actions",AMBER),("ACT","write / file / release",TEAL)]
x=Inches(0.6)
for i,(t_,d,c) in enumerate(flow):
    tile(s,x,Inches(2.7),Inches(3.3),Inches(1.15),t_,d,c,tcolor=NAVY if c==AMBER else WHITE,tsize=15,ssize=10)
    if i<2: arrow(s,Emu(int(x)+int(Inches(3.35))),Inches(3.05),Inches(0.5),Inches(0.45),SLATE)
    x=Emu(int(x)+int(Inches(3.85)))
text(s,Inches(0.6),Inches(4.3),Inches(12),Inches(0.4),"Every statement is classified:",13,NAVY,bold=True)
chips=["Observed","Evidence","Recommendation","Assumption","Unknown"]
x=Inches(0.6)
for ch_ in chips:
    c=rrect(s,x,Inches(4.75),Inches(2.3),Inches(0.55),PAPER,line=TEAL)
    text(s,x,Inches(4.75),Inches(2.3),Inches(0.55),ch_,12,NAVY,bold=True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
    x=Emu(int(x)+int(Inches(2.45)))
b=rrect(s,Inches(0.6),Inches(5.6),Inches(12.1),Inches(0.8),NAVY)
text(s,Inches(0.6),Inches(5.6),Inches(12.1),Inches(0.8),
     "AI NEVER APPROVES RELEASES — it recommends GO / CONDITIONAL / NO-GO with evidence; the human signs off.",14,WHITE,bold=True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
notes(s,"This is what makes it safe for high-stakes delivery. Writes to Jira/GitHub/test tools and any live "
        "submission require human approval. Release readiness is a recommendation with evidence and a sign-off "
        "checklist — the human owns the call. Today this is enforced by design and instructions; hardening it "
        "with automated gates is on the v2 roadmap (stated honestly on Slide 13).")

# ---- Slide 9: Knowledge flywheel ----
s=base(prs,"Compounding advantage","The framework gets smarter every release",
       "A RAG knowledge base with a promotion loop turns recurring or severe defects into permanent, enforced coverage — the same bug never ships twice.")
steps=[("Finding","confirmed defect / pattern",BLUE),("Ingest","human-approved",GREEN),
       ("Promote","N≥2 · incident · invariant",AMBER),("Regression test","permanent guard",TEAL),
       ("Retrieval default","future runs test it",NAVY)]
x=Inches(0.55)
for i,(t_,d,c) in enumerate(steps):
    tile(s,x,Inches(3.1),Inches(2.25),Inches(1.25),t_,d,c,tcolor=NAVY if c==AMBER else WHITE,tsize=13,ssize=9)
    if i<4: arrow(s,Emu(int(x)+int(Inches(2.28))),Inches(3.55),Inches(0.28),Inches(0.35),SLATE)
    x=Emu(int(x)+int(Inches(2.53)))
text(s,Inches(0.55),Inches(4.7),Inches(12),Inches(0.5),
     "↺  Loop closes: promoted regressions feed future runs — QA compounds instead of resetting.",13,GREEN,bold=True)
text(s,Inches(0.55),Inches(5.4),Inches(12),Inches(0.5),"22 knowledge categories · standards seeded · client memory accrues",12,SLATE)
notes(s,"22 knowledge categories. Standards are seeded and reusable; project memory accrues per client. The "
        "differentiator is promotion: a defect seen twice, or any incident-class defect, becomes a failure-pattern "
        "plus a permanent regression test that future runs always check. QA compounds instead of resetting — the "
        "longer we run, the harder it is to ship a repeat defect.")

# ---- Slide 10: Integrations ----
s=base(prs,"Vendor independence","Plugs into your stack — no lock-in",
       "Nine integrations via a capability-based adapter layer. Swapping a vendor changes one adapter — never the agents or workflow.")
hub=rrect(s,Inches(0.6),Inches(3.4),Inches(2.5),Inches(1.1),NAVY)
text(s,Inches(0.6),Inches(3.4),Inches(2.5),Inches(1.1),"11 QA Agents\n→ capability router",13,WHITE,bold=True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
arrow(s,Inches(3.15),Inches(3.75),Inches(0.5),Inches(0.4),SLATE)
ad=[("Jira","requirements/defects"),("GitHub","code/change"),("Figma","design"),("Zephyr","test-mgmt"),
    ("Maestro","mobile"),("Playwright","web"),("Proxy","network"),("Crashlytics","crash"),("Knowledge","RAG")]
x0=Inches(3.8); y0=Inches(2.55); cw=Inches(2.9); chh=Inches(0.8)
for i,(t_,d) in enumerate(ad):
    c=i%3; rr=i//3
    cx=Emu(int(x0)+c*(int(cw)+int(Inches(0.1)))); cy=Emu(int(y0)+rr*(int(chh)+int(Inches(0.14))))
    tile(s,cx,cy,cw,chh,t_,d,TEAL if t_=="Knowledge" else SLATE,tsize=12,ssize=9)
text(s,Inches(0.6),Inches(6.35),Inches(12),Inches(0.5),
     "Agents call a CAPABILITY, not a vendor →  swap Jira↔Linear or Crashlytics↔Sentry = 1 adapter change.",12,NAVY,bold=True)
notes(s,"Jira, GitHub, Figma, Zephyr, Maestro, Playwright, a network proxy, Crashlytics, and the Knowledge Base. "
        "Agents call a capability, not a vendor. That protects the investment: your tool choices can change without "
        "re-engineering QA — you replace one adapter and everything else is unchanged.")

# ---- Slide 11: Reusability ----
s=base(prs,"Reusability","Onboard a client in hours — configuration, not construction",
       "A new project supplies only 8 inputs and connects its tools; everything else is inherited. Proven with the core untouched.")
inbox=rrect(s,Inches(0.5),Inches(2.6),Inches(3.6),Inches(3.3),PAPER)
text(s,Inches(0.5),Inches(2.7),Inches(3.6),Inches(0.4),"8 INPUTS IN",13,TEAL,bold=True,align=PP_ALIGN.CENTER)
eight=["Project info","Technology stack","Jira","GitHub","Figma","API docs","Business rules","Environments"]
text(s,Inches(0.7),Inches(3.15),Inches(3.3),Inches(2.7),
     "\n".join("•  "+e for e in eight),13,INK)
arrow(s,Inches(4.2),Inches(4.0),Inches(0.7),Inches(0.5),SLATE)
core=rrect(s,Inches(5.0),Inches(3.1),Inches(3.3),Inches(2.3),NAVY)
text(s,Inches(5.0),Inches(3.1),Inches(3.3),Inches(2.3),
     "INHERITED\nFRAMEWORK\n\n13 skills · 12 templates\n9 adapters · knowledge\ngovernance · workflow",13,WHITE,bold=True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
arrow(s,Inches(8.4),Inches(4.0),Inches(0.7),Inches(0.5),SLATE)
out=rrect(s,Inches(9.2),Inches(3.1),Inches(3.6),Inches(2.3),TEAL)
text(s,Inches(9.2),Inches(3.1),Inches(3.6),Inches(2.3),
     "READINESS REPORT\n(READY / CONDITIONAL /\nBLOCKED)\n+ any Unknowns",13,WHITE,bold=True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
b=rrect(s,Inches(0.5),Inches(6.1),Inches(12.3),Inches(0.7),ROADBG)
text(s,Inches(0.5),Inches(6.1),Inches(12.3),Inches(0.7),
     "Proven: the 'Notely' example client is a full configuration with 0 framework files changed.",13,NAVY,bold=True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
notes(s,"The 8 inputs: project info, tech stack, Jira, GitHub, Figma, API docs, business rules, environments. "
        "Bootstrap scaffolds, validates, and produces a readiness report before any testing. Our 'Notely' example "
        "demonstrates a complete configuration with zero changes to the framework — that's the reusability "
        "guarantee, made concrete and testable.")

# ---- Slide 12: Business value ----
s=base(prs,"Business value","Faster, consistent, compounding QA — fully auditable",
       "Standardized senior-level QA everywhere, hours-not-weeks onboarding, compounding defect prevention, tool-independence, and a defensible trail.")
pill=[("Consistency","one senior-QA standard everywhere",BLUE),
      ("Speed","hours-not-weeks onboarding; author-once/run-free",TEAL),
      ("Compounding quality","promoted regressions stop repeat defects",GREEN),
      ("Vendor freedom","no lock-in; swap tools freely",SLATE),
      ("Assurance","evidence-traceable; human-owned releases",NAVY)]
x=Inches(0.5); w=Inches(2.4)
for t_,d,c in pill:
    tile(s,x,Inches(2.7),w,Inches(2.9),t_,d,c,tsize=15,ssize=11)
    x=Emu(int(x)+int(Inches(2.47)))
text(s,Inches(0.5),Inches(5.9),Inches(12.3),Inches(0.9),
     "Note: no efficiency percentages are claimed — the framework forbids unevidenced claims and no pilot metrics exist yet. "
     "Slide 14's ask is designed to produce them.",11,SLATE,bold=True)
notes(s,"Frame as outcomes, not features: Consistency (one senior-QA standard everywhere); Speed (onboard in "
        "hours; author-once/run-free automation); Compounding Quality (promoted regressions stop repeat defects); "
        "Vendor Freedom (no lock-in); Assurance (every conclusion traces to evidence; every release decision is "
        "human-owned and documented). I am deliberately not showing invented ROI percentages — we quantify those "
        "in the pilot.")

# ---- Slide 13: Current vs roadmap ----
s=base(prs,"Honest status","What's done today vs what's next",
       "Fully specified and demonstrated (78/100). Remaining work: complete the config/standards substrate, self-validation, and the executable/enforcement layer.",roadmap=True)
now=rrect(s,Inches(0.5),Inches(2.5),Inches(6.0),Inches(3.4),PAPER)
text(s,Inches(0.65),Inches(2.6),Inches(5.7),Inches(0.4),"✓ DELIVERED TODAY",14,GREEN,bold=True)
text(s,Inches(0.65),Inches(3.05),Inches(5.7),Inches(2.8),
     "•  6-layer architecture + governance (CLAUDE.md)\n•  13 skills (agents + orchestrator + bootstrap)\n"
     "•  12 output templates\n•  9 MCP adapter specifications\n•  Knowledge base (22 categories, RAG rules)\n"
     "•  Full documentation\n•  Worked example client (framework untouched)",13,INK)
nxt=rrect(s,Inches(6.8),Inches(2.5),Inches(6.0),Inches(3.4),ROADBG)
text(s,Inches(6.95),Inches(2.6),Inches(5.7),Inches(0.4),"→ ROADMAP",14,RGBColor(0xB5,0x7A,0x10),bold=True)
text(s,Inches(6.95),Inches(3.05),Inches(5.7),Inches(2.8),
     "v1.1 (weeks):\n•  Fill referenced config/standards files\n•  Automated link + lint validation\n"
     "•  Resolve prompt layer\n\nv2.0:\n•  Hook-enforced governance\n•  Executable engine + live adapters/runners\n"
     "•  Plug-in agents (a11y, API-contract, security)\n•  Scale hardening",13,INK)
text(s,Inches(0.5),Inches(6.05),Inches(12.3),Inches(0.6),
     "Trajectory:  v1 candidate (78) ───►  v1.1 (≥90)  ───►  v2.0 (enforced & executable)",13,NAVY,bold=True,align=PP_ALIGN.CENTER)
notes(s,"Straight from our own architecture review. Done: architecture, governance, 13 skills, 12 templates, 9 "
        "adapter specs, knowledge base, docs, example client. v1.1 in weeks: fill the referenced config/standards "
        "files, add automated link/lint validation, resolve the prompt layer. v2.0: hook-enforced governance, an "
        "executable engine with live adapters/runners, first plug-in agents, and scale hardening. I'm showing this "
        "explicitly so there's no overclaiming.")

# ---- Slide 14: Ask ----
s=base(prs,"Recommendation","Approve a measured pilot on one live project",
       "Run AI-QA-Framework on one real project to quantify gains, complete v1.1 in parallel, then scale to a standard across engagements.")
steps=[("1 · PILOT","one live project, real metrics",TEAL),
       ("2 · MEASURE","speed, consistency, defect-escape",BLUE),
       ("3 · SCALE","standard across engagements",NAVY)]
x=Inches(0.7)
for i,(t_,d,c) in enumerate(steps):
    tile(s,x,Inches(2.7),Inches(3.7),Inches(1.6),t_,d,c,tsize=17,ssize=11)
    if i<2: arrow(s,Emu(int(x)+int(Inches(3.75))),Inches(3.25),Inches(0.5),Inches(0.5),SLATE)
    x=Emu(int(x)+int(Inches(4.25)))
text(s,Inches(0.7),Inches(4.7),Inches(12),Inches(0.4),"The ask:",15,NAVY,bold=True)
text(s,Inches(0.7),Inches(5.15),Inches(12),Inches(1.4),
     "1.  Endorse AI-QA-Framework as our QA standard-in-waiting.\n"
     "2.  Fund a one-project pilot to produce measured ROI.\n"
     "3.  Approve the v1.1 completion sprint (runs in parallel).",15,INK)
text(s,Inches(0.7),Inches(6.5),Inches(12),Inches(0.4),
     "Low risk: the core is built and governed; the pilot converts a strong design into proven ROI.",12,GREEN,bold=True)
notes(s,"Ask: (1) endorse the framework as our QA standard-in-waiting; (2) fund a one-project pilot to produce "
        "real metrics; (3) approve the v1.1 completion sprint, which runs in parallel. Low risk — the core is "
        "built and governed; the pilot is what converts a strong design into proven, quantified ROI.")

# ---- Slide 15: Appendix ----
s=base(prs,"Appendix","For Q&A / deeper review")
apx=[("A1","17-section canonical Skill contract (skills/_SKILL_TEMPLATE.md)"),
     ("A2","9-section Standard Output Contract (skills + templates)"),
     ("A3","Governance gate matrix — which actions require approval"),
     ("A4","Example client readiness report (clients/example-project/)"),
     ("A5","Technical-debt register TD-1…TD-7 (docs/REVIEW-v1.md)")]
y=Inches(2.6)
for tag,d in apx:
    rrect(s,Inches(0.6),y,Inches(0.9),Inches(0.6),TEAL)
    text(s,Inches(0.6),y,Inches(0.9),Inches(0.6),tag,15,WHITE,bold=True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
    text(s,Inches(1.7),y,Inches(10.8),Inches(0.6),d,14,INK,anchor=MSO_ANCHOR.MIDDLE)
    y=Emu(int(y)+int(Inches(0.8)))
notes(s,"Backup detail for questions: the skill contract, the shared output contract, the governance gate matrix, "
        "the example client's actual readiness report, and the technical-debt register from our review. All are "
        "in the repository under docs/ and the skills/templates folders.")

PPTX=os.path.join(HERE,"EXECUTIVE_PRESENTATION.pptx")
prs.save(PPTX)
print("PPTX ->",PPTX,"| slides:",len(prs.slides._sldIdLst))
