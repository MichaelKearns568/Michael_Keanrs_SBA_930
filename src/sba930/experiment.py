"""Shared experiment harness. Learners supply prompts and analyze model outputs."""
from .data import history_csv, Observation


def build_messages(task: str, history: list[Observation], target: str, units: str) -> list[dict]:
    """Only pass cutoff-safe history, not the target observation or full file."""
    task = task.strip()
    if not task or "TODO" in task.upper():
        raise ValueError(
            "Write your own task prompt before running the experiment")
    return [
        {"role": "system", "content": "You are participating in an educational financial data experiment. Use only the supplied observations for numerical evidence. Distinguish evidence from assumptions. Do not claim access to unseen data or offer personalized financial advice."},
        {"role": "user",
            "content": f"Task:\n{task}\n\nTarget date: {target}\nUnits: {units}\nHistorical data (CSV):\n{history_csv(history)}"},
    ]


def optimize_prompt(original: str) -> str:
    """Apply one structured refinement to a prompt while preserving its core task."""
    cleaned = original.strip()
    if not cleaned:
        raise ValueError("Original prompt cannot be empty")
    return (
        f"{cleaned}\n\n"
        "Refinement rule: State the target forecast value clearly first, show step-by-step "
        "calculations using only provided observations, and list key uncertainty or data-risk caveats."
    )


def assess_risks(response_a: str, response_b: str) -> dict[str, object]:
    """Compare risk findings, evidence grounding, and mitigation notes across two responses."""
    risk_keywords = (
        "risk",
        "uncertainty",
        "assumption",
        "unseen",
        "policy",
        "revision",
        "volatility",
        "mitigat",
        "caveat",
        "limitation",
    )

    def _inspect(text: str) -> dict[str, object]:
        lowered = text.lower()
        matched = [kw for kw in risk_keywords if kw in lowered]
        return {
            "char_length": len(text),
            "risk_keyword_count": len(matched),
            "matched_keywords": matched,
            "mentions_uncertainty_or_risk": any(k in lowered for k in ("risk", "uncertainty", "limitation", "caveat")),
        }

    summary_a = _inspect(response_a)
    summary_b = _inspect(response_b)
    return {
        "response_a": summary_a,
        "response_b": summary_b,
        "higher_risk_coverage": (
            "response_a"
            if summary_a["risk_keyword_count"] > summary_b["risk_keyword_count"]
            else "response_b"
            if summary_b["risk_keyword_count"] > summary_a["risk_keyword_count"]
            else "tie"
        ),
    }
