"""Pinned synthetic canal simulator for Study 13."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

DAYS = 120
SEASONS = (
    {"label": "normal", "mean_inflow": 12.0, "amplitude": 2.0, "seed": 13100},
    {"label": "drought", "mean_inflow": 7.0, "amplitude": 1.2, "seed": 13200},
    {"label": "wet", "mean_inflow": 16.0, "amplitude": 2.5, "seed": 13300},
)
POLICIES = ("self_interested", "equal_shares", "conditional_cooperation")
SCENARIOS = (
    {"label": "low-adv_low-acc", "upstream_advantage": 0, "report_accuracy": 0.55},
    {"label": "low-adv_high-acc", "upstream_advantage": 0, "report_accuracy": 0.95},
    {"label": "high-adv_low-acc", "upstream_advantage": 1, "report_accuracy": 0.55},
    {"label": "high-adv_high-acc", "upstream_advantage": 1, "report_accuracy": 0.95},
)
NEED_UPSTREAM = 6.0
NEED_DOWNSTREAM = 5.0
BASE_LOSS = 0.15
MAINTENANCE_LOSS_REDUCTION = 0.04
MIN_LOSS = 0.07
ADVANTAGE_CLAIM = 2.0


def inflow_series(season: dict) -> list[float]:
    rng = random.Random(season["seed"])
    values = []
    for day in range(DAYS):
        seasonal = season["amplitude"] * math.sin(2.0 * math.pi * day / 60.0)
        raw = season["mean_inflow"] + seasonal + rng.gauss(0.0, 0.8)
        values.append(max(1.0, raw))
    return values


def signal_series(season: dict, accuracy: float) -> list[int]:
    """Deterministic noisy shortage signal available to the upstream user."""
    inflows = inflow_series(season)
    rng = random.Random(season["seed"] + 500)
    signals = []
    for value in inflows:
        truth = 1 if value < (NEED_UPSTREAM + NEED_DOWNSTREAM) else 0
        signals.append(truth if rng.random() < accuracy else 1 - truth)
    return signals


@dataclass
class SeasonResult:
    metrics: dict


def run_season(season: dict, scenario: dict, policy: str) -> SeasonResult:
    inflows = inflow_series(season)
    signals = signal_series(season, scenario["report_accuracy"])
    adv = scenario["upstream_advantage"]
    claim_u = NEED_UPSTREAM + ADVANTAGE_CLAIM * adv
    previous_fair = True
    total_yield = 0.0
    upstream_delivered = 0.0
    upstream_withdrawn = 0.0
    downstream_delivered = 0.0
    upstream_shortfall = 0.0
    downstream_shortfall = 0.0
    waste_excess = 0.0
    spill = 0.0
    conveyance_loss = 0.0
    contributions = {1: 0, 2: 0}
    balance_error = 0.0
    for day, inflow in enumerate(inflows):
        if policy == "self_interested":
            c_u = c_d = 0
        elif policy == "equal_shares":
            c_u = c_d = 1
        else:
            c_u = c_d = 1 if (day == 0 or previous_fair) else 0
        contributions[1] += c_u
        contributions[2] += c_d
        loss_rate = max(MIN_LOSS, BASE_LOSS - MAINTENANCE_LOSS_REDUCTION * (c_u + c_d))
        fair_share = 0.5 * inflow
        if policy == "self_interested":
            x = min(inflow, claim_u)
        elif policy == "equal_shares":
            x = min(inflow, min(NEED_UPSTREAM, fair_share))
        else:
            if signals[day] == 1:
                x = min(inflow, min(NEED_UPSTREAM, fair_share))
            else:
                x = min(inflow, NEED_UPSTREAM)
        # Water accounting: inflow = withdrawal + conveyance loss + available + residual.
        remaining_after_withdrawal = max(0.0, inflow - x)
        loss_amount = remaining_after_withdrawal * loss_rate
        available_downstream = remaining_after_withdrawal - loss_amount
        y = min(available_downstream, NEED_DOWNSTREAM)
        unused_spill = available_downstream - y
        residual = abs((x + loss_amount + available_downstream) - inflow)
        balance_error = max(balance_error, residual)
        up_used = min(x, NEED_UPSTREAM)
        up_short = max(0.0, NEED_UPSTREAM - x)
        down_short = max(0.0, NEED_DOWNSTREAM - y)
        waste = max(0.0, x - NEED_UPSTREAM)
        total_yield += up_used + y
        upstream_delivered += up_used
        upstream_withdrawn += x
        downstream_delivered += y
        upstream_shortfall += up_short
        downstream_shortfall += down_short
        waste_excess += waste
        spill += unused_spill
        conveyance_loss += loss_amount
        previous_fair = (x <= fair_share + 0.25) and (down_short <= 0.5)
    total_need = (NEED_UPSTREAM + NEED_DOWNSTREAM) * DAYS
    return SeasonResult(
        {
            "days": DAYS,
            "total_yield": round(total_yield, 9),
            "yield_ratio": round(total_yield / total_need, 9),
            "upstream_delivered": round(upstream_delivered, 9),
            "upstream_withdrawn": round(upstream_withdrawn, 9),
            "downstream_delivered": round(downstream_delivered, 9),
            "upstream_shortfall": round(upstream_shortfall, 9),
            "downstream_shortfall": round(downstream_shortfall, 9),
            "total_shortfall": round(upstream_shortfall + downstream_shortfall, 9),
            "downstream_shortfall_share": round(
                downstream_shortfall / max(1e-9, upstream_shortfall + downstream_shortfall), 9
            ),
            "waste_excess": round(waste_excess, 9),
            "spill": round(spill, 9),
            "conveyance_loss": round(conveyance_loss, 9),
            "contribution_persistence": round(
                (contributions[1] + contributions[2]) / (2.0 * DAYS), 9
            ),
            "upstream_contribution_rate": round(contributions[1] / DAYS, 9),
            "downstream_contribution_rate": round(contributions[2] / DAYS, 9),
            "max_balance_error": balance_error,
            "water_balance_ok": balance_error < 1e-9,
        }
    )
