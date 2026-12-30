# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647(state, local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, local_t2p_l250_56655f14ae_2, local_t2p_l251_ee109d0e5e_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647"
    if not _by_value:
        local_t2p_l248_babe08786a_0 = local_t2p_l248_babe08786a_0._value if not local_t2p_l248_babe08786a_0._state else local_t2p_l248_babe08786a_0.get()
        local_t2p_l249_fdaedc4341_1 = local_t2p_l249_fdaedc4341_1._value if not local_t2p_l249_fdaedc4341_1._state else local_t2p_l249_fdaedc4341_1.get()
        local_t2p_l250_56655f14ae_2 = local_t2p_l250_56655f14ae_2._value if not local_t2p_l250_56655f14ae_2._state else local_t2p_l250_56655f14ae_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647, unit_557cc4ea44b0, unit_c5fed1039dd5, unit_ddc2b1196e06, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647 = True
    try:
        value_5 = local_t2p_l248_babe08786a_0
        value_6 = local_t2p_l250_56655f14ae_2
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_5, value_6, True)
        local_t2p_l252_8ef0626be3_7 = value_7
        value_9 = local_t2p_l252_8ef0626be3_7
        value_10 = local_t2p_l250_56655f14ae_2
        value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_9, value_10, "Node", True)
        local_t2p_l253_976a7ba71d_11 = value_11
        value_13 = local_t2p_l250_56655f14ae_2
        value_14 = value_13.tag
        value_15 = value_14 != 7
        if value_15:
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l249_fdaedc4341_1
        value_18 = local_t2p_l250_56655f14ae_2
        if value_18.tag != 7:
            raise PortableFault(1, None)
        value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        if not isinstance(value_17, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
        value_21 = value_17.entries.get(id(value_19))
        if value_21 is None:
            value_22 = value_20
        else:
            value_22 = value_21[1]
        value_23 = value_22
        local_t2p_l254_9eb1c5a67d_23 = value_23
        value_25 = local_t2p_l254_9eb1c5a67d_23
        value_26 = value_25.tag
        value_27 = value_26 != 0
        if value_27:
            value_28 = local_t2p_l254_9eb1c5a67d_23
            return value_28
        else:
            pass
        value_29 = local_t2p_l252_8ef0626be3_7
        value_30 = local_t2p_l253_976a7ba71d_11
        value_31 = _Vector([], 0)
        local_t2p_l255_f3b5395029_31 = _Cell(value_31)
        value_33 = local_t2p_l255_f3b5395029_31
        value_34 = value_33
        value_35 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718(state, value_29, value_30, value_34, True)
        local_t2p_l256_f6bd75e590_35 = value_35
        value_37 = local_t2p_l249_fdaedc4341_1
        value_38 = local_t2p_l250_56655f14ae_2
        if value_38.tag != 7:
            raise PortableFault(1, None)
        value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
        value_40 = local_t2p_l256_f6bd75e590_35
        if not isinstance(value_37, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_37.check(state._heap, value_39, 1, "t2p: invalid weak-table handle")
        value_37.set_entry(value_39, value_40)
        value_41 = local_t2p_l256_f6bd75e590_35
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5"
    if not _by_value:
        local_t2p_l284_dfa7d30a39_0 = local_t2p_l284_dfa7d30a39_0._value if not local_t2p_l284_dfa7d30a39_0._state else local_t2p_l284_dfa7d30a39_0.get()
        local_t2p_l285_2425caa580_1 = local_t2p_l285_2425caa580_1._value if not local_t2p_l285_2425caa580_1._state else local_t2p_l285_2425caa580_1.get()
        local_t2p_l286_8dc26dbca8_2 = local_t2p_l286_8dc26dbca8_2._value if not local_t2p_l286_8dc26dbca8_2._state else local_t2p_l286_8dc26dbca8_2.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_c6954235e807, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5 = True
    try:
        value_5 = local_t2p_l284_dfa7d30a39_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = local_t2p_l284_dfa7d30a39_0
        value_9 = local_t2p_l286_8dc26dbca8_2
        value_10 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_8, value_9, True)
        value_11 = local_t2p_l285_2425caa580_1
        value_12 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_7, value_10, value_11, True)
        local_t2p_l288_8122bdc4d3_12 = value_12
        value_14 = local_t2p_l288_8122bdc4d3_12
        value_15 = value_14.tag
        value_16 = value_15 == 4
        if value_16:
            value_18 = local_t2p_l288_8122bdc4d3_12
            if value_18.tag != 4:
                raise PortableFault(1, None)
            value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
            value_17 = value_19
        else:
            value_17 = ""
        local_t2p_l289_4cb4af9464_19 = value_17
        value_21 = local_t2p_l285_2425caa580_1
        value_22 = value_21 == "dir"
        if value_22:
            value_23 = local_t2p_l289_4cb4af9464_19
            value_24 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_23, True)
            local_t2p_l290_3751000242_24 = value_24
            value_26 = local_t2p_l290_3751000242_24
            value_27 = value_26 == "ltr"
            value_28 = value_27
            if not value_27:
                value_29 = local_t2p_l290_3751000242_24
                value_30 = value_29 == "rtl"
                value_28 = value_30
            value_31 = value_28
            if not value_28:
                value_32 = local_t2p_l290_3751000242_24
                value_33 = value_32 == "auto"
                value_31 = value_33
            if value_31:
                value_35 = local_t2p_l290_3751000242_24
                value_34 = value_35
            else:
                value_34 = ""
            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_34, True)
            return value_36
        else:
            pass
        value_37 = local_t2p_l289_4cb4af9464_19
        value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_37, True)
        return value_38
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053(state, local_t2p_l339_697156627f_0) -> bool:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932(state, local_t2p_l401_708029a851_0, local_t2p_l402_f15f260e94_1, local_t2p_l403_6b35d8057f_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932"
    if not _by_value:
        local_t2p_l401_708029a851_0 = local_t2p_l401_708029a851_0._value if not local_t2p_l401_708029a851_0._state else local_t2p_l401_708029a851_0.get()
        local_t2p_l402_f15f260e94_1 = local_t2p_l402_f15f260e94_1._value if not local_t2p_l402_f15f260e94_1._state else local_t2p_l402_f15f260e94_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932 = True
    try:
        value_4 = local_t2p_l401_708029a851_0
        value_5 = local_t2p_l402_f15f260e94_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b(state, local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1, local_t2p_l478_ae37251f97_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b"
    if not _by_value:
        local_t2p_l476_ffeb3cef7b_0 = local_t2p_l476_ffeb3cef7b_0._value if not local_t2p_l476_ffeb3cef7b_0._state else local_t2p_l476_ffeb3cef7b_0.get()
        local_t2p_l477_c38470c0d3_1 = local_t2p_l477_c38470c0d3_1._value if not local_t2p_l477_c38470c0d3_1._state else local_t2p_l477_c38470c0d3_1.get()
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b, unit_7dbcdaa0f0fa, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b = True
    try:
        value_4 = local_t2p_l476_ffeb3cef7b_0
        value_5 = local_t2p_l477_c38470c0d3_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        value_7 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_6, True)
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value
