# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc = False
def fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
        local_t2p_l44_98e87f3811_1 = local_t2p_l44_98e87f3811_1._value if not local_t2p_l44_98e87f3811_1._state else local_t2p_l44_98e87f3811_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_c6954235e807
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        _linked_fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc = True
    try:
        value_3 = local_t2p_l43_afdf41e8b9_0
        value_4 = local_t2p_l44_98e87f3811_1
        value_5 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_3, value_4, True)
        local_t2p_l45_43479e4ff3_5 = value_5
        value_7 = local_t2p_l43_afdf41e8b9_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l45_43479e4ff3_5
        value_11 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_9, value_10, True)
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
        value_14 = value_13 != "script"
        if value_14:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            value_16 = -(1.0)
            return value_16
        else:
            pass
        value_17 = local_t2p_l45_43479e4ff3_5
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221 = False
def fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221(state, local_t2p_l90_7eadb0def4_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221"
    if not _by_value:
        local_t2p_l90_7eadb0def4_0 = local_t2p_l90_7eadb0def4_0._value if not local_t2p_l90_7eadb0def4_0._state else local_t2p_l90_7eadb0def4_0.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221, unit_1b146fe98089, unit_232313f05355, unit_3fe2d36104ed, unit_466760dbac82, unit_557cc4ea44b0, unit_63336971e538, unit_7dbcdaa0f0fa, unit_8be3088411c7, unit_97cda5313dde, unit_a3f5c78ce292, unit_b4af222421c8, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_2 as unit_8be3088411c7
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_4 as unit_b4af222421c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_ba5fa38221 = True
    try:
        value_2 = local_t2p_l90_7eadb0def4_0
        value_3 = unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd(state, value_2, True)
        value_4 = local_t2p_l90_7eadb0def4_0
        value_5 = unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_metaPr_22392494ef(state, value_4, True)
        value_6 = local_t2p_l90_7eadb0def4_0
        value_7 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2(state, value_6, True)
        value_8 = local_t2p_l90_7eadb0def4_0
        value_9 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906(state, value_8, True)
        value_10 = local_t2p_l90_7eadb0def4_0
        value_11 = unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_attrib_71ab7ab6bd(state, value_10, True)
        value_12 = _Cell("lang")
        value_13 = _Cell("title")
        value_14 = _Cell("dir")
        value_15 = _Vector([value_12, value_13, value_14], 3)
        local_t2p_l91_73f9084c56_15 = _Cell(value_15)
        value_17 = local_t2p_l91_73f9084c56_15
        value_18 = value_17
        local_t2p_l92_887e886a3b_18 = value_18
        value_20 = local_t2p_l90_7eadb0def4_0
        value_21 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_20, "HTMLElement", True, True)
        local_t2p_l93_bae8f70828_21 = value_21
        value_23 = _Vector([], 0)
        local_t2p_l94_457d2acd90_23 = _Cell(value_23)
        value_25 = local_t2p_l94_457d2acd90_23
        value_26 = value_25
        local_t2p_l95_83189293b8_26 = value_26
        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l96_15cb31a92e_28 = value_28
        value_30 = local_t2p_l96_15cb31a92e_28
        value_31 = value_30.tag
        value_32 = value_31 == 7
        if value_32:
            value_33 = local_t2p_l96_15cb31a92e_28
            if value_33.tag != 7:
                raise PortableFault(1, None)
            value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
            value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "DOMStringMap", True)
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_34, value_35, value_36, False, False, True, True)
        else:
            pass
        value_38 = local_t2p_l93_bae8f70828_21
        value_39 = local_t2p_l90_7eadb0def4_0
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l95_83189293b8_26
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l96_15cb31a92e_28
        value_44 = _Cell(value_43)
        def value_45(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_46 = capture0._value if not capture0._state else capture0.get()
                value_47 = _Cell(value_46)
                value_48 = capture1._value if not capture1._state else capture1.get()
                value_49 = _Cell(value_48)
                value_50 = capture2._value if not capture2._state else capture2.get()
                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                value_52 = _Cell(value_51)
                return value_45(value_47, value_49, value_52)
            return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488), (state, capture0, capture1, capture2,))
        value_53 = value_45(value_40, value_42, value_44)
        value_54 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_38, "HTMLElement.prototype", "dataset", "get", value_53, True)
        local_t2p_l97_710aa6b62f_54 = 0.0
        while True:
            value_56 = local_t2p_l97_710aa6b62f_54
            value_57 = local_t2p_l92_887e886a3b_18
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = len(value_58.cells)
            value_60 = int(value_59) & ((1 << 64) - 1)
            value_61 = float(value_60)
            value_62 = value_56 < value_61
            value_63 = value_62
            if not value_63:
                break
            try:
                value_64 = local_t2p_l92_887e886a3b_18
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = local_t2p_l97_710aa6b62f_54
                value_67 = value_66
                if math.isnan(value_67):
                    value_67 = 0
                elif math.isinf(value_67):
                    value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                else:
                    value_67 = int(value_67)
                value_68 = int(value_67) & ((1 << 64) - 1)
                if value_68 < 0 or value_68 >= len(value_65.cells):
                    raise PortableFault(1, None)
                value_69 = value_65.cells[value_68]
                value_69 = value_69._value if not value_69._state else value_69.get()
                local_t2p_l98_fb80d8a83a_69 = value_69
                value_71 = local_t2p_l93_bae8f70828_21
                value_72 = local_t2p_l98_fb80d8a83a_69
                value_73 = local_t2p_l90_7eadb0def4_0
                value_74 = _Cell(value_73)
                value_75 = local_t2p_l98_fb80d8a83a_69
                value_76 = _Cell(value_75)
                def value_77(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_78 = capture0._value if not capture0._state else capture0.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture1._value if not capture1._state else capture1.get()
                        value_81 = _Cell(value_80)
                        return value_77(value_79, value_81)
                    return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5), (state, capture0, capture1,))
                value_82 = value_77(value_74, value_76)
                value_83 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_71, "HTMLElement.prototype", value_72, "get", value_82, True)
                value_84 = local_t2p_l93_bae8f70828_21
                value_85 = local_t2p_l98_fb80d8a83a_69
                value_86 = local_t2p_l90_7eadb0def4_0
                value_87 = _Cell(value_86)
                value_88 = local_t2p_l98_fb80d8a83a_69
                value_89 = _Cell(value_88)
                def value_90(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_91 = capture0._value if not capture0._state else capture0.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture1._value if not capture1._state else capture1.get()
                        value_94 = _Cell(value_93)
                        return value_90(value_92, value_94)
                    return _Function(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6, invoke, clone, state._function_code(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6), (state, capture0, capture1,))
                value_95 = value_90(value_87, value_89)
                value_96 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_84, "HTMLElement.prototype", value_85, "set", value_95, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_97 = local_t2p_l97_710aa6b62f_54
                value_98 = value_97 + 1.0
                local_t2p_l97_710aa6b62f_54 = value_98
            except _Continue:
                continue
            except _Break:
                break
        value_99 = local_t2p_l90_7eadb0def4_0
        value_100 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_99, "Document", True, True)
        local_t2p_l99_92f082e013_100 = value_100
        value_102 = local_t2p_l99_92f082e013_100
        value_103 = local_t2p_l90_7eadb0def4_0
        value_104 = _Cell(value_103)
        def value_105(capture0):
            def invoke(argument1, argument2):
                return unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_106 = capture0._value if not capture0._state else capture0.get()
                value_107 = _Cell(value_106)
                return value_105(value_107)
            return _Function(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d, invoke, clone, state._function_code(unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d), (state, capture0,))
        value_108 = value_105(value_104)
        value_109 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_102, "Document.prototype", "title", "get", value_108, True)
        value_110 = local_t2p_l99_92f082e013_100
        value_111 = local_t2p_l90_7eadb0def4_0
        value_112 = _Cell(value_111)
        def value_113(capture0):
            def invoke(argument1, argument2):
                return unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_114 = capture0._value if not capture0._state else capture0.get()
                value_115 = _Cell(value_114)
                return value_113(value_115)
            return _Function(unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92, invoke, clone, state._function_code(unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_29804bdf92), (state, capture0,))
        value_116 = value_113(value_112)
        value_117 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_110, "Document.prototype", "title", "set", value_116, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, local_t2p_l190_f685e4f0ec_2, local_t2p_l191_cb775d94fb_3, local_t2p_l192_b4c235048b_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
        local_t2p_l189_8a5c294126_1 = local_t2p_l189_8a5c294126_1._value if not local_t2p_l189_8a5c294126_1._state else local_t2p_l189_8a5c294126_1.get()
        local_t2p_l190_f685e4f0ec_2 = local_t2p_l190_f685e4f0ec_2._value if not local_t2p_l190_f685e4f0ec_2._state else local_t2p_l190_f685e4f0ec_2.get()
        local_t2p_l191_cb775d94fb_3 = local_t2p_l191_cb775d94fb_3._value if not local_t2p_l191_cb775d94fb_3._state else local_t2p_l191_cb775d94fb_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f, unit_bc6bfd611a40, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f = True
    try:
        value_6 = local_t2p_l188_42f5e9db0d_0
        value_7 = local_t2p_l191_cb775d94fb_3
        value_8 = fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc(state, value_6, value_7, True)
        local_t2p_l193_447a231ebb_8 = value_8
        value_10 = local_t2p_l188_42f5e9db0d_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = local_t2p_l193_447a231ebb_8
        value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_12, value_13, "async", True)
        value_15 = value_14.tag
        value_16 = value_15 != 1
        if value_16:
            value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
            return value_17
        else:
            pass
        local_t2p_l194_cfeac37c04_17 = 0.0
        while True:
            value_19 = local_t2p_l194_cfeac37c04_17
            value_20 = local_t2p_l190_f685e4f0ec_2
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_19 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l190_f685e4f0ec_2
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l194_cfeac37c04_17
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_32 = value_28.cells[value_31]
                value_32 = value_32._value if not value_32._state else value_32.get()
                value_33 = local_t2p_l193_447a231ebb_8
                value_34 = value_32 == value_33
                if value_34:
                    value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
                    return value_35
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l194_cfeac37c04_17
                value_37 = value_36 + 1.0
                local_t2p_l194_cfeac37c04_17 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = local_t2p_l193_447a231ebb_8
        value_39 = local_t2p_l189_8a5c294126_1
        value_40 = value_38 >= value_39
        value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_40, True)
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
