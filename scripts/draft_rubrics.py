"""Draft rubrics for Winter 2027 (TECHIN 542), written from the assignment instructions.

The Winter 2027 Canvas course has no rubrics attached to Gates 7-11 or the presentations, so these are used
instead. They override anything attached in Canvas and follow the Launch II format: four performance levels per
criterion, each level a ";"-separated list, and criterion points that add up to the assignment's points.
Replace an entry (or delete it to fall back to the Canvas rubric) once the final rubric is published.
"""

LABELS = ("Exceeds expectations", "Meets expectations", "Approaching expectations", "Missed expectations")

# Points per level (exceeds, meets, approaching, missed), reused across gates.
P2 = (2.0, 1.5, 1.0, 0.0)
P3 = (3.0, 2.0, 1.0, 0.0)
P4 = (4.0, 3.0, 2.0, 0.0)
P5 = (5.0, 4.0, 2.0, 0.0)
P6 = (6.0, 5.0, 3.0, 0.0)
P8 = (8.0, 7.0, 4.0, 0.0)
P10 = (10.0, 8.0, 6.0, 0.0)
P10_PRESENTATION = (10.0, 8.0, 5.0, 0.0)
P12 = (12.0, 10.0, 6.0, 0.0)
P15 = (15.0, 12.0, 8.0, 0.0)


def criterion(name: str, points: tuple[float, ...], *texts: str) -> dict:
    return {
        "name": name,
        "points": points[0],
        "description": "",
        "levels": [{"label": label, "points": p, "text": t} for label, p, t in zip(LABELS, points, texts)],
    }


# Same "Cycle DRI Ownership & Evidence Log" slide closes every gate.
DRI_LOG = criterion(
    "DRI Ownership & Evidence Log", P3,
    "Every deliverable links to an artifact that independently verifies the owner's work; Next-cycle priorities are "
    "concrete and sequenced against the team's critical path; Shared work on hard boundaries is split into distinct, "
    "verifiable pieces",
    "Every team member is a named DRI for a distinct deliverable; Each outcome is marked Done / Partial / Blocked with "
    "a one-line note; Each row links a verifiable artifact (PR, CAD revision, Figma history, log, or clip); Each row "
    "names a concrete next-cycle deliverable",
    "Table is present but some deliverables are vague or shared without clear owners; Some artifact links are missing "
    "or do not verify the claimed work",
    "DRI table is missing or incomplete; Contributions cannot be verified; Next-cycle priorities are absent",
)

GATE_7 = [
    criterion(
        "System & Interface Map", P6,
        "Subsystem breakdown is minimal and clearly chosen to de-risk the project; Interfaces are specific enough to "
        "build against (schemas, packet formats, physical handoffs); Map could be used directly to onboard a new "
        "engineer",
        "One clear architecture diagram breaks the product into subsystems; Key inputs, outputs, and preliminary "
        "interfaces between subsystems are labeled; An architectural lead is named for each subsystem",
        "Subsystems are identified but boundaries or interfaces are vague; Leads are missing for some subsystems",
        "Architecture diagram is missing, unclear, or aspirational; Interfaces and ownership are not defined",
    ),
    criterion(
        "First Working Proof", P12,
        "Proof tests the riskiest assumption in the project and produces a clear go / no-go signal; Evidence reveals "
        "non-obvious constraints or behaviors that change the plan; New work is clearly separated from prior-quarter "
        "prototypes",
        "A thin end-to-end walking skeleton or targeted high-risk spikes show real product behavior, not library setup "
        "or \"Hello World\"; The assumption being tested is stated; Observable output or data proves it works; Team "
        "demo video (≤ 2 min) shows the working proof in action",
        "Proof works but tests a low-risk or loosely stated assumption; Evidence of real behavior is partial or hard to "
        "interpret; Newly built work is hard to separate from prior work",
        "No real working proof is shown; Work is setup, tutorial-level, or untested; Demo video is missing",
    ),
    criterion(
        "Technical & Integration Risks", P4,
        "Risks are prioritized and tied to evidence from the working proof; Each risk has a credible mitigation or "
        "test planned for Gate 8",
        "Top 2–3 technical or integration risks are identified; Risks are specific to this system's subsystems and "
        "interfaces",
        "Risks are listed but generic or not tied to the architecture",
        "Risks are missing or ignored",
    ),
    DRI_LOG,
]

