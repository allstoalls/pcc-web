# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647(state, local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, local_t2p_l250_56655f14ae_2, local_t2p_l251_ee109d0e5e_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647, unit_232313f05355, unit_557cc4ea44b0, unit_978244ecfe9e, unit_ddc2b1196e06
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647 = True
    with state._heap.frame(state, (local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, local_t2p_l250_56655f14ae_2, local_t2p_l251_ee109d0e5e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l248_babe08786a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l250_56655f14ae_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_fd990e2114(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l252_8ef0626be3_9 = value_9
                _roots.scopes[-1].append(local_t2p_l252_8ef0626be3_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l252_8ef0626be3_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l250_56655f14ae_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Node")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_12, value_14, value_15)
                local_t2p_l253_976a7ba71d_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l250_56655f14ae_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = value_18.tag
                value_20 = value_19 != 7
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l249_fdaedc4341_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l250_56655f14ae_2.get()
                _stmt_stack[-1].append(value_24)
                if value_24.tag != 7:
                    raise PortableFault(1, None)
                value_25 = value_24._read(0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_26)
                if not isinstance(value_23, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_23.check(state._heap, value_25, 1, "t2p: invalid weak-table handle")
                value_27 = _roots.keep(value_23.entries.get(id(value_25)))
                if value_27 is None:
                    value_28 = value_26
                else:
                    value_28 = value_27[1]
                value_29 = _roots.keep(value_28)
                local_t2p_l254_9eb1c5a67d_29 = value_29
                _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l254_9eb1c5a67d_29
                value_32 = value_31.tag
                value_33 = value_32 != 0
                if value_33:
                    try:
                        value_34 = local_t2p_l254_9eb1c5a67d_29
                        _roots.operands[0].append(value_34)
                        return value_34
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l252_8ef0626be3_9
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l253_976a7ba71d_16
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    try:
                        value_39 = _Vector([], 0)
                        local_t2p_l255_f3b5395029_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l255_f3b5395029_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718(state, value_36, value_38, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l256_f6bd75e590_44 = value_44
                _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l249_fdaedc4341_1.get()
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l250_56655f14ae_2.get()
                _stmt_stack[-1].append(value_47)
                if value_47.tag != 7:
                    raise PortableFault(1, None)
                value_48 = value_47._read(0)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l256_f6bd75e590_44
                if not isinstance(value_46, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_46.check(state._heap, value_48, 1, "t2p: invalid weak-table handle")
                value_46.set_entry(value_48, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_50 = local_t2p_l256_f6bd75e590_44
                _roots.operands[0].append(value_50)
                return value_50
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5, unit_51fda80c043a, unit_bc6bfd611a40, unit_c6954235e807, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5 = True
    with state._heap.frame(state, (local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, local_t2p_l286_8dc26dbca8_2, local_t2p_l287_01dde00aec_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l284_dfa7d30a39_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l284_dfa7d30a39_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l286_8dc26dbca8_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_10, value_12)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l285_2425caa580_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_8, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l288_8122bdc4d3_17 = value_17
                _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l288_8122bdc4d3_17
                value_20 = value_19.tag
                value_21 = value_20 == 4
                if value_21:
                    value_23 = local_t2p_l288_8122bdc4d3_17
                    if value_23.tag != 4:
                        raise PortableFault(1, None)
                    value_24 = value_23._read(0)
                    value_22 = value_24
                else:
                    value_22 = ""
                local_t2p_l289_4cb4af9464_24 = value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l285_2425caa580_1.get()
                value_27 = value_26 == "dir"
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l289_4cb4af9464_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_29)
                        local_t2p_l290_3751000242_30 = value_30
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l290_3751000242_30
                        value_33 = value_32 == "ltr"
                        value_34 = value_33
                        if not value_33:
                            value_35 = local_t2p_l290_3751000242_30
                            value_36 = value_35 == "rtl"
                            value_34 = value_36
                        value_37 = value_34
                        if not value_34:
                            value_38 = local_t2p_l290_3751000242_30
                            value_39 = value_38 == "auto"
                            value_37 = value_39
                        if value_37:
                            value_41 = local_t2p_l290_3751000242_30
                            value_40 = value_41
                        else:
                            value_40 = ""
                        value_42 = _Cell(value_40)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        _roots.operands[0].append(value_43)
                        return value_43
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l289_4cb4af9464_24
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_45)
                _stmt_stack[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053(state, local_t2p_l339_697156627f_0) -> bool:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l339_697156627f_0, _leaf_result))

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932(state, local_t2p_l401_708029a851_0, local_t2p_l402_f15f260e94_1, local_t2p_l403_6b35d8057f_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932 = True
    with state._heap.frame(state, (local_t2p_l401_708029a851_0, local_t2p_l402_f15f260e94_1, local_t2p_l403_6b35d8057f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l401_708029a851_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l402_f15f260e94_1.get()
                _stmt_stack[-1].append(value_5)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_6 = value_4.invoke(value_5)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b(state, local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1, local_t2p_l478_ae37251f97_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b, unit_7b3fe7ddb961, unit_7dbcdaa0f0fa
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b = True
    with state._heap.frame(state, (local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1, local_t2p_l478_ae37251f97_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l476_ffeb3cef7b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l477_c38470c0d3_1.get()
                _stmt_stack[-1].append(value_5)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_6 = value_4.invoke(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
