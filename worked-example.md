# Worked Example (Hypothetical): One Record Identity Across Four Stages

This is a fictional training example, not a real customer, project, order, inspection or accepted installation. It shows how the same **Record Identity** can preserve earlier facts while each project stage adds its own observations and open items.

[Open the four-stage CSV](worked-example.csv) or [print the one-page receiving report](receiving-discrepancy-example.pdf). The CSV uses the same columns as the blank log. The example gives due dates for the open items but no dates for the stage events, so each `stage_date` reads `not recorded`.

The example does not approve a panel system, fixing design, substrate, fire performance, weatherproofing or code compliance. Replace every example value with controlled project information and the responsible team's decision.

## Core Record

| Field | Hypothetical value |
| --- | --- |
| Record Identity | EXAMPLE-ACP-EAST-01 |
| Project area | Fictional east elevation, review area E-01 |
| Panel Identity | Submitted panel reference P-01; production batch not yet assigned |
| Finish Reference | Physical sample S-02 |
| Evidence Location | Example project CDE / Envelope / EXAMPLE-ACP-EAST-01 |

## Stage 1 — Technical submission

| Field | Hypothetical value |
| --- | --- |
| Current Revision | Submittal schedule A03 |
| Stage Status | Product and evidence references recorded for review |
| Evidence Location | CDE / Submittals / A03 |
| Open Item | Confirm which fabrication drawing will carry the approved finish direction |
| Owner | Design coordination role |
| Due Date | Example only: 2027-01-12 |
| Next Action | Issue the controlled fabrication reference or return a dated comment |

**What carries forward:** Record Identity, submitted Panel Identity, Finish Reference and the A03 evidence location.

## Stage 2 — Pre-fabrication review

| Field | Hypothetical value |
| --- | --- |
| Current Revision | Fabrication drawing F07 |
| Stage Status | Trial-fold information recorded; full production not released by this record |
| Evidence Location | CDE / Fabrication / F07 / Trial fold TF-01 |
| Open Item | Confirm that the finish direction shown on F07 matches sample S-02 and the panel schedule |
| Owner | Fabrication coordination role |
| Due Date | Example only: 2027-01-15 |
| Next Action | Compare F07, the controlled sample and the trial fold before production release |

**What carries forward:** the earlier A03 submittal remains part of the evidence chain. F07 does not erase it.

## Stage 3 — Receiving discrepancy

The delivery note refers to drawing revision F06 while the project record identifies F07 as current.

The [receiving report](receiving-discrepancy-example.pdf) shows the evidence to retain, who checks the discrepancy and how to record the decision. Use the [blank receiving note](receiving-discrepancy-note.md) to capture a different case.

| Field | Hypothetical value |
| --- | --- |
| Current Revision | F07 in the controlled project record; F06 printed on the delivery note |
| Panel Identity | Submitted panel P-01; pack PK-03. The example does not specify a supplier batch ID. |
| Stage Status | Affected pack held for document comparison |
| Evidence Location | CDE / Receiving / PK-03 / photographs and delivery note |
| Open Item | Establish whether the printed F06 reference is a document error or indicates different fabrication information |
| Owner | Site receiving and document-control roles |
| Due Date | Example only: 2027-02-03 |
| Next Action | Compare the pack label, purchase record, released drawing and supplier response before movement or use |

**Boundary:** this record identifies a mismatch. It does not decide that the delivered panels comply or fail.

## Stage 4 — First installed area

| Field | Hypothetical value |
| --- | --- |
| Current Revision | F07 |
| Panel Identity | Submitted panel P-01; pack PK-03 after the discrepancy was resolved through the project process |
| Finish Reference | Physical sample S-02 |
| Stage Status | First-area observations recorded for the responsible team |
| Evidence Location | CDE / Installation / E-01 / dated photographs |
| Open Item | Review the recorded joint alignment and finish appearance under the project's stated observation conditions |
| Owner | Site coordination and design-review roles |
| Due Date | Example only: 2027-02-10 |
| Next Action | Record the responsible team's bounded disposition before repeating the same installation condition |

**Boundary:** a first-panel record supports coordination. It is not engineering approval, an installation certificate or proof for unrelated project areas.

## What this example demonstrates

1. One Record Identity continues through every stage.
2. A new revision or batch reference is added without deleting the earlier source.
3. Every Open Item has a role, due date and next action.
4. Stage Status is limited to the stated scope and date.
5. Photographs remain traceable to a panel or pack identity and an Evidence Location.

Copy the blank [CSV Adapter](project-evidence-chain-template.csv) to build the same sequence for a real project using controlled information.
