#!/usr/bin/env python3
"""Audit source-map attribution and unverifiable-source boundaries.

The script only inspects repository Markdown files. It does not access the
network, upload content, read secrets, or modify files. It is a deterministic
guard against treating unreadable external articles as absorbed sources.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Sequence


ROOT = Path(__file__).resolve().parents[1]
PRODUCT_SOURCE_MAP = ROOT / "product-architecture-expert" / "references" / "source-map.md"
PRODUCT_SKILL_MD = ROOT / "product-architecture-expert" / "SKILL.md"
PRODUCT_ROUTING = ROOT / "product-architecture-expert" / "references" / "product-scenario-routing.md"
PAYMENT_SOURCE_MAP = ROOT / "payment-expert" / "references" / "source-map.md"
PAYMENT_SKILL_MD = ROOT / "payment-expert" / "SKILL.md"
PAYMENT_ROUTING = ROOT / "payment-expert" / "references" / "payment-scenario-routing.md"
PAYMENT_METHOD_CARDS = ROOT / "payment-expert" / "references" / "payment-method-cards.md"
PAYMENT_REFERENCES = ROOT / "payment-expert" / "references"
SENIOR_SOURCE_MAP = ROOT / "senior-software-architect" / "references" / "source-map.md"
SENIOR_SKILL_MD = ROOT / "senior-software-architect" / "SKILL.md"
SENIOR_WORKFLOW = ROOT / "senior-software-architect" / "references" / "external-knowledge-verification.md"
RESOURCE_DISTILLER_SOURCE_MAP = ROOT / "resource-capability-distiller" / "references" / "source-map.md"

RESOURCE_DISTILLER_SECTION_HEADING = "### Skill 蒸馏与压缩保真"
RESOURCE_DISTILLER_SECTION_TERMS = [
    "别再迷信什么蒸馏Skill，你需要的是工程化思维",
    "https://mp.weixin.qq.com/s/E-fcahXKL3x7zXKnJ5nZ8g",
    "作者：马佳彬",
    "发布时间：2026-07-01 18:00 +0800",
    "读取日期：2026-08-05",
    "读取状态：标题、作者、发布时间与正文已读取",
    "Codex 桌面内置浏览器",
    "https://github.com/majiabin2020/high-fidelity-de-ai-skill",
]
RESOURCE_DISTILLER_BOUNDARY_TERMS = [
    "固定评分阈值",
    "未把 Markdown harness、evaluator 或责任声明当作可执行测试",
    "未复制项目代码、数据集、文章原文",
    "未把来源项目作为运行时依赖",
]

COMMON_RULE_TERMS = [
    "Playwright 或等价浏览器自动化读取标题、作者、发布时间和正文",
    "公开 HTML 中可读取到标题、作者、发布时间和正文",
    "Playwright 尝试状态、公开 HTML 读取状态和读取日期",
    "未读取到正文、页面删除、只剩验证页或正文为空",
    "不得作为已吸收来源",
    "不代表原文逐字表述",
]

PRODUCT_RULE_TERMS = [
    *COMMON_RULE_TERMS,
    "不作为监管、合同、卡组织规则、财务准则或上线结论",
]

SENIOR_RULE_TERMS = [
    *COMMON_RULE_TERMS,
    "不作为生产、资金、安全、合规、外部 API、SDK、云产品、法规规则或上线结论",
]

COMMON_BOUNDARY_TERMS = [
    "不复制文章正文",
    "不得继续作为已吸收来源",
]

PRODUCT_BOUNDARY_TERMS = [
    *COMMON_BOUNDARY_TERMS,
    "不声称技能代表作者本人观点",
    "必须按最新公开来源",
    "合同或专业确认结果复核",
]

SENIOR_BOUNDARY_TERMS = [
    *COMMON_BOUNDARY_TERMS,
    "不声称技能代表外部作者",
    "必须按最新官方来源",
]

FRESHNESS_TERMS = [
    "不把读取日期当成当前核验日期",
    "不代表来源仍然最新可用",
    "外部知识时效性门禁",
    "来源、版本或发布日期",
    "核验日期",
    "确认方",
]

KNOWN_UNVERIFIABLE_URLS = {
    "https://mp.weixin.qq.com/s/vHJ7LlePC8o5qV84XVtU4Q": [
        "2026-05-26 Playwright 核验结果为页面已被发布者删除",
        "正文不可复核",
        "仅保留为历史索引线索",
        "不得作为已吸收来源",
    ],
}


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def line_no(text: str, needle: str) -> int:
    before = text.split(needle, 1)[0]
    return before.count("\n") + 1


def source_bullets(text: str) -> list[tuple[int, str]]:
    bullets: list[tuple[int, str]] = []
    for idx, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("- ") and "http" in stripped:
            bullets.append((idx, stripped))
    return bullets


URL_PATTERN = re.compile(
    r"""
    `(?P<backticked>https?://[^`]+)`
    |
    \[[^\]]+\]
    \(
        \s*
        (?:
            <(?P<angled>https?://[^>\s]+)>
            |
            (?P<inline>https?://(?:[^\s()]|\([^\s()]*\))+)
        )
        (?:\s+(?:"[^"]*"|'[^']*'|\([^)]*\)))?
        \s*
    \)
    """,
    re.VERBOSE,
)


def urls(line: str) -> list[str]:
    return [
        next(url for url in match.groupdict().values() if url is not None)
        for match in URL_PATTERN.finditer(line)
    ]


def has_date(text: str) -> bool:
    return bool(re.search(r"20\d{2}-\d{2}-\d{2}", text))


def audit_text(
    text: str,
    *,
    source_label: str,
    skill_text: str,
    skill_label: str,
    routing_text: str,
    routing_label: str,
    rule_terms: Sequence[str] = PRODUCT_RULE_TERMS,
    boundary_terms: Sequence[str] = PRODUCT_BOUNDARY_TERMS,
    routing_required: bool = True,
    require_freshness_terms: bool = False,
    require_product_unverifiable_url: bool = False,
) -> list[str]:
    failures: list[str] = []

    for term in rule_terms:
        if term not in text:
            failures.append(f"{source_label}: missing source reading rule term: {term}")

    for term in boundary_terms:
        if term not in text:
            failures.append(f"{source_label}: missing source boundary term: {term}")

    if require_freshness_terms:
        for term in FRESHNESS_TERMS:
            if term not in text:
                failures.append(f"{source_label}: missing freshness boundary term: {term}")

    if "references/source-map.md" not in skill_text:
        failures.append(f"{skill_label}: does not link source-map.md")

    if routing_required and "source-map.md" not in routing_text:
        failures.append(f"{routing_label}: payment routing does not link source-map.md")

    seen_urls: dict[str, int] = {}
    for lineno, bullet in source_bullets(text):
        bullet_urls = urls(bullet)
        if not bullet_urls:
            failures.append(f"{source_label}:{lineno}: source bullet has http text but no supported URL")
            continue

        for url in bullet_urls:
            if url in seen_urls:
                failures.append(
                    f"{source_label}:{lineno}: duplicate URL also appears at line {seen_urls[url]}: {url}"
                )
            seen_urls[url] = lineno

        is_wechat_article = "mp.weixin.qq.com" in bullet and "微信公众号文章" in bullet
        if is_wechat_article:
            has_supported_status = any(
                term in bullet
                for term in [
                    "公开内容用于参考",
                    "公开内容仅用于",
                    "Playwright 核验结果",
                ]
            )
            if not has_supported_status:
                failures.append(
                    f"{source_label}:{lineno}: WeChat article must state readable reference or Playwright audit status"
                )
            has_html_fallback_status = "公开 HTML" in bullet and has_supported_status
            if has_html_fallback_status:
                for required in ["Playwright", "标题、作者、发布时间和正文"]:
                    if required not in bullet:
                        failures.append(
                            f"{source_label}:{lineno}: HTML fallback source missing trace term: {required}"
                        )
                if not has_date(bullet):
                    failures.append(f"{source_label}:{lineno}: HTML fallback source must record read date")

        is_unverifiable = any(
            term in bullet
            for term in [
                "不可复核",
                "历史索引线索",
                "已被发布者删除",
                "只剩验证页",
            ]
        )
        if is_unverifiable:
            if "公开内容用于参考" in bullet or "公开内容仅用于" in bullet:
                failures.append(
                    f"{source_label}:{lineno}: unverifiable source must not be written as absorbed reference"
                )
            for required in ["Playwright 核验结果", "正文不可复核", "不得作为已吸收来源"]:
                if required not in bullet:
                    failures.append(
                        f"{source_label}:{lineno}: unverifiable source missing downgrade term: {required}"
                    )
            if not has_date(bullet):
                failures.append(f"{source_label}:{lineno}: unverifiable source must record audit date")

    if require_product_unverifiable_url:
        for url, required_terms in KNOWN_UNVERIFIABLE_URLS.items():
            if url not in text:
                failures.append(f"{source_label}: known unverifiable URL missing from source map: {url}")
                continue
            line_start = line_no(text, url)
            source_line = next((line for _, line in source_bullets(text) if url in line), "")
            for term in required_terms:
                if term not in source_line:
                    failures.append(f"{source_label}:{line_start}: known unverifiable source missing: {term}")

    if "公开内容用于参考多业务线清结算全局规划" in text:
        failures.append(f"{source_label}: stale attribution for deleted clearing article")

    return failures


def audit_resource_distiller_source_map(text: str) -> list[str]:
    failures: list[str] = []
    start = text.find(RESOURCE_DISTILLER_SECTION_HEADING)
    end = text.find("\n## 二、", start + 1) if start >= 0 else -1
    section = text[start:end] if start >= 0 and end >= 0 else ""
    for term in RESOURCE_DISTILLER_SECTION_TERMS:
        if term not in section:
            failures.append(f"resource distiller source entry missing: {term}")
    for term in RESOURCE_DISTILLER_BOUNDARY_TERMS:
        if term not in text:
            failures.append(f"resource distiller source boundary missing: {term}")
    return failures


def audit_current() -> list[str]:
    failures: list[str] = []
    failures.extend(
        audit_text(
            read(PRODUCT_SOURCE_MAP),
            source_label=rel(PRODUCT_SOURCE_MAP),
            skill_text=read(PRODUCT_SKILL_MD),
            skill_label=rel(PRODUCT_SKILL_MD),
            routing_text=read(PRODUCT_ROUTING),
            routing_label=rel(PRODUCT_ROUTING),
            rule_terms=PRODUCT_RULE_TERMS,
            boundary_terms=PRODUCT_BOUNDARY_TERMS,
            routing_required=False,
            require_freshness_terms=True,
            require_product_unverifiable_url=False,
        )
    )
    failures.extend(audit_resource_distiller_source_map(read(RESOURCE_DISTILLER_SOURCE_MAP)))
    failures.extend(
        audit_payment_provenance(read(PAYMENT_SOURCE_MAP), read(PAYMENT_METHOD_CARDS))
    )
    failures.extend(
        audit_payment_reference_attribution(
            [(rel(path), read(path)) for path in sorted(PAYMENT_REFERENCES.glob("*.md"))]
        )
    )
    failures.extend(
        audit_text(
            read(PAYMENT_SOURCE_MAP),
            source_label=rel(PAYMENT_SOURCE_MAP),
            skill_text=read(PAYMENT_SKILL_MD),
            skill_label=rel(PAYMENT_SKILL_MD),
            routing_text=read(PAYMENT_ROUTING),
            routing_label=rel(PAYMENT_ROUTING),
            rule_terms=PRODUCT_RULE_TERMS,
            boundary_terms=PRODUCT_BOUNDARY_TERMS,
            require_freshness_terms=True,
            require_product_unverifiable_url=True,
        )
    )
    failures.extend(
        audit_text(
            read(SENIOR_SOURCE_MAP),
            source_label=rel(SENIOR_SOURCE_MAP),
            skill_text=read(SENIOR_SKILL_MD),
            skill_label=rel(SENIOR_SKILL_MD),
            routing_text=read(SENIOR_WORKFLOW),
            routing_label=rel(SENIOR_WORKFLOW),
            rule_terms=SENIOR_RULE_TERMS,
            boundary_terms=SENIOR_BOUNDARY_TERMS,
            routing_required=False,
            require_freshness_terms=True,
        )
    )
    product_urls = set(re.findall(r"https?://[^`\s]+", read(PRODUCT_SOURCE_MAP)))
    payment_urls = set(re.findall(r"https?://[^`\s]+", read(PAYMENT_SOURCE_MAP)))
    for duplicate in sorted(product_urls & payment_urls):
        failures.append(f"source ownership duplicated between product and payment: {duplicate}")
    return failures


