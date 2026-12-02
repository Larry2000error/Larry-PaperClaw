#!/usr/bin/env python3
from __future__ import annotations

import json
import re

from clients.llm_client import call_llm


def extract_author(body: str) -> str:
    match = re.search(r"\| \*\*作者\*\* \|([^|]+)\|", body or "")
    return match.group(1).strip() if match else "-"


def extract_institution(body: str) -> str:
    match = re.search(r"\| \*\*(?:单位|机构)\*\* \|([^|]+)\|", body or "")
    return match.group(1).strip() if match else "-"


def is_invalid_digest_field(value: str) -> bool:
    normalized = (value or "").strip()
    return normalized in {"", "-", "待提取", "未知", "Unknown", "N/A"}


def validate_papers_for_digest(papers: list[dict]) -> list[str]:
    errors: list[str] = []
    for paper in papers:
        title = extract_report_title(paper)
        authors = extract_author(paper.get("body") or "")
        institution = extract_institution(paper.get("body") or "")
        if is_invalid_digest_field(authors) or "et al." in authors:
            errors.append(f"{title}: 作者信息不合格")
        if is_invalid_digest_field(institution):
            errors.append(f"{title}: 单位信息不合格")
    return errors


def extract_report_title(issue: dict) -> str:
    body = issue.get("body") or ""
    match = re.search(r"^#\s*\[(\d{8})\]\s+(.+)$", body, re.MULTILINE)
    if match:
        return f"[{match.group(1)}] {match.group(2).strip()}"
    return issue.get("title") or ""


def extract_paper_date(issue: dict) -> str | None:
    for label in issue.get("labels", []):
        name = label.get("name", "") if isinstance(label, dict) else ""
        if re.fullmatch(r"\d{8}", name):
            return name

    body = issue.get("body") or ""
    body_match = re.search(r"\[(\d{8})\]", body)
    if body_match:
        return body_match.group(1)

    title_match = re.match(r"^\[(\d{8})\]\s+", issue.get("title") or "")
    return title_match.group(1) if title_match else None


def build_digest_with_llm(date: str, papers: list, stats: dict | None = None) -> str:
    items = []
    for i, paper in enumerate(papers, 1):
        labels = [label["name"] for label in paper.get("labels", []) if label["name"] not in [date, "日报"]]
        items.append(
            {
                "idx": i,
                "issue": paper["number"],
                "title": extract_report_title(paper),
                "authors": extract_author(paper.get("body") or ""),
                "institution": extract_institution(paper.get("body") or ""),
                "labels": labels,
                "url": paper["html_url"],
            }
        )

    prompt = (
        "你是遥感AI日报编辑。请基于给定论文列表输出严格JSON：\n"
        "{\n"
        '  "overview": "120-180字，概述今日研究趋势",\n'
        '  "highlights": ["3条，每条20-40字"],\n'
        '  "one_liners": [{"idx":1,"summary":"每篇一句话，25-45字"}],\n'
        '  "observations": ["2条，偏分析判断，每条24-48字"]\n'
        "}\n"
        "要求：中文、客观、不要编造细节。\n\n"
        f"日期: {date}\n候选: {json.dumps(items, ensure_ascii=False)}"
    )
    output = call_llm(prompt, max_tokens=1800, timeout=240)
    match = re.search(r"\{[\s\S]*\}", output)
    data = {"overview": "", "highlights": [], "one_liners": []}
    if match:
        try:
            data = json.loads(match.group(0))
        except Exception:
            pass

    one_liners = {
        item.get("idx"): item.get("summary", "")
        for item in data.get("one_liners", [])
        if isinstance(item, dict)
    }

    overview_text = data.get("overview") or "本期论文及其全文解读见下表。"
    candidate_count = (stats or {}).get("candidate_count")
    llm_selected_count = (stats or {}).get("llm_selected_count")
    included_count = len(items)

    if candidate_count is None:
        candidate_count = included_count
    if llm_selected_count is None:
        llm_selected_count = included_count

    counts_text = (
        f"今日共检索候选论文 {candidate_count} 篇；"
        f"关键词+LLM 智能匹配遥感交叉论文 {llm_selected_count} 篇；"
        f"最终纳入日报 {included_count} 篇。"
    )

    return render_digest(date, items, counts_text=counts_text, overview=overview_text,
                         highlights=data.get("highlights") or [p["title"] for p in items],
                         summaries=[one_liners.get(i) or "详见单篇精读。" for i in range(1, included_count + 1)],
                         observations=data.get("observations") or ["本期未生成额外的跨论文观察。"])


def render_digest(date, items, *, counts_text, overview, highlights, summaries, observations):
    """Canonical daily index; the linked paper issues own the full readings."""
    if len(summaries) != len(items):
        raise ValueError("Each paper needs one table summary")
    def cell(value):
        return " ".join(str(value).split()).replace("|", r"\|")

    lines = [f"# 日报 {date}", "", "## 📌 今日概况", "", counts_text, "", overview,
             "", "## ✨ 今日亮点", ""]
    lines.extend(f"- {highlight}" for highlight in highlights[:3])
    lines.append("")
    lines += ["## 🗂 今日文章列表", "", "| 标题 | 作者 | 单位 | 一句话概括 | Issue |", "|---|---|---|---|---|"]
    for paper, summary in zip(items, summaries):
        lines.append(
            f"| {cell(paper['title'])} | {cell(paper['authors'])} | {cell(paper['institution'])} | {cell(summary)} | [#{paper['issue']}]({paper['url']}) |"
        )

    lines += ["", "## 🔎 观察", ""]
    for observation in observations[:2]:
        lines.append(f"- {observation}")

    lines += ["", "---", "", "Powered by OpenClaw🦞"]
    return "\n".join(lines)
