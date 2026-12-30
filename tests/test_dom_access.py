"""Compare selector and receiver operations against the generated renderer."""
from importlib import import_module
import json
from pathlib import Path
import unittest

from pcc_js import runtime as js
from pcc_js.linked import linked_calls
from pcc_web import runtime as web
from pcc_web.runtime import _css_access
from pcc_web.runtime._support import _Cell, _Context, _Vector, PortableFault


def symbols():
    result = {}
    for package in (js, web):
        data = json.loads(Path(package.__file__).with_name('_source_map.json').read_bytes())
        for row in data['symbols']:
            name = row['symbol'].rsplit('_', 1)[0]
            if (row['unit']=='t2p_rt_css_selectors_ts' and name=='reads'
                    and row['python_name'].startswith('global_')):
                result['observations'] = row['python_name']
            if name in ('JsValue', 'JsDomDocument', 'JsDomNode', 'JsDomAttribute', 'JsBrowserDom',
                        'CssNode', 'CssData', 'CssSelectorReads', 'jsDomNode', 'matchAt',
                        'jsBrowserDomIndex'):
                result[name] = getattr(import_module(row['python_module']), row['python_name'])
    return result


ops = symbols()


def vector(items):
    return _Cell(_Vector([_Cell(item) for item in items], len(items)))


class DomAccess(unittest.TestCase):
    def setUp(self):
        self.ctx = _Context(False)
        self.reads = ops['CssSelectorReads'](0.0, vector([]), vector([]), vector([]))
        self.observations = _Cell(_Cell(self.reads))
        setattr(self.ctx, ops['observations'], self.observations)
        self.attribute = ops['JsDomAttribute']('class', 'a\tb\fc', '', '', 3.0)
        self.element = ops['JsDomNode'](0.0, 'DIV', 'div', 'http://www.w3.org/1999/xhtml', '',
                                        -1.0, vector([]), 0.0, vector([_Cell(self.attribute)]), -1.0)
        self.ref = _Cell(self.element)
        self.doc = _Cell(ops['JsDomDocument'](None, vector([self.ref]), 'no-quirks', None, 0, 0, None, None))
        self.kind = ops['CssNode']('string', 'ClassSelector', 'type', 0.0, vector([]))
        self.name = ops['CssNode']('string', 'b', 'name', 0.0, vector([]))
        root = ops['CssNode']('object', '', '', -1.0, vector([1.0, 2.0]))
        self.data = _Cell(ops['CssData'](vector([_Cell(root), _Cell(self.kind), _Cell(self.name)])))
        self.args = (self.data, vector([0.0]), 1.0, self.doc, 0.0)

    def compare(self, name, *args):
        def invoke(force):
            self.ctx._heap.force_collection = force
            try:
                return ops[name](self.ctx, *map(_Cell, args))
            except PortableFault as exc:
                return exc.code, str(exc)
            finally:
                self.assertFalse(self.ctx._heap.frames)

        actual = invoke(False)
        self.assertEqual(actual, invoke(True))
        return actual

    def test_single_selector_reads_live_attributes_and_namespace(self):
        for text, wanted, expected in [('a\tb\fc', 'b', True), ('a\vb', 'b', False),
                                       ('c\u00a0b', 'b', False), ('a\r\n你', '你', True),
                                       ('aa', 'a', False), ('', '', False)]:
            self.attribute._write(1, text)
            self.name._write(1, wanted)
            self.assertIs(self.compare('matchAt', *self.args), expected)
        self.kind._write(1, 'IdSelector')
        self.attribute._write(0, 'id')
        self.attribute._write(1, 'item')
        self.name._write(1, 'item')
        self.assertTrue(self.compare('matchAt', *self.args))
        self.kind._write(1, 'TypeSelector')
        self.name._write(1, 'DIV')
        self.assertTrue(self.compare('matchAt', *self.args))
        self.element._write(3, 'svg')
        self.assertFalse(self.compare('matchAt', *self.args))
        self.name._write(1, 'a|div')
        self.assertIsInstance(self.compare('matchAt', *self.args), tuple)

    def test_dependency_observation_and_bounds(self):
        self.reads._write(0, 1.0)
        self.assertIsNone(_css_access.match_at(self.observations, *map(_Cell, self.args)))
        self.assertTrue(self.compare('matchAt', *self.args))
        entries = self.reads._read(1).get().cells
        self.assertEqual(len(entries), 1)
        row = entries[0].get().get()
        self.assertEqual([row._read(i) for i in range(3)], [0.0, 'class', 3.0])
        self.assertEqual([cell.get() for cell in self.reads._read(2).get().cells],[0.])
        self.kind._write(1, 'TypeSelector')
        self.name._write(1, 'div')
        self.assertIsNone(_css_access.match_at(self.observations, *map(_Cell, self.args)))
        self.assertTrue(self.compare('matchAt', *self.args))
        self.assertIs(self.compare('jsDomNode', self.doc, 0.0), self.ref)
        for i in (-1.0, 0.5, 1.0, float('inf'), float('nan')):
            self.assertIsInstance(self.compare('jsDomNode', self.doc, i), tuple)

    def test_receiver_requires_current_realm_and_owner(self):
        # Registration, not position in a wrapper array, owns node identity.
        with linked_calls() as calls:
            web.Program(calls.state)
            dom = ('pcc_web.runtime','runtime/js/browser_dom.ts')
            string = lambda text: calls.core('jsString', text)
            def node(name,tag,parent,children):
                return calls.object(node_name=string(name),tag=string(tag),
                    namespace=string('http://www.w3.org/1999/xhtml'),
                    parent=calls.core('jsNumber',parent),attributes=calls.array([]),
                    children=calls.array(calls.core('jsNumber',i) for i in children))
            source = calls.object(document=calls.object(mode=string('no-quirks')),
                nodes=calls.array([node('#document','',-1.,[1.]),node('DIV','div',0.,[])]))
            realm = calls.call(*dom,'jsBrowserDom',source)
            other = calls.call(*dom,'jsBrowserXmlDocument',realm)
            element = calls.call(*dom,'jsBrowserDomNode',realm,1.)
            self.assertEqual(calls.call(*dom,'jsBrowserDomIndex',realm,element,'Element'),1.)
            self.assertEqual(calls.call(*dom,'jsBrowserDomIndex',realm,element,'Node'),1.)
            with self.assertRaisesRegex(PortableFault,'cross-document'):
                calls.call(*dom,'jsBrowserDomIndex',other,element,'Element')
            self.assertTrue(calls.core('jsSameValue',element,calls.call(*dom,'jsBrowserDomNode',realm,1.)))


if __name__ == '__main__':
    unittest.main()
