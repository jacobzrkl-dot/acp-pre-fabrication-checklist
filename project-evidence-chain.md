# ACP project evidence chain

This is the shared record Interface for the repository. It defines the minimum information that should survive when ACP work moves from technical submission to fabrication, delivery, storage and first-panel review.

Each stage checklist is an Adapter at this seam. It may add observations needed for its own stage, but it should preserve the Core Record below and must not rewrite an earlier fact to make a later record appear complete.

## Core Record

| Field ID | Field | Rule |
|---|---|---|
| `record_id` | Record Identity | Assign one stable project identifier and carry it through every Stage Record. |
| `project_area` | Project and work area | Name the elevation, zone, panel group or other controlled scope. |
| `stage` | Project stage | Use the stage that produced the record: submission, fabrication, finish decision, delivery/storage or first-panel review. |
| `current_revision` | Current Revision | Name the drawing, schedule or submission revision relied on at that stage. |
| `panel_identity` | Panel Identity | Preserve the submitted product reference and append batch, pack or panel marks when issued. |
| `finish_reference` | Finish Reference | Carry the controlled finish or physical-sample identity; use `not recorded` when none is available. |
| `stage_status` | Stage Status | State the project's disposition and its scope without implying approval of unrelated matters. |
| `evidence_location` | Evidence Location | Point to the controlled document set, register, photographs or decision record. |

Every Stage Record also carries zero or more Open Items:

| Field ID | Open-item field | Rule |
|---|---|---|
| `open_item` | Question or difference | Describe the missing fact or decision without assigning an unverified cause. |
| `owner` | Responsible role | Use the project role responsible for resolving the item. |
| `due_date` | Due date | Use the project's agreed date or `not assigned`. |
| `next_action` | Next action | State the evidence or decision needed to move the record forward. |

## Invariants

1. Keep the same `record_id` when the same project area or panel group moves to a new stage.
2. Append a new Stage Record; do not overwrite the previous stage's `current_revision`, `stage_status` or evidence.
3. Use `not recorded` when a Core Record value is unavailable. Do not infer a product, finish, batch, revision or decision.
4. A new batch, pack or panel mark extends `panel_identity`; it does not replace the submitted product reference.
5. A photograph supports a record only when its location and subject can be reconstructed.
6. An Open Item remains open until its responsible project role records a decision or evidence location.
7. A Stage Status applies only to the named scope, date and Current Revision.

## Stage Adapters

| Adapter | Receives | Adds | Produces |
|---|---|---|---|
| [Technical-submittal record](technical-submittal-traceability-record.md) | Specification, submission, drawings, evidence list and sample | Submitted identities, applicability questions and review disposition | A controlled reference for fabrication release |
| [Routing and folding checklist](checklist.md) | Released panel identity, drawings and finish direction | Trial-piece, tooling, fold and first-off observations | A repeatable fabrication-stage record |
| [Finish-control record](finish-control-record.md) | Finish decision and physical sample | Comparison conditions, order reference and finish disposition | A finish identity that can survive later stages |
| [Delivery-to-storage checklist](site-handover-checklist.md) | Delivery note, pack identity and prior condition record | Visible observations, storage handoff and unresolved differences | A retrievable site handover record |
| [First-panel review checklist](first-panel-review-checklist.md) | Panel or pack identity, Current Revision and controlled finish reference | Installed location, observations and project decision | A first-installed-area record for the next work area |

## Flat CSV Adapter

[`project-evidence-chain-template.csv`](project-evidence-chain-template.csv) is a portable event-log Adapter for teams that cannot use the Markdown records. Use one row per Stage Record and repeat a row when several Open Items need separate owners or next actions.

The CSV is deliberately a coordination record rather than an approval database. Project-specific documents and responsible professionals remain authoritative.

## Failure modes

- **Broken identity:** a stage cannot name the earlier `record_id` or `panel_identity`. Stop the handoff and locate the controlled reference.
- **Silent revision change:** a later record uses a different drawing without recording the new `current_revision`. Add a new Stage Record and preserve the earlier one.
- **Appearance substituted for evidence:** a visual observation is used to infer product identity or compliance. Separate the observation from the required evidence or decision.
- **Ownerless Open Item:** a difference is recorded without a responsible role or next action. The record is not ready for handoff.
- **Unretrievable evidence:** a source exists only in an inbox, unlabelled image or person's memory. Move or reference it through the project's controlled process.

## Scope

The Project Evidence Chain is a document-control aid. It is not engineering advice, a certificate, a warranty, a test report, a method statement, an inspection certificate or permission to begin work.
