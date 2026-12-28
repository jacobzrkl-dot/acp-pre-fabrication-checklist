# ACP Pre-Fabrication Checklist

[![Validate evidence-chain toolkit](https://github.com/jacobzrkl-dot/acp-pre-fabrication-checklist/actions/workflows/validate-toolkit.yml/badge.svg)](https://github.com/jacobzrkl-dot/acp-pre-fabrication-checklist/actions/workflows/validate-toolkit.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

A practical planning checklist for teams coordinating aluminium composite panel (ACP) routing, folding and installation before a production run.

It is intended to help a buyer, fabricator, installer and façade designer agree on the information that should be confirmed before panels are cut. It is not a substitute for approved engineering, project drawings or the processing manual for a specific panel system.

## Delivery note and drawing disagree

The delivery note for pack PK-03 cites F06, but the project drawing is F07. In this fictional example, the receiving team holds that pack for review and records both revisions. Follow the same panel from submission to first installation in the [four-stage example](worked-example.md).

- [Download the one-page receiving report (PDF)](receiving-discrepancy-example.pdf) to see what the team records and who checks the difference.
- [Open the four-stage log (CSV)](worked-example.csv) to follow the record ID, evidence, owner and next action for each stage.
- [Copy the blank receiving note](receiving-discrepancy-note.md) or [download the blank event log](project-evidence-chain-template.csv) for your own project.

## Quick start

| Project moment | Start with | Record produced |
| --- | --- | --- |
| Product and evidence review | [Technical-submittal traceability record](technical-submittal-traceability-record.md) | Controlled product, evidence and drawing references |
| Before routing and folding | [Pre-fabrication checklist](checklist.md) | Trial-fold and fabrication-release questions |
| Finish selection and ordering | [Finish-control record](finish-control-record.md) | Physical-sample and finish-reference trail |
| Delivery into storage | [Site-handover checklist](site-handover-checklist.md) | Pack identity and visible-condition record |
| Label or document mismatch | [Receiving-discrepancy note](receiving-discrepancy-note.md) | A bounded hold record with owner and next action |
| First installed area | [First-panel review checklist](first-panel-review-checklist.md) | Installed-condition observations before repetition |

Download the [v1.1.0 ZIP archive](https://github.com/jacobzrkl-dot/acp-pre-fabrication-checklist/archive/refs/tags/v1.1.0.zip) or see the [latest release](https://github.com/jacobzrkl-dot/acp-pre-fabrication-checklist/releases/latest) for individual files. The [v1.0.0 archive](https://github.com/jacobzrkl-dot/acp-pre-fabrication-checklist/archive/refs/tags/v1.0.0.zip) is available for earlier project records.

## Start with the Project Evidence Chain

The repository now uses one shared [ACP project evidence chain](project-evidence-chain.md). Assign one Record Identity to the project area or panel group, then carry the same Core Record through the relevant Stage Record Adapters below.

Teams that need a spreadsheet-style event log can copy the [CSV Adapter](project-evidence-chain-template.csv). Each row records one project stage and preserves the controlled revision, panel identity, finish reference, status, evidence location and any Open Item.

Read the [worked hypothetical example](worked-example.md) to see how one Record Identity can continue from technical submission through receiving and first-panel review without overwriting earlier facts.

## Choose a Stage Record Adapter

- Download or copy [`checklist.md`](checklist.md) into the project handover pack.
- Use [`site-handover-checklist.md`](site-handover-checklist.md) when the packs move from delivery inspection into site storage.
- Use [`receiving-discrepancy-note.md`](receiving-discrepancy-note.md) when a pack label and delivery paper disagree; copy its blank record before the affected packs move into the next stage.
- Use [`first-panel-review-checklist.md`](first-panel-review-checklist.md) after the first ACP panel or first small review area is installed.
- Use [`finish-control-record.md`](finish-control-record.md) to keep the approved physical finish sample connected to the order, batch, drawing revision and first installed condition.
- Use [`technical-submittal-traceability-record.md`](technical-submittal-traceability-record.md) to connect the selected panel, physical sample, evidence list, current drawings and fabrication release.
- Use [`fabrication-flow.svg`](fabrication-flow.svg) in a project discussion or training handout.
- Confirm every item against the approved drawing revision and the selected panel system.
- Make and inspect a trial fold from the actual panel batch before releasing production.

Each Adapter remains usable by itself. The shared Interface matters when several teams or project stages need to reconstruct the same evidence later.

## Full explanatory guide

Read the complete guide, including routing/folding checks, fixing coordination, internal ACP specification references and FAQs:

https://www.zjjxacp.com/acp-routing-and-folding-pre-fabrication-checklist/

## Scope

The checklist covers:

1. Panel construction and finish confirmation
2. Fabrication drawing coordination
3. Trial-fold approval
4. Cassette and fixing-detail checks
5. Site handover and first-install inspection

The companion handover checklist covers a later, distinct stage: preserving pack identity and visible-condition records between receiving and site storage. The first-panel module continues the record after the initial installed condition is available. Neither document is a lifting plan, safety procedure, engineering approval or installation certificate.

The finish-control record covers a parallel evidence chain for decorative appearance decisions. Its full explanatory guide is available at:

https://www.zjjxacp.com/acp-panel-finish-approval-checklist-for-project-teams/

The technical-submittal traceability record covers the earlier approval-to-release stage. Its supporting explanation is available at:

https://www.zjjxacp.com/acp-panel-technical-submittal-checklist/

## Contributing

Corrections and practical improvements are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request. Contributions must remain vendor-neutral and must not include confidential project records or promotional links.

See [CHANGELOG.md](CHANGELOG.md) for the stable release history.

## Licence

Except where otherwise noted, this repository is licensed under the [Creative Commons Attribution 4.0 International licence](LICENSE) (`CC-BY-4.0`).

Recommended attribution: **ACP Pre-Fabrication Checklist contributors, version used, repository URL, CC BY 4.0**. Indicate whether you made changes and retain a link to the licence.

The licence permits reuse; it does not turn a record, adaptation or checklist into engineering approval, certification, project acceptance or an endorsement by the contributors.