GATE_8 = [
    criterion(
        "Interface Contract & Live Integration Test", P10,
        "Tests probe edge cases, latency, or physical limits beyond the happy path; Evidence is well instrumented and "
        "easy to interpret; Results reshape the interface contract or the integration plan",
        "The 1–2 riskiest subsystem interfaces are identified with their contract (payload or signal format, protocol, "
        "latency or physical constraints, any stubbed module); At least three integration test cases list inputs, "
        "expected cross-boundary behavior, pass/fail criteria, and actual results; Live demo clip (≤ 2 min) shows real "
        "subsystems exchanging signals or data, not both sides mocked",
        "Integration is attempted but the boundary chosen is low risk or the contract is loosely defined; Fewer than "
        "three test cases, or pass/fail criteria are unclear; Demo relies heavily on mocks",
        "No real cross-boundary integration is shown; Tests are missing, trivial, or both sides are mocked; Demo clip is "
        "missing",
    ),
    criterion(
        "Integration Bug Log", P4,
        "Debugging is systematic and reveals deeper architectural or interface flaws; Lessons are generalized to "
        "upcoming integrations",
        "Top integration issues are listed in a compact table; Root-cause hypotheses are reasonable and evidence based; "
        "Fixes or open risks are stated; A DRI is named for each issue",
        "Issues are listed but weakly analyzed; Root causes or owners are vague",
        "Integration issues are not reported or are glossed over",
    ),
    criterion(
        "Early User Validation", P6,
        "Testing targets the user-facing assumption where comprehension or trust matters most; Findings are surprising "
        "or decisive and clearly change design or technical choices; Analysis is rigorous for the sample size",
        "Scope and protocol are summarized: interaction tested, hypotheses, participant count, and method; Tests use "
        "real participants; Top 3 findings are backed by evidence and analysis; Design or technical implications are "
        "explained and justified; Every team member leads some tests or analysis",
        "Testing is done but the protocol is thin or participants are not representative; Findings are listed but "
        "weakly supported or not connected to decisions",
        "No user validation was done, or findings are anecdotal or unsupported",
    ),
    criterion(
        "Critical Path to Alpha", P2,
        "Blockers are sequenced with dependencies and lead times; Plan shows clear judgment about what to cut or stub "
        "for Alpha",
        "Top 3 blockers to a complete end-to-end Alpha flow are listed (technical, hardware lead time, or UX); Each has "
        "a named DRI and a target fix date",
        "Blockers are listed but vague, or DRIs and dates are missing",
        "No critical path to Alpha is given",
    ),
    DRI_LOG,
]

GATE_9 = [
    criterion(
        "End-to-End Alpha Demo", P12,
        "The Alpha flow is robust enough to run more than once on camera; Demo exposes real limits honestly and shows "
        "the team understands why they occur",
        "Video (≤ 3 min) shows one complete primary flow from start to finish through real, integrated components (for "
        "example user action → processing → response, or sensor → logic → actuator); Every manual or stubbed step is "
        "clearly labeled",
        "Flow is shown but parts are disconnected, heavily stubbed, or not clearly labeled; Demo covers only part of the "
        "primary use case",
        "No end-to-end flow is shown; Components run only in isolation; Demo video is missing",
    ),
    criterion(
        "Reality-Check Architecture Overlay", P4,
        "Overlay is precise enough to plan the remaining work from; Differences from the Gate 7 architecture are "
        "explained",
        "The Gate 7 architecture diagram is reused and color-coded by what is true today: Implemented & Integrated, "
        "Implemented Standalone, or Stubbed / Out of Scope for Alpha; The start-to-end Alpha path is labeled",
        "Overlay is present but reflects intention more than reality, or the Alpha path is unclear",
        "Overlay is missing or does not match the demonstrated system",
    ),
    criterion(
        "E2E Bottlenecks", P3,
        "Bottlenecks are measured, not just observed, and prioritized by their impact on the demo and on field "
        "validation",
        "Key issues that surfaced once components ran together are listed (for example latency, state mismatch, "
        "calibration drift, UX friction); Each has a DRI",
        "Issues are listed but generic or without owners",
        "Bottlenecks are not identified",
    ),
    criterion(
        "Week 7 Validation Schedule", P3,
        "Sessions cover a deliberate mix of users and stakeholders matched to the riskiest open questions",
        "At least 2–3 external user or stakeholder sessions are already booked for Week 7; Each lists the date, "
        "participant profile, and the team member leading it",
        "Sessions are planned but not confirmed, or details are missing",
        "No validation sessions are scheduled",
    ),
    DRI_LOG,
]

