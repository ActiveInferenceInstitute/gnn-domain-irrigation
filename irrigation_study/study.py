"""Reproducible exploratory pilot for Study 13 (irrigation commons)."""

from __future__ import annotations

import argparse
import hashlib
import json
import statistics
import tempfile
from collections import defaultdict
from pathlib import Path
from typing import Any

from .core import (
    ADVANTAGE_CLAIM,
    BASE_LOSS,
    DAYS,
    MAINTENANCE_LOSS_REDUCTION,
    MIN_LOSS,
    NEED_DOWNSTREAM,
    NEED_UPSTREAM,
    POLICIES,
    SCENARIOS,
    SEASONS,
    run_season,
)

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE_DIR = ROOT / "evidence"


def json_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(json_bytes(value))


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def collect_protocol() -> dict[str, Any]:
    return {
        "schema": "irrigation-pilot-protocol/v1",
        "study": "GNN Research Study 13: Irrigation commons and water rights",
        "date": "2026-12-22",
        "release_boundary": "Local exploratory synthetic canal pilot only. No remote writes, publication, merge or deposit. No real watershed calibration claim.",
        "synthetic_input": {
            "seasons": list(SEASONS),
            "days_per_season": DAYS,
            "seed_note": "deterministic seeds in SEASONS; inflow = mean + 2*sin(2*pi*day/60) + seeded normal noise, floor 1.0",
            "needs": {"upstream": NEED_UPSTREAM, "downstream": NEED_DOWNSTREAM},
            "base_conveyance_loss": BASE_LOSS,
            "maintenance_loss_reduction_each": MAINTENANCE_LOSS_REDUCTION,
            "minimum_loss": MIN_LOSS,
            "upstream_advantage_claim_bonus": ADVANTAGE_CLAIM,
            "scenarios": list(SCENARIOS),
            "policies": list(POLICIES),
        },
        "policy_definitions": {
            "self_interested": "upstream withdraws min(inflow, need_upstream + advantage_bonus*advantage); downstream takes min(available, need_downstream); no maintenance",
            "equal_shares": "upstream withdraws min(inflow, need_upstream, 0.5*inflow); both users contribute maintenance every day",
            "conditional_cooperation": "upstream restrains to fair share when noisy downstream-shortage signal is 1 else takes need_upstream; both contribute maintenance on day 0 and after a previous fair day (withdrawal <= 0.5*inflow+0.25 and downstream shortfall <=0.5)",
        },
        "accounting": "inflow = upstream withdrawal + conveyance loss + downstream available; downstream available = withdrawal + unused spill; conveyance loss = (inflow-upstream withdrawal) * effective loss rate",
        "gate_checks": "water balance closes every day; downstream shortfall in known drought stress case is lower under equal shares than self-interested policy",
        "limitations": [
            "Synthetic two-user canal; not calibrated to a real watershed.",
            "Preferences and maintenance effects are modeled, not estimated from field data.",
            "Three synthetic seasons and four reporting-accuracy/advantage scenarios only.",
        ],
    }


def run_all() -> list[dict[str, Any]]:
    rows = []
    for scenario in SCENARIOS:
        for season in SEASONS:
            for policy in POLICIES:
                result = run_season(season, scenario, policy)
                rows.append(
                    {
                        "scenario": scenario["label"],
                        "upstream_advantage": scenario["upstream_advantage"],
                        "report_accuracy": scenario["report_accuracy"],
                        "season": season["label"],
                        "policy": policy,
                        **result.metrics,
                    }
                )
    return rows


