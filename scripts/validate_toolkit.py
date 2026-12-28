from __future__ import annotations

import csv
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

CORE_FIELDS = {
    "record_id",
    "project_area",
    "stage",
    "current_revision",
    "panel_identity",
    "finish_reference",
    "stage_status",
    "evidence_location",
    "open_item",
    "owner",
    "due_date",
    "next_action",
}

ADAPTERS = (
    "technical-submittal-traceability-record.md",
    "checklist.md",
    "finish-control-record.md",
    "site-handover-checklist.md",
    "first-panel-review-checklist.md",
)

MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    raise SystemExit(1)


def read(relative_path: str) -> str:
    path = ROOT / relative_path
    if not path.is_file():
        fail(f"missing required file: {relative_path}")
    return path.read_text(encoding="utf-8")


def validate_core_interface() -> None:
    core = read("project-evidence-chain.md")
    missing = sorted(field for field in CORE_FIELDS if f"`{field}`" not in core)
    if missing:
        fail("core Interface is missing field IDs: " + ", ".join(missing))


def validate_adapters() -> None:
    for adapter in ADAPTERS:
        content = read(adapter)
        if "## Evidence-chain handoff" not in content:
            fail(f"{adapter} is missing its Evidence-chain handoff section")
        if "(project-evidence-chain.md)" not in content:
            fail(f"{adapter} does not link to the core Interface")
        if "**Receives:**" not in content or "**Preserves:**" not in content or "**Produces:**" not in content:
            fail(f"{adapter} does not declare the Adapter handoff")


def validate_csv_adapter() -> None:
    csv_path = ROOT / "project-evidence-chain-template.csv"
    if not csv_path.is_file():
        fail("missing CSV Adapter")
    with csv_path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        header = next(reader, [])
    missing = sorted(CORE_FIELDS - set(header))
    if missing:
        fail("CSV Adapter is missing fields: " + ", ".join(missing))

    with (ROOT / "worked-example.csv").open(encoding="utf-8-sig", newline="") as handle:
        example = csv.DictReader(handle)
        if example.fieldnames != header:
            fail("worked example must use the blank log's column order")
        stages = list(example)
    if len(stages) != 4 or any(None in row or not all(row.values()) for row in stages):
        fail("worked example must contain four complete stage records")
    if any(row["record_id"] != "EXAMPLE-ACP-EAST-01" for row in stages):
        fail("worked example must keep the same fictional record ID")
    if any("P-01" not in row["panel_identity"] or row["finish_reference"] != "S-02" for row in stages):
        fail("worked example must retain the submitted panel and sample references")
    receiving = stages[2]
    if receiving["stage"] != "Receiving discrepancy" or "held" not in receiving["stage_status"]:
        fail("worked example must preserve the receiving hold")
    if not all(revision in receiving["current_revision"] for revision in ("F06", "F07")):
        fail("receiving record must preserve both drawing revisions")
    if any("PK-03" not in row["panel_identity"] for row in stages[2:]):
        fail("worked example must carry the affected pack through the first-area review")


def validate_readme() -> None:
    readme = read("README.md")
    required_links = (
        "(project-evidence-chain.md)",
        "(project-evidence-chain-template.csv)",
        "(worked-example.md)",
        "(worked-example.csv)",
        "(receiving-discrepancy-example.pdf)",
        "(CONTRIBUTING.md)",
        "(CHANGELOG.md)",
        "(LICENSE)",
    )
    for link in required_links:
        if link not in readme:
            fail(f"README is missing the toolkit entry {link}")

    required_release_markers = (
        "v1.1.0.zip",
        "releases/latest",
        "CC-BY-4.0",
    )
    missing_markers = [text for text in required_release_markers if text not in readme]
    if missing_markers:
        fail("README is missing release or licence markers: " + ", ".join(missing_markers))


def validate_license() -> None:
    license_text = read("LICENSE")
    required_text = (
        "Attribution 4.0 International",
        "Creative Commons Attribution 4.0 International Public License",
        "Section 3 -- License Conditions.",
    )
    missing = [text for text in required_text if text not in license_text]
    if missing:
        fail("LICENSE is missing CC BY 4.0 legal text: " + ", ".join(missing))


def validate_worked_example() -> None:
    report = ROOT / "receiving-discrepancy-example.pdf"
    if not report.is_file() or not report.read_bytes().startswith(b"%PDF-"):
        fail("missing or invalid receiving report PDF")
    example = read("worked-example.md")
    required_boundaries = (
        "This is a fictional training example",
        "not a real customer",
        "not engineering approval",
    )
    missing = [text for text in required_boundaries if text not in example]
    if missing:
        fail("worked example is missing boundaries: " + ", ".join(missing))


def validate_relative_markdown_links() -> None:
    for markdown_path in ROOT.glob("*.md"):
        content = markdown_path.read_text(encoding="utf-8")
        for target in MARKDOWN_LINK.findall(content):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            relative_target = target.split("#", 1)[0]
            if not relative_target:
                continue
            resolved = (markdown_path.parent / relative_target).resolve()
            if not resolved.is_file():
                fail(f"{markdown_path.name} links to missing file: {target}")


def main() -> int:
    validate_core_interface()
    validate_adapters()
    validate_csv_adapter()
    validate_readme()
    validate_license()
    validate_worked_example()
    validate_relative_markdown_links()
    print(f"OK: validated {len(ADAPTERS)} Stage Record Adapters and the CSV Adapter")
    return 0


if __name__ == "__main__":
    sys.exit(main())