GATE_10 = [
    criterion(
        "Repeatability Testing", P6,
        "Test protocol is reproducible by someone outside the team; Metrics are compared against targets; Results "
        "reveal performance limits or trends",
        "2–3 realistic end-to-end scenarios are run multiple consecutive times across varied inputs or conditions; "
        "Runs passed / total and key metrics (latency, accuracy, error rate, etc.) are reported; A clip (≤ 2 min) shows "
        "consecutive runs or logged execution; Test protocol is clear",
        "Testing is limited to few runs or a single condition; Metrics or protocol are incomplete",
        "No repeatability testing; Claims are not supported by logged runs",
    ),
    criterion(
        "Failure-Mode Analysis", P3,
        "Stress conditions are chosen deliberately to find the system's breaking points; Failures are traced to root "
        "causes",
        "Failure-mode table records where the system degrades or breaks under bad, missing, or stress inputs, with "
        "observed behavior, evidence (log or metric), severity, and DRI",
        "Some failure modes are listed but evidence or severity is missing; Only happy-path inputs were tried",
        "Failure modes are not explored",
    ),
    criterion(
        "Field & Stakeholder Sessions", P5,
        "Participants closely match the target users or deciders; Sessions are run in realistic settings that test the "
        "system as it would really be used",
        "The system is tested with real users or stakeholders outside the classroom; Profile, count, and setting are "
        "reported; Each team member's role is shown with labeled photos or a brief clip (≤ 2 min)",
        "Sessions are few, convenience samples, or roles are unclear",
        "No external validation sessions were held",
    ),
    criterion(
        "Observed Field Gaps", P5,
        "Gaps reveal non-obvious or systemic issues; Evidence clearly links each gap to risk or value for launch",
        "Top 4–6 real-world gaps are backed by quotes, task errors, or telemetry; Each is tagged Critical / Medium / "
        "Minor and notes who observed or documented it",
        "Gaps are listed but weakly supported or not prioritized",
        "Gaps are vague, generic, or not grounded in evidence",
    ),
    criterion(
        "Shortlist for Beta Feature Freeze", P3,
        "Prioritization shows clear trade-offs under time and scope; Shortlist is realistic for the time left before "
        "Beta",
        "Lab and field findings are combined into one prioritized shortlist of the top 3–5 fixes to implement before "
        "Beta",
        "Shortlist is present but not prioritized or not tied to findings",
        "No shortlist, or fixes are unrelated to the evidence",
    ),
    DRI_LOG,
]

GATE_11 = [
    criterion(
        "Iteration Decision Matrix & Before → After Proof", P10,
        "Decisions show strong trade-off reasoning; Accepted issues are well argued, not avoided; Improvements are "
        "measured and side effects or regressions are checked",
        "Top Gate 10 lab and field findings are consolidated into one decision table (Fix / Mitigate / Accept, change "
        "or rationale, DRI); At least 3 meaningful fixes are implemented with verifiable artifacts; Before → after "
        "comparisons (metrics, logs, revisions, or clips) show each improvement",
        "Decisions are listed but weakly justified; Fewer than 3 fixes, or before → after evidence is thin",
        "Matrix is missing; No fixes are implemented, or everything is deferred",
    ),
    criterion(
        "Frozen Beta Demo Rehearsal", P8,
        "Workflow runs smoothly and confidently; Narration makes the system's value clear to an outside audience; "
        "Baseline numbers are measured against targets",
        "Narrated video (2–3 min) runs the frozen core end-to-end workflow at least 2 consecutive times cleanly from "
        "start to finish; A Final Performance Baseline box reports key measured numbers ready for the poster, slides, "
        "and video; No unrelated new features or cosmetic-only changes",
        "Workflow runs once, or runs with failures or restarts; Baseline numbers are incomplete",
        "No rehearsal recording, or the core workflow does not run end to end",
    ),
    criterion(
        "Demo-Day Fallback Playbook", P4,
        "Fallbacks have been rehearsed and timed; Team clearly decided what to cut to protect the core demo",
        "Top 3–4 demo-day failure modes list detection or system handling, a live fallback or recovery step, and who "
        "verified it; Go / No-Go scope states what is demoed live, what is cut or shown by backup clip, and setup and "
        "reset time",
        "Failure modes are listed but fallbacks are untested or vague; Scope is unclear",
        "No fallback plan or feature-freeze scope",
    ),
    DRI_LOG,
]

