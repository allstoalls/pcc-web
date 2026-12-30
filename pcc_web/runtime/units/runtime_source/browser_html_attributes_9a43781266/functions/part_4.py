# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd = False
def fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd(state, local_t2p_l7624_188405bfa2_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd, unit_0b24df48531e, unit_1b146fe98089, unit_557cc4ea44b0, unit_ada849b1a10f
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_f as unit_0b24df48531e
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_8 as unit_ada849b1a10f
        _linked_fn_t2p_rt_browser_html_attributes_ts_script_fcc11423dd = True
    with state._heap.frame(state, (local_t2p_l7624_188405bfa2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7624_188405bfa2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("HTMLScriptElement")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_3, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l7625_3e7bdcfa9f_6 = value_6
                _roots.scopes[-1].append(local_t2p_l7625_3e7bdcfa9f_6)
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
                value_8 = local_t2p_l7624_188405bfa2_0.get()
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
                local_t2p_l7626_b28a2a82d6_16 = value_16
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
                        local_t2p_l7627_01f967a6b5_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l7627_01f967a6b5_18)
                    value_21 = value_20
                local_t2p_l7628_1c9d53eba8_21 = value_21
                _roots.scopes[-1].append(local_t2p_l7628_1c9d53eba8_21)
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
                value_23 = local_t2p_l7625_3e7bdcfa9f_6
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("HTMLScriptElement.prototype")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("async")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("get")
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7624_188405bfa2_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7626_b28a2a82d6_16
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7628_1c9d53eba8_21
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _Cell(value_40)
                        return value_35(value_37, value_39, value_41)
                    return _Function(unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f, invoke, clone, state._function_code(unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_t2p_st_3276607f2f), (state, capture0, capture1, capture2,))
                value_42 = _roots.keep(value_35(value_30, value_32, value_34))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_25, value_26, value_27, value_28, value_43)
                _stmt_stack[-1].append(value_44)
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
                value_45 = local_t2p_l7625_3e7bdcfa9f_6
                value_46 = _storage._copy_722c8d56560652(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("HTMLScriptElement.prototype")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("async")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("set")
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7624_188405bfa2_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7628_1c9d53eba8_21
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture1.get()
                        value_59 = _Cell(value_58)
                        return value_55(value_57, value_59)
                    return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566), (state, capture0, capture1,))
                value_60 = _roots.keep(value_55(value_52, value_54))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_47, value_48, value_49, value_50, value_61)
                _stmt_stack[-1].append(value_62)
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
                value_63 = local_t2p_l7625_3e7bdcfa9f_6
                value_64 = _storage._copy_722c8d56560652(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("HTMLScriptElement.prototype")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("src")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("set")
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l7624_188405bfa2_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                def value_71(capture0):
                    def invoke(argument1, argument2):
                        return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_72 = capture0.get()
                        value_73 = _Cell(value_72)
                        return value_71(value_73)
                    return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3), (state, capture0,))
                value_74 = _roots.keep(value_71(value_70))
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_65, value_66, value_67, value_68, value_75)
                _stmt_stack[-1].append(value_76)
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566(state, local_t2p_l7773_1ef6d49523_0, local_t2p_l7774_12951c48ff_1, local_t2p_l7775_0999720cca_2, local_t2p_l7776_49e386cdbb_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566, unit_a3f5c78ce292, unit_ada849b1a10f, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_8 as unit_ada849b1a10f
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c724077566 = True
    with state._heap.frame(state, (local_t2p_l7773_1ef6d49523_0, local_t2p_l7774_12951c48ff_1, local_t2p_l7775_0999720cca_2, local_t2p_l7776_49e386cdbb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7773_1ef6d49523_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7775_0999720cca_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc(state, value_6, value_9)
                local_t2p_l7777_6724bd2e7d_10 = value_10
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
                value_12 = local_t2p_l7776_49e386cdbb_3.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 == 0.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("Missing async value")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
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
                local_t2p_l7778_70f1d51c59_19 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7779_016b97af76_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l7779_016b97af76_20
                            value_23 = local_t2p_l7774_12951c48ff_1.get()
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_22 < value_27
                            value_29 = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l7774_12951c48ff_1.get()
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l7779_016b97af76_20
                                value_33 = value_32
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                if value_34 < 0 or value_34 >= len(value_31.cells):
                                    raise PortableFault(1, None)
                                value_35 = value_31.cells[value_34].get()
                                value_36 = local_t2p_l7777_6724bd2e7d_10
                                value_37 = value_35 == value_36
                                if value_37:
                                    try:
                                        local_t2p_l7778_70f1d51c59_19 = True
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
                                value_38 = local_t2p_l7779_016b97af76_20
                                value_39 = value_38 + 1.0
                                local_t2p_l7779_016b97af76_20 = value_39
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
                value_40 = local_t2p_l7778_70f1d51c59_19
                value_41 = not (value_40)
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l7774_12951c48ff_1.get()
                        _stmt_stack[-1].append(value_42)
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l7777_6724bd2e7d_10
                        value_45 = value_43.capacity
                        try:
                            value_43.cells.append(_Cell(value_44))
                            value_46 = len(value_43.cells)
                            value_43.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
                            if value_43.capacity != value_45:
                                value_43.owner = object()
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
                value_47 = local_t2p_l7776_49e386cdbb_3.get()
                _stmt_stack[-1].append(value_47)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = 0.0
                if math.isnan(value_49):
                    value_49 = 0
                elif math.isinf(value_49):
                    value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                else:
                    value_49 = int(value_49)
                value_50 = int(value_49) & ((1 << 64) - 1)
                if value_50 < 0 or value_50 >= len(value_48.cells):
                    raise PortableFault(1, None)
                value_51 = value_48.cells[value_50].get()
                _stmt_stack[-1].append(value_51)
                value_52 = _storage._copy_722c8d56560652(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53)
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l7773_1ef6d49523_0.get()
                        _stmt_stack[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l7777_6724bd2e7d_10
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell("async")
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_58, value_60, value_61, value_62)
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
                        value_64 = local_t2p_l7773_1ef6d49523_0.get()
                        _stmt_stack[-1].append(value_64)
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l7777_6724bd2e7d_10
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell("async")
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_67, value_69, value_70)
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
                value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_72)
                _roots.operands[0].append(value_72)
                return value_72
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded(state, local_t2p_l7787_08cba06262_0, local_t2p_l7788_0cca4227a8_1, local_t2p_l7789_06a610845f_2, local_t2p_l7790_25656b16f5_3, local_t2p_l7791_1df1d92810_4):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_642dcfdded = True
    with state._heap.frame(state, (local_t2p_l7787_08cba06262_0, local_t2p_l7788_0cca4227a8_1, local_t2p_l7789_06a610845f_2, local_t2p_l7790_25656b16f5_3, local_t2p_l7791_1df1d92810_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7787_08cba06262_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7788_0cca4227a8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7790_25656b16f5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_13 = value_10.invoke(value_12)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7789_06a610845f_2.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_9, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l7792_e525df38a4_17 = value_17
                _roots.scopes[-1].append(local_t2p_l7792_e525df38a4_17)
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
                value_19 = local_t2p_l7792_e525df38a4_17
                value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                value_21 = value_20 == 1
                if value_21:
                    value_23 = _Cell("")
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_22 = value_24
                else:
                    value_25 = local_t2p_l7792_e525df38a4_17
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_22 = value_26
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1(state, local_t2p_l7806_a155fe2d21_0, local_t2p_l7807_3821ff7754_1) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_85f7d1a0a1 = True
    with state._heap.frame(state, (local_t2p_l7806_a155fe2d21_0, local_t2p_l7807_3821ff7754_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Cannot assign to a read-only NodeList index")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3(state, local_t2p_l7982_2a9eea3673_0, local_t2p_l7983_7443f8fc5e_1, local_t2p_l7984_bf1b8936bf_2, local_t2p_l7985_d8c5063a4f_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3, unit_4d89f1d7a209, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3 = True
    with state._heap.frame(state, (local_t2p_l7982_2a9eea3673_0, local_t2p_l7983_7443f8fc5e_1, local_t2p_l7984_bf1b8936bf_2, local_t2p_l7985_d8c5063a4f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7982_2a9eea3673_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7984_bf1b8936bf_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7986_cde1ed5499_8 = _roots.bind(_Cell(value_8))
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
                value_10 = local_t2p_l7983_7443f8fc5e_1.get()
                value_11 = value_10 == "clear"
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = None
                        try:
                            value_14 = local_t2p_l7986_cde1ed5499_8.get()
                            _stmt_stack[-1].append(value_14)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            _stmt_stack[-1].append(value_15)
                            value_13 = value_15
                        except PortableFault as value_16:
                            value_12 = value_16
                            value_13 = None
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l7987_43bcede148_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l7987_43bcede148_17)
                            value_20 = value_19
                        if value_12 is not None:
                            raise value_12
                        value_13._cell(1).value = value_20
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
                        value_21 = None
                        try:
                            value_23 = local_t2p_l7986_cde1ed5499_8.get()
                            _stmt_stack[-1].append(value_23)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _stmt_stack[-1].append(value_24)
                            value_22 = value_24
                        except PortableFault as value_25:
                            value_21 = value_25
                            value_22 = None
                        with _roots.heap.scope_context:
                            try:
                                value_26 = _Vector([], 0)
                                local_t2p_l7988_527f9b6c68_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l7988_527f9b6c68_26)
                            value_29 = value_28
                        if value_21 is not None:
                            raise value_21
                        value_22._cell(2).value = value_29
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
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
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
                value_31 = local_t2p_l7983_7443f8fc5e_1.get()
                value_32 = "Failed to execute '" + value_31
                value_33 = value_32 + "' on 'Storage': "
                local_t2p_l7989_076cdfdca7_33 = value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l7985_d8c5063a4f_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7983_7443f8fc5e_1.get()
                value_38 = value_37 == "setItem"
                if value_38:
                    value_39 = 2.0
                else:
                    value_39 = 1.0
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7989_076cdfdca7_33
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_36, value_40, value_42)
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
                value_44 = local_t2p_l7983_7443f8fc5e_1.get()
                value_45 = value_44 == "key"
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l7985_d8c5063a4f_3.get()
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
                        value_51 = _storage._copy_722c8d56560652(value_50, False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_52)
                        local_t2p_l7990_f3d25a37f4_53 = value_53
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
                        value_55 = local_t2p_l7990_f3d25a37f4_53
                        value_56 = local_t2p_l7986_cde1ed5499_8.get()
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                        _stmt_stack[-1].append(value_58)
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = len(value_59.cells)
                        value_61 = int(value_60) & ((1 << 64) - 1)
                        value_62 = float(value_61)
                        value_63 = value_55 < value_62
                        if value_63:
                            value_65 = local_t2p_l7986_cde1ed5499_8.get()
                            _stmt_stack[-1].append(value_65)
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                            _stmt_stack[-1].append(value_67)
                            if value_67 is None:
                                raise PortableFault(1, None)
                            value_68 = value_67.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l7990_f3d25a37f4_53
                            value_70 = value_69
                            if math.isnan(value_70):
                                value_70 = 0
                            elif math.isinf(value_70):
                                value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                            else:
                                value_70 = int(value_70)
                            value_71 = int(value_70) & ((1 << 64) - 1)
                            if value_71 < 0 or value_71 >= len(value_68.cells):
                                raise PortableFault(1, None)
                            value_72 = value_68.cells[value_71].get()
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_64 = value_74
                        else:
                            value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                            _stmt_stack[-1].append(value_75)
                            value_64 = value_75
                        _roots.operands[0].append(value_64)
                        return value_64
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
                value_76 = local_t2p_l7985_d8c5063a4f_3.get()
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = 0.0
                if math.isnan(value_78):
                    value_78 = 0
                elif math.isinf(value_78):
                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                else:
                    value_78 = int(value_78)
                value_79 = int(value_78) & ((1 << 64) - 1)
                if value_79 < 0 or value_79 >= len(value_77.cells):
                    raise PortableFault(1, None)
                value_80 = value_77.cells[value_79].get()
                _stmt_stack[-1].append(value_80)
                value_81 = _storage._copy_722c8d56560652(value_80, False)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l7989_076cdfdca7_33
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_82, value_84)
                local_t2p_l7991_5cb1ee2997_85 = value_85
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
                value_87 = local_t2p_l7983_7443f8fc5e_1.get()
                value_88 = value_87 == "setItem"
                if value_88:
                    value_90 = local_t2p_l7985_d8c5063a4f_3.get()
                    _stmt_stack[-1].append(value_90)
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90.get()
                    _stmt_stack[-1].append(value_91)
                    value_92 = 1.0
                    if math.isnan(value_92):
                        value_92 = 0
                    elif math.isinf(value_92):
                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                    else:
                        value_92 = int(value_92)
                    value_93 = int(value_92) & ((1 << 64) - 1)
                    if value_93 < 0 or value_93 >= len(value_91.cells):
                        raise PortableFault(1, None)
                    value_94 = value_91.cells[value_93].get()
                    _stmt_stack[-1].append(value_94)
                    value_95 = _storage._copy_722c8d56560652(value_94, False)
                    _stmt_stack[-1].append(value_95)
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = local_t2p_l7989_076cdfdca7_33
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_96, value_98)
                    value_89 = value_99
                else:
                    value_89 = ""
                local_t2p_l7992_96f33e54b3_99 = value_89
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
                value_101 = -(1.0)
                local_t2p_l7993_bf1937c313_101 = value_101
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7994_59a977bced_102 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_104 = local_t2p_l7994_59a977bced_102
                            value_105 = local_t2p_l7986_cde1ed5499_8.get()
                            if value_105 is None:
                                raise PortableFault(1, None)
                            value_106 = value_105.get()
                            value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107.get()
                            value_109 = len(value_108.cells)
                            value_110 = int(value_109) & ((1 << 64) - 1)
                            value_111 = float(value_110)
                            value_112 = value_104 < value_111
                            value_113 = value_112
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_113:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l7986_cde1ed5499_8.get()
                                _stmt_stack[-1].append(value_114)
                                if value_114 is None:
                                    raise PortableFault(1, None)
                                value_115 = value_114.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = (value_115._fields[1].get() if value_115._addressed & (1 << 1) else value_115._fields[1])
                                _stmt_stack[-1].append(value_116)
                                if value_116 is None:
                                    raise PortableFault(1, None)
                                value_117 = value_116.get()
                                _stmt_stack[-1].append(value_117)
                                value_118 = local_t2p_l7994_59a977bced_102
                                value_119 = value_118
                                if math.isnan(value_119):
                                    value_119 = 0
                                elif math.isinf(value_119):
                                    value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                else:
                                    value_119 = int(value_119)
                                value_120 = int(value_119) & ((1 << 64) - 1)
                                if value_120 < 0 or value_120 >= len(value_117.cells):
                                    raise PortableFault(1, None)
                                value_121 = value_117.cells[value_120].get()
                                value_122 = local_t2p_l7991_5cb1ee2997_85
                                value_123 = value_121 == value_122
                                if value_123:
                                    try:
                                        value_124 = local_t2p_l7994_59a977bced_102
                                        local_t2p_l7993_bf1937c313_101 = value_124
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
                                value_125 = local_t2p_l7994_59a977bced_102
                                value_126 = value_125 + 1.0
                                local_t2p_l7994_59a977bced_102 = value_126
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
                value_127 = local_t2p_l7983_7443f8fc5e_1.get()
                value_128 = value_127 == "getItem"
                if value_128:
                    _stmt_stack.append([])
                    try:
                        value_129 = local_t2p_l7993_bf1937c313_101
                        value_130 = value_129 < 0.0
                        if value_130:
                            value_132 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                            _stmt_stack[-1].append(value_132)
                            value_131 = value_132
                        else:
                            value_133 = local_t2p_l7986_cde1ed5499_8.get()
                            _stmt_stack[-1].append(value_133)
                            if value_133 is None:
                                raise PortableFault(1, None)
                            value_134 = value_133.get()
                            _stmt_stack[-1].append(value_134)
                            value_135 = (value_134._fields[2].get() if value_134._addressed & (1 << 2) else value_134._fields[2])
                            _stmt_stack[-1].append(value_135)
                            if value_135 is None:
                                raise PortableFault(1, None)
                            value_136 = value_135.get()
                            _stmt_stack[-1].append(value_136)
                            value_137 = local_t2p_l7993_bf1937c313_101
                            value_138 = value_137
                            if math.isnan(value_138):
                                value_138 = 0
                            elif math.isinf(value_138):
                                value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                            else:
                                value_138 = int(value_138)
                            value_139 = int(value_138) & ((1 << 64) - 1)
                            if value_139 < 0 or value_139 >= len(value_136.cells):
                                raise PortableFault(1, None)
                            value_140 = value_136.cells[value_139].get()
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_141)
                            _stmt_stack[-1].append(value_142)
                            value_131 = value_142
                        _roots.operands[0].append(value_131)
                        return value_131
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
                value_143 = local_t2p_l7983_7443f8fc5e_1.get()
                value_144 = value_143 == "setItem"
                if value_144:
                    _stmt_stack.append([])
                    try:
                        value_145 = local_t2p_l7993_bf1937c313_101
                        value_146 = value_145 < 0.0
                        if value_146:
                            _stmt_stack.append([])
                            try:
                                value_147 = local_t2p_l7986_cde1ed5499_8.get()
                                _stmt_stack[-1].append(value_147)
                                if value_147 is None:
                                    raise PortableFault(1, None)
                                value_148 = value_147.get()
                                _stmt_stack[-1].append(value_148)
                                value_149 = (value_148._fields[1].get() if value_148._addressed & (1 << 1) else value_148._fields[1])
                                _stmt_stack[-1].append(value_149)
                                if value_149 is None:
                                    raise PortableFault(1, None)
                                value_150 = value_149.get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = local_t2p_l7991_5cb1ee2997_85
                                value_152 = value_150.capacity
                                try:
                                    value_150.cells.append(_Cell(value_151))
                                    value_153 = len(value_150.cells)
                                    value_150.capacity = value_152 if value_153 <= value_152 else max(value_153, max(1, value_152 * 2))
                                    if value_150.capacity != value_152:
                                        value_150.owner = object()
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
                                value_154 = local_t2p_l7986_cde1ed5499_8.get()
                                _stmt_stack[-1].append(value_154)
                                if value_154 is None:
                                    raise PortableFault(1, None)
                                value_155 = value_154.get()
                                _stmt_stack[-1].append(value_155)
                                value_156 = (value_155._fields[2].get() if value_155._addressed & (1 << 2) else value_155._fields[2])
                                _stmt_stack[-1].append(value_156)
                                if value_156 is None:
                                    raise PortableFault(1, None)
                                value_157 = value_156.get()
                                _stmt_stack[-1].append(value_157)
                                value_158 = local_t2p_l7992_96f33e54b3_99
                                value_159 = value_157.capacity
                                try:
                                    value_157.cells.append(_Cell(value_158))
                                    value_160 = len(value_157.cells)
                                    value_157.capacity = value_159 if value_160 <= value_159 else max(value_160, max(1, value_159 * 2))
                                    if value_157.capacity != value_159:
                                        value_157.owner = object()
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
                                value_161 = None
                                try:
                                    value_163 = local_t2p_l7986_cde1ed5499_8.get()
                                    if value_163 is None:
                                        raise PortableFault(1, None)
                                    value_164 = value_163.get()
                                    value_165 = (value_164._fields[2].get() if value_164._addressed & (1 << 2) else value_164._fields[2])
                                    if value_165 is None:
                                        raise PortableFault(1, None)
                                    value_166 = value_165.get()
                                    value_162 = value_166
                                except PortableFault as value_167:
                                    value_161 = value_167
                                    value_162 = None
                                value_168 = local_t2p_l7993_bf1937c313_101
                                value_169 = value_168
                                if math.isnan(value_169):
                                    value_169 = 0
                                elif math.isinf(value_169):
                                    value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                else:
                                    value_169 = int(value_169)
                                value_170 = int(value_169) & ((1 << 64) - 1)
                                value_171 = local_t2p_l7992_96f33e54b3_99
                                if value_161 is not None:
                                    raise value_161
                                if value_170 < 0 or value_170 >= len(value_162.cells):
                                    raise PortableFault(1, None)
                                value_162.cells[value_170].value = value_171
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
                        value_172 = local_t2p_l7993_bf1937c313_101
                        value_173 = value_172 >= 0.0
                        if value_173:
                            with _roots.heap.statement_context:
                                try:
                                    value_174 = local_t2p_l7993_bf1937c313_101
                                    value_175 = value_174 + 1.0
                                    local_t2p_l7995_fbb1b99a87_175 = value_175
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_177 = local_t2p_l7995_fbb1b99a87_175
                                            value_178 = local_t2p_l7986_cde1ed5499_8.get()
                                            if value_178 is None:
                                                raise PortableFault(1, None)
                                            value_179 = value_178.get()
                                            value_180 = (value_179._fields[1].get() if value_179._addressed & (1 << 1) else value_179._fields[1])
                                            if value_180 is None:
                                                raise PortableFault(1, None)
                                            value_181 = value_180.get()
                                            value_182 = len(value_181.cells)
                                            value_183 = int(value_182) & ((1 << 64) - 1)
                                            value_184 = float(value_183)
                                            value_185 = value_177 < value_184
                                            value_186 = value_185
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_186:
                                            break
                                        try:
                                            def value_187():
                                                nonlocal local_t2p_l7989_076cdfdca7_33, local_t2p_l7991_5cb1ee2997_85, local_t2p_l7992_96f33e54b3_99, local_t2p_l7993_bf1937c313_101, local_t2p_l7995_fbb1b99a87_175
                                                try:
                                                    value_188 = None
                                                    try:
                                                        value_190 = local_t2p_l7986_cde1ed5499_8.get()
                                                        if value_190 is None:
                                                            raise PortableFault(1, None)
                                                        value_191 = value_190.get()
                                                        value_192 = (value_191._fields[1].get() if value_191._addressed & (1 << 1) else value_191._fields[1])
                                                        if value_192 is None:
                                                            raise PortableFault(1, None)
                                                        value_193 = value_192.get()
                                                        value_189 = value_193
                                                    except PortableFault as value_194:
                                                        value_188 = value_194
                                                        value_189 = None
                                                    value_195 = local_t2p_l7995_fbb1b99a87_175
                                                    value_196 = value_195 - 1.0
                                                    value_197 = value_196
                                                    if math.isnan(value_197):
                                                        value_197 = 0
                                                    elif math.isinf(value_197):
                                                        value_197 = ((1 << 64) - 1) if value_197 > 0 else 0
                                                    else:
                                                        value_197 = int(value_197)
                                                    value_198 = int(value_197) & ((1 << 64) - 1)
                                                    value_199 = local_t2p_l7986_cde1ed5499_8.get()
                                                    if value_199 is None:
                                                        raise PortableFault(1, None)
                                                    value_200 = value_199.get()
                                                    value_201 = (value_200._fields[1].get() if value_200._addressed & (1 << 1) else value_200._fields[1])
                                                    if value_201 is None:
                                                        raise PortableFault(1, None)
                                                    value_202 = value_201.get()
                                                    value_203 = local_t2p_l7995_fbb1b99a87_175
                                                    value_204 = value_203
                                                    if math.isnan(value_204):
                                                        value_204 = 0
                                                    elif math.isinf(value_204):
                                                        value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
                                                    else:
                                                        value_204 = int(value_204)
                                                    value_205 = int(value_204) & ((1 << 64) - 1)
                                                    if value_205 < 0 or value_205 >= len(value_202.cells):
                                                        raise PortableFault(1, None)
                                                    value_206 = value_202.cells[value_205].get()
                                                    if value_188 is not None:
                                                        raise value_188
                                                    if value_198 < 0 or value_198 >= len(value_189.cells):
                                                        raise PortableFault(1, None)
                                                    value_189.cells[value_198].value = value_206
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_207 = None
                                                    try:
                                                        value_209 = local_t2p_l7986_cde1ed5499_8.get()
                                                        if value_209 is None:
                                                            raise PortableFault(1, None)
                                                        value_210 = value_209.get()
                                                        value_211 = (value_210._fields[2].get() if value_210._addressed & (1 << 2) else value_210._fields[2])
                                                        if value_211 is None:
                                                            raise PortableFault(1, None)
                                                        value_212 = value_211.get()
                                                        value_208 = value_212
                                                    except PortableFault as value_213:
                                                        value_207 = value_213
                                                        value_208 = None
                                                    value_214 = local_t2p_l7995_fbb1b99a87_175
                                                    value_215 = value_214 - 1.0
                                                    value_216 = value_215
                                                    if math.isnan(value_216):
                                                        value_216 = 0
                                                    elif math.isinf(value_216):
                                                        value_216 = ((1 << 64) - 1) if value_216 > 0 else 0
                                                    else:
                                                        value_216 = int(value_216)
                                                    value_217 = int(value_216) & ((1 << 64) - 1)
                                                    value_218 = local_t2p_l7986_cde1ed5499_8.get()
                                                    if value_218 is None:
                                                        raise PortableFault(1, None)
                                                    value_219 = value_218.get()
                                                    value_220 = (value_219._fields[2].get() if value_219._addressed & (1 << 2) else value_219._fields[2])
                                                    if value_220 is None:
                                                        raise PortableFault(1, None)
                                                    value_221 = value_220.get()
                                                    value_222 = local_t2p_l7995_fbb1b99a87_175
                                                    value_223 = value_222
                                                    if math.isnan(value_223):
                                                        value_223 = 0
                                                    elif math.isinf(value_223):
                                                        value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
                                                    else:
                                                        value_223 = int(value_223)
                                                    value_224 = int(value_223) & ((1 << 64) - 1)
                                                    if value_224 < 0 or value_224 >= len(value_221.cells):
                                                        raise PortableFault(1, None)
                                                    value_225 = value_221.cells[value_224].get()
                                                    if value_207 is not None:
                                                        raise value_207
                                                    if value_217 < 0 or value_217 >= len(value_208.cells):
                                                        raise PortableFault(1, None)
                                                    value_208.cells[value_217].value = value_225
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_187()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_226():
                                                nonlocal local_t2p_l7989_076cdfdca7_33, local_t2p_l7991_5cb1ee2997_85, local_t2p_l7992_96f33e54b3_99, local_t2p_l7993_bf1937c313_101, local_t2p_l7995_fbb1b99a87_175
                                                try:
                                                    value_227 = local_t2p_l7995_fbb1b99a87_175
                                                    value_228 = value_227 + 1.0
                                                    local_t2p_l7995_fbb1b99a87_175 = value_228
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_226()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_229 = local_t2p_l7986_cde1ed5499_8.get()
                                _stmt_stack[-1].append(value_229)
                                if value_229 is None:
                                    raise PortableFault(1, None)
                                value_230 = value_229.get()
                                _stmt_stack[-1].append(value_230)
                                value_231 = (value_230._fields[1].get() if value_230._addressed & (1 << 1) else value_230._fields[1])
                                _stmt_stack[-1].append(value_231)
                                if value_231 is None:
                                    raise PortableFault(1, None)
                                value_232 = value_231.get()
                                _stmt_stack[-1].append(value_232)
                                value_233 = len(value_232.cells)
                                value_234 = int(value_233) & ((1 << 64) - 1)
                                value_235 = value_234 > 0
                                if value_235:
                                    _stmt_stack.append([])
                                    try:
                                        value_236 = local_t2p_l7986_cde1ed5499_8.get()
                                        _stmt_stack[-1].append(value_236)
                                        if value_236 is None:
                                            raise PortableFault(1, None)
                                        value_237 = value_236.get()
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = (value_237._fields[1].get() if value_237._addressed & (1 << 1) else value_237._fields[1])
                                        _stmt_stack[-1].append(value_238)
                                        value_239 = local_t2p_l7986_cde1ed5499_8.get()
                                        _stmt_stack[-1].append(value_239)
                                        if value_239 is None:
                                            raise PortableFault(1, None)
                                        value_240 = value_239.get()
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = (value_240._fields[1].get() if value_240._addressed & (1 << 1) else value_240._fields[1])
                                        _stmt_stack[-1].append(value_241)
                                        if value_241 is None:
                                            raise PortableFault(1, None)
                                        value_242 = value_241.get()
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = len(value_242.cells)
                                        value_244 = int(value_243) & ((1 << 64) - 1)
                                        value_245 = value_244 - 1
                                        value_246 = int(value_245) & ((1 << 64) - 1)
                                        if value_238 is None:
                                            raise PortableFault(1, None)
                                        value_247 = value_238.get()
                                        _stmt_stack[-1].append(value_247)
                                        if value_246 < 0 or value_246 > len(value_247.cells):
                                            raise PortableFault(1, None)
                                        for value_248 in value_247.cells[value_246:]:
                                            value_248.clear()
                                        del value_247.cells[value_246:]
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
                                value_249 = local_t2p_l7986_cde1ed5499_8.get()
                                _stmt_stack[-1].append(value_249)
                                if value_249 is None:
                                    raise PortableFault(1, None)
                                value_250 = value_249.get()
                                _stmt_stack[-1].append(value_250)
                                value_251 = (value_250._fields[2].get() if value_250._addressed & (1 << 2) else value_250._fields[2])
                                _stmt_stack[-1].append(value_251)
                                if value_251 is None:
                                    raise PortableFault(1, None)
                                value_252 = value_251.get()
                                _stmt_stack[-1].append(value_252)
                                value_253 = len(value_252.cells)
                                value_254 = int(value_253) & ((1 << 64) - 1)
                                value_255 = value_254 > 0
                                if value_255:
                                    _stmt_stack.append([])
                                    try:
                                        value_256 = local_t2p_l7986_cde1ed5499_8.get()
                                        _stmt_stack[-1].append(value_256)
                                        if value_256 is None:
                                            raise PortableFault(1, None)
                                        value_257 = value_256.get()
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = (value_257._fields[2].get() if value_257._addressed & (1 << 2) else value_257._fields[2])
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = local_t2p_l7986_cde1ed5499_8.get()
                                        _stmt_stack[-1].append(value_259)
                                        if value_259 is None:
                                            raise PortableFault(1, None)
                                        value_260 = value_259.get()
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = (value_260._fields[2].get() if value_260._addressed & (1 << 2) else value_260._fields[2])
                                        _stmt_stack[-1].append(value_261)
                                        if value_261 is None:
                                            raise PortableFault(1, None)
                                        value_262 = value_261.get()
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = len(value_262.cells)
                                        value_264 = int(value_263) & ((1 << 64) - 1)
                                        value_265 = value_264 - 1
                                        value_266 = int(value_265) & ((1 << 64) - 1)
                                        if value_258 is None:
                                            raise PortableFault(1, None)
                                        value_267 = value_258.get()
                                        _stmt_stack[-1].append(value_267)
                                        if value_266 < 0 or value_266 > len(value_267.cells):
                                            raise PortableFault(1, None)
                                        for value_268 in value_267.cells[value_266:]:
                                            value_268.clear()
                                        del value_267.cells[value_266:]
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
                value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_269)
                _roots.operands[0].append(value_269)
                return value_269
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
