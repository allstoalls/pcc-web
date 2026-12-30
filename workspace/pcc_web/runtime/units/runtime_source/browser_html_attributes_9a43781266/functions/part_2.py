# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125 = False
def fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
        local_t2p_l61_2f58a2b6a6_2 = local_t2p_l61_2f58a2b6a6_2._value if not local_t2p_l61_2f58a2b6a6_2._state else local_t2p_l61_2f58a2b6a6_2.get()
        local_t2p_l62_b3013a9588_3 = local_t2p_l62_b3013a9588_3._value if not local_t2p_l62_b3013a9588_3._state else local_t2p_l62_b3013a9588_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125, unit_466760dbac82, unit_63336971e538, unit_ac2a4879f67a, unit_b4af222421c8, unit_c234f01b7e3f, unit_c4871a41a0ae, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_4 as unit_b4af222421c8
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_html_attributes_ts_childL_431c37a125 = True
    try:
        value_5 = local_t2p_l61_2f58a2b6a6_2
        value_6 = local_t2p_l59_1390630493_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l60_9f8a8b22eb_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l62_b3013a9588_3
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                value_17 = capture2._value if not capture2._state else capture2.get()
                value_18 = _Cell(value_17)
                return value_12(value_14, value_16, value_18)
            return _Function(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8, invoke, clone, state._function_code(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ee783aa2c8), (state, capture0, capture1, capture2,))
        value_19 = value_12(value_7, value_9, value_11)
        value_20 = value_19
        def value_21():
            def invoke(argument0, argument1):
                return unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_21()
            return _Function(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1, invoke, clone, state._function_code(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1), (state, ))
        value_22 = value_21()
        value_23 = value_22
        value_24 = local_t2p_l59_1390630493_0
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l60_9f8a8b22eb_1
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l62_b3013a9588_3
        value_29 = _Cell(value_28)
        def value_30(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                value_33 = capture1._value if not capture1._state else capture1.get()
                value_34 = _Cell(value_33)
                value_35 = capture2._value if not capture2._state else capture2.get()
                value_36 = _Cell(value_35)
                return value_30(value_32, value_34, value_36)
            return _Function(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33, invoke, clone, state._function_code(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_e60f5f8b33), (state, capture0, capture1, capture2,))
        value_37 = value_30(value_25, value_27, value_29)
        value_38 = value_37
        value_39 = local_t2p_l59_1390630493_0
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l60_9f8a8b22eb_1
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l62_b3013a9588_3
        value_44 = _Cell(value_43)
        def value_45(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_46 = capture0._value if not capture0._state else capture0.get()
                value_47 = _Cell(value_46)
                value_48 = capture1._value if not capture1._state else capture1.get()
                value_49 = _Cell(value_48)
                value_50 = capture2._value if not capture2._state else capture2.get()
                value_51 = _Cell(value_50)
                return value_45(value_47, value_49, value_51)
            return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf), (state, capture0, capture1, capture2,))
        value_52 = value_45(value_40, value_42, value_44)
        value_53 = value_52
        def value_54():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_54()
            return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0), (state, ))
        value_55 = value_54()
        value_56 = value_55
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (value_20, value_23, value_38, value_53, value_56,))
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_57, True)
        value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_58, True)
        local_t2p_l63_db453540ac_59 = value_59
        value_61 = local_t2p_l63_db453540ac_59
        value_62 = value_61.tag
        value_63 = value_62 == 7
        if value_63:
            value_64 = None
            try:
                value_66 = local_t2p_l63_db453540ac_59
                if value_66.tag != 7:
                    raise PortableFault(1, None)
                value_67 = (value_66._payload[0] if type(value_66._payload) is tuple else value_66._payload[0].get())
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_65 = value_68
            except PortableFault as value_69:
                value_64 = value_69
                value_65 = None
            if value_64 is not None:
                raise value_64
            value_65._cell(10).value = True
        else:
            pass
        value_70 = local_t2p_l63_db453540ac_59
        return value_70
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42 = False
def fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42"
    if not _by_value:
        local_t2p_l71_410ee583b3_0 = local_t2p_l71_410ee583b3_0._value if not local_t2p_l71_410ee583b3_0._state else local_t2p_l71_410ee583b3_0.get()
        local_t2p_l72_8a8b358134_1 = local_t2p_l72_8a8b358134_1._value if not local_t2p_l72_8a8b358134_1._state else local_t2p_l72_8a8b358134_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42, unit_ddc2b1196e06
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42 = True
    try:
        value_3 = local_t2p_l71_410ee583b3_0
        value_4 = -(1.0)
        value_5 = local_t2p_l72_8a8b358134_1
        value_6 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718(state, value_3, value_4, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2 = False
def fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2(state, local_t2p_l78_74f2c69a00_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2"
    if not _by_value:
        local_t2p_l78_74f2c69a00_0 = local_t2p_l78_74f2c69a00_0._value if not local_t2p_l78_74f2c69a00_0._state else local_t2p_l78_74f2c69a00_0.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2, unit_0aef2788fb05, unit_1b146fe98089, unit_3fe2d36104ed, unit_557cc4ea44b0, unit_97cda5313dde, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c234f01b7e3f, unit_c2ac3f5fb2c9, unit_ddc2b1196e06, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_nodeLi_679ee606f2 = True
    try:
        value_2 = _WeakMap(state._heap)
        local_t2p_l79_e582939d8a_2 = value_2
        value_4 = local_t2p_l78_74f2c69a00_0
        value_5 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_4, "NodeList", True, True)
        local_t2p_l80_57d75c6e32_5 = value_5
        value_7 = local_t2p_l78_74f2c69a00_0
        value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_7, "Node", True, True)
        value_9 = local_t2p_l78_74f2c69a00_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l79_e582939d8a_2
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2, argument3):
                return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_8, "Node.prototype", "childNodes", "get", value_18, True)
        value_20 = local_t2p_l80_57d75c6e32_5
        def value_21():
            def invoke(argument0, argument1):
                return unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_21()
            return _Function(unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb, invoke, clone, state._function_code(unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ce15e8fbfb), (state, ))
        value_22 = value_21()
        value_23 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_20, "NodeList.prototype", "length", "get", value_22, True)
        value_24 = local_t2p_l80_57d75c6e32_5
        def value_25():
            def invoke(argument0, argument1):
                return unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_25()
            return _Function(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a, invoke, clone, state._function_code(unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_67f2e7ff0a), (state, ))
        value_26 = value_25()
        value_27 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_24, "NodeList.prototype", "item", "value", value_26, True)
        value_28 = local_t2p_l80_57d75c6e32_5
        def value_29():
            def invoke(argument0, argument1):
                return unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_29()
            return _Function(unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5, invoke, clone, state._function_code(unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d7e8418db5), (state, ))
        value_30 = value_29()
        value_31 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_28, "NodeList.prototype", "forEach", "value", value_30, True)
        value_32 = _Cell("Element")
        value_33 = _Cell("Document")
        value_34 = _Cell("DocumentFragment")
        value_35 = _Vector([value_32, value_33, value_34], 3)
        local_t2p_l81_ac80d6242e_35 = _Cell(value_35)
        value_37 = local_t2p_l81_ac80d6242e_35
        value_38 = value_37
        local_t2p_l82_620cd159b2_38 = value_38
        local_t2p_l83_8862fa430a_39 = 0.0
        while True:
            value_41 = local_t2p_l83_8862fa430a_39
            value_42 = local_t2p_l82_620cd159b2_38
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = len(value_43.cells)
            value_45 = int(value_44) & ((1 << 64) - 1)
            value_46 = float(value_45)
            value_47 = value_41 < value_46
            value_48 = value_47
            if not value_48:
                break
            try:
                value_49 = local_t2p_l82_620cd159b2_38
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49._value if not value_49._state else value_49.get()
                value_51 = local_t2p_l83_8862fa430a_39
                value_52 = value_51
                if math.isnan(value_52):
                    value_52 = 0
                elif math.isinf(value_52):
                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                else:
                    value_52 = int(value_52)
                value_53 = int(value_52) & ((1 << 64) - 1)
                if value_53 < 0 or value_53 >= len(value_50.cells):
                    raise PortableFault(1, None)
                value_54 = value_50.cells[value_53]
                value_54 = value_54._value if not value_54._state else value_54.get()
                local_t2p_l84_b80febd6a6_54 = value_54
                value_56 = local_t2p_l78_74f2c69a00_0
                value_57 = local_t2p_l84_b80febd6a6_54
                value_58 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_56, value_57, True, True)
                value_59 = local_t2p_l84_b80febd6a6_54
                value_60 = value_59 + ".prototype"
                value_61 = local_t2p_l78_74f2c69a00_0
                value_62 = _Cell(value_61)
                value_63 = local_t2p_l84_b80febd6a6_54
                value_64 = _Cell(value_63)
                def value_65(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_66 = capture0._value if not capture0._state else capture0.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture1._value if not capture1._state else capture1.get()
                        value_69 = _Cell(value_68)
                        return value_65(value_67, value_69)
                    return _Function(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602, invoke, clone, state._function_code(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602), (state, capture0, capture1,))
                value_70 = value_65(value_62, value_64)
                value_71 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_58, value_60, "querySelectorAll", "value", value_70, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_72 = local_t2p_l83_8862fa430a_39
                value_73 = value_72 + 1.0
                local_t2p_l83_8862fa430a_39 = value_73
            except _Continue:
                continue
            except _Break:
                break
        value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
        local_t2p_l85_d19e62c43f_74 = value_74
        value_76 = local_t2p_l80_57d75c6e32_5
        value_77 = value_76.tag
        value_78 = value_77 == 7
        if value_78:
            local_t2p_l86_e42fdd540d_78 = 0.0
            while True:
                value_80 = local_t2p_l86_e42fdd540d_78
                value_81 = local_t2p_l80_57d75c6e32_5
                if value_81.tag != 7:
                    raise PortableFault(1, None)
                value_82 = (value_81._payload[0] if type(value_81._payload) is tuple else value_81._payload[0].get())
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = len(value_85.cells)
                value_87 = int(value_86) & ((1 << 64) - 1)
                value_88 = float(value_87)
                value_89 = value_80 < value_88
                value_90 = value_89
                if not value_90:
                    break
                try:
                    value_91 = local_t2p_l80_57d75c6e32_5
                    if value_91.tag != 7:
                        raise PortableFault(1, None)
                    value_92 = (value_91._payload[0] if type(value_91._payload) is tuple else value_91._payload[0].get())
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92._value if not value_92._state else value_92.get()
                    value_94 = (value_93._fields[3].get() if value_93._addressed & (1 << 3) else value_93._fields[3])
                    if value_94 is None:
                        raise PortableFault(1, None)
                    value_95 = value_94._value if not value_94._state else value_94.get()
                    value_96 = local_t2p_l86_e42fdd540d_78
                    value_97 = value_96
                    if math.isnan(value_97):
                        value_97 = 0
                    elif math.isinf(value_97):
                        value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                    else:
                        value_97 = int(value_97)
                    value_98 = int(value_97) & ((1 << 64) - 1)
                    if value_98 < 0 or value_98 >= len(value_95.cells):
                        raise PortableFault(1, None)
                    value_99 = value_95.cells[value_98]
                    value_99 = value_99._value if not value_99._state else value_99.get()
                    local_t2p_l87_b8501ed3b0_99 = value_99
                    value_101 = local_t2p_l87_b8501ed3b0_99
                    if value_101 is None:
                        raise PortableFault(1, None)
                    value_102 = value_101._value if not value_101._state else value_101.get()
                    value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
                    local_t2p_l88_53a4f681e3_103 = value_103
                    value_105 = local_t2p_l88_53a4f681e3_103
                    value_106 = local_t2p_l85_d19e62c43f_74
                    value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_105, value_106, True)
                    if value_107:
                        value_108 = "values"
                    else:
                        value_109 = local_t2p_l88_53a4f681e3_103
                        value_110 = value_109.tag
                        value_111 = value_110 == 4
                        if value_111:
                            value_113 = local_t2p_l88_53a4f681e3_103
                            if value_113.tag != 4:
                                raise PortableFault(1, None)
                            value_114 = (value_113._payload[0] if type(value_113._payload) is tuple else value_113._payload[0].get())
                            value_112 = value_114
                        else:
                            value_112 = ""
                        value_108 = value_112
                    local_t2p_l89_8ab40717a2_114 = value_108
                    value_116 = local_t2p_l89_8ab40717a2_114
                    value_117 = value_116 == "values"
                    value_118 = value_117
                    if not value_117:
                        value_119 = local_t2p_l89_8ab40717a2_114
                        value_120 = value_119 == "keys"
                        value_118 = value_120
                    value_121 = value_118
                    if not value_118:
                        value_122 = local_t2p_l89_8ab40717a2_114
                        value_123 = value_122 == "entries"
                        value_121 = value_123
                    if value_121:
                        value_124 = None
                        try:
                            value_126 = local_t2p_l87_b8501ed3b0_99
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126._value if not value_126._state else value_126.get()
                            value_125 = value_127
                        except PortableFault as value_128:
                            value_124 = value_128
                            value_125 = None
                        value_129 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
                        value_129 = value_129._value if not value_129._state else value_129.get()
                        value_130 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_129, True)
                        value_131 = local_t2p_l89_8ab40717a2_114
                        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_130, value_131, True)
                        if value_124 is not None:
                            raise value_124
                        value_125._cell(1).value = value_132
                        value_133 = None
                        try:
                            value_135 = local_t2p_l87_b8501ed3b0_99
                            if value_135 is None:
                                raise PortableFault(1, None)
                            value_136 = value_135._value if not value_135._state else value_135.get()
                            value_134 = value_136
                        except PortableFault as value_137:
                            value_133 = value_137
                            value_134 = None
                        if value_133 is not None:
                            raise value_133
                        value_134._cell(8).value = ""
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_138 = local_t2p_l86_e42fdd540d_78
                    value_139 = value_138 + 1.0
                    local_t2p_l86_e42fdd540d_78 = value_139
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        return None
    except _Return as returned:
        return returned.value