MID_QUARTER = [
    criterion(
        "System Architecture & Interfaces", P10_PRESENTATION,
        "Architecture shows strong systems thinking; Hidden dependencies or risks are explicitly identified; "
        "Architecture reflects learning from early builds",
        "Clear system overview reflecting the current build (subsystems, key interfaces, and leads); Inputs, outputs, "
        "and dependencies are identified; Draws directly on Gate 7–8 work",
        "Subsystems are identified but lack clarity or completeness; Interfaces or ownership are weakly defined",
        "Architecture is missing, unclear, or aspirational; Interfaces and ownership are not defined",
    ),
    criterion(
        "Early Working Proof & User Validation", P10_PRESENTATION,
        "Working proof and user insights validate or invalidate key assumptions; Evidence reveals non-obvious "
        "constraints that changed the plan",
        "Walking skeleton or high-risk spikes are demonstrated live where possible, with stubbed parts explained; "
        "Early user-validation insights are presented with evidence",
        "Working proof is minimally functional or weakly justified; User insights are anecdotal",
        "No real working proof is demonstrated; No user validation is presented",
    ),
    criterion(
        "Critical Interface Integration", P10_PRESENTATION,
        "Integration reveals important failures or constraints; Team demonstrates strong understanding of interface "
        "contracts; Evidence directly informs next steps",
        "Real data, signals, or events flow across the critical interface; Integration test results show expected "
        "versus actual behavior; Concrete evidence is shown (logs, traces, demos)",
        "Integration is shallow or largely mocked; Testing is limited or evidence is poorly interpreted",
        "No integration is attempted; Subsystems remain isolated; Claims are unsupported by evidence",
    ),
    criterion(
        "Risks & Path to Alpha", P10_PRESENTATION,
        "Risks are clearly prioritized and justified; Plan shows strong prioritization and realistic sequencing toward "
        "the Gate 9 Alpha system",
        "Key technical, integration, and usability risks are identified and tied to evidence; Path to the Gate 9 Alpha "
        "system names blockers and DRIs",
        "Risks are identified but poorly prioritized; Plan lacks specificity or realism",
        "Risks are ignored or minimized; No clear path to Alpha",
    ),
    criterion(
        "Individual Ownership & Communication", P10_PRESENTATION,
        "Students confidently answer questions beyond their own work; Presentation feels like a real industry review; "
        "Poster and demo are clear and professional",
        "All students participate in person and verbally; Each student explains the whole system and defends the "
        "artifacts they owned; Presentation and demo fit in 7 minutes with time for Q&A; Poster is presented; No "
        "reading from a script",
        "All students speak, but understanding varies; Some reliance on teammates to answer questions; Reading or "
        "overrunning time detracts from clarity",
        "Presentation is disorganized, scripted, or over time; One or more students do not meaningfully participate; "
        "Individuals cannot explain their role",
    ),
]

FINAL = [
    criterion(
        "Problem, User & Value", P15,
        "Story is compelling and evidence based; The value of the product is obvious to an outside audience",
        "Problem, target user, and value proposition are clear and grounded in research and validation evidence; The "
        "product's evolution across both quarters is explained",
        "Problem and user are stated but loosely supported by evidence",
        "Problem, user, or value is unclear or unsupported",
    ),
    criterion(
        "Built System & Technical Execution", P15,
        "System is stable and polished; Architecture and engineering decisions are explained with clear trade-offs",
        "The built system and its architecture are presented clearly; The core end-to-end workflow is shown working; "
        "Key engineering decisions are explained",
        "System is shown but incomplete or unstable; Architecture or decisions are explained superficially",
        "No working system is shown, or the team cannot explain how it works",
    ),
    criterion(
        "Testing & Validation Evidence", P15,
        "Evidence is rigorous and quantified against targets; Validation clearly shaped the final system",
        "System has been tested under realistic conditions; Performance results and field or stakeholder validation "
        "findings are reported with evidence",
        "Testing is limited or evidence is partial",
        "Testing and validation evidence are missing",
    ),
    criterion(
        "Strengths, Limits & Iteration", P15,
        "Limits and failure modes are analyzed candidly; Team shows strong judgment about what was fixed, mitigated, "
        "or accepted",
        "Strengths and limits of the system are explained honestly; Changes made from evidence are shown",
        "Limits are acknowledged only partly or vaguely",
        "Limits are ignored or overstated claims are made",
    ),
    criterion(
        "Launch Readiness & Next Steps", P15,
        "Next steps are concrete, prioritized, and credible for a sponsor to act on",
        "Readiness for handoff to the sponsor is assessed; Clear next steps for the next six months are proposed",
        "Next steps are generic or not tied to the current state of the system",
        "No next steps or launch plan are presented",
    ),
    criterion(
        "Professional Delivery & Q&A", P15,
        "Presentation feels like a real industry review; Students answer questions beyond their own area with "
        "confidence and depth",
        "All team members present in person and can explain the whole project; Presentation uses no more than 10 "
        "minutes and follows the course slide template; Questions are handled thoughtfully; Professional dress; No "
        "reading from a script",
        "Delivery is uneven; Some reliance on teammates or reading; Time is not well managed",
        "Presentation is disorganized, scripted, or over time; One or more students do not meaningfully participate",
    ),
]

# Keys match import_canvas.py: "gate N" or "<course> <lowercase title>".
DRAFT_RUBRICS = {
    "gate 7": GATE_7,
    "gate 8": GATE_8,
    "gate 9": GATE_9,
    "gate 10": GATE_10,
    "gate 11": GATE_11,
    "TECHIN 542 mid-quarter presentation": MID_QUARTER,
    "TECHIN 542 final presentation": FINAL,
}
