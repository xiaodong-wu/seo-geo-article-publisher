import runpy
import unittest
from pathlib import Path


check = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts" / "article_structure.py"))["article_structure_error"]
OPEN = '<article class="article-content"><div class="article-table-wrap">'
TABLE = '<table><thead><tr><th>Energy</th></tr></thead><tbody><tr><td>10.20 kWh</td></tr>'
END = '</tbody></table></div>'
AFTER = '<p>Explanation</p><h2>FAQ</h2></article>'


class ArticleStructureTests(unittest.TestCase):
    def test_source_and_host_wrapped_tables(self):
        for html in (
            OPEN + TABLE + END + AFTER,
            OPEN + '<div style="overflow:auto">' + TABLE + END + '</div>' + AFTER,
            OPEN + '<table><tr><td><p>Cell<br>line</p></td></tr></table></div>' + AFTER,
            OPEN + TABLE + END + '<div class="article-table-wrap">' + TABLE + END + AFTER,
        ):
            with self.subTest(html=html):
                self.assertEqual(check('<header><div></header>' + html + '<footer><table>'), "")

    def test_reject_incomplete_crossed_or_late_closing_tags(self):
        for html in (
            OPEN + TABLE + AFTER,
            OPEN + TABLE + '</table></div>' + AFTER,
            OPEN + TABLE + '</tbody></table>' + AFTER,
            OPEN + TABLE + '</tbody></div></table>' + AFTER,
            OPEN + TABLE + '<p>Explanation</p>' + END + AFTER,
            OPEN + TABLE + 'absent cell' + END + AFTER,
            OPEN + TABLE + END,
            OPEN + '<table/></div>' + AFTER,
            OPEN + TABLE + END + '</div>' + AFTER,
        ):
            with self.subTest(html=html):
                self.assertIn("Article structure", check(html))
