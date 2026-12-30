# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_b1edbcf87c(state, local_t2p_l11355_d8a295d8ba_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_b1edbcf87c"
    with state._heap.frame(state, (local_t2p_l11355_d8a295d8ba_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l11356_c04f65c00a_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l11356_c04f65c00a_1
                            value_4 = local_t2p_l11355_d8a295d8ba_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_11 = None
                                try:
                                    value_13 = local_t2p_l11355_d8a295d8ba_0.get()
                                    _stmt_stack[-1].append(value_13)
                                    if value_13 is None:
                                        raise PortableFault(1, None)
                                    value_14 = value_13.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = local_t2p_l11356_c04f65c00a_1
                                    value_16 = value_15
                                    if math.isnan(value_16):
                                        value_16 = 0
                                    elif math.isinf(value_16):
                                        value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                                    else:
                                        value_16 = int(value_16)
                                    value_17 = int(value_16) & ((1 << 64) - 1)
                                    if value_17 < 0 or value_17 >= len(value_14.cells):
                                        raise PortableFault(1, None)
                                    value_18 = value_14.cells[value_17].get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_12 = value_19
                                except PortableFault as value_20:
                                    value_11 = value_20
                                    value_12 = None
                                with _roots.heap.scope_context:
                                    try:
                                        value_21 = _Vector([], 0)
                                        local_t2p_l11357_395440dedb_21 = _roots.bind(_Cell(value_21))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_23 = _roots.keep(local_t2p_l11357_395440dedb_21)
                                    value_24 = value_23
                                if value_11 is not None:
                                    raise value_11
                                value_12._cell(2).value = value_24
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
                                value_25 = local_t2p_l11356_c04f65c00a_1
                                value_26 = value_25 + 1.0
                                local_t2p_l11356_c04f65c00a_1 = value_26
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
                while True:
                    try:
                        value_27 = local_t2p_l11355_d8a295d8ba_0.get()
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = len(value_28.cells)
                        value_30 = int(value_29) & ((1 << 64) - 1)
                        value_31 = float(value_30)
                        value_32 = value_31 > 0.0
                        value_33 = value_32
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_33:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l11355_d8a295d8ba_0.get()
                            _stmt_stack[-1].append(value_34)
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = len(value_35.cells)
                            value_37 = int(value_36) & ((1 << 64) - 1)
                            value_38 = value_37 > 0
                            if value_38:
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l11355_d8a295d8ba_0.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l11355_d8a295d8ba_0.get()
                                    _stmt_stack[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = len(value_41.cells)
                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                    value_44 = value_43 - 1
                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_39.get()
                                    _stmt_stack[-1].append(value_46)
                                    if value_45 < 0 or value_45 > len(value_46.cells):
                                        raise PortableFault(1, None)
                                    for value_47 in value_46.cells[value_45:]:
                                        value_47.clear()
                                    del value_46.cells[value_45:]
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
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_document_owner_ts_t2p_sta_ad5b1ad1c6(state, local_t2p_l11421_910a025d47_0, local_t2p_l11422_04b1d47b47_1) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_ad5b1ad1c6"
    with state._heap.frame(state, (local_t2p_l11421_910a025d47_0, local_t2p_l11422_04b1d47b47_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l11422_04b1d47b47_1.get()
                value_4 = value_3 < 4.0
                if value_4:
                    try:
                        value_5 = local_t2p_l11421_910a025d47_0.get()
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        value_7 = local_t2p_l11422_04b1d47b47_1.get()
                        value_8 = value_7
                        if math.isnan(value_8):
                            value_8 = 0
                        elif math.isinf(value_8):
                            value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
                        else:
                            value_8 = int(value_8)
                        value_9 = int(value_8) & ((1 << 64) - 1)
                        if value_9 < 0 or value_9 >= len(value_6.cells):
                            raise PortableFault(1, None)
                        value_10 = value_6.cells[value_9].get()
                        return value_10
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
                value_11 = local_t2p_l11422_04b1d47b47_1.get()
                value_12 = value_11 == 4.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l11422_04b1d47b47_1.get()
                    value_15 = value_14 == 6.0
                    value_13 = value_15
                local_t2p_l11423_563ae171e8_15 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l11421_910a025d47_0.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l11423_563ae171e8_15
                if value_19:
                    value_20 = 1.0
                else:
                    value_20 = 0.0
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_23 = value_18.cells[value_22].get()
                local_t2p_l11424_2c2ee217cb_23 = value_23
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
                value_25 = local_t2p_l11421_910a025d47_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l11423_563ae171e8_15
                if value_27:
                    value_28 = 3.0
                else:
                    value_28 = 2.0
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_26.cells):
                    raise PortableFault(1, None)
                value_31 = value_26.cells[value_30].get()
                local_t2p_l11425_6bdfea76ff_31 = value_31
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
                value_33 = local_t2p_l11425_6bdfea76ff_31
                value_34 = local_t2p_l11425_6bdfea76ff_31
                value_35 = value_33 != value_34
                if value_35:
                    try:
                        value_36 = local_t2p_l11425_6bdfea76ff_31
                        return value_36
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
                value_37 = local_t2p_l11422_04b1d47b47_1.get()
                value_38 = value_37 == 4.0
                value_39 = value_38
                if not value_38:
                    value_40 = local_t2p_l11422_04b1d47b47_1.get()
                    value_41 = value_40 == 7.0
                    value_39 = value_41
                local_t2p_l11426_5458fbb702_41 = value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l11426_5458fbb702_41
                value_44 = local_t2p_l11425_6bdfea76ff_31
                value_45 = value_44 < 0.0
                value_46 = value_43 == value_45
                if value_46:
                    value_48 = local_t2p_l11424_2c2ee217cb_23
                    value_49 = local_t2p_l11425_6bdfea76ff_31
                    value_50 = value_48 + value_49
                    value_47 = value_50
                else:
                    value_51 = local_t2p_l11424_2c2ee217cb_23
                    value_47 = value_51
                return value_47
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_565d3eea55 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_565d3eea55(state, local_t2p_l11544_2883685e5e_0, local_t2p_l11545_caf3a5f4b2_1, local_t2p_l11546_c4efed110e_2):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_565d3eea55"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_565d3eea55, unit_51fda80c043a, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_565d3eea55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_565d3eea55 = True
    with state._heap.frame(state, (local_t2p_l11544_2883685e5e_0, local_t2p_l11545_caf3a5f4b2_1, local_t2p_l11546_c4efed110e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l11544_2883685e5e_0.get()
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_5 = local_t2p_l11545_caf3a5f4b2_1.get()
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = local_t2p_l11546_c4efed110e_2.get()
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = _roots.keep(_Vector([value_8, value_12], 2))
                                local_t2p_l11547_27f34bbda0_13 = _roots.bind(_Cell(value_13))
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
                            value_15 = _roots.keep(local_t2p_l11547_27f34bbda0_13)
                            value_16 = value_15
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_17 = value_4.invoke(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_18], 1))
                        local_t2p_l11548_0eaba0be90_19 = _roots.bind(_Cell(value_19))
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
                    value_21 = _roots.keep(local_t2p_l11548_0eaba0be90_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l11549_a6251507bb_24 = value_24
                _roots.scopes[-1].append(local_t2p_l11549_a6251507bb_24)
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
                value_26 = local_t2p_l11549_a6251507bb_24
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca(state, value_28)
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
                value_30 = local_t2p_l11549_a6251507bb_24
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _roots.operands[0].append(value_31)
                return value_31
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
