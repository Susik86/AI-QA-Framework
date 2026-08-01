#!/usr/bin/env python3
"""Shareable PDF of the AI-QA-Framework executive deck (vector, reportlab). Mirrors the PPTX content.
Run: python3 docs/build_pdf.py -> docs/EXECUTIVE_PRESENTATION.pdf"""
import os
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen import canvas

HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,"EXECUTIVE_PRESENTATION.pdf")
W,H=landscape(letter)  # 792 x 612 pt
NAVY=HexColor("#0B2545"); TEAL=HexColor("#12B5A5"); AMBER=HexColor("#F4A62A"); SLATE=HexColor("#5A6B7B")
BLUE=HexColor("#1B6CA8"); GREEN=HexColor("#3E8E7E"); INK=HexColor("#2E3B45"); PAPER=HexColor("#F5F7FA")
WHITE=HexColor("#FFFFFF"); MUTE=HexColor("#8A97A3"); ROAD=HexColor("#FBEED8")
F="Helvetica"; FB="Helvetica-Bold"; FI="Helvetica-Oblique"

def wrap(c,txt,font,size,maxw):
    c.setFont(font,size); return simpleSplit(txt,font,size,maxw)

def para(c,x,y,txt,font,size,color,maxw,lead=None,align="l"):
    lead=lead or size*1.25; c.setFillColor(color); c.setFont(font,size)
    for ln in wrap(c,txt,font,size,maxw):
        if align=="c": c.drawCentredString(x,y,ln)
        else: c.drawString(x,y,ln)
        y-=lead
    return y

def rect(c,x,y,w,h,fill,radius=6):
    c.setFillColor(fill); c.roundRect(x,y,w,h,radius,stroke=0,fill=1)

