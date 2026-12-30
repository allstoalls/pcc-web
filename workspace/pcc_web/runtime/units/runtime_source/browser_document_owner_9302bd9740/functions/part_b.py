# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_877d74e354 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_877d74e354(state, local_t2p_l236_fe30b3e5b5_0):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_877d74e354"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_877d74e354, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_877d74e354:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_877d74e354 = True
    with state._heap.frame(state, (local_t2p_l236_fe30b3e5b5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l236_fe30b3e5b5_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                local_t2p_l237_c486ecb3d7_4 = value_4
                _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_4)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l236_fe30b3e5b5_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l238_82cc8a8f4f_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l238_82cc8a8f4f_11)
                    value_14 = value_13
                if value_6 is not None:
                    raise value_6
                value_7._cell(3).value = value_14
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
                value_15 = local_t2p_l237_c486ecb3d7_4
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d00c16b7d6 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_d00c16b7d6(state, local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, local_t2p_l244_a1c0e986e2_2, local_t2p_l245_2dbae27358_3, local_t2p_l246_0cb76d6b74_4) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_d00c16b7d6"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d00c16b7d6, unit_cc821871b314
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d00c16b7d6:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_8 as unit_cc821871b314
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_d00c16b7d6 = True
    with state._heap.frame(state, (local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, local_t2p_l244_a1c0e986e2_2, local_t2p_l245_2dbae27358_3, local_t2p_l246_0cb76d6b74_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l245_2dbae27358_3.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                if value_7:
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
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
                value_8 = local_t2p_l244_a1c0e986e2_2.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_8.value = False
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
                value_9 = local_t2p_l243_ca8ea9adc4_1.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                local_t2p_l247_8ba40fafca_10 = value_10
                _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l243_ca8ea9adc4_1.get()
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l248_babe08786a_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l248_babe08786a_13)
                    value_16 = value_15
                if value_12 is None:
                    raise PortableFault(1, None)
                value_12.value = value_16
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
                    local_t2p_l249_fdaedc4341_16 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l249_fdaedc4341_16
                            value_19 = local_t2p_l247_8ba40fafca_10
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = len(value_20.cells)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            value_23 = float(value_22)
                            value_24 = value_18 < value_23
                            value_25 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_25:
                            break
                        try:
                            try:
                                value_26 = None
                                try:
                                    value_28 = local_t2p_l247_8ba40fafca_10
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    value_30 = local_t2p_l249_fdaedc4341_16
                                    value_31 = value_30
                                    if math.isnan(value_31):
                                        value_31 = 0
                                    elif math.isinf(value_31):
                                        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                    else:
                                        value_31 = int(value_31)
                                    value_32 = int(value_31) & ((1 << 64) - 1)
                                    if value_32 < 0 or value_32 >= len(value_29.cells):
                                        raise PortableFault(1, None)
                                    value_33 = value_29.cells[value_32].get()
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_27 = value_34
                                except PortableFault as value_35:
                                    value_26 = value_35
                                    value_27 = None
                                if value_26 is not None:
                                    raise value_26
                                value_27._cell(4).value = False
                            finally:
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
                                value_36 = local_t2p_l249_fdaedc4341_16
                                value_37 = value_36 + 1.0
                                local_t2p_l249_fdaedc4341_16 = value_37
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l250_56655f14ae_37 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l250_56655f14ae_37
                            value_40 = local_t2p_l247_8ba40fafca_10
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = len(value_41.cells)
                            value_43 = int(value_42) & ((1 << 64) - 1)
                            value_44 = float(value_43)
                            value_45 = value_39 < value_44
                            value_46 = value_45
                            if value_45:
                                value_47 = local_t2p_l245_2dbae27358_3.get()
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                value_49 = not (value_48)
                                value_46 = value_49
                            value_50 = value_46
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
                        if not value_50:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_51 = local_t2p_l247_8ba40fafca_10
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    value_53 = local_t2p_l250_56655f14ae_37
                                    value_54 = value_53
                                    if math.isnan(value_54):
                                        value_54 = 0
                                    elif math.isinf(value_54):
                                        value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                    else:
                                        value_54 = int(value_54)
                                    value_55 = int(value_54) & ((1 << 64) - 1)
                                    if value_55 < 0 or value_55 >= len(value_52.cells):
                                        raise PortableFault(1, None)
                                    value_56 = value_52.cells[value_55].get()
                                    local_t2p_l251_ee109d0e5e_56 = _roots.bind(_Cell(value_56))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l252_8ef0626be3_57 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_59 = local_t2p_l252_8ef0626be3_57
                                                value_60 = local_t2p_l251_ee109d0e5e_56.get()
                                                if value_60 is None:
                                                    raise PortableFault(1, None)
                                                value_61 = value_60.get()
                                                value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                                                if value_62 is None:
                                                    raise PortableFault(1, None)
                                                value_63 = value_62.get()
                                                value_64 = len(value_63.cells)
                                                value_65 = int(value_64) & ((1 << 64) - 1)
                                                value_66 = float(value_65)
                                                value_67 = value_59 < value_66
                                                value_68 = value_67
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_68:
                                                break
                                            try:
                                                def value_69():
                                                    nonlocal local_t2p_l250_56655f14ae_37, local_t2p_l252_8ef0626be3_57
                                                    with _roots.heap.statement_context:
                                                        value_70 = None
                                                        try:
                                                            value_72 = local_t2p_l251_ee109d0e5e_56.get()
                                                            _stmt_stack[-1].append(value_72)
                                                            if value_72 is None:
                                                                raise PortableFault(1, None)
                                                            value_73 = value_72.get()
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                                                            _stmt_stack[-1].append(value_74)
                                                            if value_74 is None:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = local_t2p_l252_8ef0626be3_57
                                                            value_77 = value_76
                                                            if math.isnan(value_77):
                                                                value_77 = 0
                                                            elif math.isinf(value_77):
                                                                value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                                            else:
                                                                value_77 = int(value_77)
                                                            value_78 = int(value_77) & ((1 << 64) - 1)
                                                            if value_78 < 0 or value_78 >= len(value_75.cells):
                                                                raise PortableFault(1, None)
                                                            value_79 = value_75.cells[value_78].get()
                                                            _stmt_stack[-1].append(value_79)
                                                            if value_79 is None:
                                                                raise PortableFault(1, None)
                                                            value_80 = value_79.get()
                                                            _stmt_stack[-1].append(value_80)
                                                            value_71 = value_80
                                                        except PortableFault as value_81:
                                                            value_70 = value_81
                                                            value_71 = None
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_82 = _Vector([], 0)
                                                                local_t2p_l253_976a7ba71d_82 = _roots.bind(_Cell(value_82))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_84 = _roots.keep(local_t2p_l253_976a7ba71d_82)
                                                            value_85 = value_84
                                                        if value_70 is not None:
                                                            raise value_70
                                                        value_71._cell(9).value = value_85
                                                value_69()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_86():
                                                    nonlocal local_t2p_l250_56655f14ae_37, local_t2p_l252_8ef0626be3_57
                                                    try:
                                                        value_87 = local_t2p_l252_8ef0626be3_57
                                                        value_88 = value_87 + 1.0
                                                        local_t2p_l252_8ef0626be3_57 = value_88
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_86()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l251_ee109d0e5e_56.get()
                                    _stmt_stack[-1].append(value_89)
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                                    _stmt_stack[-1].append(value_91)
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91.get()
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = len(value_92.cells)
                                    value_94 = int(value_93) & ((1 << 64) - 1)
                                    value_95 = float(value_94)
                                    value_96 = value_95 == 0.0
                                    if value_96:
                                        def value_97():
                                            nonlocal local_t2p_l250_56655f14ae_37
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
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
                                        value_97()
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
                                    value_98 = local_t2p_l246_0cb76d6b74_4.get()
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l251_ee109d0e5e_56.get()
                                    _stmt_stack[-1].append(value_99)
                                    if value_98 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_98.invoke(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l254_9eb1c5a67d_100 = _roots.bind(_Cell(value_100))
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
                                    value_102 = None
                                    try:
                                        try:
                                            def value_104():
                                                nonlocal local_t2p_l250_56655f14ae_37
                                                with _roots.heap.statement_context:
                                                    value_105 = local_t2p_l242_b6edf2537f_0.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    if value_105 is None:
                                                        raise PortableFault(1, None)
                                                    value_106 = value_105.get()
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = (value_106._fields[6].get() if value_106._addressed & (1 << 6) else value_106._fields[6])
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = local_t2p_l251_ee109d0e5e_56.get()
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = local_t2p_l254_9eb1c5a67d_100.get()
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    def value_112(capture0, capture1):
                                                        def invoke():
                                                            return unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4532b2255d(state, capture0, capture1)
                                                        def clone():
                                                            value_113 = capture0.get()
                                                            value_114 = _Cell(value_113)
                                                            value_115 = capture1.get()
                                                            value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                                                            value_117 = _Cell(value_116)
                                                            return value_112(value_114, value_117)
                                                        return _Function(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4532b2255d, invoke, clone, state._function_code(unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_t2p_sta_4532b2255d), (state, capture0, capture1,))
                                                    value_118 = _roots.keep(value_112(value_109, value_111))
                                                    if value_107 is None:
                                                        raise PortableFault(1, None)
                                                    value_119 = value_107.invoke(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                            value_104()
                                        except _Thrown as value_103:
                                            if value_103.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l255_f3b5395029_119 = _roots.bind(_Cell(value_103.value))
                                                    with _roots.heap.statement_context:
                                                        value_121 = local_t2p_l242_b6edf2537f_0.get()
                                                        _stmt_stack[-1].append(value_121)
                                                        if value_121 is None:
                                                            raise PortableFault(1, None)
                                                        value_122 = value_121.get()
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = (value_122._fields[5].get() if value_122._addressed & (1 << 5) else value_122._fields[5])
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = local_t2p_l255_f3b5395029_119.get()
                                                        _stmt_stack[-1].append(value_124)
                                                        if value_123 is None:
                                                            raise PortableFault(1, None)
                                                        value_125 = value_123.invoke(value_124)
                                            else:
                                                raise
                                    except BaseException as value_103:
                                        value_102 = value_103
                                    if not isinstance(value_102, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_102):
                                                pass
                                        except BaseException as value_103:
                                            value_102 = value_103
                                    if value_102 is not None:
                                        raise value_102
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_126 = local_t2p_l250_56655f14ae_37
                                value_127 = value_126 + 1.0
                                local_t2p_l250_56655f14ae_37 = value_127
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_415493dbe3 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_415493dbe3(state, local_t2p_l260_14554628c3_0, local_t2p_l261_2cf8e99793_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_415493dbe3"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_415493dbe3, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_415493dbe3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_415493dbe3 = True
    with state._heap.frame(state, (local_t2p_l260_14554628c3_0, local_t2p_l261_2cf8e99793_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'MutationObserver': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_618771e491 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_618771e491(state, local_t2p_l355_f589554cb5_0, local_t2p_l356_bd67c8ae33_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_618771e491"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_618771e491, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_618771e491:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_618771e491 = True
    with state._heap.frame(state, (local_t2p_l355_f589554cb5_0, local_t2p_l356_bd67c8ae33_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'ResizeObserver': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_acfcaaf5ed = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_acfcaaf5ed(state, local_t2p_l391_0a6d4143c5_0, local_t2p_l392_0156687b58_1, local_t2p_l393_684f42a4bb_2, local_t2p_l394_ee865972b1_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_acfcaaf5ed"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_acfcaaf5ed, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_acfcaaf5ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_acfcaaf5ed = True
    with state._heap.frame(state, (local_t2p_l391_0a6d4143c5_0, local_t2p_l392_0156687b58_1, local_t2p_l393_684f42a4bb_2, local_t2p_l394_ee865972b1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l392_0156687b58_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l391_0a6d4143c5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l393_684f42a4bb_2.get()
                _stmt_stack[-1].append(value_7)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_8 = value_6.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_9 = value_5.invoke(value_8)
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
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_43e3d41ea3 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_43e3d41ea3(state, local_t2p_l459_f025a8fe43_0, local_t2p_l460_9b507ad7c4_1, local_t2p_l461_2459c399db_2, local_t2p_l462_8dbc4a143e_3, local_t2p_l463_04970c883d_4):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_43e3d41ea3"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_43e3d41ea3, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_43e3d41ea3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_43e3d41ea3 = True
    with state._heap.frame(state, (local_t2p_l459_f025a8fe43_0, local_t2p_l460_9b507ad7c4_1, local_t2p_l461_2459c399db_2, local_t2p_l462_8dbc4a143e_3, local_t2p_l463_04970c883d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l460_9b507ad7c4_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l462_8dbc4a143e_3.get()
                _stmt_stack[-1].append(value_7)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_8 = value_6.invoke(value_7, False)
                _stmt_stack[-1].append(value_8)
                local_t2p_l464_06b95a23fa_8 = value_8
                _roots.scopes[-1].append(local_t2p_l464_06b95a23fa_8)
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
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_10)
                local_t2p_l465_674f3ec0aa_10 = value_10
                _roots.scopes[-1].append(local_t2p_l465_674f3ec0aa_10)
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
                    local_t2p_l466_b2a921a891_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l466_b2a921a891_11
                            value_14 = local_t2p_l459_f025a8fe43_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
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
                                value_21 = local_t2p_l465_674f3ec0aa_10
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l459_f025a8fe43_0.get()
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l466_b2a921a891_11
                                value_26 = value_25
                                if math.isnan(value_26):
                                    value_26 = 0
                                elif math.isinf(value_26):
                                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                else:
                                    value_26 = int(value_26)
                                value_27 = int(value_26) & ((1 << 64) - 1)
                                if value_27 < 0 or value_27 >= len(value_24.cells):
                                    raise PortableFault(1, None)
                                value_28 = value_24.cells[value_27].get()
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l461_2459c399db_2.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l464_06b95a23fa_8
                                value_32 = local_t2p_l466_b2a921a891_11
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_30.invoke(value_31, value_32)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_22, value_29, value_36)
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
                                value_38 = local_t2p_l466_b2a921a891_11
                                value_39 = value_38 + 1.0
                                local_t2p_l466_b2a921a891_11 = value_39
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
                value_40 = local_t2p_l465_674f3ec0aa_10
                _roots.operands[0].append(value_40)
                return value_40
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