PAYMENT_EVIDENCE_ID = re.compile(
    r"`(C\d{2}|S[23]-[A-Z0-9]+-\d{3}|[A-Z][A-Z0-9]+-\d{3})`"
)
PAYMENT_UNVERIFIED_ATTRIBUTION = [
    (
        "unverified vendor document extraction",
        re.compile(
            r"(?is)(?:(?:提炼|整理|抽取|归纳|总结|依据|根据|参考).{0,40}(?:Formance|Highnote).{0,30}(?:官方)?文档|(?:Formance|Highnote).{0,30}(?:官方)?文档.{0,30}(?:提炼|整理|抽取|归纳|总结))"
        ),
    ),
    (
        "unverified public article extraction",
        re.compile(
            r"(?is)(?:(?:参考|依据|根据|提炼|来自).{0,50}(?:陈天宇宙)?公开文章|(?:陈天宇宙)?公开文章.{0,50}(?:提炼|整理|抽取|归纳|总结))"
        ),
    ),
]
PAYMENT_VENDOR_BOUNDARIES = {
    "formance-reference-patterns.md": [
        "D1",
        "`source-map.md`",
        "正文读取证据",
        "不得写成 Formance 官方结论",
        "## 待核验导航",
    ],
    "highnote-reference-patterns.md": [
        "D1",
        "`source-map.md`",
        "正文读取证据",
        "不得写成 Highnote 官方结论",
        "## 待核验导航",
    ],
}