def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:
    by_scenario: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        by_scenario[row["scenario"]].append(row)
    scenarios: dict[str, Any] = {}
    for scenario in SCENARIOS:
        label = scenario["label"]
        data = by_scenario[label]
        policies: dict[str, Any] = {}
        lookup = {}
        for policy in POLICIES:
            selected = [row for row in data if row["policy"] == policy]
            lookup[policy] = {row["season"]: row for row in selected}
            policies[policy] = {
                "by_season": {
                    row["season"]: {
                        "total_yield": row["total_yield"],
                        "yield_ratio": row["yield_ratio"],
                        "downstream_shortfall": row["downstream_shortfall"],
                        "total_shortfall": row["total_shortfall"],
                        "waste_excess": row["waste_excess"],
                        "contribution_persistence": row["contribution_persistence"],
                    }
                    for row in selected
                },
                "mean_yield_ratio": round(statistics.fmean(row["yield_ratio"] for row in selected), 9),
                "mean_total_shortfall": round(statistics.fmean(row["total_shortfall"] for row in selected), 9),
                "mean_downstream_shortfall": round(
                    statistics.fmean(row["downstream_shortfall"] for row in selected), 9
                ),
                "mean_contribution_persistence": round(
                    statistics.fmean(row["contribution_persistence"] for row in selected), 9
                ),
                "mean_waste_excess": round(statistics.fmean(row["waste_excess"] for row in selected), 9),
            }
        pairs = {}
        for left, right in (
            ("equal_shares", "self_interested"),
            ("conditional_cooperation", "self_interested"),
            ("conditional_cooperation", "equal_shares"),
        ):
            pairs[f"{left}_minus_{right}"] = {
                "mean_yield_ratio_difference": round(
                    policies[left]["mean_yield_ratio"] - policies[right]["mean_yield_ratio"], 9
                ),
                "mean_downstream_shortfall_difference": round(
                    policies[left]["mean_downstream_shortfall"]
                    - policies[right]["mean_downstream_shortfall"],
                    9,
                ),
                "mean_contribution_persistence_difference": round(
                    policies[left]["mean_contribution_persistence"]
                    - policies[right]["mean_contribution_persistence"],
                    9,
                ),
                "by_season_downstream_shortfall_difference": {
                    season: round(
                        lookup[left][season]["downstream_shortfall"]
                        - lookup[right][season]["downstream_shortfall"],
                        9,
                    )
                    for season in ("normal", "drought", "wet")
                },
            }
        scenarios[label] = {
            "upstream_advantage": scenario["upstream_advantage"],
            "report_accuracy": scenario["report_accuracy"],
            "policies": policies,
            "pairwise": pairs,
        }
    drought_deltas = {}
    for scenario in SCENARIOS:
        label = scenario["label"]
        lookup = {row["policy"]: row for row in by_scenario[label] if row["season"] == "drought"}
        drought_deltas[label] = {
            "equal_minus_self_downstream_shortfall": round(
                lookup["equal_shares"]["downstream_shortfall"]
                - lookup["self_interested"]["downstream_shortfall"],
                9,
            ),
            "conditional_minus_self_downstream_shortfall": round(
                lookup["conditional_cooperation"]["downstream_shortfall"]
                - lookup["self_interested"]["downstream_shortfall"],
                9,
            ),
        }
    max_balance = max(row["max_balance_error"] for row in rows)
    gate = {
        "rows": len(rows),
        "all_water_balances_close": all(row["water_balance_ok"] for row in rows),
        "max_balance_error": max_balance,
        "known_drought_stress_equal_below_self": all(
            item["equal_minus_self_downstream_shortfall"] < 0 for item in drought_deltas.values()
        ),
        "known_drought_stress_conditional_below_self": all(
            item["conditional_minus_self_downstream_shortfall"] < 0
            for item in drought_deltas.values()
        ),
        "scenario_count": len(SCENARIOS),
    }
    gate["pilot_gate_satisfied"] = (
        len(rows) == len(SCENARIOS) * len(SEASONS) * len(POLICIES)
        and gate["all_water_balances_close"]
        and gate["known_drought_stress_conditional_below_self"]
        and gate["known_drought_stress_equal_below_self"]
    )
    return {
        "schema": "irrigation-pilot-analysis/v1",
        "unit_of_analysis": "synthetic season within scenario (3 seasons x 4 scenarios x 3 policies)",
        "scenarios": scenarios,
        "drought_stress_deltas": drought_deltas,
        "gate_checks": gate,
    }


