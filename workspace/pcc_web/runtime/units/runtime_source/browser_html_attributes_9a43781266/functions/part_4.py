# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd = False
def fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd(state, local_t2p_l46_1d7e83e9bb_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd, unit_0b24df48531e, unit_1b146fe98089, unit_557cc4ea44b0, unit_ada849b1a10f
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_f as unit_0b24df48531e
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_8 as unit_ada849b1a10f
        _linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("HTMLScriptElement")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_3, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l47_e24738c294_6 = value_6
                _roots.scopes[-1].append(local_t2p_l47_e24738c294_6)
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
                value_8 = local_t2p_l46_1d7e83e9bb_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                local_t2p_l48_6e13c3f6c3_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l49_dfa465f779_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l49_dfa465f779_18)
                    value_21 = value_20
                local_t2p_l50_a93244f920_21 = value_21
                _roots.scopes[-1].append(local_t2p_l50_a93244f920_21)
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
                value_23 = local_t2p_l47_e24738c294_6
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("HTMLScriptElement.prototype")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("async")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("get")
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l48_6e13c3f6c3_16
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l50_a93244f920_21
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture2.get()
                        value_40 = _Cell(value_39)
                        return value_34(value_36, value_38, value_40)
                    return _Function(unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f, invoke, clone, state._function_code(unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f), (state, capture0, capture1, capture2,))
                value_41 = _roots.keep(value_34(value_29, value_31, value_33))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_24, value_25, value_26, value_27, value_42)
                _stmt_stack[-1].append(value_43)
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
                value_44 = local_t2p_l47_e24738c294_6
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("HTMLScriptElement.prototype")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("async")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("set")
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l50_a93244f920_21
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                def value_53(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_54 = capture0.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture1.get()
                        value_57 = _Cell(value_56)
                        return value_53(value_55, value_57)
                    return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566), (state, capture0, capture1,))
                value_58 = _roots.keep(value_53(value_50, value_52))
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_45, value_46, value_47, value_48, value_59)
                _stmt_stack[-1].append(value_60)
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
                value_61 = local_t2p_l47_e24738c294_6
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("HTMLScriptElement.prototype")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("src")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("set")
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0):
                    def invoke(argument1, argument2):
                        return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _Cell(value_69)
                        return value_68(value_70)
                    return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3), (state, capture0,))
                value_71 = _roots.keep(value_68(value_67))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_62, value_63, value_64, value_65, value_72)
                _stmt_stack[-1].append(value_73)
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566(state, local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566, unit_232313f05355, unit_978244ecfe9e, unit_ada849b1a10f, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_8 as unit_ada849b1a10f
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566 = True
    with state._heap.frame(state, (local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l195_c327a541d6_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l197_205f8a75d2_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc(state, value_6, value_8)
                local_t2p_l199_7c77063e68_9 = value_9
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
                value_11 = local_t2p_l198_da5bf2b888_3.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_15 == 0.0
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("Missing async value")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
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
            try:
                local_t2p_l200_41909c15b8_18 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l201_6cec617665_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l201_6cec617665_19
                            value_22 = local_t2p_l196_c7afb23433_1.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l196_c7afb23433_1.get()
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l201_6cec617665_19
                                value_32 = value_31
                                if math.isnan(value_32):
                                    value_32 = 0
                                elif math.isinf(value_32):
                                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                else:
                                    value_32 = int(value_32)
                                value_33 = int(value_32) & ((1 << 64) - 1)
                                if value_33 < 0 or value_33 >= len(value_30.cells):
                                    raise PortableFault(1, None)
                                value_34 = value_30.cells[value_33].get()
                                value_35 = local_t2p_l199_7c77063e68_9
                                value_36 = value_34 == value_35
                                if value_36:
                                    try:
                                        local_t2p_l200_41909c15b8_18 = True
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_37 = local_t2p_l201_6cec617665_19
                                value_38 = value_37 + 1.0
                                local_t2p_l201_6cec617665_19 = value_38
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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
                value_39 = local_t2p_l200_41909c15b8_18
                value_40 = not (value_39)
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l196_c7afb23433_1.get()
                        _stmt_stack[-1].append(value_41)
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l199_7c77063e68_9
                        value_44 = value_42.capacity
                        try:
                            value_42.cells.append(_Cell(value_43))
                            value_45 = len(value_42.cells)
                            value_42.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                            if value_42.capacity != value_44:
                                value_42.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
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
                value_46 = local_t2p_l198_da5bf2b888_3.get()
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = 0.0
                if math.isnan(value_48):
                    value_48 = 0
                elif math.isinf(value_48):
                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                else:
                    value_48 = int(value_48)
                value_49 = int(value_48) & ((1 << 64) - 1)
                if value_49 < 0 or value_49 >= len(value_47.cells):
                    raise PortableFault(1, None)
                value_50 = value_47.cells[value_49].get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l195_c327a541d6_0.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l199_7c77063e68_9
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("async")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_56, value_58, value_59, value_60)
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
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l195_c327a541d6_0.get()
                        _stmt_stack[-1].append(value_62)
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l199_7c77063e68_9
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("async")
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_65, value_67, value_68)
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
                value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_70)
                _roots.operands[0].append(value_70)
                return value_70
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded(state, local_t2p_l209_724b6680cc_0, local_t2p_l210_0f00f135c2_1, local_t2p_l211_804722c2e7_2, local_t2p_l212_c44a312e45_3, local_t2p_l213_82c75efeee_4):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded, unit_51fda80c043a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded = True
    with state._heap.frame(state, (local_t2p_l209_724b6680cc_0, local_t2p_l210_0f00f135c2_1, local_t2p_l211_804722c2e7_2, local_t2p_l212_c44a312e45_3, local_t2p_l213_82c75efeee_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l209_724b6680cc_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l210_0f00f135c2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l212_c44a312e45_3.get()
                _stmt_stack[-1].append(value_11)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_12 = value_10.invoke(value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l211_804722c2e7_2.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_9, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l214_0cab2ba1c0_16 = value_16
                _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_16)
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
                value_18 = local_t2p_l214_0cab2ba1c0_16
                value_19 = value_18.tag
                value_20 = value_19 == 1
                if value_20:
                    value_22 = _Cell("")
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_21 = value_23
                else:
                    value_24 = local_t2p_l214_0cab2ba1c0_16
                    value_21 = value_24
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1(state, local_t2p_l228_6a7fb1bc94_0, local_t2p_l229_5aaa784563_1) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1 = True
    with state._heap.frame(state, (local_t2p_l228_6a7fb1bc94_0, local_t2p_l229_5aaa784563_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Cannot assign to a read-only NodeList index")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
                _stmt_stack[-1].append(value_4)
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, local_t2p_l406_d8306e591d_2, local_t2p_l407_abe4c55afc_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3 = True
    with state._heap.frame(state, (local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, local_t2p_l406_d8306e591d_2, local_t2p_l407_abe4c55afc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l404_5f22ac6c13_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l406_d8306e591d_2.get()
                _stmt_stack[-1].append(value_6)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l408_0278637f05_7 = _roots.bind(_Cell(value_7))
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
                value_9 = local_t2p_l405_1e5446f27f_1.get()
                value_10 = value_9 == "clear"
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = None
                        try:
                            value_13 = local_t2p_l408_0278637f05_7.get()
                            _stmt_stack[-1].append(value_13)
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            _stmt_stack[-1].append(value_14)
                            value_12 = value_14
                        except PortableFault as value_15:
                            value_11 = value_15
                            value_12 = None
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l409_9f61996219_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l409_9f61996219_16)
                            value_19 = value_18
                        if value_11 is not None:
                            raise value_11
                        value_12._cell(1).value = value_19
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
                        value_20 = None
                        try:
                            value_22 = local_t2p_l408_0278637f05_7.get()
                            _stmt_stack[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_21 = value_23
                        except PortableFault as value_24:
                            value_20 = value_24
                            value_21 = None
                        with _roots.heap.scope_context:
                            try:
                                value_25 = _Vector([], 0)
                                local_t2p_l410_988862de5b_25 = _roots.bind(_Cell(value_25))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = _roots.keep(local_t2p_l410_988862de5b_25)
                            value_28 = value_27
                        if value_20 is not None:
                            raise value_20
                        value_21._cell(2).value = value_28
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
                        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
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
            try:
                value_30 = local_t2p_l405_1e5446f27f_1.get()
                value_31 = "Failed to execute '" + value_30
                value_32 = value_31 + "' on 'Storage': "
                local_t2p_l411_d1da75cbbd_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l407_abe4c55afc_3.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l405_1e5446f27f_1.get()
                value_37 = value_36 == "setItem"
                if value_37:
                    value_38 = 2.0
                else:
                    value_38 = 1.0
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l411_d1da75cbbd_32
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_35, value_39, value_41)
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
                value_43 = local_t2p_l405_1e5446f27f_1.get()
                value_44 = value_43 == "key"
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l407_abe4c55afc_3.get()
                        _stmt_stack[-1].append(value_45)
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = 0.0
                        if math.isnan(value_47):
                            value_47 = 0
                        elif math.isinf(value_47):
                            value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                        else:
                            value_47 = int(value_47)
                        value_48 = int(value_47) & ((1 << 64) - 1)
                        if value_48 < 0 or value_48 >= len(value_46.cells):
                            raise PortableFault(1, None)
                        value_49 = value_46.cells[value_48].get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_50)
                        local_t2p_l412_d6f2a82f83_51 = value_51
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
                        value_53 = local_t2p_l412_d6f2a82f83_51
                        value_54 = local_t2p_l408_0278637f05_7.get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = len(value_57.cells)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        value_60 = float(value_59)
                        value_61 = value_53 < value_60
                        if value_61:
                            value_63 = local_t2p_l408_0278637f05_7.get()
                            _stmt_stack[-1].append(value_63)
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                            _stmt_stack[-1].append(value_65)
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l412_d6f2a82f83_51
                            value_68 = value_67
                            if math.isnan(value_68):
                                value_68 = 0
                            elif math.isinf(value_68):
                                value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                            else:
                                value_68 = int(value_68)
                            value_69 = int(value_68) & ((1 << 64) - 1)
                            if value_69 < 0 or value_69 >= len(value_66.cells):
                                raise PortableFault(1, None)
                            value_70 = value_66.cells[value_69].get()
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_71)
                            _stmt_stack[-1].append(value_72)
                            value_62 = value_72
                        else:
                            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                            _stmt_stack[-1].append(value_73)
                            value_62 = value_73
                        _roots.operands[0].append(value_62)
                        return value_62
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
                value_74 = local_t2p_l407_abe4c55afc_3.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = 0.0
                if math.isnan(value_76):
                    value_76 = 0
                elif math.isinf(value_76):
                    value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                else:
                    value_76 = int(value_76)
                value_77 = int(value_76) & ((1 << 64) - 1)
                if value_77 < 0 or value_77 >= len(value_75.cells):
                    raise PortableFault(1, None)
                value_78 = value_75.cells[value_77].get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l411_d1da75cbbd_32
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_79, value_81)
                local_t2p_l413_db0194291d_82 = value_82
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
                value_84 = local_t2p_l405_1e5446f27f_1.get()
                value_85 = value_84 == "setItem"
                if value_85:
                    value_87 = local_t2p_l407_abe4c55afc_3.get()
                    _stmt_stack[-1].append(value_87)
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87.get()
                    _stmt_stack[-1].append(value_88)
                    value_89 = 1.0
                    if math.isnan(value_89):
                        value_89 = 0
                    elif math.isinf(value_89):
                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                    else:
                        value_89 = int(value_89)
                    value_90 = int(value_89) & ((1 << 64) - 1)
                    if value_90 < 0 or value_90 >= len(value_88.cells):
                        raise PortableFault(1, None)
                    value_91 = value_88.cells[value_90].get()
                    _stmt_stack[-1].append(value_91)
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l411_d1da75cbbd_32
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_92, value_94)
                    value_86 = value_95
                else:
                    value_86 = ""
                local_t2p_l414_2e85eb511f_95 = value_86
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
                value_97 = -(1.0)
                local_t2p_l415_301f0c8f2d_97 = value_97
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l416_80449e707c_98 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_100 = local_t2p_l416_80449e707c_98
                            value_101 = local_t2p_l408_0278637f05_7.get()
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101.get()
                            value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                            if value_103 is None:
                                raise PortableFault(1, None)
                            value_104 = value_103.get()
                            value_105 = len(value_104.cells)
                            value_106 = int(value_105) & ((1 << 64) - 1)
                            value_107 = float(value_106)
                            value_108 = value_100 < value_107
                            value_109 = value_108
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_109:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_110 = local_t2p_l408_0278637f05_7.get()
                                _stmt_stack[-1].append(value_110)
                                if value_110 is None:
                                    raise PortableFault(1, None)
                                value_111 = value_110.get()
                                _stmt_stack[-1].append(value_111)
                                value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
                                _stmt_stack[-1].append(value_112)
                                if value_112 is None:
                                    raise PortableFault(1, None)
                                value_113 = value_112.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = local_t2p_l416_80449e707c_98
                                value_115 = value_114
                                if math.isnan(value_115):
                                    value_115 = 0
                                elif math.isinf(value_115):
                                    value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                                else:
                                    value_115 = int(value_115)
                                value_116 = int(value_115) & ((1 << 64) - 1)
                                if value_116 < 0 or value_116 >= len(value_113.cells):
                                    raise PortableFault(1, None)
                                value_117 = value_113.cells[value_116].get()
                                value_118 = local_t2p_l413_db0194291d_82
                                value_119 = value_117 == value_118
                                if value_119:
                                    try:
                                        value_120 = local_t2p_l416_80449e707c_98
                                        local_t2p_l415_301f0c8f2d_97 = value_120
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_121 = local_t2p_l416_80449e707c_98
                                value_122 = value_121 + 1.0
                                local_t2p_l416_80449e707c_98 = value_122
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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
                value_123 = local_t2p_l405_1e5446f27f_1.get()
                value_124 = value_123 == "getItem"
                if value_124:
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l415_301f0c8f2d_97
                        value_126 = value_125 < 0.0
                        if value_126:
                            value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                            _stmt_stack[-1].append(value_128)
                            value_127 = value_128
                        else:
                            value_129 = local_t2p_l408_0278637f05_7.get()
                            _stmt_stack[-1].append(value_129)
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = (value_130._fields[2].get() if value_130._addressed & (1 << 2) else value_130._fields[2])
                            _stmt_stack[-1].append(value_131)
                            if value_131 is None:
                                raise PortableFault(1, None)
                            value_132 = value_131.get()
                            _stmt_stack[-1].append(value_132)
                            value_133 = local_t2p_l415_301f0c8f2d_97
                            value_134 = value_133
                            if math.isnan(value_134):
                                value_134 = 0
                            elif math.isinf(value_134):
                                value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                            else:
                                value_134 = int(value_134)
                            value_135 = int(value_134) & ((1 << 64) - 1)
                            if value_135 < 0 or value_135 >= len(value_132.cells):
                                raise PortableFault(1, None)
                            value_136 = value_132.cells[value_135].get()
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_137)
                            _stmt_stack[-1].append(value_138)
                            value_127 = value_138
                        _roots.operands[0].append(value_127)
                        return value_127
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
            with _roots.heap.statement_context:
                value_139 = local_t2p_l405_1e5446f27f_1.get()
                value_140 = value_139 == "setItem"
                if value_140:
                    _stmt_stack.append([])
                    try:
                        value_141 = local_t2p_l415_301f0c8f2d_97
                        value_142 = value_141 < 0.0
                        if value_142:
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l408_0278637f05_7.get()
                                _stmt_stack[-1].append(value_143)
                                if value_143 is None:
                                    raise PortableFault(1, None)
                                value_144 = value_143.get()
                                _stmt_stack[-1].append(value_144)
                                value_145 = (value_144._fields[1].get() if value_144._addressed & (1 << 1) else value_144._fields[1])
                                _stmt_stack[-1].append(value_145)
                                if value_145 is None:
                                    raise PortableFault(1, None)
                                value_146 = value_145.get()
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l413_db0194291d_82
                                value_148 = value_146.capacity
                                try:
                                    value_146.cells.append(_Cell(value_147))
                                    value_149 = len(value_146.cells)
                                    value_146.capacity = value_148 if value_149 <= value_148 else max(value_149, max(1, value_148 * 2))
                                    if value_146.capacity != value_148:
                                        value_146.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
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
                                value_150 = local_t2p_l408_0278637f05_7.get()
                                _stmt_stack[-1].append(value_150)
                                if value_150 is None:
                                    raise PortableFault(1, None)
                                value_151 = value_150.get()
                                _stmt_stack[-1].append(value_151)
                                value_152 = (value_151._fields[2].get() if value_151._addressed & (1 << 2) else value_151._fields[2])
                                _stmt_stack[-1].append(value_152)
                                if value_152 is None:
                                    raise PortableFault(1, None)
                                value_153 = value_152.get()
                                _stmt_stack[-1].append(value_153)
                                value_154 = local_t2p_l414_2e85eb511f_95
                                value_155 = value_153.capacity
                                try:
                                    value_153.cells.append(_Cell(value_154))
                                    value_156 = len(value_153.cells)
                                    value_153.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                                    if value_153.capacity != value_155:
                                        value_153.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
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
                            try:
                                value_157 = None
                                try:
                                    value_159 = local_t2p_l408_0278637f05_7.get()
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159.get()
                                    value_161 = (value_160._fields[2].get() if value_160._addressed & (1 << 2) else value_160._fields[2])
                                    if value_161 is None:
                                        raise PortableFault(1, None)
                                    value_162 = value_161.get()
                                    value_158 = value_162
                                except PortableFault as value_163:
                                    value_157 = value_163
                                    value_158 = None
                                value_164 = local_t2p_l415_301f0c8f2d_97
                                value_165 = value_164
                                if math.isnan(value_165):
                                    value_165 = 0
                                elif math.isinf(value_165):
                                    value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                                else:
                                    value_165 = int(value_165)
                                value_166 = int(value_165) & ((1 << 64) - 1)
                                value_167 = local_t2p_l414_2e85eb511f_95
                                if value_157 is not None:
                                    raise value_157
                                if value_166 < 0 or value_166 >= len(value_158.cells):
                                    raise PortableFault(1, None)
                                value_158.cells[value_166].value = value_167
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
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
                    with _roots.heap.statement_context:
                        value_168 = local_t2p_l415_301f0c8f2d_97
                        value_169 = value_168 >= 0.0
                        if value_169:
                            with _roots.heap.statement_context:
                                try:
                                    value_170 = local_t2p_l415_301f0c8f2d_97
                                    value_171 = value_170 + 1.0
                                    local_t2p_l417_d86c330bbb_171 = value_171
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_173 = local_t2p_l417_d86c330bbb_171
                                            value_174 = local_t2p_l408_0278637f05_7.get()
                                            if value_174 is None:
                                                raise PortableFault(1, None)
                                            value_175 = value_174.get()
                                            value_176 = (value_175._fields[1].get() if value_175._addressed & (1 << 1) else value_175._fields[1])
                                            if value_176 is None:
                                                raise PortableFault(1, None)
                                            value_177 = value_176.get()
                                            value_178 = len(value_177.cells)
                                            value_179 = int(value_178) & ((1 << 64) - 1)
                                            value_180 = float(value_179)
                                            value_181 = value_173 < value_180
                                            value_182 = value_181
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_182:
                                            break
                                        try:
                                            def value_183():
                                                nonlocal local_t2p_l411_d1da75cbbd_32, local_t2p_l413_db0194291d_82, local_t2p_l414_2e85eb511f_95, local_t2p_l415_301f0c8f2d_97, local_t2p_l417_d86c330bbb_171
                                                try:
                                                    value_184 = None
                                                    try:
                                                        value_186 = local_t2p_l408_0278637f05_7.get()
                                                        if value_186 is None:
                                                            raise PortableFault(1, None)
                                                        value_187 = value_186.get()
                                                        value_188 = (value_187._fields[1].get() if value_187._addressed & (1 << 1) else value_187._fields[1])
                                                        if value_188 is None:
                                                            raise PortableFault(1, None)
                                                        value_189 = value_188.get()
                                                        value_185 = value_189
                                                    except PortableFault as value_190:
                                                        value_184 = value_190
                                                        value_185 = None
                                                    value_191 = local_t2p_l417_d86c330bbb_171
                                                    value_192 = value_191 - 1.0
                                                    value_193 = value_192
                                                    if math.isnan(value_193):
                                                        value_193 = 0
                                                    elif math.isinf(value_193):
                                                        value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                                                    else:
                                                        value_193 = int(value_193)
                                                    value_194 = int(value_193) & ((1 << 64) - 1)
                                                    value_195 = local_t2p_l408_0278637f05_7.get()
                                                    if value_195 is None:
                                                        raise PortableFault(1, None)
                                                    value_196 = value_195.get()
                                                    value_197 = (value_196._fields[1].get() if value_196._addressed & (1 << 1) else value_196._fields[1])
                                                    if value_197 is None:
                                                        raise PortableFault(1, None)
                                                    value_198 = value_197.get()
                                                    value_199 = local_t2p_l417_d86c330bbb_171
                                                    value_200 = value_199
                                                    if math.isnan(value_200):
                                                        value_200 = 0
                                                    elif math.isinf(value_200):
                                                        value_200 = ((1 << 64) - 1) if value_200 > 0 else 0
                                                    else:
                                                        value_200 = int(value_200)
                                                    value_201 = int(value_200) & ((1 << 64) - 1)
                                                    if value_201 < 0 or value_201 >= len(value_198.cells):
                                                        raise PortableFault(1, None)
                                                    value_202 = value_198.cells[value_201].get()
                                                    if value_184 is not None:
                                                        raise value_184
                                                    if value_194 < 0 or value_194 >= len(value_185.cells):
                                                        raise PortableFault(1, None)
                                                    value_185.cells[value_194].value = value_202
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_203 = None
                                                    try:
                                                        value_205 = local_t2p_l408_0278637f05_7.get()
                                                        if value_205 is None:
                                                            raise PortableFault(1, None)
                                                        value_206 = value_205.get()
                                                        value_207 = (value_206._fields[2].get() if value_206._addressed & (1 << 2) else value_206._fields[2])
                                                        if value_207 is None:
                                                            raise PortableFault(1, None)
                                                        value_208 = value_207.get()
                                                        value_204 = value_208
                                                    except PortableFault as value_209:
                                                        value_203 = value_209
                                                        value_204 = None
                                                    value_210 = local_t2p_l417_d86c330bbb_171
                                                    value_211 = value_210 - 1.0
                                                    value_212 = value_211
                                                    if math.isnan(value_212):
                                                        value_212 = 0
                                                    elif math.isinf(value_212):
                                                        value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                                                    else:
                                                        value_212 = int(value_212)
                                                    value_213 = int(value_212) & ((1 << 64) - 1)
                                                    value_214 = local_t2p_l408_0278637f05_7.get()
                                                    if value_214 is None:
                                                        raise PortableFault(1, None)
                                                    value_215 = value_214.get()
                                                    value_216 = (value_215._fields[2].get() if value_215._addressed & (1 << 2) else value_215._fields[2])
                                                    if value_216 is None:
                                                        raise PortableFault(1, None)
                                                    value_217 = value_216.get()
                                                    value_218 = local_t2p_l417_d86c330bbb_171
                                                    value_219 = value_218
                                                    if math.isnan(value_219):
                                                        value_219 = 0
                                                    elif math.isinf(value_219):
                                                        value_219 = ((1 << 64) - 1) if value_219 > 0 else 0
                                                    else:
                                                        value_219 = int(value_219)
                                                    value_220 = int(value_219) & ((1 << 64) - 1)
                                                    if value_220 < 0 or value_220 >= len(value_217.cells):
                                                        raise PortableFault(1, None)
                                                    value_221 = value_217.cells[value_220].get()
                                                    if value_203 is not None:
                                                        raise value_203
                                                    if value_213 < 0 or value_213 >= len(value_204.cells):
                                                        raise PortableFault(1, None)
                                                    value_204.cells[value_213].value = value_221
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_183()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_222():
                                                nonlocal local_t2p_l411_d1da75cbbd_32, local_t2p_l413_db0194291d_82, local_t2p_l414_2e85eb511f_95, local_t2p_l415_301f0c8f2d_97, local_t2p_l417_d86c330bbb_171
                                                try:
                                                    value_223 = local_t2p_l417_d86c330bbb_171
                                                    value_224 = value_223 + 1.0
                                                    local_t2p_l417_d86c330bbb_171 = value_224
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_222()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_225 = local_t2p_l408_0278637f05_7.get()
                                _stmt_stack[-1].append(value_225)
                                if value_225 is None:
                                    raise PortableFault(1, None)
                                value_226 = value_225.get()
                                _stmt_stack[-1].append(value_226)
                                value_227 = (value_226._fields[1].get() if value_226._addressed & (1 << 1) else value_226._fields[1])
                                _stmt_stack[-1].append(value_227)
                                if value_227 is None:
                                    raise PortableFault(1, None)
                                value_228 = value_227.get()
                                _stmt_stack[-1].append(value_228)
                                value_229 = len(value_228.cells)
                                value_230 = int(value_229) & ((1 << 64) - 1)
                                value_231 = value_230 > 0
                                if value_231:
                                    _stmt_stack.append([])
                                    try:
                                        value_232 = local_t2p_l408_0278637f05_7.get()
                                        _stmt_stack[-1].append(value_232)
                                        if value_232 is None:
                                            raise PortableFault(1, None)
                                        value_233 = value_232.get()
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = (value_233._fields[1].get() if value_233._addressed & (1 << 1) else value_233._fields[1])
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = local_t2p_l408_0278637f05_7.get()
                                        _stmt_stack[-1].append(value_235)
                                        if value_235 is None:
                                            raise PortableFault(1, None)
                                        value_236 = value_235.get()
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = (value_236._fields[1].get() if value_236._addressed & (1 << 1) else value_236._fields[1])
                                        _stmt_stack[-1].append(value_237)
                                        if value_237 is None:
                                            raise PortableFault(1, None)
                                        value_238 = value_237.get()
                                        _stmt_stack[-1].append(value_238)
                                        value_239 = len(value_238.cells)
                                        value_240 = int(value_239) & ((1 << 64) - 1)
                                        value_241 = value_240 - 1
                                        value_242 = int(value_241) & ((1 << 64) - 1)
                                        if value_234 is None:
                                            raise PortableFault(1, None)
                                        value_243 = value_234.get()
                                        _stmt_stack[-1].append(value_243)
                                        if value_242 < 0 or value_242 > len(value_243.cells):
                                            raise PortableFault(1, None)
                                        for value_244 in value_243.cells[value_242:]:
                                            value_244.clear()
                                        del value_243.cells[value_242:]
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
                                value_245 = local_t2p_l408_0278637f05_7.get()
                                _stmt_stack[-1].append(value_245)
                                if value_245 is None:
                                    raise PortableFault(1, None)
                                value_246 = value_245.get()
                                _stmt_stack[-1].append(value_246)
                                value_247 = (value_246._fields[2].get() if value_246._addressed & (1 << 2) else value_246._fields[2])
                                _stmt_stack[-1].append(value_247)
                                if value_247 is None:
                                    raise PortableFault(1, None)
                                value_248 = value_247.get()
                                _stmt_stack[-1].append(value_248)
                                value_249 = len(value_248.cells)
                                value_250 = int(value_249) & ((1 << 64) - 1)
                                value_251 = value_250 > 0
                                if value_251:
                                    _stmt_stack.append([])
                                    try:
                                        value_252 = local_t2p_l408_0278637f05_7.get()
                                        _stmt_stack[-1].append(value_252)
                                        if value_252 is None:
                                            raise PortableFault(1, None)
                                        value_253 = value_252.get()
                                        _stmt_stack[-1].append(value_253)
                                        value_254 = (value_253._fields[2].get() if value_253._addressed & (1 << 2) else value_253._fields[2])
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = local_t2p_l408_0278637f05_7.get()
                                        _stmt_stack[-1].append(value_255)
                                        if value_255 is None:
                                            raise PortableFault(1, None)
                                        value_256 = value_255.get()
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = (value_256._fields[2].get() if value_256._addressed & (1 << 2) else value_256._fields[2])
                                        _stmt_stack[-1].append(value_257)
                                        if value_257 is None:
                                            raise PortableFault(1, None)
                                        value_258 = value_257.get()
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = len(value_258.cells)
                                        value_260 = int(value_259) & ((1 << 64) - 1)
                                        value_261 = value_260 - 1
                                        value_262 = int(value_261) & ((1 << 64) - 1)
                                        if value_254 is None:
                                            raise PortableFault(1, None)
                                        value_263 = value_254.get()
                                        _stmt_stack[-1].append(value_263)
                                        if value_262 < 0 or value_262 > len(value_263.cells):
                                            raise PortableFault(1, None)
                                        for value_264 in value_263.cells[value_262:]:
                                            value_264.clear()
                                        del value_263.cells[value_262:]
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
                        else:
                            pass
            _stmt_stack.append([])
            try:
                value_265 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_265)
                _roots.operands[0].append(value_265)
                return value_265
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
