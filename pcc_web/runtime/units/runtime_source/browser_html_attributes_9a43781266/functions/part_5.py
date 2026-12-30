# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_html_attributes_ts_attrib_aca35efc8b(state, local_t2p_l7678_c427a6daae_0) -> str:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_attrib_aca35efc8b"
    with state._heap.frame(state, (local_t2p_l7678_c427a6daae_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7678_c427a6daae_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                value_5 = value_4 == ""
                if value_5:
                    value_7 = local_t2p_l7678_c427a6daae_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    value_6 = value_9
                else:
                    value_10 = local_t2p_l7678_c427a6daae_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
                    value_13 = value_12 + ":"
                    value_14 = local_t2p_l7678_c427a6daae_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    value_17 = value_13 + value_16
                    value_6 = value_17
                return value_6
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

def fn_t2p_rt_browser_html_attributes_ts_t2p_st_b86a2554fa(state, local_t2p_l7918_81b08305a5_0, local_t2p_l7919_40e920aac2_1):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_b86a2554fa"
    with state._heap.frame(state, (local_t2p_l7918_81b08305a5_0, local_t2p_l7919_40e920aac2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l7920_643fccc307_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l7920_643fccc307_3)
                    value_6 = value_5
                local_t2p_l7921_360c23b92b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l7921_360c23b92b_6)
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
                    local_t2p_l7922_c3181cb4d7_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l7922_c3181cb4d7_7
                            value_10 = local_t2p_l7918_81b08305a5_0.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_9 < value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l7921_360c23b92b_6
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                with _roots.heap.scope_context:
                                    try:
                                        value_23 = local_t2p_l7922_c3181cb4d7_7
                                        local_t2p_l7923_ca83d715b7_23 = value_23
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_25 = local_t2p_l7923_ca83d715b7_23
                                    value_26 = value_25 == 0.0
                                    if value_26:
                                        value_27 = "0"
                                    else:
                                        value_28 = local_t2p_l7923_ca83d715b7_23
                                        value_29 = _roots.keep(_t2p_float_text(value_28, 64, "Decimal"))
                                        value_27 = value_29
                                    value_30 = _roots.keep(value_27)
                                value_31 = "" + value_30
                                value_32 = value_22.capacity
                                try:
                                    value_22.cells.append(_Cell(value_31))
                                    value_33 = len(value_22.cells)
                                    value_22.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                                    if value_22.capacity != value_32:
                                        value_22.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l7922_c3181cb4d7_7
                                value_35 = value_34 + 1.0
                                local_t2p_l7922_c3181cb4d7_7 = value_35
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
                value_36 = local_t2p_l7919_40e920aac2_1.get()
                value_37 = not (value_36)
                if value_37:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l7924_deac328816_37 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_39 = local_t2p_l7924_deac328816_37
                                    value_40 = local_t2p_l7918_81b08305a5_0.get()
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                    if value_42 is None:
                                        raise PortableFault(1, None)
                                    value_43 = value_42.get()
                                    value_44 = (value_43._fields[8].get() if value_43._addressed & (1 << 8) else value_43._fields[8])
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    value_46 = len(value_45.cells)
                                    value_47 = int(value_46) & ((1 << 64) - 1)
                                    value_48 = float(value_47)
                                    value_49 = value_39 < value_48
                                    value_50 = value_49
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_50:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_51 = local_t2p_l7921_360c23b92b_6
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = local_t2p_l7918_81b08305a5_0.get()
                                        _stmt_stack[-1].append(value_53)
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = (value_56._fields[8].get() if value_56._addressed & (1 << 8) else value_56._fields[8])
                                        _stmt_stack[-1].append(value_57)
                                        if value_57 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_57.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l7924_deac328816_37
                                        value_60 = value_59
                                        if math.isnan(value_60):
                                            value_60 = 0
                                        elif math.isinf(value_60):
                                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                        else:
                                            value_60 = int(value_60)
                                        value_61 = int(value_60) & ((1 << 64) - 1)
                                        if value_61 < 0 or value_61 >= len(value_58.cells):
                                            raise PortableFault(1, None)
                                        value_62 = value_58.cells[value_61].get()
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = fn_t2p_rt_browser_html_attributes_ts_attrib_aca35efc8b(state, value_63)
                                        value_65 = value_52.capacity
                                        try:
                                            value_52.cells.append(_Cell(value_64))
                                            value_66 = len(value_52.cells)
                                            value_52.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                                            if value_52.capacity != value_65:
                                                value_52.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_67 = local_t2p_l7924_deac328816_37
                                        value_68 = value_67 + 1.0
                                        local_t2p_l7924_deac328816_37 = value_68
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
                value_69 = local_t2p_l7921_360c23b92b_6
                _roots.operands[0].append(value_69)
                return value_69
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
