# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_state_10496____82d5921842 = False
def fn_t2p_rt_browser_style_ts_state_10496____82d5921842(state, local_t2p_l9199_758a1a35df_0, local_t2p_l9200_b5b741cffa_1):
    "Generated function: fn_t2p_rt_browser_style_ts_state_10496____82d5921842"
    global _linked_fn_t2p_rt_browser_style_ts_state_10496____82d5921842, unit_6246d272c105, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_style_ts_state_10496____82d5921842:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_style_ts_state_10496____82d5921842 = True
    with state._heap.frame(state, (local_t2p_l9199_758a1a35df_0, local_t2p_l9200_b5b741cffa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9201_9191cd3c51_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l9201_9191cd3c51_2
                            value_5 = local_t2p_l9199_758a1a35df_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l9199_758a1a35df_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l9201_9191cd3c51_2
                                value_19 = value_18
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                _stmt_stack[-1].append(value_23)
                                value_24 = _storage._copy_722c8d56560652(value_23, False)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l9200_b5b741cffa_1.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _storage._copy_722c8d56560652(value_26, False)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_25, value_28)
                                if value_29:
                                    with _roots.heap.statement_context:
                                        value_30 = local_t2p_l9199_758a1a35df_0.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l9199_758a1a35df_0.get()
                                        _stmt_stack[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                                        _stmt_stack[-1].append(value_34)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l9201_9191cd3c51_2
                                        value_37 = value_36
                                        if math.isnan(value_37):
                                            value_37 = 0
                                        elif math.isinf(value_37):
                                            value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                        else:
                                            value_37 = int(value_37)
                                        value_38 = int(value_37) & ((1 << 64) - 1)
                                        if value_38 < 0 or value_38 >= len(value_35.cells):
                                            raise PortableFault(1, None)
                                        value_39 = value_35.cells[value_38].get()
                                        _stmt_stack[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_31, value_42)
                                        _stmt_stack[-1].append(value_43)
                                    try:
                                        value_44 = local_t2p_l9199_758a1a35df_0.get()
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        value_48 = local_t2p_l9201_9191cd3c51_2
                                        value_49 = value_48
                                        if math.isnan(value_49):
                                            value_49 = 0
                                        elif math.isinf(value_49):
                                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                        else:
                                            value_49 = int(value_49)
                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                        if value_50 < 0 or value_50 >= len(value_47.cells):
                                            raise PortableFault(1, None)
                                        value_51 = value_47.cells[value_50].get()
                                        _roots.operands[0].append(value_51)
                                        return value_51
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
                                value_52 = local_t2p_l9201_9191cd3c51_2
                                value_53 = value_52 + 1.0
                                local_t2p_l9201_9191cd3c51_2 = value_53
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
                value_54 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_54)
                _stmt_stack[-1].append(value_55)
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
                value_56 = local_t2p_l9199_758a1a35df_0.get()
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                value_60 = 0.0
                if math.isnan(value_60):
                    value_60 = 0
                elif math.isinf(value_60):
                    value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                else:
                    value_60 = int(value_60)
                value_61 = int(value_60) & ((1 << 64) - 1)
                if value_61 < 0 or value_61 >= len(value_59.cells):
                    raise PortableFault(1, None)
                value_62 = value_59.cells[value_61].get()
                _roots.operands[0].append(value_62)
                return value_62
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

_linked_fn_t2p_rt_browser_style_ts_authorBackground_45adde8899 = False
def fn_t2p_rt_browser_style_ts_authorBackground_45adde8899(state, local_t2p_l9413_2fc981e722_0, local_t2p_l9414_b877f34392_1, local_t2p_l9415_941cea1292_2) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_authorBackground_45adde8899"
    global _linked_fn_t2p_rt_browser_style_ts_authorBackground_45adde8899, unit_0e067794d24b, unit_79b938eedb28, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_style_ts_authorBackground_45adde8899:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_style_ts_authorBackground_45adde8899 = True
    with state._heap.frame(state, (local_t2p_l9413_2fc981e722_0, local_t2p_l9414_b877f34392_1, local_t2p_l9415_941cea1292_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    value_4 = local_t2p_l9413_2fc981e722_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_6 = len(value_5.cells)
                    value_7 = int(value_6) & ((1 << 64) - 1)
                    value_8 = float(value_7)
                    value_9 = value_8 - 1.0
                    local_t2p_l9416_a0f3d36e7f_9 = value_9
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l9416_a0f3d36e7f_9
                            value_12 = value_11 >= 0.0
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_14 = local_t2p_l9413_2fc981e722_0.get()
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = local_t2p_l9416_a0f3d36e7f_9
                                    value_17 = value_16
                                    if math.isnan(value_17):
                                        value_17 = 0
                                    elif math.isinf(value_17):
                                        value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                    else:
                                        value_17 = int(value_17)
                                    value_18 = int(value_17) & ((1 << 64) - 1)
                                    if value_18 < 0 or value_18 >= len(value_15.cells):
                                        raise PortableFault(1, None)
                                    value_19 = value_15.cells[value_18].get()
                                    local_t2p_l9417_7f1d301d55_19 = value_19
                                    _roots.scopes[-1].append(local_t2p_l9417_7f1d301d55_19)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l9417_7f1d301d55_19
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
                                    _stmt_stack[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.invoke()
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
                                    value_25 = local_t2p_l9417_7f1d301d55_19
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l9414_b877f34392_1.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l9415_941cea1292_2.get()
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell("background-color")
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l9417_7f1d301d55_19
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_e811c4e963(state, value_28, value_30, value_32, value_33, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l9418_dc3901990f_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l9418_dc3901990f_38)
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
                                    value_40 = local_t2p_l9418_dc3901990f_38
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                    value_43 = not (value_42)
                                    if value_43:
                                        def value_44():
                                            nonlocal local_t2p_l9416_a0f3d36e7f_9
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_44()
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
                                    value_45 = local_t2p_l9418_dc3901990f_38
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                                    local_t2p_l9419_429da80dea_47 = _roots.bind(_Cell(value_47))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l9419_429da80dea_47.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l9418_dc3901990f_38
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell("value")
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_50, value_54, value_55)
                                    local_t2p_l9420_e341f6906d_56 = value_56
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
                                    value_58 = local_t2p_l9419_429da80dea_47.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l9419_429da80dea_47.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l9420_e341f6906d_56
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("children")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_61, value_63, value_64)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_59, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    local_t2p_l9421_77537bba49_67 = value_67
                                    _roots.scopes[-1].append(local_t2p_l9421_77537bba49_67)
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
                                    value_69 = local_t2p_l9421_77537bba49_67
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = len(value_70.cells)
                                    value_72 = int(value_71) & ((1 << 64) - 1)
                                    value_73 = float(value_72)
                                    value_74 = value_73 != 1.0
                                    if value_74:
                                        def value_75():
                                            nonlocal local_t2p_l9416_a0f3d36e7f_9, local_t2p_l9420_e341f6906d_56
                                            with _roots.heap.statement_context:
                                                value_76 = _Cell("t2p: compound computed background-color requires color syntax")
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_76)
                                                _stmt_stack[-1].append(value_77)
                                        value_75()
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
                                    value_78 = local_t2p_l9421_77537bba49_67
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    value_80 = 0.0
                                    if math.isnan(value_80):
                                        value_80 = 0
                                    elif math.isinf(value_80):
                                        value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                    else:
                                        value_80 = int(value_80)
                                    value_81 = int(value_80) & ((1 << 64) - 1)
                                    if value_81 < 0 or value_81 >= len(value_79.cells):
                                        raise PortableFault(1, None)
                                    value_82 = value_79.cells[value_81].get()
                                    local_t2p_l9422_51df74631d_82 = value_82
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l9419_429da80dea_47.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = local_t2p_l9422_51df74631d_82
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell("type")
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_85, value_87, value_88)
                                    local_t2p_l9423_a41db1db8a_89 = value_89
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
                                    value_91 = local_t2p_l9423_a41db1db8a_89
                                    value_92 = value_91 == "Hash"
                                    if value_92:
                                        def value_93():
                                            nonlocal local_t2p_l9416_a0f3d36e7f_9, local_t2p_l9420_e341f6906d_56, local_t2p_l9422_51df74631d_82, local_t2p_l9423_a41db1db8a_89
                                            with _roots.heap.statement_context:
                                                value_94 = local_t2p_l9419_429da80dea_47.get()
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = _Cell(value_94)
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = local_t2p_l9422_51df74631d_82
                                                value_97 = _Cell(value_96)
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = _Cell("value")
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_95, value_97, value_98)
                                                value_100 = "#" + value_99
                                                raise _Return(value_100)
                                        value_93()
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
                                    value_101 = local_t2p_l9423_a41db1db8a_89
                                    value_102 = value_101 == "Identifier"
                                    if value_102:
                                        def value_103():
                                            nonlocal local_t2p_l9416_a0f3d36e7f_9, local_t2p_l9420_e341f6906d_56, local_t2p_l9422_51df74631d_82, local_t2p_l9423_a41db1db8a_89
                                            with _roots.heap.statement_context:
                                                value_104 = local_t2p_l9419_429da80dea_47.get()
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = _Cell(value_104)
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = local_t2p_l9422_51df74631d_82
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell("name")
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_105, value_107, value_108)
                                                raise _Return(value_109)
                                        value_103()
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
                                    value_110 = _Cell("t2p: linked background color token requires its computed value")
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_110)
                                    _stmt_stack[-1].append(value_111)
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
                                value_112 = local_t2p_l9416_a0f3d36e7f_9
                                value_113 = value_112 - 1.0
                                local_t2p_l9416_a0f3d36e7f_9 = value_113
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
            try:
                return ""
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee(state, local_t2p_l9623_79b62870fb_0, local_t2p_l9624_9d201b5a8d_1, local_t2p_l9625_748040d0b9_2, local_t2p_l9626_bee3119224_3, local_t2p_l9627_2aa0577c4e_4, local_t2p_l9628_3dd930438a_5):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee, unit_2287a2607fec, unit_557cc4ea44b0, unit_6246d272c105, unit_71732140551d, unit_98bdfc8f3ce0, unit_ac2a4879f67a, unit_b1718dedae56, unit_bac604d1f20d, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_ec3a391ded23, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_8 as unit_bac604d1f20d
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_15_b2cd60f2ee = True
    with state._heap.frame(state, (local_t2p_l9623_79b62870fb_0, local_t2p_l9624_9d201b5a8d_1, local_t2p_l9625_748040d0b9_2, local_t2p_l9626_bee3119224_3, local_t2p_l9627_2aa0577c4e_4, local_t2p_l9628_3dd930438a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9624_9d201b5a8d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9627_2aa0577c4e_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Element")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_8, value_11, value_12)
                local_t2p_l9629_1bbfb3f060_13 = value_13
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
                value_15 = local_t2p_l9624_9d201b5a8d_1.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l9629_1bbfb3f060_13
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_18, value_20)
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                value_24 = local_t2p_l9626_bee3119224_3.get()
                value_25 = value_23 != value_24
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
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
                try:
                    local_t2p_l9630_ac9e543b57_27 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_29 = local_t2p_l9630_ac9e543b57_27
                            value_30 = local_t2p_l9623_79b62870fb_0.get()
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_29 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l9623_79b62870fb_0.get()
                                _stmt_stack[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l9630_ac9e543b57_27
                                value_44 = value_43
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_42.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_42.cells[value_45].get()
                                _stmt_stack[-1].append(value_46)
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                value_49 = local_t2p_l9629_1bbfb3f060_13
                                value_50 = value_48 == value_49
                                if value_50:
                                    with _roots.heap.statement_context:
                                        value_51 = local_t2p_l9623_79b62870fb_0.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = local_t2p_l9629_1bbfb3f060_13
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_52, value_54)
                                        _stmt_stack[-1].append(value_55)
                                    try:
                                        value_56 = local_t2p_l9623_79b62870fb_0.get()
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        value_60 = local_t2p_l9630_ac9e543b57_27
                                        value_61 = value_60
                                        if math.isnan(value_61):
                                            value_61 = 0
                                        elif math.isinf(value_61):
                                            value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                        else:
                                            value_61 = int(value_61)
                                        value_62 = int(value_61) & ((1 << 64) - 1)
                                        if value_62 < 0 or value_62 >= len(value_59.cells):
                                            raise PortableFault(1, None)
                                        value_63 = value_59.cells[value_62].get()
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                                        _roots.operands[0].append(value_66)
                                        return value_66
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
                                value_67 = local_t2p_l9630_ac9e543b57_27
                                value_68 = value_67 + 1.0
                                local_t2p_l9630_ac9e543b57_27 = value_68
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
                value_69 = local_t2p_l9624_9d201b5a8d_1.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l9629_1bbfb3f060_13
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("style")
                _stmt_stack[-1].append(value_75)
                value_76 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_72, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                local_t2p_l9631_d7c5533369_76 = value_76
                _roots.scopes[-1].append(local_t2p_l9631_d7c5533369_76)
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
                value_78 = local_t2p_l9631_d7c5533369_76
                value_79 = _storage._read_tag_722c8d56560652(value_78, _roots.operands[-1])
                value_80 = value_79 == 4
                if value_80:
                    value_82 = local_t2p_l9631_d7c5533369_76
                    if value_82.tag != 4:
                        raise PortableFault(1, None)
                    value_83 = value_82._read(0)
                    value_81 = value_83
                else:
                    value_81 = ""
                local_t2p_l9632_023c3fc4eb_83 = value_81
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l9627_2aa0577c4e_4.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _storage._copy_722c8d56560652(value_86, False)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l9629_1bbfb3f060_13
                        value_89 = local_t2p_l9632_023c3fc4eb_83
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36(state, value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l9632_023c3fc4eb_83
                        value_93 = _roots.keep(unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Style_1714____12a3fc3cef(value_85, value_87, value_88, value_92, value_91))
                        local_t2p_l9633_fdd54e6d53_93 = _roots.bind(_Cell(value_93))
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
                    value_95 = _roots.keep(local_t2p_l9633_fdd54e6d53_93)
                    value_96 = value_95
                local_t2p_l9634_44db9991a8_96 = value_96
                _roots.scopes[-1].append(local_t2p_l9634_44db9991a8_96)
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
                value_98 = local_t2p_l9625_748040d0b9_2.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _storage._copy_722c8d56560652(value_98, False)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l9623_79b62870fb_0.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l9629_1bbfb3f060_13
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                def value_105(capture0, capture1):
                    def invoke(argument2):
                        return unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_106 = capture0.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture1.get()
                        value_109 = _Cell(value_108)
                        return value_105(value_107, value_109)
                    return _Function(unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790, invoke, clone, state._function_code(unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790), (state, capture0, capture1,))
                value_110 = _roots.keep(value_105(value_102, value_104))
                value_111 = value_110
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l9623_79b62870fb_0.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l9634_44db9991a8_96
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                def value_116(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_117 = capture0.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture1.get()
                        value_120 = _Cell(value_119)
                        return value_116(value_118, value_120)
                    return _Function(unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d, invoke, clone, state._function_code(unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d), (state, capture0, capture1,))
                value_121 = _roots.keep(value_116(value_113, value_115))
                value_122 = value_121
                _stmt_stack[-1].append(value_122)
                def value_123():
                    def invoke(argument0):
                        return unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d(state, _Cell(argument0))
                    def clone():
                        return value_123()
                    return _Function(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d, invoke, clone, state._function_code(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d), (state, ))
                value_124 = _roots.keep(value_123())
                value_125 = value_124
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l9623_79b62870fb_0.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l9629_1bbfb3f060_13
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                def value_130(capture0, capture1):
                    def invoke(argument2):
                        return unit_2287a2607fec.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_131 = capture0.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture1.get()
                        value_134 = _Cell(value_133)
                        return value_130(value_132, value_134)
                    return _Function(unit_2287a2607fec.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6, invoke, clone, state._function_code(unit_2287a2607fec.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6), (state, capture0, capture1,))
                value_135 = _roots.keep(value_130(value_127, value_129))
                value_136 = value_135
                _stmt_stack[-1].append(value_136)
                def value_137():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_137()
                    return _Function(unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc, invoke, clone, state._function_code(unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc), (state, ))
                value_138 = _roots.keep(value_137())
                value_139 = value_138
                _stmt_stack[-1].append(value_139)
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (value_111, value_122, value_125, value_136, value_139,))
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_100, value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_143)
                _stmt_stack[-1].append(value_144)
                local_t2p_l9635_bd104ead70_144 = value_144
                _roots.scopes[-1].append(local_t2p_l9635_bd104ead70_144)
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
                value_146 = local_t2p_l9635_bd104ead70_144
                value_147 = _storage._read_tag_722c8d56560652(value_146, _roots.operands[-1])
                value_148 = value_147 == 7
                if value_148:
                    try:
                        value_149 = None
                        try:
                            value_151 = local_t2p_l9635_bd104ead70_144
                            if value_151.tag != 7:
                                raise PortableFault(1, None)
                            value_152 = value_151._read(0)
                            if value_152 is None:
                                raise PortableFault(1, None)
                            value_153 = value_152.get()
                            value_150 = value_153
                        except PortableFault as value_154:
                            value_149 = value_154
                            value_150 = None
                        if value_149 is not None:
                            raise value_149
                        value_150._cell(10).value = True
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
            try:
                value_155 = None
                try:
                    value_157 = local_t2p_l9634_44db9991a8_96
                    if value_157 is None:
                        raise PortableFault(1, None)
                    value_158 = value_157.get()
                    value_156 = value_158
                except PortableFault as value_159:
                    value_155 = value_159
                    value_156 = None
                value_160 = local_t2p_l9635_bd104ead70_144
                value_161 = _storage._copy_722c8d56560652(value_160, False)
                if value_155 is not None:
                    raise value_155
                value_156._cell(0).value = _storage._store_722c8d56560652(value_156._cell(0).value, value_161)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_162 = local_t2p_l9623_79b62870fb_0.get()
                _stmt_stack[-1].append(value_162)
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                _stmt_stack[-1].append(value_163)
                value_164 = (value_163._fields[1].get() if value_163._addressed & (1 << 1) else value_163._fields[1])
                _stmt_stack[-1].append(value_164)
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164.get()
                _stmt_stack[-1].append(value_165)
                value_166 = local_t2p_l9634_44db9991a8_96
                value_167 = value_165.capacity
                try:
                    value_165.cells.append(_Cell(value_166))
                    value_168 = len(value_165.cells)
                    value_165.capacity = value_167 if value_168 <= value_167 else max(value_168, max(1, value_167 * 2))
                    if value_165.capacity != value_167:
                        value_165.owner = object()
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
            try:
                value_169 = local_t2p_l9635_bd104ead70_144
                value_170 = _storage._copy_722c8d56560652(value_169, False)
                _roots.operands[0].append(value_170)
                return value_170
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d(state, local_t2p_l9643_6a5918ef8d_0, local_t2p_l9644_206fa57414_1, local_t2p_l9645_aba464ef52_2, local_t2p_l9646_3f7dac2785_3):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_f55b48601d = True
    with state._heap.frame(state, (local_t2p_l9643_6a5918ef8d_0, local_t2p_l9644_206fa57414_1, local_t2p_l9645_aba464ef52_2, local_t2p_l9646_3f7dac2785_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l9643_6a5918ef8d_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l9645_aba464ef52_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l9644_206fa57414_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l9646_3f7dac2785_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe(state, value_6, value_9, value_11, value_13)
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95(state, local_t2p_l9652_7792daa1cf_0, local_t2p_l9653_4d2264b6b5_1, local_t2p_l9654_1aebe3c742_2):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95, unit_ca9d0aa8d6b4, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_19_9845199c95 = True
    with state._heap.frame(state, (local_t2p_l9652_7792daa1cf_0, local_t2p_l9653_4d2264b6b5_1, local_t2p_l9654_1aebe3c742_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9652_7792daa1cf_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l9652_7792daa1cf_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l9653_4d2264b6b5_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_style_ts_state_10496____82d5921842(state, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9654_1aebe3c742_2.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = 0.0
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_17 = value_14.cells[value_16].get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5(state, value_5, value_12, value_19)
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
                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_21)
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
