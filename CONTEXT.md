# ACP Project Evidence Chain

This repository provides project-coordination records that preserve ACP identity and decisions as work moves from technical submission to fabrication, delivery and the first installed area. It does not replace project approval, engineering or system-specific instructions.

## Language

**Project Evidence Chain**:
The continuous set of controlled identities, references, decisions and open items carried between ACP project stages.
_Avoid_: Paper trail, approval chain

**Core Record**:
The minimum shared fields that every stage record preserves without rewriting earlier facts.
_Avoid_: Master approval, universal checklist

**Stage Record**:
A dated view of the Core Record plus the observations and decisions relevant to one project stage.
_Avoid_: Certificate, sign-off

**Record Identity**:
The stable identifier that connects successive Stage Records to the same project area or panel group.
_Avoid_: File name, email subject

**Panel Identity**:
The controlled product, panel, batch or pack reference used by the project at a stated stage.
_Avoid_: Generic ACP description

**Finish Reference**:
The controlled colour, pattern, gloss, direction or physical-sample reference used for comparison.
_Avoid_: Appearance note, colour name

**Current Revision**:
The drawing, schedule or submission revision stated as current for a Stage Record.
_Avoid_: Latest drawing

**Stage Status**:
The project's recorded disposition for the stated scope and date, without implying approval of unrelated matters.
_Avoid_: Approved, complete

**Open Item**:
A question, difference or missing reference that has an owner and a dated next action.
_Avoid_: Comment, issue

**Evidence Location**:
The retrievable project location of the controlled source, photograph, document or decision record.
_Avoid_: Inbox, someone's computer

## Relationships

- One **Project Evidence Chain** has exactly one **Record Identity** and one or more **Stage Records**.
- Every **Stage Record** preserves the **Core Record** and adds stage-specific observations.
- A **Panel Identity** may gain a batch or pack reference without losing its earlier submitted reference.
- A **Finish Reference** remains connected to the same **Record Identity** through fabrication, delivery and first-panel review.
- Every unresolved **Open Item** has one responsible role, one next action and one due date where the project process requires it.
- Every **Stage Status** is limited to the scope, **Current Revision** and date written in that Stage Record.

## Example dialogue

> **Project coordinator:** “The first panel looks different from the sample. Do we open a new record?”
> **Domain expert:** “Keep the same **Record Identity**. Add a first-panel **Stage Record**, name the **Panel Identity** and **Finish Reference**, record the comparison conditions, and assign the difference as an **Open Item**. Do not overwrite the earlier submission or fabrication facts.”

## Flagged ambiguities

- “Approval” was used for appearance selection, document review and installation release. Resolved: use **Stage Status** and state the exact scope instead.
- “Batch” was used as both a supplier production reference and a site pack reference. Resolved: both belong to **Panel Identity**, but their source and stage must be named.
- “Latest drawing” can mean a person's newest copy rather than the controlled project revision. Resolved: use **Current Revision** and name its source.
