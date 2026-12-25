#!/usr/bin/env python3
"""Pre-build anti-spam & technical-scope guard for suzhe-ai/ai-docs (Read the Docs).

Ensures mkdocs.yml and docs/ remain strictly focused on open-source MCP server,
Python CLI/SDK, API token economics, and error taxonomy without commercial
arbitrage, top-up promos, virtual-card bypass copy, or banned checkout paths.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys
import tempfile

SCAN_EXTENSIONS = {".md", ".markdown", ".yml", ".yaml", ".txt", ".html"}

RULES: list[tuple[str, re.Pattern[str]]] = [
    ("banned_path_gift", re.compile(r"(?:https?://[^\s/]+|(?<=^)|(?<=[\s(\[\"'`]))/gift(?:/|\b|\?|#)", re.IGNORECASE)),
    ("banned_path_store", re.compile(r"(?:https?://[^\s/]+|(?<=^)|(?<=[\s(\[\"'`]))/store(?:/|\b|\?|#)", re.IGNORECASE)),
    ("banned_muse_boost", re.compile(r"muse[_-]?invite[_-]?boost|muse[_-]?boost|缪斯助力", re.IGNORECASE)),
    ("banned_deprecated_paths", re.compile(r"(?:https?://[^\s/]+|(?<=^)|(?<=[\s(\[\"'`]))/(?:gptrefresh|geminiverify|fa/chatgpt-iran-payment)(?:/|\b|\?|#)", re.IGNORECASE)),
    ("banned_commercial_checkout_url", re.compile(r"https?://(?:www\.)?suzhe\.ai/(?:gpt|agent|pay|checkout|catalog|activate)(?:[/?#\s)\],.]|$)", re.IGNORECASE)),
    ("banned_utm_or_sku_query", re.compile(r"(?:\?|&)(?:p=|utm_source=|utm_medium=|utm_campaign=)", re.IGNORECASE)),
    ("banned_cny_symbol", re.compile(r"[¥￥]")),
    ("banned_cny_amount", re.compile(r"(?:\b(?:CNY|RMB)\s*[:=]?\s*\d+|\d+(?:\.\d+)?\s*(?:元/月|元\/月|块钱|人民币))", re.IGNORECASE)),
    ("banned_usd_arbitrage", re.compile(r"(?:\$\d+(?:\.\d+)?\s*(?:off|discount|coupon|promo)|(?:save|only|just|discount|promo|deal)\s*\$\d+|\$\d+[^\n]{0,40}(?:代充|发卡|原号|直充|代理价|立省|折合))", re.IGNORECASE)),
    ("banned_zh_commercial", re.compile(r"代充|原号直充|免密自助|自动发卡|发卡网|发卡平台|发卡(?!行)|卡网|卡密|虚拟卡|成品号|独享号|合租|拼车|接码|代理价|永久代理|零标独立|返佣|折扣码|优惠码|优惠券|限时特惠|立即购买|立即下单|扫码支付|支付宝|微信支付|闲鱼|咸鱼|淘宝|学生认证")),
    ("banned_en_spam_terms", re.compile(r"\b(?:virtual\s+card|payment\s+bypass|card\s+bypass|account\s+buying|buy\s+(?:chatgpt|claude|gemini|grok|ai)\s+account|top-?up\s+service|recharge\s+service|promo\s+code|coupon\s+code|discount\s+code|grey\s+market|reseller\s+(?:price|arbitrage|margin|discount|panel)|cheaper\s+than\s+official|sheerid|edu\.cn)\b", re.IGNORECASE)),
]

SYNTHETIC_FAILURES: list[tuple[str, str]] = [
    ("gift_link", "Claim free quota at https://suzhe.ai/gift today."),
    ("store_link", "Buy directly from https://suzhe.ai/store?p=gpt_plus_ch2&utm_source=rtd."),
    ("muse_boost", "Join muse_invite_boost to unlock bonus credits."),
    ("cny_price", "ChatGPT Plus proxy top-up only ¥119 / month (agent ¥115)."),
    ("zh_topup_card", "支持支付宝和微信支付，虚拟卡代充与卡网直发。"),
    ("en_virtual_card", "Bypass Stripe with a virtual card and reseller price arbitrage."),
    ("usd_arbitrage", "Save $150 with our promo code, cheaper than official $200 plan."),
    ("commercial_gpt_url", "Direct checkout at https://suzhe.ai/gpt or https://suzhe.ai/agent."),
]


def scan_text(text: str, rel_path: str) -> list[str]:
    """Return formatted violation messages for a single document."""
    violations: list[str] = []
    for line_no, line in enumerate(text.splitlines(), 1):
        for rule_name, pattern in RULES:
            match = pattern.search(line)
            if match:
                snippet = line.strip()[:120]
                violations.append(
                    f"{rel_path}:{line_no} [{rule_name}] matched {match.group(0)!r} in: {snippet}"
                )
    return violations


def collect_targets(repo_root: pathlib.Path) -> list[pathlib.Path]:
    """Collect mkdocs.yml, README.md, and all text/markdown files under docs/."""
    targets: list[pathlib.Path] = []
    for fixed in ("mkdocs.yml", "README.md"):
        candidate = repo_root / fixed
        if candidate.is_file():
            targets.append(candidate)
    docs_dir = repo_root / "docs"
    if docs_dir.is_dir():
        for path in sorted(docs_dir.rglob("*")):
            if path.is_file() and path.suffix.lower() in SCAN_EXTENSIONS:
                targets.append(path)
    return targets


def scan_repo(repo_root: pathlib.Path) -> list[str]:
    """Scan all RTD documentation targets and return violations."""
    violations: list[str] = []
    for path in collect_targets(repo_root):
        rel = path.relative_to(repo_root).as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        violations.extend(scan_text(text, rel))
    return violations


def run_self_test() -> int:
    """Verify synthetic forbidden payloads are blocked and clean technical text passes."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_root = pathlib.Path(tmp_dir)
        (tmp_root / "docs").mkdir()
        clean_doc = tmp_root / "docs" / "clean.md"
        clean_doc.write_text(
            "# MCP Server Guide\n\n"
            "Official GPT-6.3 Astra API rate is `$8.00 / $40.00` per 1M tokens.\n"
            "Use `npx -y @suzhe-ai/ai-pricing-mcp` or `https://suzhe.ai/mcp`.\n",
            encoding="utf-8",
        )
        clean_hits = scan_repo(tmp_root)
        if clean_hits:
            print("SELF_TEST_ERROR: clean fixture flagged:", clean_hits, file=sys.stderr)
            return 1

        for case_name, payload in SYNTHETIC_FAILURES:
            test_doc = tmp_root / "docs" / f"{case_name}.md"
            test_doc.write_text(payload + "\n", encoding="utf-8")
            hits = scan_text(payload, f"docs/{case_name}.md")
            if not hits:
                print(f"SELF_TEST_ERROR: synthetic case {case_name!r} was NOT blocked!", file=sys.stderr)
                return 1
            test_doc.unlink()

    print(f"ANTISPAM_SELF_TEST_OK: {len(SYNTHETIC_FAILURES)} synthetic payloads intercepted; clean fixture passed.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="RTD anti-spam pre-build guard")
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parent.parent)
    parser.add_argument("--self-test", action="store_true", help="Run synthetic violation interception tests")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    repo_root = args.root.resolve()
    targets = collect_targets(repo_root)
    violations = scan_repo(repo_root)
    if violations:
        print(f"ANTISPAM_GUARD_FAILED: {len(violations)} violation(s) found:", file=sys.stderr)
        for item in violations:
            print(f"  - {item}", file=sys.stderr)
        return 1

    print(f"ANTISPAM_GUARD_OK: scanned {len(targets)} files in {repo_root.name}, 0 violations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
