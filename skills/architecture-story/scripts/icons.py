"""Built-in multi-color vector service icons (40x40 viewBox) + deterministic monogram fallback."""

from __future__ import annotations
import html

ICONS: dict[str, str] = {
    # Actors & Clients
    "hush": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#18211C"/><circle cx="20" cy="20" r="11" fill="#E8ECE6"/><path d="M25.5 23A6.8 6.8 0 0 1 17 14.5a6.8 6.8 0 1 0 8.5 8.5z" fill="#18211C"/></svg>',
    "user": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#334155"/><circle cx="20" cy="15" r="5" fill="none" stroke="#FFF" stroke-width="2.2"/><path d="M10.5 31c0-5 4.2-8.5 9.5-8.5s9.5 3.5 9.5 8.5" fill="none" stroke="#FFF" stroke-width="2.2" stroke-linecap="round"/></svg>',
    "browser": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#1E293B"/><rect x="8" y="10" width="24" height="20" rx="3" fill="none" stroke="#FFF" stroke-width="2"/><line x1="8" y1="16" x2="32" y2="16" stroke="#FFF" stroke-width="1.8"/><circle cx="12" cy="13" r="1.1" fill="#FFF"/><circle cx="15.5" cy="13" r="1.1" fill="#FFF"/></svg>',
    "visitors": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#2563EB"/><circle cx="20" cy="20" r="11" fill="none" stroke="#FFF" stroke-width="2"/><ellipse cx="20" cy="20" rx="5" ry="11" fill="none" stroke="#FFF" stroke-width="1.8"/><line x1="9" y1="20" x2="31" y2="20" stroke="#FFF" stroke-width="1.8"/></svg>',
    "mobile": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0284C7"/><rect x="13" y="7.5" width="14" height="25" rx="2.8" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="20" cy="28.5" r="1.3" fill="#FFF"/></svg>',
    "cli": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0F172A"/><path d="M12 15l6 5-6 5m8 0h8" fill="none" stroke="#38BDF8" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',

    # Git, DevOps & Cloud Platforms
    "github": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#24292F"/><path fill="#FFF" fill-rule="evenodd" d="M20 8a12 12 0 0 0-3.79 23.39c.6.11.82-.26.82-.58v-2.17c-3.34.73-4.04-1.42-4.04-1.42-.55-1.38-1.33-1.75-1.33-1.75-1.09-.74.08-.73.08-.73 1.2.09 1.84 1.24 1.84 1.24 1.07 1.83 2.81 1.3 3.5 1 .11-.78.42-1.3.76-1.6-2.67-.3-5.47-1.33-5.47-5.93 0-1.31.47-2.38 1.24-3.22-.13-.3-.54-1.52.12-3.18 0 0 1.01-.32 3.3 1.23a11.5 11.5 0 0 1 6.02 0c2.29-1.55 3.3-1.23 3.3-1.23.66 1.66.25 2.88.12 3.18.77.84 1.24 1.91 1.24 3.22 0 4.61-2.81 5.62-5.48 5.92.43.37.81 1.1.81 2.22v3.29c0 .32.22.7.83.58A12 12 0 0 0 20 8z"/></svg>',
    "gitlab": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#FC6D26"/><polygon points="20,31 10,18 13.5,9 16.5,18 23.5,18 26.5,9 30,18" fill="none" stroke="#FFF" stroke-width="2" stroke-linejoin="round"/></svg>',
    "docker": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0284C7"/><rect x="11" y="17" width="4" height="4" fill="#FFF"/><rect x="16" y="17" width="4" height="4" fill="#FFF"/><rect x="21" y="17" width="4" height="4" fill="#FFF"/><rect x="16" y="12" width="4" height="4" fill="#FFF"/><path d="M8 22h21c1.5 0 3-.8 4-2.2.8 1.8.2 4.2-1.5 5.2-1.8 3.6-6.2 5.5-12 5.5-6.4 0-10.5-3-11.5-8.5z" fill="none" stroke="#FFF" stroke-width="1.8"/></svg>',
    "kubernetes": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#326CE5"/><polygon points="20,8 30,13 32,24 25,32 15,32 8,24 10,13" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="none" stroke="#FFF" stroke-width="2"/><path d="M20 11v5m0 8v5m-8-11 4.5 2m7 2 4.5 2m0-6-4.5 2m-7 2L12 24" stroke="#FFF" stroke-width="1.7"/></svg>',
    "terraform": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#7B42BC"/><polygon points="10,9 17,13 17,21 10,17" fill="#FFF"/><polygon points="18.5,14 25.5,18 25.5,26 18.5,22" fill="#FFF"/><polygon points="27,18 33,14.5 33,22.5 27,26" fill="#E9D5FF"/><polygon points="18.5,23.5 25.5,27.5 25.5,34 18.5,30" fill="#FFF"/></svg>',
    "cloudflare": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#F38020"/><path d="M12 26h17a4.5 4.5 0 0 0 .5-9 6.5 6.5 0 0 0-12.6-1.5A4.5 4.5 0 0 0 12 26z" fill="none" stroke="#FFF" stroke-width="2.2" stroke-linejoin="round"/></svg>',
    "vercel": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0A0A0A"/><polygon points="20,10 31,29 9,29" fill="#FFF"/></svg>',

    # AI & MCP
    "claude": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#D97757"/><g stroke="#FFF" stroke-width="2.4" stroke-linecap="round"><line x1="20" y1="8" x2="20" y2="32"/><line x1="8" y1="20" x2="32" y2="20"/><line x1="11.5" y1="11.5" x2="28.5" y2="28.5"/><line x1="28.5" y1="11.5" x2="11.5" y2="28.5"/><line x1="15" y1="9.2" x2="25" y2="30.8"/><line x1="9.2" y1="15" x2="30.8" y2="25"/></g><circle cx="20" cy="20" r="3.2" fill="#D97757"/></svg>',
    "openai": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#10A37F"/><circle cx="20" cy="20" r="9.5" fill="none" stroke="#FFF" stroke-width="2"/><polygon points="20,13 26,16.5 26,23.5 20,27 14,23.5 14,16.5" fill="none" stroke="#FFF" stroke-width="1.8"/></svg>',
    "gemini": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#4F46E5"/><path d="M20 7c1.5 7.5 5.5 11.5 13 13-7.5 1.5-11.5 5.5-13 13-1.5-7.5-5.5-11.5-13-13 7.5-1.5 11.5-5.5 13-13z" fill="#FFF"/></svg>',
    "mcp": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0F766E"/><path d="M13 24v-6a4 4 0 0 1 7-2.6A4 4 0 0 1 27 18v6" fill="none" stroke="#FFF" stroke-width="2.2" stroke-linecap="round"/><circle cx="13" cy="26" r="2.2" fill="#FFF"/><circle cx="20" cy="26" r="2.2" fill="#FFF"/><circle cx="27" cy="26" r="2.2" fill="#FFF"/></svg>',

    # AWS Official Architecture Palette Icons
    "aws-route53": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#8C4FFF"/><path d="M11 12h18l2 5-11 15L9 17z" fill="none" stroke="#FFF" stroke-width="2" stroke-linejoin="round"/><text x="20" y="23.5" text-anchor="middle" fill="#FFF" font-size="10.5" font-weight="800" font-family="sans-serif">53</text></svg>',
    "aws-cloudfront": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#8C4FFF"/><circle cx="20" cy="20" r="9" fill="none" stroke="#FFF" stroke-width="1.9"/><circle cx="20" cy="11" r="2.5" fill="#FFF"/><circle cx="28.5" cy="24" r="2.5" fill="#FFF"/><circle cx="11.5" cy="24" r="2.5" fill="#FFF"/><path d="M20 13.5v6.5l7 4M20 20l-7 4" stroke="#FFF" stroke-width="1.7"/></svg>',
    "aws-kvs": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#6D28D9"/><rect x="9" y="11" width="22" height="7" rx="2" fill="none" stroke="#FFF" stroke-width="1.9"/><rect x="9" y="22" width="22" height="7" rx="2" fill="none" stroke="#FFF" stroke-width="1.9"/><circle cx="13.5" cy="14.5" r="1.4" fill="#FFF"/><circle cx="13.5" cy="25.5" r="1.4" fill="#FFF"/><line x1="18" y1="14.5" x2="27" y2="14.5" stroke="#FFF" stroke-width="1.9"/><line x1="18" y1="25.5" x2="27" y2="25.5" stroke="#FFF" stroke-width="1.9"/></svg>',
    "aws-apigw": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#E7157B"/><path d="M12 10v20M28 10v20M16 15l-4 5 4 5M24 15l4 5-4 5M18 20h4" fill="none" stroke="#FFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "aws-lambda": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#ED7100"/><path d="M13 29l6.5-14.5M15.5 11h4.2l8.3 18h-4.3z" fill="none" stroke="#FFF" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "aws-ec2": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#ED7100"/><rect x="12" y="12" width="16" height="16" rx="2" fill="none" stroke="#FFF" stroke-width="2"/><path d="M16 9v3m4-3v3m4-3v3M16 28v3m4-3v3m4-3v3M9 16h3m-3 4h3m-3 4h3m16-8h3m-3 4h3m-3 4h3" stroke="#FFF" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "aws-ecs": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#ED7100"/><polygon points="20,9 30,14.5 30,25.5 20,31 10,25.5 10,14.5" fill="none" stroke="#FFF" stroke-width="2"/><rect x="16" y="16" width="8" height="8" fill="none" stroke="#FFF" stroke-width="1.8"/></svg>',
    "aws-s3": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#3F8624"/><path d="M12 14h16l-2 16H14z" fill="none" stroke="#FFF" stroke-width="2" stroke-linejoin="round"/><ellipse cx="20" cy="14" rx="8" ry="2.6" fill="#3F8624" stroke="#FFF" stroke-width="2"/><path d="M12 14c0-4 16-4 16 0" fill="none" stroke="#FFF" stroke-width="1.6"/></svg>',
    "aws-dsql": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#3B48CC"/><ellipse cx="20" cy="12.5" rx="9.5" ry="3.8" fill="none" stroke="#FFF" stroke-width="2"/><path d="M10.5 12.5v15c0 2.1 4.3 3.8 9.5 3.8s9.5-1.7 9.5-3.8v-15" fill="none" stroke="#FFF" stroke-width="2"/><path d="M10.5 20c0 2.1 4.3 3.8 9.5 3.8s9.5-1.7 9.5-3.8" fill="none" stroke="#FFF" stroke-width="2"/></svg>',
    "aws-dsql-opt": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#3B48CC"/><ellipse cx="20" cy="12.5" rx="9.5" ry="3.8" fill="none" stroke="#FFF" stroke-width="2"/><path d="M10.5 12.5v15c0 2.1 4.3 3.8 9.5 3.8s9.5-1.7 9.5-3.8v-15" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="27" cy="26" r="4.5" fill="#10B981"/><path d="M25 26l1.4 1.4L29 24.8" fill="none" stroke="#FFF" stroke-width="1.6"/></svg>',
    "aws-dynamodb": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#3B48CC"/><path d="M11 13h14l4 7-4 7H11l3-7z" fill="none" stroke="#FFF" stroke-width="2" stroke-linejoin="round"/><path d="M21 10l-4 9h5l-3 11" fill="none" stroke="#FBBF24" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "aws-step-functions": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#E7157B"/><rect x="9" y="10" width="8" height="7" rx="1.5" fill="none" stroke="#FFF" stroke-width="2"/><rect x="23" y="16.5" width="8" height="7" rx="1.5" fill="none" stroke="#FFF" stroke-width="2"/><rect x="9" y="23" width="8" height="7" rx="1.5" fill="none" stroke="#FFF" stroke-width="2"/><path d="M17 13.5h4v6.5h2M23 20h-2v6.5h-4" fill="none" stroke="#FFF" stroke-width="1.9"/></svg>',
    "aws-codebuild": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#2E73B8"/><polygon points="20,8 30,14 30,26 20,32 10,26 10,14" fill="none" stroke="#FFF" stroke-width="2"/><path d="M20 8v12m10-6L20 20m-10-6l10 6m0 0v12" stroke="#FFF" stroke-width="1.8"/></svg>',
    "aws-eventbridge": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#E7157B"/><circle cx="13" cy="20" r="3.2" fill="#FFF"/><circle cx="27" cy="12" r="2.8" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="27" cy="20" r="2.8" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="27" cy="28" r="2.8" fill="none" stroke="#FFF" stroke-width="2"/><path d="M16 19l8.5-6M16.2 20h8M16 21l8.5 6" stroke="#FFF" stroke-width="1.8"/></svg>',
    "aws-sqs": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#E7157B"/><rect x="9" y="14" width="5" height="12" rx="1" fill="#FFF"/><rect x="16.5" y="14" width="5" height="12" rx="1" fill="#FFF" opacity=".8"/><rect x="24" y="14" width="5" height="12" rx="1" fill="#FFF" opacity=".6"/><path d="M31 20h3m-2-2 2 2-2 2" stroke="#FFF" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "aws-budgets": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#3F8624"/><path d="M20 8l10 4v7c0 6.5-4.3 10.6-10 12.5C14.3 29.6 10 25.5 10 19v-7z" fill="none" stroke="#FFF" stroke-width="2"/><text x="20" y="24" text-anchor="middle" fill="#FFF" font-size="12" font-weight="800" font-family="sans-serif">$</text></svg>',
    "aws-cloudwatch": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#E7157B"/><path d="M11 27V18m5 9V13m5 14v-7m5 7V15" stroke="#FFF" stroke-width="2.4" stroke-linecap="round"/><line x1="9" y1="29" x2="31" y2="29" stroke="#FFF" stroke-width="2"/></svg>',
    "aws-acm": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#DD344C"/><rect x="11" y="18" width="18" height="13" rx="2.5" fill="none" stroke="#FFF" stroke-width="2"/><path d="M15 18v-3.5a5 5 0 0 1 10 0V18" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="20" cy="24.5" r="2" fill="#FFF"/></svg>',
    "aws-iam": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#DD344C"/><path d="M20 9l9 3.5v6.5c0 5.5-3.8 9.2-9 11-5.2-1.8-9-5.5-9-11v-6.5z" fill="none" stroke="#FFF" stroke-width="2"/><path d="M16.5 20l2.5 2.5 5-5" fill="none" stroke="#FFF" stroke-width="2.2" stroke-linecap="round"/></svg>',
    "aws-waf": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#DD344C"/><rect x="9" y="11" width="22" height="18" rx="2" fill="none" stroke="#FFF" stroke-width="2"/><line x1="9" y1="17" x2="31" y2="17" stroke="#FFF" stroke-width="1.8"/><line x1="9" y1="23" x2="31" y2="23" stroke="#FFF" stroke-width="1.8"/><line x1="20" y1="11" x2="20" y2="17" stroke="#FFF" stroke-width="1.8"/><line x1="15" y1="17" x2="15" y2="23" stroke="#FFF" stroke-width="1.8"/><line x1="25" y1="17" x2="25" y2="23" stroke="#FFF" stroke-width="1.8"/></svg>',
    "aws-ssm": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#C925D1"/><circle cx="16.5" cy="20" r="5.5" fill="none" stroke="#FFF" stroke-width="2"/><path d="M22 20h9m-3 0v4m-3-4v3" stroke="#FFF" stroke-width="2" stroke-linecap="round"/></svg>',
    "aws-cognito": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#DD344C"/><circle cx="17" cy="16" r="4.5" fill="none" stroke="#FFF" stroke-width="2"/><path d="M9.5 29c0-4.2 3.4-7 7.5-7s7.5 2.8 7.5 7" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="27.5" cy="18" r="3" fill="none" stroke="#FDE047" stroke-width="2"/><path d="M27.5 21v6m0-2h2.5" stroke="#FDE047" stroke-width="2" stroke-linecap="round"/></svg>',
    "aws-bedrock": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#059669"/><polygon points="20,8 31,14 31,26 20,32 9,26 9,14" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="20" cy="20" r="4" fill="#FFF"/></svg>',

    # Databases, Auth & Generic Infra
    "postgres": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#336791"/><ellipse cx="20" cy="13" rx="9" ry="3.5" fill="none" stroke="#FFF" stroke-width="2"/><path d="M11 13v14c0 2 4 3.5 9 3.5s9-1.5 9-3.5V13" fill="none" stroke="#FFF" stroke-width="2"/><text x="20" y="24.5" text-anchor="middle" fill="#FFF" font-size="9.5" font-weight="800" font-family="sans-serif">PG</text></svg>',
    "sqlite": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0F80CC"/><path d="M24 9c3 4 4 10 1 18l-5 4c-4-6-4-14 4-22z" fill="none" stroke="#FFF" stroke-width="2"/><line x1="15" y1="29" x2="25" y2="13" stroke="#FFF" stroke-width="1.8"/></svg>',
    "redis": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#DC2626"/><polygon points="20,10 31,15 20,20 9,15" fill="none" stroke="#FFF" stroke-width="2"/><path d="M9 20l11 5 11-5M9 25l11 5 11-5" fill="none" stroke="#FFF" stroke-width="2"/></svg>',
    "clickhouse": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#CA8A04"/><rect x="10" y="10" width="3.5" height="20" fill="#FFF"/><rect x="16" y="10" width="3.5" height="20" fill="#FFF"/><rect x="22" y="10" width="3.5" height="20" fill="#FFF"/><rect x="28" y="16" width="3.5" height="8" fill="#EF4444"/></svg>',
    "kafka": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#18181B"/><circle cx="15" cy="20" r="3.5" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="25" cy="12" r="3" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="25" cy="28" r="3" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="27" cy="20" r="2.5" fill="none" stroke="#FFF" stroke-width="2"/><path d="M18 18l5-4.5M18 22l5 4.5M18.5 20h6" stroke="#FFF" stroke-width="1.8"/></svg>',
    "supabase": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#16A34A"/><path d="M21.5 9L11 22h9l-1.5 9L29 18h-9z" fill="#FFF"/></svg>',
    "stripe": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#635BFF"/><text x="20" y="26" text-anchor="middle" fill="#FFF" font-size="19" font-weight="800" font-family="sans-serif">S</text></svg>',
    "oauth": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#0284C7"/><rect x="11" y="18" width="18" height="12" rx="2.5" fill="none" stroke="#FFF" stroke-width="2"/><path d="M15 18v-3a5 5 0 0 1 10 0v3" fill="none" stroke="#FFF" stroke-width="2"/></svg>',
    "webhook": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#EA580C"/><circle cx="20" cy="13" r="3" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="13" cy="26" r="3" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="27" cy="26" r="3" fill="none" stroke="#FFF" stroke-width="2"/><path d="M18.5 15.5l-4 8M21.5 15.5l4 8M16 26h8" stroke="#FFF" stroke-width="2"/></svg>',
    "server": '<svg viewBox="0 0 40 40"><rect width="40" height="40" rx="8" fill="#475569"/><rect x="10" y="10" width="20" height="8" rx="2" fill="none" stroke="#FFF" stroke-width="2"/><rect x="10" y="22" width="20" height="8" rx="2" fill="none" stroke="#FFF" stroke-width="2"/><circle cx="14" cy="14" r="1.4" fill="#FFF"/><circle cx="14" cy="26" r="1.4" fill="#FFF"/></svg>',
}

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
