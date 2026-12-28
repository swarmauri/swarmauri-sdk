"""Generate one SDK report from a pinned local checkout of BlastImpact."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

RELEASE = "v0.1.0a1"
ENGINE = "d2aa9abc123e2f974dd2a8136b081942e219babd"
ROOT = Path(__file__).resolve().parents[2]


def summary(report):
    """Render counts and revision identifiers for the public job summary."""
    paths = [r for rows in report.get("external_paths", {}).values() for r in rows]
    metadata = "enabled" if report.get("external_environment") else "off"
    lines = [
        "## BlastImpact · advisory only",
        "",
        "Required checks and package selection are unchanged.",
        "",
        f"BlastImpact `{RELEASE}` (`{ENGINE[:12]}`).",
        "",
        f"Compared `{report['base'][:12]}` to `{report['head'][:12]}`.",
        "",
        "| Measure | Count |",
        "|---|---:|",
        f"| Direct packages | {len(report['direct'])} |",
        f"| Additional packages with symbol evidence | {len(report['additional']) - len(report['module_only'])} |",
        f"| Additional packages with module evidence only | {len(report['module_only'])} |",
        f"| Additional packages reached without class widening | {len(set(report['additional']).intersection(report.get('precise_symbols', [])))} |",
        f"| Additional packages with specific attribute paths | {len(set(report['additional']).intersection(report.get('attribute_paths', [])))} |",
        f"| Additional packages with possible attribute access | {len(set(report['additional']).intersection(report.get('possible_attributes', [])))} |",
        f"| Additional packages with broad class context | {len(set(report['additional']).intersection(report.get('class_context', [])))} |",
        f"| Documentation-only initializer paths | {len(report.get('documentation_only', []))} |",
        f"| Static candidates | {len(report['static_candidates'])} |",
        f"| Priority packages | {len(report.get('priority_packages', report['packages']))} |",
        f"| Lower-priority module paths | {len(report.get('lower_priority', {}))} |",
        f"| Scoped import exclusions | {len(report.get('scoped_only', []))} |",
        f"| Initializer-only paths | {len(report.get('initializer_only', []))} |",
        f"| Fallback roots | {len(report.get('fallback_roots', []))} |",
        f"| Package paths excluded by module tracing | {len(report.get('fallback_pruned', []))} |",
        f"| Total including fallback | {len(report['packages'])} |",
        f"| Review suggestions outside static evidence | {len(report.get('review_candidates', {}))} |",
        f"| New cross-package import references | {len(report.get('new_imports', []))} |",
        f"| Packages with changed local dependency declarations | {len(report.get('declared_dependency_changes', {}))} |",
        f"| Changed entry point groups | {len(report.get('changed_entry_point_groups', []))} |",
        f"| Narrowed manifest inputs | {len(report.get('manifest_decisions', {}))} |",
        f"| External metadata | {metadata} |",
        f"| Independent external paths | {sum(r['status'] == 'independent' for r in paths)} |",
        f"| Exposed or uncertain external paths | {sum(r['status'] != 'independent' for r in paths)} |",
        f"| Shared inputs | {len(report['shared_inputs'])} |",
        f"| Unmodeled files | {len(report['unmodeled_files'])} |",
        f"| Scan warnings | {sum(map(len, report['warnings'].values()))} |",
        "",
        "Review suggestions never expand test selection and may overlap fallback. Use the local JSON option to inspect evidence paths, warnings and fallback packages. Dynamic dependencies can be missed.",
    ]
    return "\n".join(lines) + "\n"


def main():
    """Run the trusted analyzer against committed SDK trees."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path, required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--json", type=Path, help="Optional local evidence file")
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--external-site", type=Path, action="append", default=[])
    args = parser.parse_args()
    rev = subprocess.check_output(
        ["git", "-C", str(args.engine), "rev-parse", "HEAD"], text=True
    ).strip()
    if rev != ENGINE:
        raise SystemExit("BlastImpact revision mismatch")
    sys.path.insert(0, str(args.engine.resolve() / "packages" / "blastimpact"))
    from blastimpact import BlastImpact

    report = BlastImpact(ROOT, external_sites=args.external_site).impact(
        args.base, args.head
    )
    report["engine_release"] = RELEASE
    report["engine_commit"] = rev
    if args.json is not None:
        args.json.write_text(
            json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf8"
        )
    with args.summary.open("a", encoding="utf8") as f:
        f.write(summary(report))


if __name__ == "__main__":
    main()