def slide(c,eyebrow,title,message,bullets,notes,diagram=None,roadmap=False,cover=False):
    if cover:
        rect(c,0,0,W,H,NAVY,0); rect(c,0,0,14,H,TEAL,0)
        c.setFillColor(TEAL); c.setFont(FB,13); c.drawString(60,H-150,"AI QUALITY-ENGINEERING OPERATING SYSTEM")
        c.setFillColor(WHITE); c.setFont(FB,46); c.drawString(60,H-210,"AI-QA-Framework")
        c.setFillColor(HexColor("#C9D6E0")); c.setFont(F,16)
        c.drawString(60,H-245,"Senior-QA capability across the full lifecycle — one reusable, governed core.")
        mx=60
        for n,l in [("13","AI Skills"),("15","Workflow stages"),("9","Integrations"),("1","Reusable core")]:
            rect(c,mx,H-380,150,64,HexColor("#113359"),8)
            c.setFillColor(TEAL); c.setFont(FB,26); c.drawCentredString(mx+75,H-345,n)
            c.setFillColor(WHITE); c.setFont(F,10); c.drawCentredString(mx+75,H-368,l); mx+=168
        c.setFillColor(MUTE); c.setFont(F,10)
        c.drawString(60,60,"Executive Briefing · 20–30 min · Source of truth: the framework in this repository")
        c.showPage(); return
    # standard page
    rect(c,0,H-10,W,10,AMBER if roadmap else TEAL,0)
    c.setFillColor(TEAL); c.setFont(FB,11); c.drawString(48,H-42,eyebrow.upper())
    c.setFillColor(NAVY); c.setFont(FB,24); c.drawString(48,H-72,title)
    y=H-96
    if message:
        lines=wrap(c,message,FI,12,W-120); bh=14*len(lines)+16
        rect(c,48,y-bh+6,W-96,bh,PAPER,6)
        yy=y-8
        c.setFillColor(INK); c.setFont(FI,12)
        for ln in lines: c.drawString(60,yy-6,ln); yy-=14
        y=y-bh-6
    # optional diagram band
    if diagram=="arch":
        layers=[("LAYER 6 · GOVERNANCE — CLAUDE.md",NAVY),("LAYER 5 · ORCHESTRATION — QA Orchestrator",TEAL),
                ("LAYER 4 · AGENTS — 11 QA Skills",BLUE),("LAYER 3 · KNOWLEDGE — RAG",GREEN),
                ("LAYER 2 · INTEGRATION — 9 MCP adapters",SLATE),("LAYER 1 · EXECUTION — Maestro/Playwright/Proxy/Crash/CI",INK)]
        ly=y-8
        for name,col in layers:
            rect(c,48,ly-26,W-160,24,col,4); c.setFillColor(WHITE); c.setFont(FB,10); c.drawString(60,ly-19,name); ly-=30
        rect(c,W-104,ly+4,56,26*0+ (30*6)-4,AMBER,4)
        c.setFillColor(NAVY); c.setFont(FB,8); c.drawCentredString(W-76,y-90,"CONFIG"); c.drawCentredString(W-76,y-100,"per client")
        y=ly-6
    elif diagram=="workflow":
        stages=["1 Req","2 GitImpact","3 Design","4 Gap","5 Risk","6 Strategy","7 Cases","8 AutRec",
                "9 AutGen","10 Exec","11 Proxy","12 Crash","13 RCA","14 Bug","15 Release"]
        gates={8,13,14}; per=5; bw=(W-96-4*8)/per; bh=26; sx=48; sy=y-8
        for i,st in enumerate(stages):
            col=AMBER if i in gates else (TEAL if i==14 else BLUE)
            cx=sx+(i%per)*(bw+8); cy=sy-(i//per)*(bh+10)
            rect(c,cx,cy-bh,bw,bh,col,4)
            c.setFillColor(NAVY if i in gates else WHITE); c.setFont(FB,8.5); c.drawCentredString(cx+bw/2,cy-bh+9,st)
        c.setFillColor(SLATE); c.setFont(FB,9)
        c.drawString(48,sy-3*(bh+10)-4,"Amber = human-approval gate · Execution runs in CI (no AI) · Release recommends; human decides")
        y=sy-3*(bh+10)-24
    # bullets
    for lead,rest in bullets:
        c.setFillColor(TEAL); c.setFont(FB,12); c.drawString(48,y-4,"▸")
        seg=(lead+((" — "+rest) if rest else ""))
        lines=wrap(c,seg,F,12,W-120)
        c.setFillColor(NAVY); c.setFont(FB,12); c.drawString(64,y-4,lead)
        if rest:
            offx=64+c.stringWidth(lead,FB,12)
            c.setFillColor(INK); c.setFont(F,12)
            # print remainder wrapped under
            rem=" — "+rest
            c.drawString(offx,y-4,rem if c.stringWidth(rem,F,12)<(W-120-offx+48) else "")
            if c.stringWidth(rem,F,12)>=(W-120-offx+48):
                yy=y-4
                for ln in wrap(c,rest,F,12,W-140):
                    yy-=15; c.setFillColor(INK); c.setFont(F,12); c.drawString(64,yy,ln)
                y=yy
        y-=20
    # speaker notes block
    nlines=wrap(c,notes,F,9,W-120); nh=11*len(nlines)+22
    rect(c,48,44,W-96,nh,HexColor("#EEF2F6"),6)
    c.setFillColor(SLATE); c.setFont(FB,8); c.drawString(60,44+nh-12,"SPEAKER NOTES")
    yy=44+nh-24; c.setFillColor(INK); c.setFont(F,9)
    for ln in nlines: c.drawString(60,yy,ln); yy-=11
    # footer
    c.setFillColor(MUTE); c.setFont(F,8)
    c.drawString(48,30,"AI-QA-Framework · Executive Briefing"); c.drawRightString(W-48,30,"Confidential")
    c.showPage()

c=canvas.Canvas(OUT,pagesize=landscape(letter))
slide(c,"","","",[],"",cover=True)
S=[
 ("Why we built it","QA does not scale the way delivery demands",
  "QA is slow, inconsistent, non-reusable across projects, and hard to staff at senior level — driving release risk and cost.",
  [("Slow","every project re-invents strategy, cases, reporting"),("Inconsistent","senior judgment scarce and uneven"),
   ("Non-reusable","nothing carries across clients/projects"),("Recurring defects","knowledge evaporates between releases")],
  "Every project re-invents test strategy, cases, and reporting. Senior judgment is scarce and uneven. Knowledge evaporates between releases, so defects recur. Ad-hoc AI tools aren't governed, reusable, or auditable — a liability in enterprise QA. Net effect: release risk and cost.",None,False),
 ("What we built","One reusable AI QA operating system — governed, not improvised",
  "AI acts as a Senior QA Engineer across 15 stages under hard governance; onboarding a client changes only configuration — never the core.",
  [("Evidence-driven","every claim labeled + confidence-rated; never fabricates"),
   ("Human-governed","AI recommends, humans approve; never approves a release"),
   ("Reusable core","identical for every client; only the client folder changes")],
  "Two design commitments make this enterprise-grade: evidence-driven (claims labeled Observed/Evidence/Recommendation/Assumption/Unknown and confidence-rated; never fabricates) and human-governed (AI recommends, humans approve; never approves a release). Reusable: the core is identical for every client.",None,False),
 ("What exists today","Delivered: a complete, specified framework",
  "Fully architected and specified end-to-end — every layer present, proven by a worked example. Honest readiness: 78/100.",
  [("13 Skills","11 agents + Orchestrator + Bootstrap"),("12 templates",""),("9 MCP adapters",""),
   ("22 knowledge categories","RAG"),("6 documentation guides",""),("1 worked example client","")],
  "Real repository artifacts, not aspirations: 13 skills, 12 templates, 9 adapters, a 22-category knowledge base, six documentation guides, and a fictional example client. 8 build phases, 125 files. Readiness is an honest 78/100 from our own architecture review; current-vs-roadmap is on the status slide.",None,False),
 ("Technical architecture","Six layers, one-directional dependencies",
  "Governance constrains all; orchestration sequences agents; agents use knowledge + integrations; execution is deterministic.",
  [], "Governance (CLAUDE.md) → Orchestration → 11 Agents → RAG Knowledge → vendor-independent Integration → Execution tools. Dependencies point downward only — swap a vendor or add an agent without touching the rest. Configuration binds the layers per client without editing them.","arch",False),
 ("The agents","Eleven QA agents + Orchestrator + Bootstrap",
  "Each quality activity is a separate, reusable, governed agent on one identical contract — so they compose into one system.",
  [("11 specialists","Requirement, Git-Impact, Design, Strategy, Cases, Automation, Execution, Proxy, Crash, Bug, Release"),
   ("QA Orchestrator","plans & runs the 15-stage workflow"),("Project Bootstrap","onboards any client in hours, zero framework edits")],
  "Eleven specialist agents cover the lifecycle, plus the Orchestrator that runs them and Bootstrap that onboards clients. Every agent uses the same 17-section contract — purpose, when to use/not, inputs, MCP rules, workflow, guardrails, confidence, extension points — so they behave as one coherent product.",None,False),
 ("Workflow transformation","From ad-hoc testing to a governed 15-stage pipeline",
  "Each stage is owned by an agent, uses the right tool, and produces a traceable artifact. The Orchestrator selects the stages that fit the change.",
  [], "The Orchestrator picks stages that fit the change (typo → short path; feature → full path). Automation is authored once by AI, then run by CI with no AI in the loop — the cost model. Amber stages pause for human approval; release is a recommendation, never an approval.","workflow",False),
 ("Governance & trust","Evidence-driven, human-approved",
  "The AI labels every claim, reports confidence, never fabricates, and never approves a release — humans decide at every outward action.",
  [("Recommend → Gate → Act","writes to Jira/GitHub/tools & live submissions require human approval"),
   ("5 claim classes","Observed · Evidence · Recommendation · Assumption · Unknown"),
   ("Never approves releases","recommends GO/CONDITIONAL/NO-GO with evidence; human signs off")],
  "Safe for high-stakes delivery. Writes and live submissions require human approval. Release readiness is a recommendation with evidence and a sign-off checklist; the human owns the call. Today enforced by design/instructions; automated enforcement is on the v2 roadmap (stated honestly).",None,False),
 ("Compounding advantage","The framework gets smarter every release",
  "A RAG knowledge base with a promotion loop turns recurring or severe defects into permanent, enforced coverage — the same bug never ships twice.",
  [("Promotion loop","Finding → Ingest (approved) → Promote (N≥2/incident) → Regression test → Retrieval-default"),
   ("22 categories","standards seeded; client memory accrues"),("Compounding","QA improves the longer it runs")],
  "22 knowledge categories. Standards seeded; project memory accrues per client. Differentiator = promotion: a defect seen twice, or any incident-class defect, becomes a failure-pattern plus a permanent regression test future runs always check. QA compounds instead of resetting.",None,False),
 ("Vendor independence","Plugs into your stack — no lock-in",
  "Nine integrations via a capability-based adapter layer. Swapping a vendor changes one adapter — never the agents or workflow.",
  [("9 adapters","Jira, GitHub, Figma, Zephyr, Maestro, Playwright, Proxy, Crashlytics, Knowledge Base"),
   ("Capability, not vendor","agents address a capability; the adapter knows the tool"),
   ("Swap = 1 adapter","e.g. Jira↔Linear, Crashlytics↔Sentry — nothing else changes")],
  "Agents call a capability, not a vendor. Your tool choices can change without re-engineering QA — replace one adapter and everything else is unchanged. This protects the investment over time.",None,False),
 ("Reusability","Onboard a client in hours — configuration, not construction",
  "A new project supplies only 8 inputs and connects its tools; everything else is inherited. Proven with the core untouched.",
  [("8 inputs","project info · tech stack · Jira · GitHub · Figma · API docs · business rules · environments"),
   ("Everything else inherited","skills, templates, standards, workflow, governance"),
   ("Proven","'Notely' example = full config, 0 framework files changed")],
  "The 8 inputs, then connect tools. Bootstrap scaffolds, validates, and produces a readiness report before any testing. The 'Notely' example demonstrates a complete configuration with zero changes to the framework — the reusability guarantee made concrete.",None,False),
 ("Business value","Faster, consistent, compounding QA — fully auditable",
  "Standardized senior-level QA everywhere, hours-not-weeks onboarding, compounding defect prevention, tool-independence, and a defensible trail.",
  [("Consistency","one senior-QA standard everywhere"),("Speed","hours-not-weeks onboarding; author-once/run-free"),
   ("Compounding quality","promoted regressions stop repeat defects"),("Vendor freedom","no lock-in"),
   ("Assurance","evidence-traceable; human-owned releases")],
  "Outcomes, not features: Consistency, Speed, Compounding Quality, Vendor Freedom, Assurance. No efficiency percentages are claimed — the framework forbids unevidenced claims and no pilot metrics exist yet. The ask is designed to produce them.",None,False),
 ("Honest status","What's done today vs what's next",
  "Fully specified and demonstrated (78/100). Remaining: complete the config/standards substrate, self-validation, and the executable/enforcement layer.",
  [("Delivered","architecture · governance · 13 skills · 12 templates · 9 adapter specs · knowledge base · docs · example client"),
   ("v1.1 (weeks)","fill referenced config/standards files · automated link+lint validation · resolve prompt layer"),
   ("v2.0","hook-enforced governance · executable engine + live adapters/runners · plug-in agents · scale hardening")],
  "From our own architecture review. Done: the full spec + example. v1.1 in weeks: fill referenced files, add link/lint validation, resolve the prompt layer. v2.0: hook-enforced governance, executable engine with live adapters/runners, first plug-in agents, scale hardening. Shown explicitly so there's no overclaiming.",None,True),
 ("Recommendation","Approve a measured pilot on one live project",
  "Run AI-QA-Framework on one real project to quantify gains, complete v1.1 in parallel, then scale to a standard.",
  [("1 · Pilot","one live project, real metrics"),("2 · Measure","speed, consistency, defect-escape"),
   ("3 · Scale","standard across engagements"),
   ("The ask","endorse as standard-in-waiting · fund the pilot · approve the v1.1 sprint")],
  "Ask: endorse the framework as our QA standard-in-waiting; fund a one-project pilot for real metrics; approve the v1.1 completion sprint (runs in parallel). Low risk — the core is built and governed; the pilot converts a strong design into proven ROI.",None,False),
 ("Appendix","For Q&A / deeper review",
  "Backup detail lives in the repository under docs/ and the skills/templates folders.",
  [("A1","17-section canonical Skill contract"),("A2","9-section Standard Output Contract"),
   ("A3","Governance gate matrix"),("A4","Example client readiness report"),("A5","Technical-debt register TD-1…TD-7")],
  "Backup for questions: the skill contract, the shared output contract, the governance gate matrix, the example client's actual readiness report, and the technical-debt register from our review.",None,False),
]
for tup in S: slide(c,*tup)
c.save()
print("PDF ->",OUT)
