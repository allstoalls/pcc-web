# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd = False
def fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd(state, local_t2p_l46_1d7e83e9bb_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd, unit_0b24df48531e, unit_1b146fe98089, unit_557cc4ea44b0, unit_ada849b1a10f
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_f as unit_0b24df48531e
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_8 as unit_ada849b1a10f
        _linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd = True
    try:
        value_2 = local_t2p_l46_1d7e83e9bb_0
        value_3 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_2, "HTMLScriptElement", True, True)
        local_t2p_l47_e24738c294_3 = value_3
        value_5 = local_t2p_l46_1d7e83e9bb_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        local_t2p_l48_6e13c3f6c3_13 = value_13
        value_15 = _Vector([], 0)
        local_t2p_l49_dfa465f779_15 = _Cell(value_15)
        value_17 = local_t2p_l49_dfa465f779_15
        value_18 = value_17
        local_t2p_l50_a93244f920_18 = value_18
        value_20 = local_t2p_l47_e24738c294_3
        value_21 = local_t2p_l46_1d7e83e9bb_0
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l48_6e13c3f6c3_13
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l50_a93244f920_18
        value_26 = _Cell(value_25)
        def value_27(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _Cell(value_28)
                value_30 = capture1._value if not capture1._state else capture1.get()
                value_31 = _Cell(value_30)
                value_32 = capture2._value if not capture2._state else capture2.get()
                value_33 = _Cell(value_32)
                return value_27(value_29, value_31, value_33)
            return _Function(unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f, invoke, clone, state._function_code(unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f), (state, capture0, capture1, capture2,))
        value_34 = value_27(value_22, value_24, value_26)
        value_35 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_20, "HTMLScriptElement.prototype", "async", "get", value_34, True)
        value_36 = local_t2p_l47_e24738c294_3
        value_37 = local_t2p_l46_1d7e83e9bb_0
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l50_a93244f920_18
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _Cell(value_42)
                value_44 = capture1._value if not capture1._state else capture1.get()
                value_45 = _Cell(value_44)
                return value_41(value_43, value_45)
            return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566), (state, capture0, capture1,))
        value_46 = value_41(value_38, value_40)
        value_47 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_36, "HTMLScriptElement.prototype", "async", "set", value_46, True)
        value_48 = local_t2p_l47_e24738c294_3
        value_49 = local_t2p_l46_1d7e83e9bb_0
        value_50 = _Cell(value_49)
        def value_51(capture0):
            def invoke(argument1, argument2):
                return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _Cell(value_52)
                return value_51(value_53)
            return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3), (state, capture0,))
        value_54 = value_51(value_50)
        value_55 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_48, "HTMLScriptElement.prototype", "src", "set", value_54, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566(state, local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566"
    if not _by_value:
        local_t2p_l195_c327a541d6_0 = local_t2p_l195_c327a541d6_0._value if not local_t2p_l195_c327a541d6_0._state else local_t2p_l195_c327a541d6_0.get()
        local_t2p_l196_c7afb23433_1 = local_t2p_l196_c7afb23433_1._value if not local_t2p_l196_c7afb23433_1._state else local_t2p_l196_c7afb23433_1.get()
        local_t2p_l197_205f8a75d2_2 = local_t2p_l197_205f8a75d2_2._value if not local_t2p_l197_205f8a75d2_2._state else local_t2p_l197_205f8a75d2_2.get()
        local_t2p_l198_da5bf2b888_3 = local_t2p_l198_da5bf2b888_3._value if not local_t2p_l198_da5bf2b888_3._state else local_t2p_l198_da5bf2b888_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566, unit_a3f5c78ce292, unit_ada849b1a10f, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_8 as unit_ada849b1a10f
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566 = True
    try:
        value_5 = local_t2p_l195_c327a541d6_0
        value_6 = local_t2p_l197_205f8a75d2_2
        value_7 = unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc(state, value_5, value_6, True)
        local_t2p_l199_7c77063e68_7 = value_7
        value_9 = local_t2p_l198_da5bf2b888_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 == 0.0
        if value_14:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Missing async value", True)
            return value_15
        else:
            pass
        local_t2p_l200_41909c15b8_15 = False
        local_t2p_l201_6cec617665_16 = 0.0
        while True:
            value_18 = local_t2p_l201_6cec617665_16
            value_19 = local_t2p_l196_c7afb23433_1
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_18 < value_23
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = local_t2p_l196_c7afb23433_1
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l201_6cec617665_16
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_31 = value_27.cells[value_30]
                value_31 = value_31._value if not value_31._state else value_31.get()
                value_32 = local_t2p_l199_7c77063e68_7
                value_33 = value_31 == value_32
                if value_33:
                    local_t2p_l200_41909c15b8_15 = True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l201_6cec617665_16
                value_35 = value_34 + 1.0
                local_t2p_l201_6cec617665_16 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = local_t2p_l200_41909c15b8_15
        value_37 = not (value_36)
        if value_37:
            value_38 = local_t2p_l196_c7afb23433_1
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = local_t2p_l199_7c77063e68_7
            value_41 = value_39.capacity
            try:
                value_39.cells.append(_Cell(value_40))
                value_42 = len(value_39.cells)
                value_39.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                if value_39.capacity != value_41:
                    value_39.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_43 = local_t2p_l198_da5bf2b888_3
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = 0.0
        if math.isnan(value_45):
            value_45 = 0
        elif math.isinf(value_45):
            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
        else:
            value_45 = int(value_45)
        value_46 = int(value_45) & ((1 << 64) - 1)
        if value_46 < 0 or value_46 >= len(value_44.cells):
            raise PortableFault(1, None)
        value_47 = value_44.cells[value_46]
        value_47 = value_47._value if not value_47._state else value_47.get()
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_49 = local_t2p_l195_c327a541d6_0
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
            value_52 = local_t2p_l199_7c77063e68_7
            value_53 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_51, value_52, "async", "", True)
        else:
            value_54 = local_t2p_l195_c327a541d6_0
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
            value_57 = local_t2p_l199_7c77063e68_7
            value_58 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_56, value_57, "async", True)
        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_59
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded(state, local_t2p_l209_724b6680cc_0, local_t2p_l210_0f00f135c2_1, local_t2p_l211_804722c2e7_2, local_t2p_l212_c44a312e45_3, local_t2p_l213_82c75efeee_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded"
    if not _by_value:
        local_t2p_l209_724b6680cc_0 = local_t2p_l209_724b6680cc_0._value if not local_t2p_l209_724b6680cc_0._state else local_t2p_l209_724b6680cc_0.get()
        local_t2p_l210_0f00f135c2_1 = local_t2p_l210_0f00f135c2_1._value if not local_t2p_l210_0f00f135c2_1._state else local_t2p_l210_0f00f135c2_1.get()
        local_t2p_l211_804722c2e7_2 = local_t2p_l211_804722c2e7_2._value if not local_t2p_l211_804722c2e7_2._state else local_t2p_l211_804722c2e7_2.get()
        local_t2p_l212_c44a312e45_3 = local_t2p_l212_c44a312e45_3._value if not local_t2p_l212_c44a312e45_3._state else local_t2p_l212_c44a312e45_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded = True
    try:
        value_6 = local_t2p_l209_724b6680cc_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = local_t2p_l210_0f00f135c2_1
        value_10 = local_t2p_l212_c44a312e45_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_11 = value_9.invoke(value_10)
        value_12 = local_t2p_l211_804722c2e7_2
        value_13 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_8, value_11, value_12, True)
        local_t2p_l214_0cab2ba1c0_13 = value_13
        value_15 = local_t2p_l214_0cab2ba1c0_13
        value_16 = value_15.tag
        value_17 = value_16 == 1
        if value_17:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            value_18 = value_19
        else:
            value_20 = local_t2p_l214_0cab2ba1c0_13
            value_18 = value_20
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1(state, local_t2p_l228_6a7fb1bc94_0, local_t2p_l229_5aaa784563_1) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot assign to a read-only NodeList index", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, local_t2p_l406_d8306e591d_2, local_t2p_l407_abe4c55afc_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3"
    if not _by_value:
        local_t2p_l404_5f22ac6c13_0 = local_t2p_l404_5f22ac6c13_0._value if not local_t2p_l404_5f22ac6c13_0._state else local_t2p_l404_5f22ac6c13_0.get()
        local_t2p_l405_1e5446f27f_1 = local_t2p_l405_1e5446f27f_1._value if not local_t2p_l405_1e5446f27f_1._state else local_t2p_l405_1e5446f27f_1.get()
        local_t2p_l406_d8306e591d_2 = local_t2p_l406_d8306e591d_2._value if not local_t2p_l406_d8306e591d_2._state else local_t2p_l406_d8306e591d_2.get()
        local_t2p_l407_abe4c55afc_3 = local_t2p_l407_abe4c55afc_3._value if not local_t2p_l407_abe4c55afc_3._state else local_t2p_l407_abe4c55afc_3.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3, unit_4d89f1d7a209, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3 = True
    try:
        value_5 = local_t2p_l404_5f22ac6c13_0
        value_6 = local_t2p_l406_d8306e591d_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        local_t2p_l408_0278637f05_7 = value_7
        value_9 = local_t2p_l405_1e5446f27f_1
        value_10 = value_9 == "clear"
        if value_10:
            value_11 = None
            try:
                value_13 = local_t2p_l408_0278637f05_7
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_12 = value_14
            except PortableFault as value_15:
                value_11 = value_15
                value_12 = None
            value_16 = _Vector([], 0)
            local_t2p_l409_9f61996219_16 = _Cell(value_16)
            value_18 = local_t2p_l409_9f61996219_16
            value_19 = value_18
            if value_11 is not None:
                raise value_11
            value_12._cell(1).value = value_19
            value_20 = None
            try:
                value_22 = local_t2p_l408_0278637f05_7
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_21 = value_23
            except PortableFault as value_24:
                value_20 = value_24
                value_21 = None
            value_25 = _Vector([], 0)
            local_t2p_l410_988862de5b_25 = _Cell(value_25)
            value_27 = local_t2p_l410_988862de5b_25
            value_28 = value_27
            if value_20 is not None:
                raise value_20
            value_21._cell(2).value = value_28
            value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_29
        else:
            pass
        value_30 = local_t2p_l405_1e5446f27f_1
        value_31 = "Failed to execute '" + value_30
        value_32 = value_31 + "' on 'Storage': "
        local_t2p_l411_d1da75cbbd_32 = value_32
        value_34 = local_t2p_l407_abe4c55afc_3
        value_35 = local_t2p_l405_1e5446f27f_1
        value_36 = value_35 == "setItem"
        if value_36:
            value_37 = 2.0
        else:
            value_37 = 1.0
        value_38 = local_t2p_l411_d1da75cbbd_32
        value_39 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_34, value_37, value_38, True)
        value_40 = local_t2p_l405_1e5446f27f_1
        value_41 = value_40 == "key"
        if value_41:
            value_42 = local_t2p_l407_abe4c55afc_3
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = 0.0
            if math.isnan(value_44):
                value_44 = 0
            elif math.isinf(value_44):
                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
            else:
                value_44 = int(value_44)
            value_45 = int(value_44) & ((1 << 64) - 1)
            if value_45 < 0 or value_45 >= len(value_43.cells):
                raise PortableFault(1, None)
            value_46 = value_43.cells[value_45]
            value_46 = value_46._value if not value_46._state else value_46.get()
            value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_46, True)
            local_t2p_l412_d6f2a82f83_47 = value_47
            value_49 = local_t2p_l412_d6f2a82f83_47
            value_50 = local_t2p_l408_0278637f05_7
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = len(value_53.cells)
            value_55 = int(value_54) & ((1 << 64) - 1)
            value_56 = float(value_55)
            value_57 = value_49 < value_56
            if value_57:
                value_59 = local_t2p_l408_0278637f05_7
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = local_t2p_l412_d6f2a82f83_47
                value_64 = value_63
                if math.isnan(value_64):
                    value_64 = 0
                elif math.isinf(value_64):
                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                else:
                    value_64 = int(value_64)
                value_65 = int(value_64) & ((1 << 64) - 1)
                if value_65 < 0 or value_65 >= len(value_62.cells):
                    raise PortableFault(1, None)
                value_66 = value_62.cells[value_65]
                value_66 = value_66._value if not value_66._state else value_66.get()
                value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_66, True)
                value_58 = value_67
            else:
                value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_58 = value_68
            return value_58
        else:
            pass
        value_69 = local_t2p_l407_abe4c55afc_3
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = 0.0
        if math.isnan(value_71):
            value_71 = 0
        elif math.isinf(value_71):
            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
        else:
            value_71 = int(value_71)
        value_72 = int(value_71) & ((1 << 64) - 1)
        if value_72 < 0 or value_72 >= len(value_70.cells):
            raise PortableFault(1, None)
        value_73 = value_70.cells[value_72]
        value_73 = value_73._value if not value_73._state else value_73.get()
        value_74 = local_t2p_l411_d1da75cbbd_32
        value_75 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_73, value_74, True)
        local_t2p_l413_db0194291d_75 = value_75
        value_77 = local_t2p_l405_1e5446f27f_1
        value_78 = value_77 == "setItem"
        if value_78:
            value_80 = local_t2p_l407_abe4c55afc_3
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_82 = 1.0
            if math.isnan(value_82):
                value_82 = 0
            elif math.isinf(value_82):
                value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
            else:
                value_82 = int(value_82)
            value_83 = int(value_82) & ((1 << 64) - 1)
            if value_83 < 0 or value_83 >= len(value_81.cells):
                raise PortableFault(1, None)
            value_84 = value_81.cells[value_83]
            value_84 = value_84._value if not value_84._state else value_84.get()
            value_85 = local_t2p_l411_d1da75cbbd_32
            value_86 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_84, value_85, True)
            value_79 = value_86
        else:
            value_79 = ""
        local_t2p_l414_2e85eb511f_86 = value_79
        value_88 = -(1.0)
        local_t2p_l415_301f0c8f2d_88 = value_88
        local_t2p_l416_80449e707c_89 = 0.0
        while True:
            value_91 = local_t2p_l416_80449e707c_89
            value_92 = local_t2p_l408_0278637f05_7
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
            if value_94 is None:
                raise PortableFault(1, None)
            value_95 = value_94._value if not value_94._state else value_94.get()
            value_96 = len(value_95.cells)
            value_97 = int(value_96) & ((1 << 64) - 1)
            value_98 = float(value_97)
            value_99 = value_91 < value_98
            value_100 = value_99
            if not value_100:
                break
            try:
                value_101 = local_t2p_l408_0278637f05_7
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101._value if not value_101._state else value_101.get()
                value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103._value if not value_103._state else value_103.get()
                value_105 = local_t2p_l416_80449e707c_89
                value_106 = value_105
                if math.isnan(value_106):
                    value_106 = 0
                elif math.isinf(value_106):
                    value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                else:
                    value_106 = int(value_106)
                value_107 = int(value_106) & ((1 << 64) - 1)
                if value_107 < 0 or value_107 >= len(value_104.cells):
                    raise PortableFault(1, None)
                value_108 = value_104.cells[value_107]
                value_108 = value_108._value if not value_108._state else value_108.get()
                value_109 = local_t2p_l413_db0194291d_75
                value_110 = value_108 == value_109
                if value_110:
                    value_111 = local_t2p_l416_80449e707c_89
                    local_t2p_l415_301f0c8f2d_88 = value_111
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_112 = local_t2p_l416_80449e707c_89
                value_113 = value_112 + 1.0
                local_t2p_l416_80449e707c_89 = value_113
            except _Continue:
                continue
            except _Break:
                break
        value_114 = local_t2p_l405_1e5446f27f_1
        value_115 = value_114 == "getItem"
        if value_115:
            value_116 = local_t2p_l415_301f0c8f2d_88
            value_117 = value_116 < 0.0
            if value_117:
                value_119 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_118 = value_119
            else:
                value_120 = local_t2p_l408_0278637f05_7
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = (value_121._fields[2].get() if value_121._addressed & (1 << 2) else value_121._fields[2])
                if value_122 is None:
                    raise PortableFault(1, None)
                value_123 = value_122._value if not value_122._state else value_122.get()
                value_124 = local_t2p_l415_301f0c8f2d_88
                value_125 = value_124
                if math.isnan(value_125):
                    value_125 = 0
                elif math.isinf(value_125):
                    value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                else:
                    value_125 = int(value_125)
                value_126 = int(value_125) & ((1 << 64) - 1)
                if value_126 < 0 or value_126 >= len(value_123.cells):
                    raise PortableFault(1, None)
                value_127 = value_123.cells[value_126]
                value_127 = value_127._value if not value_127._state else value_127.get()
                value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_127, True)
                value_118 = value_128
            return value_118
        else:
            pass
        value_129 = local_t2p_l405_1e5446f27f_1
        value_130 = value_129 == "setItem"
        if value_130:
            value_131 = local_t2p_l415_301f0c8f2d_88
            value_132 = value_131 < 0.0
            if value_132:
                value_133 = local_t2p_l408_0278637f05_7
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133._value if not value_133._state else value_133.get()
                value_135 = (value_134._fields[1].get() if value_134._addressed & (1 << 1) else value_134._fields[1])
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135._value if not value_135._state else value_135.get()
                value_137 = local_t2p_l413_db0194291d_75
                value_138 = value_136.capacity
                try:
                    value_136.cells.append(_Cell(value_137))
                    value_139 = len(value_136.cells)
                    value_136.capacity = value_138 if value_139 <= value_138 else max(value_139, max(1, value_138 * 2))
                    if value_136.capacity != value_138:
                        value_136.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_140 = local_t2p_l408_0278637f05_7
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140._value if not value_140._state else value_140.get()
                value_142 = (value_141._fields[2].get() if value_141._addressed & (1 << 2) else value_141._fields[2])
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142._value if not value_142._state else value_142.get()
                value_144 = local_t2p_l414_2e85eb511f_86
                value_145 = value_143.capacity
                try:
                    value_143.cells.append(_Cell(value_144))
                    value_146 = len(value_143.cells)
                    value_143.capacity = value_145 if value_146 <= value_145 else max(value_146, max(1, value_145 * 2))
                    if value_143.capacity != value_145:
                        value_143.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            else:
                value_147 = None
                try:
                    value_149 = local_t2p_l408_0278637f05_7
                    if value_149 is None:
                        raise PortableFault(1, None)
                    value_150 = value_149._value if not value_149._state else value_149.get()
                    value_151 = (value_150._fields[2].get() if value_150._addressed & (1 << 2) else value_150._fields[2])
                    if value_151 is None:
                        raise PortableFault(1, None)
                    value_152 = value_151._value if not value_151._state else value_151.get()
                    value_148 = value_152
                except PortableFault as value_153:
                    value_147 = value_153
                    value_148 = None
                value_154 = local_t2p_l415_301f0c8f2d_88
                value_155 = value_154
                if math.isnan(value_155):
                    value_155 = 0
                elif math.isinf(value_155):
                    value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                else:
                    value_155 = int(value_155)
                value_156 = int(value_155) & ((1 << 64) - 1)
                value_157 = local_t2p_l414_2e85eb511f_86
                if value_147 is not None:
                    raise value_147
                if value_156 < 0 or value_156 >= len(value_148.cells):
                    raise PortableFault(1, None)
                value_148.cells[value_156].value = value_157
        else:
            value_158 = local_t2p_l415_301f0c8f2d_88
            value_159 = value_158 >= 0.0
            if value_159:
                value_160 = local_t2p_l415_301f0c8f2d_88
                value_161 = value_160 + 1.0
                local_t2p_l417_d86c330bbb_161 = value_161
                while True:
                    value_163 = local_t2p_l417_d86c330bbb_161
                    value_164 = local_t2p_l408_0278637f05_7
                    if value_164 is None:
                        raise PortableFault(1, None)
                    value_165 = value_164._value if not value_164._state else value_164.get()
                    value_166 = (value_165._fields[1].get() if value_165._addressed & (1 << 1) else value_165._fields[1])
                    if value_166 is None:
                        raise PortableFault(1, None)
                    value_167 = value_166._value if not value_166._state else value_166.get()
                    value_168 = len(value_167.cells)
                    value_169 = int(value_168) & ((1 << 64) - 1)
                    value_170 = float(value_169)
                    value_171 = value_163 < value_170
                    value_172 = value_171
                    if not value_172:
                        break
                    try:
                        value_173 = None
                        try:
                            value_175 = local_t2p_l408_0278637f05_7
                            if value_175 is None:
                                raise PortableFault(1, None)
                            value_176 = value_175._value if not value_175._state else value_175.get()
                            value_177 = (value_176._fields[1].get() if value_176._addressed & (1 << 1) else value_176._fields[1])
                            if value_177 is None:
                                raise PortableFault(1, None)
                            value_178 = value_177._value if not value_177._state else value_177.get()
                            value_174 = value_178
                        except PortableFault as value_179:
                            value_173 = value_179
                            value_174 = None
                        value_180 = local_t2p_l417_d86c330bbb_161
                        value_181 = value_180 - 1.0
                        value_182 = value_181
                        if math.isnan(value_182):
                            value_182 = 0
                        elif math.isinf(value_182):
                            value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                        else:
                            value_182 = int(value_182)
                        value_183 = int(value_182) & ((1 << 64) - 1)
                        value_184 = local_t2p_l408_0278637f05_7
                        if value_184 is None:
                            raise PortableFault(1, None)
                        value_185 = value_184._value if not value_184._state else value_184.get()
                        value_186 = (value_185._fields[1].get() if value_185._addressed & (1 << 1) else value_185._fields[1])
                        if value_186 is None:
                            raise PortableFault(1, None)
                        value_187 = value_186._value if not value_186._state else value_186.get()
                        value_188 = local_t2p_l417_d86c330bbb_161
                        value_189 = value_188
                        if math.isnan(value_189):
                            value_189 = 0
                        elif math.isinf(value_189):
                            value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                        else:
                            value_189 = int(value_189)
                        value_190 = int(value_189) & ((1 << 64) - 1)
                        if value_190 < 0 or value_190 >= len(value_187.cells):
                            raise PortableFault(1, None)
                        value_191 = value_187.cells[value_190]
                        value_191 = value_191._value if not value_191._state else value_191.get()
                        if value_173 is not None:
                            raise value_173
                        if value_183 < 0 or value_183 >= len(value_174.cells):
                            raise PortableFault(1, None)
                        value_174.cells[value_183].value = value_191
                        value_192 = None
                        try:
                            value_194 = local_t2p_l408_0278637f05_7
                            if value_194 is None:
                                raise PortableFault(1, None)
                            value_195 = value_194._value if not value_194._state else value_194.get()
                            value_196 = (value_195._fields[2].get() if value_195._addressed & (1 << 2) else value_195._fields[2])
                            if value_196 is None:
                                raise PortableFault(1, None)
                            value_197 = value_196._value if not value_196._state else value_196.get()
                            value_193 = value_197
                        except PortableFault as value_198:
                            value_192 = value_198
                            value_193 = None
                        value_199 = local_t2p_l417_d86c330bbb_161
                        value_200 = value_199 - 1.0
                        value_201 = value_200
                        if math.isnan(value_201):
                            value_201 = 0
                        elif math.isinf(value_201):
                            value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                        else:
                            value_201 = int(value_201)
                        value_202 = int(value_201) & ((1 << 64) - 1)
                        value_203 = local_t2p_l408_0278637f05_7
                        if value_203 is None:
                            raise PortableFault(1, None)
                        value_204 = value_203._value if not value_203._state else value_203.get()
                        value_205 = (value_204._fields[2].get() if value_204._addressed & (1 << 2) else value_204._fields[2])
                        if value_205 is None:
                            raise PortableFault(1, None)
                        value_206 = value_205._value if not value_205._state else value_205.get()
                        value_207 = local_t2p_l417_d86c330bbb_161
                        value_208 = value_207
                        if math.isnan(value_208):
                            value_208 = 0
                        elif math.isinf(value_208):
                            value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                        else:
                            value_208 = int(value_208)
                        value_209 = int(value_208) & ((1 << 64) - 1)
                        if value_209 < 0 or value_209 >= len(value_206.cells):
                            raise PortableFault(1, None)
                        value_210 = value_206.cells[value_209]
                        value_210 = value_210._value if not value_210._state else value_210.get()
                        if value_192 is not None:
                            raise value_192
                        if value_202 < 0 or value_202 >= len(value_193.cells):
                            raise PortableFault(1, None)
                        value_193.cells[value_202].value = value_210
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_211 = local_t2p_l417_d86c330bbb_161
                        value_212 = value_211 + 1.0
                        local_t2p_l417_d86c330bbb_161 = value_212
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_213 = local_t2p_l408_0278637f05_7
                if value_213 is None:
                    raise PortableFault(1, None)
                value_214 = value_213._value if not value_213._state else value_213.get()
                value_215 = (value_214._fields[1].get() if value_214._addressed & (1 << 1) else value_214._fields[1])
                if value_215 is None:
                    raise PortableFault(1, None)
                value_216 = value_215._value if not value_215._state else value_215.get()
                value_217 = len(value_216.cells)
                value_218 = int(value_217) & ((1 << 64) - 1)
                value_219 = value_218 > 0
                if value_219:
                    value_220 = local_t2p_l408_0278637f05_7
                    if value_220 is None:
                        raise PortableFault(1, None)
                    value_221 = value_220._value if not value_220._state else value_220.get()
                    value_222 = (value_221._fields[1].get() if value_221._addressed & (1 << 1) else value_221._fields[1])
                    value_223 = local_t2p_l408_0278637f05_7
                    if value_223 is None:
                        raise PortableFault(1, None)
                    value_224 = value_223._value if not value_223._state else value_223.get()
                    value_225 = (value_224._fields[1].get() if value_224._addressed & (1 << 1) else value_224._fields[1])
                    if value_225 is None:
                        raise PortableFault(1, None)
                    value_226 = value_225._value if not value_225._state else value_225.get()
                    value_227 = len(value_226.cells)
                    value_228 = int(value_227) & ((1 << 64) - 1)
                    value_229 = value_228 - 1
                    value_230 = int(value_229) & ((1 << 64) - 1)
                    if value_222 is None:
                        raise PortableFault(1, None)
                    value_231 = value_222._value if not value_222._state else value_222.get()
                    if value_230 < 0 or value_230 > len(value_231.cells):
                        raise PortableFault(1, None)
                    for value_232 in value_231.cells[value_230:]:
                        value_232.clear()
                    del value_231.cells[value_230:]
                else:
                    pass
                value_233 = local_t2p_l408_0278637f05_7
                if value_233 is None:
                    raise PortableFault(1, None)
                value_234 = value_233._value if not value_233._state else value_233.get()
                value_235 = (value_234._fields[2].get() if value_234._addressed & (1 << 2) else value_234._fields[2])
                if value_235 is None:
                    raise PortableFault(1, None)
                value_236 = value_235._value if not value_235._state else value_235.get()
                value_237 = len(value_236.cells)
                value_238 = int(value_237) & ((1 << 64) - 1)
                value_239 = value_238 > 0
                if value_239:
                    value_240 = local_t2p_l408_0278637f05_7
                    if value_240 is None:
                        raise PortableFault(1, None)
                    value_241 = value_240._value if not value_240._state else value_240.get()
                    value_242 = (value_241._fields[2].get() if value_241._addressed & (1 << 2) else value_241._fields[2])
                    value_243 = local_t2p_l408_0278637f05_7
                    if value_243 is None:
                        raise PortableFault(1, None)
                    value_244 = value_243._value if not value_243._state else value_243.get()
                    value_245 = (value_244._fields[2].get() if value_244._addressed & (1 << 2) else value_244._fields[2])
                    if value_245 is None:
                        raise PortableFault(1, None)
                    value_246 = value_245._value if not value_245._state else value_245.get()
                    value_247 = len(value_246.cells)
                    value_248 = int(value_247) & ((1 << 64) - 1)
                    value_249 = value_248 - 1
                    value_250 = int(value_249) & ((1 << 64) - 1)
                    if value_242 is None:
                        raise PortableFault(1, None)
                    value_251 = value_242._value if not value_242._state else value_242.get()
                    if value_250 < 0 or value_250 > len(value_251.cells):
                        raise PortableFault(1, None)
                    for value_252 in value_251.cells[value_250:]:
                        value_252.clear()
                    del value_251.cells[value_250:]
                else:
                    pass
            else:
                pass
        value_253 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_253
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
