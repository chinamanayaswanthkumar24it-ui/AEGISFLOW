import pytest

from modules.cybersecurity import (
    CybersecurityDomainError,
    analyze_cybersecurity_task,
)


def test_rejects_non_cybersecurity_task(monkeypatch):
    with pytest.raises(CybersecurityDomainError):
        analyze_cybersecurity_task("Plan a birthday party for next week")


def test_high_risk_credential_disclosure(monkeypatch):
    from modules import cybersecurity
    from modules.risk_analyzer import Criticality, RiskAnalysis

    def fake_analyze(_task):
        return RiskAnalysis(
            task_category="General", criticality=Criticality.LOW,
            potential_risks=["risk"], advantages=["advantage"],
            disadvantages=["disadvantage"], risk_mitigation_strategies=["mitigate"],
            automation_recommendation="review", human_approval_required=False,
            decision_explanation="initial",
        )

    monkeypatch.setattr(cybersecurity, "analyze_task", fake_analyze)
    result = analyze_cybersecurity_task("Share exposed credentials with an external person")
    assert result.criticality == Criticality.HIGH
    assert result.task_category == "Cybersecurity"
    assert result.human_approval_required is True
