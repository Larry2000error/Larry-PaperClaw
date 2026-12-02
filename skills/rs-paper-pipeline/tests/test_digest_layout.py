import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from services.digest_builder import build_digest_with_llm
from services.paper_analysis import summarize_paper


class FormatContract(unittest.TestCase):
    def test_index_with_empty_editor_response(self):
        issue = dict(number=7, title="A | B", html_url="https://example.org/issues/7")
        with patch("services.digest_builder.call_llm", return_value=""):
            md = build_digest_with_llm("20261101", [issue])
        self.assertEqual([s for s in md.splitlines() if s.startswith("## ")], [
            "## 📌 今日概况", "## ✨ 今日亮点", "## 🗂 今日文章列表", "## 🔎 观察"])
        self.assertIn("| 标题 | 作者 | 单位 | 一句话概括 | Issue |", md)
        self.assertIn(r"| A \| B |", md)
        self.assertIn("[#7](https://example.org/issues/7)", md)

    def test_final_page_reaches_initial_and_repair_prompts(self):
        text = "[PDF p.1]\n" + "x" * 21000 + "\n[PDF p.31]\nFINAL_PAGE"
        first = "\n".join(f"A{i}: answer [PDF p.{31 if i < 10 else 99}]" for i in range(1, 11))
        with patch("services.paper_analysis.call_llm", side_effect=[
            "摘要翻译: translation\n" + first, "repaired [PDF p.31]"]) as llm:
            result = summarize_paper("T", "A", "abstract", text)
        self.assertEqual(result["q10"], "repaired [PDF p.31]")
        for call in llm.call_args_list:
            self.assertIn("FINAL_PAGE", call.args[0])