def audit_payment_reference_attribution(references: Sequence[tuple[str, str]]) -> list[str]:
    failures: list[str] = []
    for label, text in references:
        for pattern_name, pattern in PAYMENT_UNVERIFIED_ATTRIBUTION:
            if pattern.search(text):
                failures.append(f"{label}: {pattern_name}")
        for filename, required_terms in PAYMENT_VENDOR_BOUNDARIES.items():
            if label.endswith(filename):
                for term in required_terms:
                    if term not in text:
                        failures.append(f"{label}: missing pending-source boundary: {term}")
    return failures


def audit_payment_provenance(source_text: str, method_text: str) -> list[str]:
    failures: list[str] = []
    for evidence_id in sorted(set(PAYMENT_EVIDENCE_ID.findall(method_text))):
        if evidence_id.startswith("PT-"):
            continue
        if f"`{evidence_id}`" not in source_text:
            failures.append(
                f"{rel(PAYMENT_SOURCE_MAP)}: unresolved method-card evidence id {evidence_id}"
            )
    for required in ["S1", "S2", "S3", "SHA-256", "冻结快照", "D1", "D2", "D3", "D4"]:
        if required not in source_text:
            failures.append(f"{rel(PAYMENT_SOURCE_MAP)}: missing provenance term {required}")
    return failures


