"""Check every fixed table against the pristine renderer's ordered output."""
import hashlib
from importlib import import_module
import inspect
import json
from pathlib import Path
import re
import unittest

from pcc_web import runtime
from pcc_web.runtime._support import _Cell, _Context, PortableFault


def builders():
    symbols = json.loads(Path(runtime.__file__).with_name('_source_map.json').read_bytes())['symbols']
    for row in symbols:
        name = row['symbol'].rsplit('_', 1)[0]
        if name in ('domProperties', 'browserWindowProperties'):
            yield name, getattr(import_module(row['python_module']), row['python_name'])


def snapshot(vector):
    result = []
    for cell in vector.cells:
        row = cell.get().get()
        data = [row._read(i) for i in range(len(row._fields))]
        value = data[7]
        data[7] = (value.tag, value._snapshot())
        if len(data) == 11:
            data[8:] = [tuple(item.get()._read(i) for i in range(5)) for item in data[8:]]
        result.append(data)
    return vector.capacity, result


def inventory():
    ctx = _Context(False)
    tables = []
    for name, build in sorted(builders()):
        labels = re.findall(r'== "([^"]+)"', inspect.getsource(build))
        for label in labels + ['<unknown>']:
            vector = build(ctx, _Cell(label)).get()
            tables.append((name, label, snapshot(vector)))
    return len(tables), sum(len(rows) for _, _, (_, rows) in tables), hashlib.sha256(
        repr(tables).encode('utf-8')).hexdigest()


# Ordered reference for 164 known labels and the two missing-label results.
EXPECTED = (166, 3049, '4004e7ae7152001b41156b62e18238abbe77bb2f5f395541effcee2c31dd2085')


class PropertyTables(unittest.TestCase):
    def test_all_labels_match_pristine_generation(self):
        self.assertEqual(inventory(), EXPECTED)

    def test_fresh_storage_even_in_same_realm(self):
        ctx = _Context(False)
        for name, build in builders():
            label = 'EventTarget.prototype' if name == 'domProperties' else 'Window.global'
            original = build(ctx, _Cell(label)).get()
            expected = snapshot(original)
            row = original.cells[0].get().get()
            row._cell(0).value = 'changed'
            if name == 'domProperties':
                row._read(8).get()._cell(0).value = 'changed'
            original.cells.reverse()
            for context in (ctx, _Context(False)):
                # Window.global includes NaN, which compares unequal to itself.
                actual = snapshot(build(context, _Cell(label)).get())
                self.assertEqual(repr(actual), repr(expected))
            self.assertFalse(ctx._heap.frames)

    def test_forced_checks_and_faults(self):
        ctx = _Context(False)
        for _, build in builders():
            ctx._heap.force_collection = False
            expected = snapshot(build(ctx, _Cell('EventTarget.prototype')).get())
            ctx._heap.force_collection = True
            self.assertEqual(snapshot(build(ctx, _Cell('EventTarget.prototype')).get()), expected)
            with self.assertRaises(PortableFault):
                build(ctx, _Cell(None, False))
            self.assertFalse(ctx._heap.frames)


if __name__ == '__main__':
    unittest.main()
