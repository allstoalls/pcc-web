"""Compare the bound CSS operations with the checked generated path."""
import json
import unittest
from importlib import import_module
from pathlib import Path

from pcc_web import runtime
from pcc_web.runtime._support import PortableFault, _Cell, _Context, _Vector


def operations():
    source = Path(runtime.__file__).parent / "_source_map.json"
    result = {}
    for row in json.loads(source.read_bytes())["symbols"]:
        if row["python_name"].startswith("global_"):
            continue
        if row["unit"] in ("t2p_rt_css_cascade_ts", "t2p_rt_css_data_ts", "t2p_rt_css_selectors_ts", "t2p_rt_browser_ascii_ts"):
            name = row["symbol"].rsplit("_", 1)[0]
            result[name] = getattr(import_module(row["python_module"]), row["python_name"])
    return result


ops = operations()


def vector(values):
    return _Cell(_Vector([_Cell(item) for item in values], len(values)))


class CssAccess(unittest.TestCase):
    def setUp(self):
        self.state = _Context(False)
        self.children = vector([1.0, 2.0, 3.0])
        self.nodes = [
            _Cell(ops["CssNode"]("object", "", "", -1.0, self.children)),
            _Cell(ops["CssNode"]("string", "first", "type", 0.0, vector([]))),
            _Cell(ops["CssNode"]("string", "duplicate", "type", 0.0, vector([]))),
            _Cell(ops["CssNode"]("array", "", "children", 0.0, vector([]))),
        ]
        self.data = _Cell(ops["CssData"](vector(self.nodes)))

    def compare(self, name, *args):
        def invoke(force):
            self.state._heap.force_collection = force
            try:
                return ops[name](self.state, *(_Cell(value) for value in args))
            except PortableFault as error:
                return (error.code, str(error))
            finally:
                self.assertFalse(self.state._heap.frames)

        value = invoke(False)
        self.assertEqual(value, invoke(True))
        return value

    def test_field_order_and_live_values(self):
        self.assertIs(self.compare("cssNode", self.data, 1.0), self.nodes[1])
        self.assertEqual(self.compare("cssString", self.data, 0.0, "type"), "first")
        self.assertEqual(self.compare("cssField", self.data, 0.0, "absent"), -1.0)
        self.assertIs(self.compare("cssItems", self.data, 3.0), self.nodes[3].get()._read(4))
        self.nodes[1].get()._cell(1).value = "changed"
        self.assertEqual(self.compare("cssString", self.data, 0.0, "type"), "changed")
        self.children.get().cells.reverse()
        self.assertEqual(self.compare("cssField", self.data, 0.0, "type"), 2.0)

    def test_declaration_name_observes_edits_and_custom_case(self):
        field = self.nodes[1].get()
        field._cell(2).value = "property"
        for raw, expected in [("COlor", "color"), ("--Mixed", "--Mixed"), ("İBLUE", "İblue")]:
            field._cell(1).value = raw
            self.assertEqual(self.compare("cssProperty", self.data, 0.0), expected)
        field._cell(2).value = "type"
        self.assertIsInstance(self.compare("cssProperty", self.data, 0.0), tuple)

    def test_invalid_data_preserves_faults(self):
        for index in [-1.0, 0.25, 4.0, float("nan"), float("inf")]:
            self.assertIsInstance(self.compare("cssNode", self.data, index), tuple)
        for op in ["cssItems", "cssText"]:
            self.assertIsInstance(self.compare(op, self.data, 0.0), tuple)
        self.assertIsInstance(self.compare("cssString", self.data, 0.0, "missing"), tuple)
        self.assertIsInstance(self.compare("cssField", self.data, 1.0, "type"), tuple)

    def test_selector_tokens_and_ascii_casing(self):
        for space in [" ", "\t", "\n", "\r", "\f", "\v", "\u00a0"]:
            text = "a" + space + "b"
            self.assertEqual(self.compare("word", text, "b"), space not in ("\v", "\u00a0"))
        self.assertFalse(self.compare("word", "a  b", ""))
        self.assertEqual(self.compare("identifier", "ID"), "ID")
        for text in ["a|b", "a\\b"]:
            self.assertIsInstance(self.compare("identifier", text), tuple)
        self.assertEqual(self.compare("jsBrowserAsciiLower", "AÄß📚"), "aÄß📚")
        self.assertEqual(self.compare("jsBrowserAsciiUpper", "aÄß📚"), "AÄß📚")


if __name__ == "__main__":
    unittest.main()