KNOWN_BAD_URL = "https://mp.weixin.qq.com/s/vHJ7LlePC8o5qV84XVtU4Q"
KNOWN_GOOD_BULLET = (
    f"- 微信公众号文章《头部大厂，怎么做清结算全局规划，分享一个真实案例！》：`{KNOWN_BAD_URL}`。"
    "2026-05-26 Playwright 核验结果为页面已被发布者删除，正文不可复核；"
    "仅保留为历史索引线索，不得作为已吸收来源。"
)
READABLE_DEMO_URL = "https://" + "mp.weixin.qq.com/s/readable-demo"
ORDINARY_DEMO_URL = "https://" + "example.com/source-map-demo"
READABLE_BULLET = (
    f"- 微信公众号文章《已读取文章》：`{READABLE_DEMO_URL}`。公开内容用于参考支付账本观。"
)
MARKDOWN_READABLE_BULLET = (
    f"- 微信公众号文章《已读取文章》：[已读取文章]({READABLE_DEMO_URL} \"Source title\")。"
    "公开内容用于参考支付账本观。"
)
HTML_FALLBACK_DEMO_URL = "https://" + "mp.weixin.qq.com/s/html-fallback-demo"
HTML_FALLBACK_BULLET = (
    f"- 微信公众号文章《HTML 可读取文章》：`{HTML_FALLBACK_DEMO_URL}`。"
    "2026-05-26 已尝试 Playwright，当前浏览器通道加载为空白；"
    "随后通过公开 HTML 读取到标题、作者、发布时间和正文，公开内容用于参考复杂度治理。"
)
MARKDOWN_KNOWN_GOOD_BULLET = (
    "- 微信公众号文章《头部大厂，怎么做清结算全局规划，分享一个真实案例！》："
    f"[历史页面]({KNOWN_BAD_URL})。2026-05-26 Playwright 核验结果为页面已被发布者删除，正文不可复核；"
    "仅保留为历史索引线索，不得作为已吸收来源。"
)
VALID_FIXTURE = f"""# 公开资料来源与支付专项提炼边界

## 读取与归因规则

- 微信文章等动态页面必须先通过 Playwright 或等价浏览器自动化读取标题、作者、发布时间和正文；如果 Playwright 当前通道失败，但公开 HTML 中可读取到标题、作者、发布时间和正文，也可以写成“公开内容用于参考”，但条目必须同时记录 Playwright 尝试状态、公开 HTML 读取状态和读取日期。
- 未读取到正文、页面删除、只剩验证页或正文为空的条目，只能标为“当前不可复核”或“历史索引线索”，不得作为已吸收来源。
- 条目中的英文术语、分层名称和能力边界可能是 Skill 为统一输出做的标准化表达，不代表原文逐字表述；需要引用作者原话时必须重新读取正文并核对。
- 从文章吸收的内容只作为产品架构问题、检查项、路由和边界，不作为监管、合同、卡组织规则、财务准则或上线结论。
- 本文只记录历史读取状态和应用位置，不把读取日期当成当前核验日期，不代表来源仍然最新可用；具体任务涉及金融、合规、监管、云产品、SDK/API、外部服务、卡组织、ACH、银行、通道、税务或会计准则时，必须进入外部知识时效性门禁，按最新公开来源、官方规则、项目 lockfile、本地依赖树、合同或专业确认结果复核，并记录来源、版本或发布日期、核验日期和确认方。

## 已参考的公开来源

{READABLE_BULLET}
{HTML_FALLBACK_BULLET}
{KNOWN_GOOD_BULLET}
- 普通公开来源：`{ORDINARY_DEMO_URL}`。公开资料用于主题发现。

## 提炼边界

- 不复制文章正文、付费课程内容、书籍章节、原图、课件、原型或专有案例。
- 不声称技能代表作者本人观点。
- 对当前不可复核、已删除或只剩索引页的文章，不得继续作为已吸收来源；相关能力只能按通用方法、项目事实或其他可核验来源表达，并标明待核验。
- 外部规则具有时效性。引用法律法规、卡组织规则、Nacha/ACH、PCI DSS、银行/通道协议、税务、会计准则、云产品、SDK/API 或外部服务规则时，必须按最新公开来源、官方规则、项目 lockfile、本地依赖树、合同或专业确认结果复核，并记录来源、版本或发布日期、核验日期和确认方。
"""
VALID_SKILL_FIXTURE = "需要核对公开来源边界时读取 `references/source-map.md`。"
VALID_ROUTING_FIXTURE = "支付专项来源和归因边界见 `source-map.md`。"
VALID_SENIOR_FIXTURE = f"""# 架构师公开来源与应用记录

## 读取与归因规则

- 微信文章等动态页面必须先通过 Playwright 或等价浏览器自动化读取标题、作者、发布时间和正文；如果 Playwright 当前通道失败，但公开 HTML 中可读取到标题、作者、发布时间和正文，也可以写成“公开内容用于参考”，但条目必须同时记录 Playwright 尝试状态、公开 HTML 读取状态和读取日期。
- 未读取到正文、页面删除、只剩验证页或正文为空的条目，只能标为“当前不可复核”或“历史索引线索”，不得作为已吸收来源。
- 条目中的英文术语、分层名称和能力边界可能是 Skill 为统一输出做的标准化表达，不代表原文逐字表述。
- 从文章吸收的内容只作为工程判断问题、检查项、路由和边界，不作为生产、资金、安全、合规、外部 API、SDK、云产品、法规规则或上线结论。
- 本文用于记录历史来源，不把读取日期当成当前核验日期。
- 本文只记录历史读取状态和应用位置，不代表来源仍然最新可用；具体任务涉及外部 API、SDK、云产品、法规、安全基线或支付清算网络时，必须回到 `workflow.md` 的外部知识时效性门禁，重新记录来源、版本或发布日期、适用范围、核验日期和确认方。

## 已参考的公开来源

{HTML_FALLBACK_BULLET}

## 提炼边界

- 不复制文章正文、付费内容、仓库示例、站点图像、品牌表达、组织内部流程或外部脚本。
- 不声称技能代表外部作者、组织或云厂商观点。
- 对当前不可复核、已删除或只剩索引页的文章，不得继续作为已吸收来源。
- 外部 API、SDK、云产品、开源组件、法规标准和安全基线具有时效性。引用这类来源时，必须按最新官方来源、项目 lockfile、本地依赖树、合同或专业确认结果复核，并记录核验日期。
"""
VALID_RESOURCE_DISTILLER_FIXTURE = f"""# 资源炼技来源与吸收边界

{RESOURCE_DISTILLER_SECTION_HEADING}

- 标题：`别再迷信什么蒸馏Skill，你需要的是工程化思维`
- URL：<https://mp.weixin.qq.com/s/E-fcahXKL3x7zXKnJ5nZ8g>
- 作者：马佳彬
- 发布时间：2026-07-01 18:00 +0800
- 读取日期：2026-08-05
- 读取状态：标题、作者、发布时间与正文已读取。
- 读取方式：通过 Codex 桌面内置浏览器读取正文。
- 关联项目：<https://github.com/majiabin2020/high-fidelity-de-ai-skill>

## 二、官方项目与论文

## 四、未吸收

- 未吸收固定评分阈值。
- 未把 Markdown harness、evaluator 或责任声明当作可执行测试。
- 未复制项目代码、数据集、文章原文。
- 未把来源项目作为运行时依赖。
"""


