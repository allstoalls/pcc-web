"""Exercise the linked text input prototype and the native UTF-16 edit path."""
import unittest

from pcc_js.linked import linked_calls
from pcc_js.runtime._support import PortableFault
from pcc_web.runtime import Program


class InputSelection(unittest.TestCase):
    def test_password_uses_code_units_and_preserves_an_unchanged_value(self):
        with linked_calls() as js:
            Program(js.state)
            dom = ('pcc_web.runtime','runtime/js/browser_dom.ts')
            inputs = ('pcc_web.runtime','runtime/js/browser_inputs.ts')
            def string(value):
                return js.core('jsString',value)
            def number(value):
                return js.core('jsNumber',float(value))
            def element(tag,parent,children):
                return js.object(node_name=string(tag.upper() if tag else '#document'),
                    tag=string(tag),namespace=string('http://www.w3.org/1999/xhtml'),
                    parent=number(parent),attributes=js.array([]),
                    children=js.array(number(i) for i in children))
            source = js.object(document=js.object(mode=string('no-quirks')),
                               nodes=js.array([element('',-1,[1]),element('input',0,[])]))
            realm = js.call(*dom,'jsBrowserDom',source)
            controls = js.call(*inputs,'jsBrowserInputs',realm)
            field = js.call(*dom,'jsBrowserDomNode',realm,1.)
            def selection():
                return tuple(js.core('jsGet',field,k)._read(0)
                             for k in ('selectionStart','selectionEnd','selectionDirection'))
            js.core('jsSet',field,'type',string('password'))
            self.assertEqual(selection(),(0,0,'none'))
            js.core('jsSet',field,'value',string('A😀B'))
            self.assertEqual(selection(),(4,4,'none'))
            js.core('jsCallMethod',field,'setSelectionRange',
                    js.arguments([number(1),number(3),string('backward')]))
            js.core('jsSet',field,'value',string('A😀B'))
            self.assertEqual(selection(),(1,3,'backward'))
            js.core('jsSet',field,'value',string('x\r\n😀'))
            self.assertEqual(selection(),(3,3,'none'))
            js.call(*inputs,'jsBrowserInputNativeValue',controls,1.,'A😀B')
            js.call(*inputs,'jsBrowserInputNativeRange',controls,1.,1.,3.)
            self.assertEqual(selection(),(1,3,'none'))
            with self.assertRaisesRegex(PortableFault,'invalid native input selection'):
                js.call(*inputs,'jsBrowserInputNativeRange',controls,1.,3.,5.)
            self.assertEqual(selection(),(1,3,'none'))
            js.core('jsSet',field,'type',string('file'))
            for name in ('selectionStart','selectionEnd','selectionDirection'):
                self.assertTrue(js.core('jsSameValue',js.core('jsGet',field,name),js.core('jsNull')))


if __name__ == '__main__':
    unittest.main()
