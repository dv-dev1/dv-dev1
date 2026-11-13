import re
import unittest
import xml.etree.ElementTree as ET

from terminal import CHAR_W, FONT_SIZE, LINES, build_svg

NS = "{http://www.w3.org/2000/svg}"


class TerminalSvgTest(unittest.TestCase):
    def setUp(self):
        self.svg = build_svg(LINES)
        self.root = ET.fromstring(self.svg)

    def test_valid_svg(self):
        self.assertEqual(self.root.get("width"), "880")
        self.assertIsNone(self.root.find(f".//{NS}script"))

    def test_contains_all_content(self):
        for cmd, out in LINES:
            self.assertIn(cmd, self.svg)
            self.assertIn(out, self.svg)

    def test_escapes_special_chars(self):
        svg = build_svg([("echo a&b", "<ok>")])
        ET.fromstring(svg)
        self.assertIn("a&amp;b", svg)
        self.assertIn("&lt;ok&gt;", svg)

    def test_rejects_line_too_wide(self):
        with self.assertRaises(ValueError):
            build_svg([("x" * 200, "y")])

    def test_single_cycle_duration(self):
        durs = {
            a.get("dur")
            for a in self.root.iter()
            if a.tag in (f"{NS}animate", f"{NS}animateTransform")
            and a.get("repeatCount") == "indefinite"
            and a.get("id") != "cursor-blink"
        }
        self.assertEqual(len(durs), 1, durs)
        blink = self.root.find(f".//{NS}animate[@id='cursor-blink']")
        self.assertEqual(blink.get("dur"), "1s")

    def test_clip_has_margin(self):
        texts = [t for cmd, out in LINES for t in (cmd, out)]
        clips = self.root.findall(f".//{NS}clipPath")
        self.assertEqual(len(clips), len(texts))
        for clip, text in zip(clips, texts):
            anim = clip.find(f"{NS}rect/{NS}animate")
            last = float(anim.get("values").split(";")[-1])
            self.assertGreaterEqual(last, len(text) * FONT_SIZE * CHAR_W + 8, text)

    def test_cursor_tracks_typing(self):
        xs = self.root.find(f".//{NS}animate[@id='cursor-x']").get("values").split(";")
        for cmd, _ in LINES:
            end = f"{28 + len('$ ' + cmd) * FONT_SIZE * CHAR_W:.2f}"
            self.assertIn(end, xs, cmd)

    def test_prompt_visible_when_cursor_reaches_row(self):
        appear = {}
        for t in self.root.iter(f"{NS}text"):
            if "".join(t.itertext()).strip() == "$":
                kts = t.find(f"{NS}animate").get("keyTimes").split(";")
                appear[float(t.get("y"))] = float(kts[1])
        rect = next(r for r in self.root.iter(f"{NS}rect") if r.find(f"{NS}animate[@id='cursor-x']") is not None)
        xa, ya = rect.findall(f"{NS}animate")[:2]
        xs, xk = xa.get("values").split(";"), xa.get("keyTimes").split(";")
        ys, yk = ya.get("values").split(";"), ya.get("keyTimes").split(";")
        self.assertEqual(xk, yk)
        line_start = f"{28 + 2 * FONT_SIZE * CHAR_W:.2f}"
        for x, y, k in zip(xs, ys, xk):
            if x == line_start:
                row_y = float(y) + FONT_SIZE - 1
                self.assertIn(row_y, appear, row_y)
                self.assertLessEqual(appear[row_y], float(k), f"cursor na linha {row_y} antes do $")

    def test_final_clip_reaches_right_edge(self):
        for clip in self.root.findall(f".//{NS}clipPath"):
            rect = clip.find(f"{NS}rect")
            last = float(rect.find(f"{NS}animate").get("values").split(";")[-1])
            self.assertGreaterEqual(last, 880 - float(rect.get("x")))

    def test_text_width_pinned_across_fonts(self):
        for t in self.root.iter(f"{NS}text"):
            if t.get("clip-path"):
                text = "".join(t.itertext())
                self.assertEqual(t.get("textLength"), f"{len(text) * FONT_SIZE * CHAR_W:.2f}", text)
                self.assertEqual(t.get("lengthAdjust"), "spacing")

    def test_spinner_has_label(self):
        frames = [t for t in self.root.iter(f"{NS}text") if "deploying" in "".join(t.itertext())]
        self.assertEqual(len(frames), 15)

    def test_deterministic(self):
        self.assertEqual(build_svg(LINES), build_svg(LINES))


if __name__ == "__main__":
    unittest.main()
