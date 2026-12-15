"""Service icons: vendored official AWS and brand logos (icons_vendor.py), a few hand-drawn generics, and a monogram fallback."""

from __future__ import annotations
import html

from icons_vendor import VENDORED

HANDMADE: dict[str, str] = {
    # Actors & Clients
    "hush": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#18211C"/><circle cx="20" cy="20" r="11" fill="#E8ECE6"/><path d="M25.5 23A6.8 6.8 0 0 1 17 14.5a6.8 6.8 0 1 0 8.5 8.5z" fill="#18211C"/></svg>',
    "user": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#334155"/><circle cx="20" cy="15" r="5" fill="none" stroke="#FFF" stroke-width="2.2"/><path d="M10.5 31c0-5 4.2-8.5 9.5-8.5s9.5 3.5 9.5 8.5" fill="none" stroke="#FFF" stroke-width="2.2" stroke-linecap="round"/></svg>',
    "browser": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#1E293B"/><rect x="8" y="10" width="24" height="20" rx="3" fill="none" stroke="#FFF" stroke-width="2"/><line x1="8" y1="16" x2="32" y2="16" stroke="#FFF" stroke-width="1.8"/><circle cx="12" cy="13" r="1.1" fill="#FFF"/><circle cx="15.5" cy="13" r="1.1" fill="#FFF"/></svg>',
    "visitors": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#2563EB"/><circle cx="20" cy="20" r="11" fill="none" stroke="#FFF" stroke-width="2"/><ellipse cx="20" cy="20" rx="5" ry="11" fill="none" stroke="#FFF" stroke-width="1.8"/><line x1="9" y1="20" x2="31" y2="20" stroke="#FFF" stroke-width="1.8"/></svg>',
    "mobile": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0284C7"/><rect x="13" y="7.5" width="14" height="25" rx="2.8" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="20" cy="28.5" r="1.3" fill="#FFF"/></svg>',
    "cli": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0F172A"/><path d="M12 15l6 5-6 5m8 0h8" fill="none" stroke="#38BDF8" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',

    "oauth": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0284C7"/><rect x="11" y="18" width="18" height="12" rx="2.5" fill="none" stroke="#FFF" stroke-width="2"/><path d="M15 18v-3a5 5 0 0 1 10 0v3" fill="none" stroke="#FFF" stroke-width="2"/></svg>',
    "webhook": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#EA580C"/><circle cx="20" cy="13" r="3" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="13" cy="26" r="3" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="27" cy="26" r="3" fill="none" stroke="#FFF" stroke-width="2"/><path d="M18.5 15.5l-4 8M21.5 15.5l4 8M16 26h8" stroke="#FFF" stroke-width="2"/></svg>',
    "server": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#475569"/><rect x="10" y="10" width="20" height="8" rx="2" fill="none" stroke="#FFF" stroke-width="2"/><rect x="10" y="22" width="20" height="8" rx="2" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="14" cy="14" r="1.4" fill="#FFF"/><circle cx="14" cy="26" r="1.4" fill="#FFF"/></svg>',
}

ICONS: dict[str, str] = {**HANDMADE, **VENDORED}

ALIASES: dict[str, str] = {
    "dev": "hush",
    "agent": "claude",
    "ai": "claude",
    "route53": "aws-route53",
    "r53": "aws-route53",
    "dns": "aws-route53",
    "cloudfront": "aws-cloudfront",
    "cdn": "aws-cloudfront",
    "kvs": "aws-kvs",
    "apigw": "aws-apigw",
    "api-gateway": "aws-apigw",
    "lambda": "aws-lambda",
    "ec2": "aws-ec2",
    "ecs": "aws-ecs",
    "fargate": "aws-ecs",
    "s3": "aws-s3",
    "dsql": "aws-dsql",
    "rds": "aws-dsql",
    "aurora": "aws-dsql",
    "dynamodb": "aws-dynamodb",
    "step-functions": "aws-step-functions",
    "sfn": "aws-step-functions",
    "codebuild": "aws-codebuild",
    "eventbridge": "aws-eventbridge",
    "sqs": "aws-sqs",
    "queue": "aws-sqs",
    "budgets": "aws-budgets",
    "cloudwatch": "aws-cloudwatch",
    "logs": "aws-cloudwatch",
    "acm": "aws-acm",
    "tls": "aws-acm",
    "iam": "aws-iam",
    "waf": "aws-waf",
    "ssm": "aws-ssm",
    "secrets": "aws-ssm",
    "cognito": "aws-cognito",
    "auth": "oauth",
    "bedrock": "aws-bedrock",
    "opentofu": "terraform",
    "k8s": "kubernetes",
    "cache": "redis",
}

PALETTE = ["#2563EB", "#7C3AED", "#0D9488", "#EA580C", "#DB2777", "#4F46E5", "#16A34A"]

def resolve_icon(key: str, fallback_label: str = "SV") -> str:
    """Resolve an icon slug, alias, inline <svg>, or deterministic monogram badge."""
    raw = (key or "").strip()
    if raw.startswith("<svg"):
        return raw
    norm = raw.lower()
    if norm in ICONS:
        return ICONS[norm]
    if norm in ALIASES:
        return ICONS[ALIASES[norm]]
    # Deterministic 2-letter monogram fallback
    words = [w for w in (fallback_label or raw or "SV").replace("-", " ").split() if w]
    mono = (words[0][0] + (words[1][0] if len(words) > 1 else words[0][1:2])).upper() or "S"
    color = PALETTE[sum(ord(c) for c in (raw or fallback_label)) % len(PALETTE)]
    safe = html.escape(mono[:2])
    return (
        f'<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="{color}"/>'
        f'<text x="20" y="25" text-anchor="middle" fill="#FFF" font-size="14" '
        f'font-weight="800" font-family="sans-serif">{safe}</text></svg>'
    )
