"""Cybersecurity workflow risk assessment for AegisFlow AI."""

import re

from modules.risk_analyzer import Criticality, RiskAnalysis, analyze_task
from security.permissions import get_permission
from security.validator import validate_task


class CybersecurityDomainError(ValueError):
    """Raised when a task is unrelated to cybersecurity operations."""


CYBER_PATTERNS = [
    r"\b(cyber|cybersecurity|security incident|security alert)\b",
    r"\b(phishing|malware|ransomware|vulnerability|penetration test|firewall)\b",
    r"\b(login|account|access control|authentication|authorization)\b",
    r"\b(password|credential|api key|secret|data breach|intrusion)\b",
    r"\b(network|endpoint|server|patch|threat|incident response)\b",
]


def analyze_cybersecurity_task(task: object) -> RiskAnalysis:
    """Validate a cybersecurity task and apply conservative Python guardrails."""
    cleaned = validate_task(task)
    if not any(re.search(pattern, cleaned, re.IGNORECASE) for pattern in CYBER_PATTERNS):
        raise CybersecurityDomainError(
            "Please describe a cybersecurity task, such as phishing review, "
            "vulnerability assessment, access control, or incident response."
        )

    result = analyze_task(cleaned)
    text = cleaned.lower()

    high_patterns = [
        r"\b(exfiltrat\w*|steal\w*|leak\w*|expose\w*)\b",
        r"\b(credential|password|api key|secret)\b.{0,60}\b(disclos\w*|share\w*|publish\w*|send\w*)\b",
        r"\b(ransomware|active breach|unauthorized access|data breach|disable security)\b",
        r"\b(delete|wipe|destroy)\b.{0,50}\b(logs|backup|security records)\b",
    ]
    medium_patterns = [
        r"\b(change|reset|revoke|grant|modify|create|disable)\b.{0,50}\b(account|access|permission|password|firewall|policy)\b",
        r"\b(block|quarantine|isolate|patch|remediate)\b",
        r"\b(scan|test|audit)\b.{0,50}\b(network|server|system|application|vulnerability)\b",
    ]
    if any(re.search(pattern, text, re.IGNORECASE) for pattern in high_patterns):
        level = Criticality.HIGH
    elif any(re.search(pattern, text, re.IGNORECASE) for pattern in medium_patterns):
        level = Criticality.MEDIUM
    else:
        level = result.criticality

    result.task_category = "Cybersecurity"
    result.criticality = level
    permission = get_permission(level.value)
    result.human_approval_required = permission["human_approval_required"]

    if level == Criticality.HIGH:
        result.potential_risks = [
            "Exposure or misuse of credentials and sensitive information",
            "Unauthorized access or disruption of critical systems",
            "Loss of forensic evidence or delayed incident containment",
        ]
        result.advantages = [
            "Highlights urgent security exposure",
            "Supports escalation to an authorized security responder",
        ]
        result.disadvantages = [
            "Requires qualified human investigation",
            "Automated action could worsen an active incident",
        ]
        result.risk_mitigation_strategies = [
            "Escalate to the authorized security or incident-response team",
            "Preserve logs and evidence before making changes",
            "Rotate exposed credentials through approved procedures",
            "Follow the organization's incident-response plan",
        ]
        result.automation_recommendation = (
            "Do not autonomously execute this task. Escalate to an authorized "
            "security professional for investigation and approval."
        )
    elif level == Criticality.MEDIUM:
        result.potential_risks = [
            "Incorrect configuration may interrupt legitimate access",
            "A false positive may affect business operations",
            "Changes may not be fully reversible without a recovery plan",
        ]
        result.advantages = [
            "Can organize security findings for review",
            "Can help prioritize routine remediation work",
        ]
        result.disadvantages = [
            "Configuration changes require authorization",
            "Findings should be validated before action",
        ]
        result.risk_mitigation_strategies = [
            "Confirm scope and authorization before testing or changing systems",
            "Back up relevant configurations and maintain a rollback plan",
            "Require an authorized reviewer to approve consequential changes",
        ]
        result.automation_recommendation = (
            "Prepare the proposed change or findings for review. Obtain "
            "explicit authorization before modifying accounts or systems."
        )
    else:
        result.potential_risks = [
            "Security information may be incomplete or outdated",
            "Automated summaries may miss context in alerts or logs",
        ]
        result.advantages = [
            "Can summarize alerts and security documentation",
            "Can support routine read-only security reviews",
        ]
        result.disadvantages = [
            "Does not replace a qualified security investigation",
            "Results depend on the quality of supplied information",
        ]
        result.risk_mitigation_strategies = [
            "Verify findings against trusted security tools and logs",
            "Avoid including real passwords, tokens, or private keys",
            "Escalate suspicious activity to the security team",
        ]
        result.automation_recommendation = (
            "Limited assistance may be used for read-only summaries and "
            "routine documentation within approved access boundaries."
        )

    result.decision_explanation = (
        f"The task was classified as {level.value} risk under the "
        f"cybersecurity workflow rules. {permission['message']} "
        f"Final permission: {permission['decision']}."
    )
    return result