def fixture_failures(name: str, source_text: str) -> list[str]:
    return audit_text(
        source_text,
        source_label=f"fixture:{name}",
        skill_text=VALID_SKILL_FIXTURE,
        skill_label=f"fixture:{name}:SKILL.md",
        routing_text=VALID_ROUTING_FIXTURE,
        routing_label=f"fixture:{name}:payment-scenario-routing.md",
    )


def run_self_test() -> list[str]:
    failures: list[str] = []
    bad_attribution_probes = [
        ("fixture:bad-formance-plain", "本文提炼 Formance 文档中的模式"),
        ("fixture:bad-formance-official", "本文整理 Formance 官方文档中的模式"),
        ("fixture:bad-highnote", "依据 Highnote 官方文档提炼产品模式"),
        ("fixture:bad-article", "根据陈天宇宙公开文章总结产品方法"),
    ]
    attribution_failures = audit_payment_reference_attribution(bad_attribution_probes)
    for label, _ in bad_attribution_probes:
        if not any(label in failure for failure in attribution_failures):
            failures.append(f"self-test payment attribution: probe passed: {label}")
    if audit_payment_reference_attribution(
        [("fixture:valid-payment-reference", "厂商文档正文和版本均为 PENDING，仅作待核验导航")]
    ):
        failures.append("self-test payment attribution: valid pending boundary should pass")
    missing_boundary = audit_payment_reference_attribution(
        [("payment-expert/references/formance-reference-patterns.md", "Formance 模式候选")]
    )
    if not any("missing pending-source boundary" in failure for failure in missing_boundary):
        failures.append("self-test payment attribution: missing vendor boundary was not detected")
    provenance_failures = audit_payment_provenance("`C02` `S1` `S2` `S3` SHA-256 冻结快照 D1 D2 D3 D4", "`C02` `PAY-003`")
    if not any("PAY-003" in failure for failure in provenance_failures):
        failures.append("self-test payment provenance: unresolved evidence id was not detected")
    valid_provenance = audit_payment_provenance(
        "`C02` `PAY-003` `S1` `S2` `S3` SHA-256 冻结快照 D1 D2 D3 D4",
        "`C02` `PAY-003`",
    )
    if valid_provenance:
        failures.append("self-test payment provenance: valid fixture should pass")
        failures.extend(valid_provenance)
    valid_failures = audit_text(
        VALID_FIXTURE,
        source_label="fixture:valid",
        skill_text=VALID_SKILL_FIXTURE,
        skill_label="fixture:valid:SKILL.md",
        routing_text=VALID_ROUTING_FIXTURE,
        routing_label="fixture:valid:payment-scenario-routing.md",
        require_freshness_terms=True,
    )
    if valid_failures:
        failures.append("self-test valid fixture should pass")
        failures.extend(valid_failures)

    inline_url = ORDINARY_DEMO_URL + "/path_(detail)"
    if urls(f"`{ORDINARY_DEMO_URL}` [带标题链接]({inline_url} \"Source title\")") != [
        ORDINARY_DEMO_URL,
        inline_url,
    ]:
        failures.append("self-test URL parser: backticked and inline URLs with title were not parsed")
    if urls(f"[尖括号链接](<{ORDINARY_DEMO_URL}/angled> 'Source title')") != [
        ORDINARY_DEMO_URL + "/angled"
    ]:
        failures.append("self-test URL parser: angled inline URL with title was not parsed")
    if urls("[未闭合链接](https://example.com/" + "a" * 4096):
        failures.append("self-test URL parser: unclosed inline URL was parsed")

    markdown_fixture = VALID_FIXTURE.replace(READABLE_BULLET, MARKDOWN_READABLE_BULLET).replace(
        KNOWN_GOOD_BULLET, MARKDOWN_KNOWN_GOOD_BULLET
    )
    markdown_failures = audit_text(
        markdown_fixture,
        source_label="fixture:markdown-links",
        skill_text=VALID_SKILL_FIXTURE,
        skill_label="fixture:markdown-links:SKILL.md",
        routing_text=VALID_ROUTING_FIXTURE,
        routing_label="fixture:markdown-links:payment-scenario-routing.md",
        require_freshness_terms=True,
    )
    if markdown_failures:
        failures.append("self-test markdown links should preserve readable and unverifiable attribution")
        failures.extend(markdown_failures)

    markdown_link_cases = [
        (
            "markdown-duplicate-url",
            markdown_fixture.replace(
                MARKDOWN_READABLE_BULLET,
                f"{MARKDOWN_READABLE_BULLET}\n{MARKDOWN_READABLE_BULLET}",
            ),
            "duplicate URL also appears",
        ),
        (
            "markdown-absorbed-unverifiable",
            markdown_fixture.replace(
                MARKDOWN_KNOWN_GOOD_BULLET,
                MARKDOWN_KNOWN_GOOD_BULLET.replace(
                    "仅保留为历史索引线索，不得作为已吸收来源",
                    "仅保留为历史索引线索，公开内容用于参考多业务线清结算全局规划，不得作为已吸收来源",
                ),
            ),
            "unverifiable source must not be written as absorbed reference",
        ),
    ]
    for name, source_text, expected in markdown_link_cases:
        case_failures = audit_text(
            source_text,
            source_label=f"fixture:{name}",
            skill_text=VALID_SKILL_FIXTURE,
            skill_label=f"fixture:{name}:SKILL.md",
            routing_text=VALID_ROUTING_FIXTURE,
            routing_label=f"fixture:{name}:payment-scenario-routing.md",
            require_freshness_terms=True,
        )
        if expected not in "\n".join(case_failures):
            failures.append(f"self-test {name}: expected failure containing {expected!r}")
            failures.extend(case_failures)

    senior_valid_failures = audit_text(
        VALID_SENIOR_FIXTURE,
        source_label="fixture:senior-valid",
        skill_text=VALID_SKILL_FIXTURE,
        skill_label="fixture:senior-valid:SKILL.md",
        routing_text=VALID_ROUTING_FIXTURE,
        routing_label="fixture:senior-valid:workflow.md",
        rule_terms=SENIOR_RULE_TERMS,
        boundary_terms=SENIOR_BOUNDARY_TERMS,
        routing_required=False,
        require_freshness_terms=True,
    )
    if senior_valid_failures:
        failures.append("self-test senior valid fixture should pass")
        failures.extend(senior_valid_failures)

    resource_valid_failures = audit_resource_distiller_source_map(VALID_RESOURCE_DISTILLER_FIXTURE)
    if resource_valid_failures:
        failures.append("self-test resource distiller valid fixture should pass")
        failures.extend(resource_valid_failures)
    for term in [*RESOURCE_DISTILLER_SECTION_TERMS, *RESOURCE_DISTILLER_BOUNDARY_TERMS]:
        case_failures = audit_resource_distiller_source_map(
            VALID_RESOURCE_DISTILLER_FIXTURE.replace(term, "", 1)
        )
        if not case_failures:
            failures.append(f"self-test resource distiller missing term passed: {term}")

    negative_cases = [
        (
            "product-missing-freshness-gate",
            VALID_FIXTURE.replace("外部知识时效性门禁", "外部知识检查"),
            "missing freshness boundary term: 外部知识时效性门禁",
        ),
        (
            "product-missing-current-verification-boundary",
            VALID_FIXTURE.replace("不代表来源仍然最新可用", "不代表来源永久可用"),
            "missing freshness boundary term: 不代表来源仍然最新可用",
        ),
        (
            "absorbed-unverifiable",
            VALID_FIXTURE.replace(
                KNOWN_GOOD_BULLET,
                KNOWN_GOOD_BULLET.replace(
                    "仅保留为历史索引线索，不得作为已吸收来源",
                    "仅保留为历史索引线索，公开内容用于参考多业务线清结算全局规划，不得作为已吸收来源",
                ),
            ),
            "unverifiable source must not be written as absorbed reference",
        ),
        (
            "missing-audit-date",
            VALID_FIXTURE.replace(
                KNOWN_GOOD_BULLET,
                KNOWN_GOOD_BULLET.replace("2026-05-26 Playwright 核验结果", "Playwright 核验结果"),
            ),
            "unverifiable source must record audit date",
        ),
        (
            "missing-downgrade-term",
            VALID_FIXTURE.replace(
                KNOWN_GOOD_BULLET,
                KNOWN_GOOD_BULLET.replace("不得作为已吸收来源", "不得作为正式来源"),
            ),
            "unverifiable source missing downgrade term: 不得作为已吸收来源",
        ),
        (
            "stale-deleted-clearing-attribution",
            VALID_FIXTURE.replace(
                READABLE_BULLET,
                READABLE_BULLET.replace("公开内容用于参考支付账本观", "公开内容用于参考多业务线清结算全局规划"),
            ),
            "stale attribution for deleted clearing article",
        ),
        (
            "duplicate-url",
            VALID_FIXTURE.replace(READABLE_BULLET, f"{READABLE_BULLET}\n{READABLE_BULLET}"),
            "duplicate URL also appears",
        ),
        (
            "wechat-missing-readable-or-audit-status",
            VALID_FIXTURE.replace(
                READABLE_BULLET,
                READABLE_BULLET.replace("公开内容用于参考支付账本观", "用于支付账本观"),
            ),
            "WeChat article must state readable reference or Playwright audit status",
        ),
        (
            "html-fallback-missing-playwright-trace",
            VALID_FIXTURE.replace(
                HTML_FALLBACK_BULLET,
                HTML_FALLBACK_BULLET.replace("已尝试 Playwright，", ""),
            ),
            "HTML fallback source missing trace term: Playwright",
        ),
        (
            "html-fallback-missing-date",
            VALID_FIXTURE.replace(
                HTML_FALLBACK_BULLET,
                HTML_FALLBACK_BULLET.replace("2026-05-26 ", ""),
            ),
            "HTML fallback source must record read date",
        ),
        (
            "html-fallback-missing-fields",
            VALID_FIXTURE.replace(
                HTML_FALLBACK_BULLET,
                HTML_FALLBACK_BULLET.replace("标题、作者、发布时间和正文", "正文"),
            ),
            "HTML fallback source missing trace term: 标题、作者、发布时间和正文",
        ),
        (
            "html-fallback-rule-wording-detected",
            VALID_FIXTURE.replace(
                HTML_FALLBACK_BULLET,
                HTML_FALLBACK_BULLET.replace("通过公开 HTML 读取到", "公开 HTML 中可读取到"),
            ).replace("2026-05-26 ", "", 1),
            "HTML fallback source must record read date",
        ),
    ]

    for name, source_text, expected in negative_cases:
        case_failures = audit_text(
            source_text,
            source_label=f"fixture:{name}",
            skill_text=VALID_SKILL_FIXTURE,
            skill_label=f"fixture:{name}:SKILL.md",
            routing_text=VALID_ROUTING_FIXTURE,
            routing_label=f"fixture:{name}:payment-scenario-routing.md",
            require_freshness_terms=True,
        )
        joined = "\n".join(case_failures)
        if not case_failures:
            failures.append(f"self-test {name}: expected failure but audit passed")
        elif expected not in joined:
            failures.append(f"self-test {name}: expected failure containing {expected!r}")
            failures.extend(case_failures)

    senior_negative_cases = [
        (
            "senior-missing-freshness-gate",
            VALID_SENIOR_FIXTURE.replace("外部知识时效性门禁", "外部知识检查"),
            "missing freshness boundary term: 外部知识时效性门禁",
        ),
        (
            "senior-missing-current-verification-boundary",
            VALID_SENIOR_FIXTURE.replace("不代表来源仍然最新可用", "不代表来源永久可用"),
            "missing freshness boundary term: 不代表来源仍然最新可用",
        ),
    ]
    for name, source_text, expected in senior_negative_cases:
        case_failures = audit_text(
            source_text,
            source_label=f"fixture:{name}",
            skill_text=VALID_SKILL_FIXTURE,
            skill_label=f"fixture:{name}:SKILL.md",
            routing_text=VALID_ROUTING_FIXTURE,
            routing_label=f"fixture:{name}:workflow.md",
            rule_terms=SENIOR_RULE_TERMS,
            boundary_terms=SENIOR_BOUNDARY_TERMS,
            routing_required=False,
            require_freshness_terms=True,
        )
        joined = "\n".join(case_failures)
        if not case_failures:
            failures.append(f"self-test {name}: expected failure but audit passed")
        elif expected not in joined:
            failures.append(f"self-test {name}: expected failure containing {expected!r}")
            failures.extend(case_failures)

    return failures


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="run embedded positive and negative fixtures for the source-map audit rules",
    )
    args = parser.parse_args(argv)

    failures = run_self_test() if args.self_test else audit_current()

    if failures:
        print("FAIL source map self-test" if args.self_test else "FAIL source map audit")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("OK source map self-test" if args.self_test else "OK source map audit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