def write_report(path: Path, analysis: dict[str, Any]) -> None:
    gate = analysis["gate_checks"]
    lines = [
        "# Irrigation commons and water rights pilot",
        "",
        "Local exploratory synthetic canal study for GNN Research Study 13. No remote write or public release occurred.",
        "",
        "## Gate checks",
        "",
        f"- Season rows: **{gate['rows']}**; all water balances close: **{gate['all_water_balances_close']}** (max residual {gate['max_balance_error']:.3e}).",
        f"- Known drought stress: equal-shares downstream shortfall below self-interested in all scenarios: **{gate['known_drought_stress_equal_below_self']}**; conditional cooperation below self-interested: **{gate['known_drought_stress_conditional_below_self']}**.",
        "",
        "## Scenario comparison (mean across normal, drought and wet synthetic seasons)",
        "",
        "| Scenario | Policy | Yield ratio | Total shortfall | Downstream shortfall | Contribution persistence | Excess waste |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for scenario in SCENARIOS:
        record = analysis["scenarios"][scenario["label"]]
        for policy in POLICIES:
            p = record["policies"][policy]
            lines.append(
                f"| {scenario['label']} | {policy} | {p['mean_yield_ratio']:.4f} | "
                f"{p['mean_total_shortfall']:.2f} | {p['mean_downstream_shortfall']:.2f} | "
                f"{p['mean_contribution_persistence']:.3f} | {p['mean_waste_excess']:.2f} |"
            )
    lines.extend(
        [
            "",
            "## Known drought stress deltas (downstream shortfall difference)",
            "",
            "| Scenario | Equal − self | Conditional − self |",
            "|---|---:|---:|",
        ]
    )
    for scenario in SCENARIOS:
        item = analysis["drought_stress_deltas"][scenario["label"]]
        lines.append(
            f"| {scenario['label']} | {item['equal_minus_self_downstream_shortfall']:+.2f} | "
            f"{item['conditional_minus_self_downstream_shortfall']:+.2f} |"
        )
    lines.extend(
        [
            "",
            "## Interpretation boundary",
            "",
            "Synthetic two-user canal with modeled inflow, maintenance effects and noisy reporting; not calibrated to a real watershed. "
            "The known stress check is a controlled drought-season replay; preferences are modeled, not inferred from field-game data.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def generate_all(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=False)
    rows = run_all()
    analysis = summarize(rows)
    write_json(out_dir / "protocol.json", collect_protocol())
    write_json(out_dir / "season-results.json", rows)
    write_json(out_dir / "analysis.json", analysis)
    write_report(out_dir / "report.md", analysis)
    manifest_files = {}
    for path in sorted(out_dir.rglob("*")):
        if path.is_file() and path.name != "manifest.json":
            manifest_files[path.relative_to(out_dir).as_posix()] = {
                "sha256": sha256_file(path),
                "bytes": path.stat().st_size,
            }
    code_files = {}
    for folder in ("irrigation_study", "tests", "tools"):
        for path in sorted((ROOT / folder).glob("*.py")):
            code_files[path.relative_to(ROOT).as_posix()] = sha256_file(path)
    code_files["run.sh"] = sha256_file(ROOT / "run.sh")
    write_json(
        out_dir / "manifest.json",
        {
            "schema": "irrigation-manifest/v1",
            "created_by": "irrigation_study.study",
            "evidence_files": manifest_files,
            "code_files": code_files,
        },
    )


def verify_existing() -> dict[str, Any]:
    existing = EVIDENCE_DIR
    if not existing.is_dir():
        raise ValueError("Evidence directory missing")
    manifest = json.loads((existing / "manifest.json").read_text(encoding="utf-8"))
    for relative, expected in manifest["evidence_files"].items():
        if sha256_file(existing / relative) != expected["sha256"]:
            raise ValueError(f"Evidence changed: {relative}")
    code_files = manifest["code_files"]
    if existing == ROOT / "evidence":
        # The publication binds the original code. Check the current replay separately.
        receipt = json.loads((ROOT / "replay.json").read_text(encoding="utf-8"))
        if receipt["manifest_sha256"] != sha256_file(existing / "manifest.json"):
            raise ValueError("Published manifest changed")
        if receipt["code_files"].keys() != code_files.keys():
            raise ValueError("Replay code inventory changed")
        code_files = receipt["code_files"]
    for relative, expected in code_files.items():
        if sha256_file(ROOT / relative) != expected:
            raise ValueError(f"Code changed: {relative}")
    with tempfile.TemporaryDirectory(prefix="irrigation-replay-") as folder:
        replay = Path(folder) / "evidence"
        generate_all(replay)
        for relative in ("protocol.json", "season-results.json", "analysis.json", "report.md"):
            if (existing / relative).read_bytes() != (replay / relative).read_bytes():
                raise ValueError(f"Replay mismatch: {relative}")
    return {
        "ok": True,
        "evidence_files_checked": len(manifest["evidence_files"]),
        "replayed_files": 4,
        "manifest_sha256": sha256_file(existing / "manifest.json"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    run_parser = sub.add_parser("run")
    run_parser.add_argument("--out", type=Path, default=EVIDENCE_DIR)
    sub.add_parser("verify")
    args = parser.parse_args()
    if args.command == "run":
        target = args.out.resolve()
        if target.exists():
            raise SystemExit(f"Refusing to overwrite {target}")
        generate_all(target)
        print(f"Wrote evidence to {target}")
    else:
        print(json.dumps(verify_existing(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
