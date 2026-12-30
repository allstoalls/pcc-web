"""The stylesheet cascade and the script parser use the same desktop observations."""
import unittest

from pcc_js.linked import linked_calls
from pcc_js.runtime._support import _Cell, PortableFault
from pcc_web.runtime import Program


class MediaFeatures(unittest.TestCase):
    def test_placeholder_has_a_separate_style_and_full_selector_weight(self):
        with linked_calls() as js:
            Program(js.state)
            selectors = ('pcc_web.runtime', 'runtime/js/css_selectors.ts')
            data = [
                ('object','','',-1.), ('string','Selector','type',0.), ('array','','children',0.),
                ('object','','',2.), ('string','TypeSelector','type',3.), ('string','input','name',3.),
                ('object','','',2.), ('string','PseudoClassSelector','type',6.), ('string','focus','name',6.),
                ('object','','',2.), ('string','PseudoElementSelector','type',9.),
                ('string','placeholder','name',9.)
            ]
            syntax = js.call('pcc_web.runtime', 'runtime/js/css_data.ts', 'cssData',
                             *(js.arguments(column) for column in zip(*data)))
            row = js.object(node_name=js.core('jsString','INPUT'),tag=js.core('jsString','input'),
                            namespace=js.core('jsString','http://www.w3.org/1999/xhtml'),
                            parent=js.core('jsNumber',-1.),children=js.array([]),attributes=js.array([]))
            source = js.object(nodes=js.array([row]),document=js.object(mode=js.core('jsString','no-quirks')))
            doc = js.call('pcc_web.runtime','runtime/js/dom_document.ts','jsDomDocument',source)
            for active in (True,False,True):
                state = _Cell(js.function(*selectors,'CssSelectorObservation')(
                    True,-1.,0. if active else -1.,False,-1.))
                args = (syntax,0.,doc,0.,state)
                self.assertIs(js.call(*selectors,'cssMatchesPlaceholderObserved',*args),active)
                self.assertIs(js.call(*selectors,'cssMatchesObserved',*args),False)
            weight = js.call(*selectors,'cssSpecificity',syntax,0.).get()
            self.assertEqual([weight._read(i) for i in range(3)],[0.,1.,2.])

    def test_stylesheet_and_script_agree(self):
        # Recorded in the native sandbox by observe_desktop_media.cjs.
        cases = {'hover': ('hover', 'none'), 'any-hover': ('hover', 'none'),
                 'pointer': ('fine', 'coarse', 'none'), 'any-pointer': ('fine', 'coarse', 'none'),
                 'forced-colors': ('none', 'active')}
        with linked_calls() as js:
            Program(js.state)
            css = ('pcc_web.runtime', 'runtime/js/css_cascade.ts')
            env = _Cell(js.function(*css, 'CssEnvironment')(False, False, 640., 480.))

            def media(name, value):
                columns = [
                    ('object', '', '', -1.),
                    ('string', 'Feature', 'type', 0.),
                    ('string', name, 'name', 0.),
                ]
                if value:
                    columns += [('object', '', 'value', 0.), ('string', 'Identifier', 'type', 3.),
                                ('string', value, 'name', 3.)]
                else:
                    columns.append(('null', '', 'value', 0.))
                data = js.call('pcc_web.runtime', 'runtime/js/css_data.ts', 'cssData',
                               *(js.arguments(items) for items in zip(*columns)))
                item = _Cell(js.function(*css, 'CssCondition')(data, 0.))
                return js.call(*css, 'cssConditions', js.arguments([item]), env)

            for name, values in cases.items():
                for value in ('', *values):
                    query = '(' + name + (': ' + value if value else '') + ')'
                    expected = value == values[0] if value else values[0] != 'none'
                    with self.subTest(query=query):
                        result = js.call('pcc_web.runtime','runtime/js/browser_media_query.ts',
                                         'jsBrowserParseMedia',query).get()
                        self.assertEqual([result._read(i) for i in range(3)], [query,expected,expected])
                        self.assertIs(media(name, value), expected)
            with self.assertRaisesRegex(PortableFault, 'requires native environment'):
                media('hover', 'unknown')


if __name__ == '__main__':
    unittest.main()
