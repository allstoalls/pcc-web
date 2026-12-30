# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_style_ts_compoundValue_11_10f0dc5673(state, local_t2p_l9207_9220ef5ca9_0) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_compoundValue_11_10f0dc5673"
    with state._heap.frame(state, (local_t2p_l9207_9220ef5ca9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l9207_9220ef5ca9_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l9208_bb8347f911_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l9208_bb8347f911_5)
                    value_8 = value_7
                local_t2p_l9209_513bce0959_8 = _roots.bind(_Cell(value_8))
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
                value_10 = local_t2p_l9209_513bce0959_8.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 0.0
                if value_15:
                    try:
                        return False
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
                local_t2p_l9210_d2aefce047_15 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9211_728e3372b1_16 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9212_7c605aa9b3_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_19 = local_t2p_l9212_7c605aa9b3_17
                            value_20 = local_t2p_l9209_513bce0959_8.get()
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_19 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            try:
                                value_27 = local_t2p_l9209_513bce0959_8.get()
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                value_29 = local_t2p_l9212_7c605aa9b3_17
                                value_30 = value_29
                                if math.isnan(value_30):
                                    value_30 = 0
                                elif math.isinf(value_30):
                                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                else:
                                    value_30 = int(value_30)
                                value_31 = int(value_30) & ((1 << 64) - 1)
                                if value_31 < 0 or value_31 >= len(value_28.cells):
                                    raise PortableFault(1, None)
                                value_32 = value_28.cells[value_31].get()
                                local_t2p_l9213_9ce6fabd6a_32 = value_32
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l9213_9ce6fabd6a_32
                                value_35 = value_34 == 0.0
                                value_36 = value_35
                                if not value_35:
                                    value_37 = local_t2p_l9213_9ce6fabd6a_32
                                    value_38 = value_37 == 59.0
                                    value_36 = value_38
                                value_39 = value_36
                                if not value_36:
                                    value_40 = local_t2p_l9213_9ce6fabd6a_32
                                    value_41 = value_40 == 33.0
                                    value_39 = value_41
                                value_42 = value_39
                                if not value_39:
                                    value_43 = local_t2p_l9213_9ce6fabd6a_32
                                    value_44 = value_43 == 123.0
                                    value_42 = value_44
                                value_45 = value_42
                                if not value_42:
                                    value_46 = local_t2p_l9213_9ce6fabd6a_32
                                    value_47 = value_46 == 125.0
                                    value_45 = value_47
                                value_48 = value_45
                                if not value_45:
                                    value_49 = local_t2p_l9213_9ce6fabd6a_32
                                    value_50 = value_49 == 92.0
                                    value_48 = value_50
                                if value_48:
                                    try:
                                        return False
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
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l9210_d2aefce047_15
                                value_52 = value_51 != 0.0
                                if value_52:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l9213_9ce6fabd6a_32
                                        value_54 = local_t2p_l9210_d2aefce047_15
                                        value_55 = value_53 == value_54
                                        if value_55:
                                            def value_56():
                                                nonlocal local_t2p_l9210_d2aefce047_15, local_t2p_l9211_728e3372b1_16, local_t2p_l9212_7c605aa9b3_17, local_t2p_l9213_9ce6fabd6a_32
                                                try:
                                                    local_t2p_l9210_d2aefce047_15 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_56()
                                        else:
                                            def value_57():
                                                nonlocal local_t2p_l9210_d2aefce047_15, local_t2p_l9211_728e3372b1_16, local_t2p_l9212_7c605aa9b3_17, local_t2p_l9213_9ce6fabd6a_32
                                                with _roots.heap.statement_context:
                                                    value_58 = local_t2p_l9213_9ce6fabd6a_32
                                                    value_59 = value_58 == 10.0
                                                    value_60 = value_59
                                                    if not value_59:
                                                        value_61 = local_t2p_l9213_9ce6fabd6a_32
                                                        value_62 = value_61 == 13.0
                                                        value_60 = value_62
                                                    if value_60:
                                                        with _roots.heap.statement_context:
                                                            return (False,)
                                                    else:
                                                        pass
                                            _forwarded = value_57()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_63 = local_t2p_l9213_9ce6fabd6a_32
                                value_64 = value_63 == 34.0
                                value_65 = value_64
                                if not value_64:
                                    value_66 = local_t2p_l9213_9ce6fabd6a_32
                                    value_67 = value_66 == 39.0
                                    value_65 = value_67
                                if value_65:
                                    try:
                                        value_68 = local_t2p_l9213_9ce6fabd6a_32
                                        local_t2p_l9210_d2aefce047_15 = value_68
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_69 = local_t2p_l9213_9ce6fabd6a_32
                                        value_70 = value_69 == 40.0
                                        if value_70:
                                            def value_71():
                                                nonlocal local_t2p_l9210_d2aefce047_15, local_t2p_l9211_728e3372b1_16, local_t2p_l9212_7c605aa9b3_17, local_t2p_l9213_9ce6fabd6a_32
                                                try:
                                                    value_72 = local_t2p_l9211_728e3372b1_16
                                                    value_73 = value_72 + 1.0
                                                    local_t2p_l9211_728e3372b1_16 = value_73
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_71()
                                        else:
                                            def value_74():
                                                nonlocal local_t2p_l9210_d2aefce047_15, local_t2p_l9211_728e3372b1_16, local_t2p_l9212_7c605aa9b3_17, local_t2p_l9213_9ce6fabd6a_32
                                                with _roots.heap.statement_context:
                                                    value_75 = local_t2p_l9213_9ce6fabd6a_32
                                                    value_76 = value_75 == 41.0
                                                    if value_76:
                                                        with _roots.heap.statement_context:
                                                            value_77 = local_t2p_l9211_728e3372b1_16
                                                            value_78 = value_77 == 0.0
                                                            if value_78:
                                                                with _roots.heap.statement_context:
                                                                    return (False,)
                                                            else:
                                                                pass
                                                        try:
                                                            value_79 = local_t2p_l9211_728e3372b1_16
                                                            value_80 = value_79 - 1.0
                                                            local_t2p_l9211_728e3372b1_16 = value_80
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_81 = local_t2p_l9213_9ce6fabd6a_32
                                                            value_82 = value_81 == 47.0
                                                            value_83 = value_82
                                                            if value_82:
                                                                value_84 = local_t2p_l9212_7c605aa9b3_17
                                                                value_85 = value_84 + 1.0
                                                                value_86 = local_t2p_l9209_513bce0959_8.get()
                                                                _stmt_stack[-1].append(value_86)
                                                                if value_86 is None:
                                                                    raise PortableFault(1, None)
                                                                value_87 = value_86.get()
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = len(value_87.cells)
                                                                value_89 = int(value_88) & ((1 << 64) - 1)
                                                                value_90 = float(value_89)
                                                                value_91 = value_85 < value_90
                                                                value_83 = value_91
                                                            value_92 = value_83
                                                            if value_83:
                                                                value_93 = local_t2p_l9209_513bce0959_8.get()
                                                                _stmt_stack[-1].append(value_93)
                                                                if value_93 is None:
                                                                    raise PortableFault(1, None)
                                                                value_94 = value_93.get()
                                                                _stmt_stack[-1].append(value_94)
                                                                value_95 = local_t2p_l9212_7c605aa9b3_17
                                                                value_96 = value_95 + 1.0
                                                                value_97 = value_96
                                                                if math.isnan(value_97):
                                                                    value_97 = 0
                                                                elif math.isinf(value_97):
                                                                    value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                                else:
                                                                    value_97 = int(value_97)
                                                                value_98 = int(value_97) & ((1 << 64) - 1)
                                                                if value_98 < 0 or value_98 >= len(value_94.cells):
                                                                    raise PortableFault(1, None)
                                                                value_99 = value_94.cells[value_98].get()
                                                                value_100 = value_99 == 42.0
                                                                value_92 = value_100
                                                            if value_92:
                                                                with _roots.heap.statement_context:
                                                                    return (False,)
                                                            else:
                                                                pass
                                            _forwarded = value_74()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_101 = local_t2p_l9212_7c605aa9b3_17
                                value_102 = value_101 + 1.0
                                local_t2p_l9212_7c605aa9b3_17 = value_102
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_103 = local_t2p_l9210_d2aefce047_15
                value_104 = value_103 == 0.0
                value_105 = value_104
                if value_104:
                    value_106 = local_t2p_l9211_728e3372b1_16
                    value_107 = value_106 == 0.0
                    value_105 = value_107
                return value_105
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

_linked_fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99 = False
def fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99(state, local_t2p_l9271_7090e38173_0, local_t2p_l9272_633e174f8c_1, local_t2p_l9273_2cef840899_2, local_t2p_l9274_794a7a28b5_3, local_t2p_l9275_f1c40f5583_4) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99"
    global _linked_fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99, unit_42e4f92d4c43
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        _linked_fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99 = True
    with state._heap.frame(state, (local_t2p_l9271_7090e38173_0, local_t2p_l9272_633e174f8c_1, local_t2p_l9273_2cef840899_2, local_t2p_l9274_794a7a28b5_3, local_t2p_l9275_f1c40f5583_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l9276_044c0c4fae_5 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9277_1ed97fe23b_6 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_8 = local_t2p_l9274_794a7a28b5_3.get()
                    local_t2p_l9278_b4db989dd9_8 = value_8
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l9278_b4db989dd9_8
                            value_11 = local_t2p_l9275_f1c40f5583_4.get()
                            value_12 = value_10 <= value_11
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
                                value_14 = local_t2p_l9278_b4db989dd9_8
                                value_15 = local_t2p_l9275_f1c40f5583_4.get()
                                value_16 = value_14 == value_15
                                if value_16:
                                    value_17 = 44.0
                                else:
                                    value_18 = local_t2p_l9273_2cef840899_2.get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = local_t2p_l9278_b4db989dd9_8
                                    value_21 = value_20
                                    if math.isnan(value_21):
                                        value_21 = 0
                                    elif math.isinf(value_21):
                                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                    else:
                                        value_21 = int(value_21)
                                    value_22 = int(value_21) & ((1 << 64) - 1)
                                    if value_22 < 0 or value_22 >= len(value_19.cells):
                                        raise PortableFault(1, None)
                                    value_23 = value_19.cells[value_22].get()
                                    value_17 = value_23
                                local_t2p_l9279_b851c0a56c_23 = value_17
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
                                value_25 = local_t2p_l9279_b851c0a56c_23
                                value_26 = value_25 == 92.0
                                if value_26:
                                    try:
                                        value_27 = local_t2p_l9278_b4db989dd9_8
                                        value_28 = value_27 + 1.0
                                        local_t2p_l9278_b4db989dd9_8 = value_28
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_29 = local_t2p_l9277_1ed97fe23b_6
                                value_30 = value_29 != 0.0
                                if value_30:
                                    with _roots.heap.statement_context:
                                        value_31 = local_t2p_l9277_1ed97fe23b_6
                                        value_32 = local_t2p_l9279_b851c0a56c_23
                                        value_33 = value_31 == value_32
                                        if value_33:
                                            def value_34():
                                                nonlocal local_t2p_l9276_044c0c4fae_5, local_t2p_l9277_1ed97fe23b_6, local_t2p_l9278_b4db989dd9_8, local_t2p_l9279_b851c0a56c_23
                                                try:
                                                    local_t2p_l9277_1ed97fe23b_6 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_34()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_35 = local_t2p_l9279_b851c0a56c_23
                                value_36 = value_35 == 34.0
                                value_37 = value_36
                                if not value_36:
                                    value_38 = local_t2p_l9279_b851c0a56c_23
                                    value_39 = value_38 == 39.0
                                    value_37 = value_39
                                if value_37:
                                    try:
                                        value_40 = local_t2p_l9279_b851c0a56c_23
                                        local_t2p_l9277_1ed97fe23b_6 = value_40
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_41 = local_t2p_l9279_b851c0a56c_23
                                value_42 = value_41 == 40.0
                                value_43 = value_42
                                if not value_42:
                                    value_44 = local_t2p_l9279_b851c0a56c_23
                                    value_45 = value_44 == 91.0
                                    value_43 = value_45
                                if value_43:
                                    try:
                                        value_46 = local_t2p_l9276_044c0c4fae_5
                                        value_47 = value_46 + 1.0
                                        local_t2p_l9276_044c0c4fae_5 = value_47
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
                                value_48 = local_t2p_l9279_b851c0a56c_23
                                value_49 = value_48 == 41.0
                                value_50 = value_49
                                if not value_49:
                                    value_51 = local_t2p_l9279_b851c0a56c_23
                                    value_52 = value_51 == 93.0
                                    value_50 = value_52
                                if value_50:
                                    try:
                                        value_53 = local_t2p_l9276_044c0c4fae_5
                                        value_54 = value_53 - 1.0
                                        local_t2p_l9276_044c0c4fae_5 = value_54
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
                                value_55 = local_t2p_l9276_044c0c4fae_5
                                value_56 = value_55 != 0.0
                                value_57 = value_56
                                if not value_56:
                                    value_58 = local_t2p_l9279_b851c0a56c_23
                                    value_59 = value_58 != 44.0
                                    value_57 = value_59
                                if value_57:
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_60 = local_t2p_l9273_2cef840899_2.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l9274_794a7a28b5_3.get()
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l9278_b4db989dd9_8
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_61, value_63, value_65)
                                local_t2p_l9280_1dc7cad8f0_66 = value_66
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
                                value_68 = local_t2p_l9280_1dc7cad8f0_66
                                value_69 = value_68 != ""
                                value_70 = value_69
                                if value_69:
                                    value_71 = local_t2p_l9271_7090e38173_0.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l9272_633e174f8c_1.get()
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l9280_1dc7cad8f0_66
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_72, value_74, value_76)
                                    value_78 = value_77 >= 0.0
                                    value_70 = value_78
                                if value_70:
                                    try:
                                        return True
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
                                value_79 = local_t2p_l9278_b4db989dd9_8
                                value_80 = value_79 + 1.0
                                local_t2p_l9274_794a7a28b5_3.value = value_80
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
                                value_81 = local_t2p_l9278_b4db989dd9_8
                                value_82 = value_81 + 1.0
                                local_t2p_l9278_b4db989dd9_8 = value_82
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
                return False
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

_linked_fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c = False
def fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, local_t2p_l9281_503d2dd323_0, local_t2p_l9282_5ba6447dbd_1, local_t2p_l9283_1d27d917ae_2) -> float:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c"
    global _linked_fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c, unit_3aedb8bf3be5, unit_42e4f92d4c43, unit_9c9d60352db0, unit_bc6bfd611a40, unit_ca9d0aa8d6b4
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c:
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        _linked_fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c = True
    with state._heap.frame(state, (local_t2p_l9281_503d2dd323_0, local_t2p_l9282_5ba6447dbd_1, local_t2p_l9283_1d27d917ae_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9281_503d2dd323_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l9282_5ba6447dbd_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l9284_d0593e1fc9_8 = _roots.bind(_Cell(value_8))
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
                    try:
                        value_10 = local_t2p_l9283_1d27d917ae_2.get()
                        value_11 = value_10.encode('utf-16-le')
                        def value_12(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_13 = value_12(value_11)
                        local_t2p_l9285_8c79dfc167_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l9285_8c79dfc167_13)
                    value_16 = value_15
                local_t2p_l9286_11346070f3_16 = _roots.bind(_Cell(value_16))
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
                value_18 = local_t2p_l9284_d0593e1fc9_8.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                value_21 = value_20 == ""
                if value_21:
                    try:
                        value_22 = -(1.0)
                        return value_22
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
                value_23 = local_t2p_l9286_11346070f3_16.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_surfaceRelation__fa5a47c0d6(state, value_24)
                local_t2p_l9287_853e6e5306_25 = value_25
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
                value_27 = local_t2p_l9287_853e6e5306_25
                value_28 = value_27 >= 0.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l9286_11346070f3_16.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l9287_853e6e5306_25
                        value_32 = value_31 + 1.0
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l9286_11346070f3_16.get()
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = len(value_35.cells)
                        value_37 = int(value_36) & ((1 << 64) - 1)
                        value_38 = float(value_37)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_30, value_33, value_39)
                        local_t2p_l9288_ecfbfc8627_40 = value_40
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
                        value_42 = local_t2p_l9288_ecfbfc8627_40
                        value_43 = value_42 == ""
                        if value_43:
                            try:
                                value_44 = -(1.0)
                                return value_44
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
                        value_45 = local_t2p_l9281_503d2dd323_0.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l9282_5ba6447dbd_1.get()
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l9288_ecfbfc8627_40
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_46, value_48, value_50)
                        local_t2p_l9289_1980befd7e_51 = value_51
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
                        value_53 = local_t2p_l9289_1980befd7e_51
                        value_54 = value_53 < 0.0
                        if value_54:
                            try:
                                value_55 = -(1.0)
                                return value_55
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
                        value_56 = local_t2p_l9287_853e6e5306_25
                        local_t2p_l9290_7fb89dfb36_56 = value_56
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_58 = local_t2p_l9290_7fb89dfb36_56
                                value_59 = value_58 >= 0.0
                                value_60 = value_59
                                if value_59:
                                    value_61 = local_t2p_l9286_11346070f3_16.get()
                                    _stmt_stack[-1].append(value_61)
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l9290_7fb89dfb36_56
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
                                    value_66 = value_62.cells[value_65].get()
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_67)
                                    value_60 = value_68
                                value_69 = value_60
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
                            if not value_69:
                                break
                            try:
                                try:
                                    value_70 = local_t2p_l9290_7fb89dfb36_56
                                    value_71 = value_70 - 1.0
                                    local_t2p_l9290_7fb89dfb36_56 = value_71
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
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l9290_7fb89dfb36_56
                        value_73 = value_72 < 0.0
                        value_74 = value_73
                        if not value_73:
                            value_75 = local_t2p_l9286_11346070f3_16.get()
                            _stmt_stack[-1].append(value_75)
                            if value_75 is None:
                                raise PortableFault(1, None)
                            value_76 = value_75.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l9290_7fb89dfb36_56
                            value_78 = value_77
                            if math.isnan(value_78):
                                value_78 = 0
                            elif math.isinf(value_78):
                                value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                            else:
                                value_78 = int(value_78)
                            value_79 = int(value_78) & ((1 << 64) - 1)
                            if value_79 < 0 or value_79 >= len(value_76.cells):
                                raise PortableFault(1, None)
                            value_80 = value_76.cells[value_79].get()
                            value_81 = value_80 == 43.0
                            value_74 = value_81
                        value_82 = value_74
                        if not value_74:
                            value_83 = local_t2p_l9286_11346070f3_16.get()
                            _stmt_stack[-1].append(value_83)
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l9290_7fb89dfb36_56
                            value_86 = value_85
                            if math.isnan(value_86):
                                value_86 = 0
                            elif math.isinf(value_86):
                                value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                            else:
                                value_86 = int(value_86)
                            value_87 = int(value_86) & ((1 << 64) - 1)
                            if value_87 < 0 or value_87 >= len(value_84.cells):
                                raise PortableFault(1, None)
                            value_88 = value_84.cells[value_87].get()
                            value_89 = value_88 == 126.0
                            value_82 = value_89
                        if value_82:
                            try:
                                value_90 = -(1.0)
                                return value_90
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
                        value_91 = local_t2p_l9286_11346070f3_16.get()
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.get()
                        value_93 = local_t2p_l9290_7fb89dfb36_56
                        value_94 = value_93
                        if math.isnan(value_94):
                            value_94 = 0
                        elif math.isinf(value_94):
                            value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                        else:
                            value_94 = int(value_94)
                        value_95 = int(value_94) & ((1 << 64) - 1)
                        if value_95 < 0 or value_95 >= len(value_92.cells):
                            raise PortableFault(1, None)
                        value_96 = value_92.cells[value_95].get()
                        value_97 = value_96 == 62.0
                        local_t2p_l9291_1e548695fc_97 = value_97
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l9286_11346070f3_16.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(0.0)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l9291_1e548695fc_97
                        if value_102:
                            value_104 = local_t2p_l9290_7fb89dfb36_56
                            value_103 = value_104
                        else:
                            value_105 = local_t2p_l9290_7fb89dfb36_56
                            value_106 = value_105 + 1.0
                            value_103 = value_106
                        value_107 = _Cell(value_103)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_100, value_101, value_107)
                        local_t2p_l9292_d7f0b3b6ac_108 = value_108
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
                        value_110 = local_t2p_l9292_d7f0b3b6ac_108
                        value_111 = value_110 == ""
                        if value_111:
                            try:
                                value_112 = -(1.0)
                                return value_112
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
                        value_113 = local_t2p_l9284_d0593e1fc9_8.get()
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113.get()
                        value_115 = (value_114._fields[5].get() if value_114._addressed & (1 << 5) else value_114._fields[5])
                        local_t2p_l9293_4c34d21d97_115 = value_115
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_117 = local_t2p_l9293_4c34d21d97_115
                                value_118 = value_117 > 0.0
                                value_119 = value_118
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_119:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_120 = local_t2p_l9281_503d2dd323_0.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = local_t2p_l9293_4c34d21d97_115
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l9292_d7f0b3b6ac_108
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_121, value_123, value_125)
                                    local_t2p_l9294_786c62a0dd_126 = value_126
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
                                    value_128 = local_t2p_l9294_786c62a0dd_126
                                    value_129 = value_128 >= 0.0
                                    if value_129:
                                        def value_130():
                                            nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9288_ecfbfc8627_40, local_t2p_l9289_1980befd7e_51, local_t2p_l9290_7fb89dfb36_56, local_t2p_l9291_1e548695fc_97, local_t2p_l9292_d7f0b3b6ac_108, local_t2p_l9293_4c34d21d97_115, local_t2p_l9294_786c62a0dd_126
                                            with _roots.heap.statement_context:
                                                value_131 = local_t2p_l9294_786c62a0dd_126
                                                value_132 = local_t2p_l9289_1980befd7e_51
                                                value_133 = value_131 + value_132
                                                return (value_133,)
                                        _forwarded = value_130()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_134 = local_t2p_l9291_1e548695fc_97
                                    if value_134:
                                        def value_135():
                                            nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9288_ecfbfc8627_40, local_t2p_l9289_1980befd7e_51, local_t2p_l9290_7fb89dfb36_56, local_t2p_l9291_1e548695fc_97, local_t2p_l9292_d7f0b3b6ac_108, local_t2p_l9293_4c34d21d97_115, local_t2p_l9294_786c62a0dd_126
                                            with _roots.heap.statement_context:
                                                value_136 = -(1.0)
                                                return (value_136,)
                                        _forwarded = value_135()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_137 = local_t2p_l9281_503d2dd323_0.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = local_t2p_l9293_4c34d21d97_115
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_138, value_140)
                                    _stmt_stack[-1].append(value_141)
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = (value_142._fields[5].get() if value_142._addressed & (1 << 5) else value_142._fields[5])
                                    local_t2p_l9293_4c34d21d97_115 = value_143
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
                    try:
                        value_144 = -(1.0)
                        return value_144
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
                local_t2p_l9295_6f90c359ac_144 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9296_e918c2a0c2_145 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9297_eb6dbbdd84_146 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_148 = local_t2p_l9297_eb6dbbdd84_146
                        value_149 = local_t2p_l9286_11346070f3_16.get()
                        if value_149 is None:
                            raise PortableFault(1, None)
                        value_150 = value_149.get()
                        value_151 = len(value_150.cells)
                        value_152 = int(value_151) & ((1 << 64) - 1)
                        value_153 = float(value_152)
                        value_154 = value_148 < value_153
                        value_155 = value_154
                        if value_154:
                            value_156 = local_t2p_l9286_11346070f3_16.get()
                            if value_156 is None:
                                raise PortableFault(1, None)
                            value_157 = value_156.get()
                            value_158 = local_t2p_l9297_eb6dbbdd84_146
                            value_159 = value_158
                            if math.isnan(value_159):
                                value_159 = 0
                            elif math.isinf(value_159):
                                value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                            else:
                                value_159 = int(value_159)
                            value_160 = int(value_159) & ((1 << 64) - 1)
                            if value_160 < 0 or value_160 >= len(value_157.cells):
                                raise PortableFault(1, None)
                            value_161 = value_157.cells[value_160].get()
                            value_162 = value_161 != 91.0
                            value_155 = value_162
                        value_163 = value_155
                        if value_155:
                            value_164 = local_t2p_l9286_11346070f3_16.get()
                            if value_164 is None:
                                raise PortableFault(1, None)
                            value_165 = value_164.get()
                            value_166 = local_t2p_l9297_eb6dbbdd84_146
                            value_167 = value_166
                            if math.isnan(value_167):
                                value_167 = 0
                            elif math.isinf(value_167):
                                value_167 = ((1 << 64) - 1) if value_167 > 0 else 0
                            else:
                                value_167 = int(value_167)
                            value_168 = int(value_167) & ((1 << 64) - 1)
                            if value_168 < 0 or value_168 >= len(value_165.cells):
                                raise PortableFault(1, None)
                            value_169 = value_165.cells[value_168].get()
                            value_170 = value_169 != 46.0
                            value_163 = value_170
                        value_171 = value_163
                        if value_163:
                            value_172 = local_t2p_l9286_11346070f3_16.get()
                            if value_172 is None:
                                raise PortableFault(1, None)
                            value_173 = value_172.get()
                            value_174 = local_t2p_l9297_eb6dbbdd84_146
                            value_175 = value_174
                            if math.isnan(value_175):
                                value_175 = 0
                            elif math.isinf(value_175):
                                value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                            else:
                                value_175 = int(value_175)
                            value_176 = int(value_175) & ((1 << 64) - 1)
                            if value_176 < 0 or value_176 >= len(value_173.cells):
                                raise PortableFault(1, None)
                            value_177 = value_173.cells[value_176].get()
                            value_178 = value_177 != 35.0
                            value_171 = value_178
                        value_179 = value_171
                        if value_171:
                            value_180 = local_t2p_l9286_11346070f3_16.get()
                            if value_180 is None:
                                raise PortableFault(1, None)
                            value_181 = value_180.get()
                            value_182 = local_t2p_l9297_eb6dbbdd84_146
                            value_183 = value_182
                            if math.isnan(value_183):
                                value_183 = 0
                            elif math.isinf(value_183):
                                value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                            else:
                                value_183 = int(value_183)
                            value_184 = int(value_183) & ((1 << 64) - 1)
                            if value_184 < 0 or value_184 >= len(value_181.cells):
                                raise PortableFault(1, None)
                            value_185 = value_181.cells[value_184].get()
                            value_186 = value_185 != 58.0
                            value_179 = value_186
                        value_187 = value_179
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_187:
                        break
                    try:
                        try:
                            value_188 = local_t2p_l9297_eb6dbbdd84_146
                            value_189 = value_188 + 1.0
                            local_t2p_l9297_eb6dbbdd84_146 = value_189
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
            _stmt_stack.append([])
            try:
                value_190 = local_t2p_l9286_11346070f3_16.get()
                _stmt_stack[-1].append(value_190)
                if value_190 is None:
                    raise PortableFault(1, None)
                value_191 = value_190.get()
                _stmt_stack[-1].append(value_191)
                value_192 = local_t2p_l9295_6f90c359ac_144
                value_193 = value_192
                if math.isnan(value_193):
                    value_193 = 0
                elif math.isinf(value_193):
                    value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                else:
                    value_193 = int(value_193)
                value_194 = int(value_193) & ((1 << 64) - 1)
                value_195 = local_t2p_l9297_eb6dbbdd84_146
                value_196 = value_195
                if math.isnan(value_196):
                    value_196 = 0
                elif math.isinf(value_196):
                    value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                else:
                    value_196 = int(value_196)
                value_197 = int(value_196) & ((1 << 64) - 1)
                if value_194 < 0 or value_197 < value_194 or value_197 > len(value_191.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_198 = _roots.keep(bytearray())
                for value_199 in range(value_194, value_197):
                    value_200 = _roots.keep(value_191.cells[value_199].get())
                    if not (0 <= value_200 <= 65535) or int(value_200) != value_200:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_201 = int(value_200)
                    value_198.append(value_201 & 255)
                    value_198.append(value_201 >> 8)
                try:
                    value_202 = value_198.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                local_t2p_l9298_a8df5d23ba_202 = value_202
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
                value_204 = local_t2p_l9298_a8df5d23ba_202
                value_205 = local_t2p_l9284_d0593e1fc9_8.get()
                _stmt_stack[-1].append(value_205)
                if value_205 is None:
                    raise PortableFault(1, None)
                value_206 = value_205.get()
                _stmt_stack[-1].append(value_206)
                value_207 = (value_206._fields[2].get() if value_206._addressed & (1 << 2) else value_206._fields[2])
                value_208 = value_204 == value_207
                if value_208:
                    try:
                        value_209 = local_t2p_l9296_e918c2a0c2_145
                        value_210 = value_209 + 1.0
                        local_t2p_l9296_e918c2a0c2_145 = value_210
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_211 = local_t2p_l9298_a8df5d23ba_202
                        value_212 = value_211 != "*"
                        value_213 = value_212
                        if value_212:
                            value_214 = local_t2p_l9298_a8df5d23ba_202
                            value_215 = value_214 != ""
                            value_213 = value_215
                        if value_213:
                            try:
                                value_216 = -(1.0)
                                return value_216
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
                while True:
                    try:
                        value_217 = local_t2p_l9297_eb6dbbdd84_146
                        value_218 = local_t2p_l9286_11346070f3_16.get()
                        if value_218 is None:
                            raise PortableFault(1, None)
                        value_219 = value_218.get()
                        value_220 = len(value_219.cells)
                        value_221 = int(value_220) & ((1 << 64) - 1)
                        value_222 = float(value_221)
                        value_223 = value_217 < value_222
                        value_224 = value_223
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_224:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_225 = local_t2p_l9286_11346070f3_16.get()
                                _stmt_stack[-1].append(value_225)
                                if value_225 is None:
                                    raise PortableFault(1, None)
                                value_226 = value_225.get()
                                _stmt_stack[-1].append(value_226)
                                value_227 = local_t2p_l9297_eb6dbbdd84_146
                                value_228 = value_227
                                if math.isnan(value_228):
                                    value_228 = 0
                                elif math.isinf(value_228):
                                    value_228 = ((1 << 64) - 1) if value_228 > 0 else 0
                                else:
                                    value_228 = int(value_228)
                                value_229 = int(value_228) & ((1 << 64) - 1)
                                if value_229 < 0 or value_229 >= len(value_226.cells):
                                    raise PortableFault(1, None)
                                value_230 = value_226.cells[value_229].get()
                                value_231 = value_230 == 58.0
                                if value_231:
                                    try:
                                        value_232 = local_t2p_l9297_eb6dbbdd84_146
                                        local_t2p_l9295_6f90c359ac_144 = value_232
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_233 = local_t2p_l9297_eb6dbbdd84_146
                                        value_234 = value_233 + 1.0
                                        local_t2p_l9297_eb6dbbdd84_146 = value_234
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_235 = local_t2p_l9297_eb6dbbdd84_146
                                                value_236 = local_t2p_l9286_11346070f3_16.get()
                                                if value_236 is None:
                                                    raise PortableFault(1, None)
                                                value_237 = value_236.get()
                                                value_238 = len(value_237.cells)
                                                value_239 = int(value_238) & ((1 << 64) - 1)
                                                value_240 = float(value_239)
                                                value_241 = value_235 < value_240
                                                value_242 = value_241
                                                if value_241:
                                                    value_243 = local_t2p_l9286_11346070f3_16.get()
                                                    if value_243 is None:
                                                        raise PortableFault(1, None)
                                                    value_244 = value_243.get()
                                                    value_245 = local_t2p_l9297_eb6dbbdd84_146
                                                    value_246 = value_245
                                                    if math.isnan(value_246):
                                                        value_246 = 0
                                                    elif math.isinf(value_246):
                                                        value_246 = ((1 << 64) - 1) if value_246 > 0 else 0
                                                    else:
                                                        value_246 = int(value_246)
                                                    value_247 = int(value_246) & ((1 << 64) - 1)
                                                    if value_247 < 0 or value_247 >= len(value_244.cells):
                                                        raise PortableFault(1, None)
                                                    value_248 = value_244.cells[value_247].get()
                                                    value_249 = value_248 != 40.0
                                                    value_242 = value_249
                                                value_250 = value_242
                                                if value_242:
                                                    value_251 = local_t2p_l9286_11346070f3_16.get()
                                                    if value_251 is None:
                                                        raise PortableFault(1, None)
                                                    value_252 = value_251.get()
                                                    value_253 = local_t2p_l9297_eb6dbbdd84_146
                                                    value_254 = value_253
                                                    if math.isnan(value_254):
                                                        value_254 = 0
                                                    elif math.isinf(value_254):
                                                        value_254 = ((1 << 64) - 1) if value_254 > 0 else 0
                                                    else:
                                                        value_254 = int(value_254)
                                                    value_255 = int(value_254) & ((1 << 64) - 1)
                                                    if value_255 < 0 or value_255 >= len(value_252.cells):
                                                        raise PortableFault(1, None)
                                                    value_256 = value_252.cells[value_255].get()
                                                    value_257 = value_256 != 91.0
                                                    value_250 = value_257
                                                value_258 = value_250
                                                if value_250:
                                                    value_259 = local_t2p_l9286_11346070f3_16.get()
                                                    if value_259 is None:
                                                        raise PortableFault(1, None)
                                                    value_260 = value_259.get()
                                                    value_261 = local_t2p_l9297_eb6dbbdd84_146
                                                    value_262 = value_261
                                                    if math.isnan(value_262):
                                                        value_262 = 0
                                                    elif math.isinf(value_262):
                                                        value_262 = ((1 << 64) - 1) if value_262 > 0 else 0
                                                    else:
                                                        value_262 = int(value_262)
                                                    value_263 = int(value_262) & ((1 << 64) - 1)
                                                    if value_263 < 0 or value_263 >= len(value_260.cells):
                                                        raise PortableFault(1, None)
                                                    value_264 = value_260.cells[value_263].get()
                                                    value_265 = value_264 != 46.0
                                                    value_258 = value_265
                                                value_266 = value_258
                                                if value_258:
                                                    value_267 = local_t2p_l9286_11346070f3_16.get()
                                                    if value_267 is None:
                                                        raise PortableFault(1, None)
                                                    value_268 = value_267.get()
                                                    value_269 = local_t2p_l9297_eb6dbbdd84_146
                                                    value_270 = value_269
                                                    if math.isnan(value_270):
                                                        value_270 = 0
                                                    elif math.isinf(value_270):
                                                        value_270 = ((1 << 64) - 1) if value_270 > 0 else 0
                                                    else:
                                                        value_270 = int(value_270)
                                                    value_271 = int(value_270) & ((1 << 64) - 1)
                                                    if value_271 < 0 or value_271 >= len(value_268.cells):
                                                        raise PortableFault(1, None)
                                                    value_272 = value_268.cells[value_271].get()
                                                    value_273 = value_272 != 35.0
                                                    value_266 = value_273
                                                value_274 = value_266
                                                if value_266:
                                                    value_275 = local_t2p_l9286_11346070f3_16.get()
                                                    if value_275 is None:
                                                        raise PortableFault(1, None)
                                                    value_276 = value_275.get()
                                                    value_277 = local_t2p_l9297_eb6dbbdd84_146
                                                    value_278 = value_277
                                                    if math.isnan(value_278):
                                                        value_278 = 0
                                                    elif math.isinf(value_278):
                                                        value_278 = ((1 << 64) - 1) if value_278 > 0 else 0
                                                    else:
                                                        value_278 = int(value_278)
                                                    value_279 = int(value_278) & ((1 << 64) - 1)
                                                    if value_279 < 0 or value_279 >= len(value_276.cells):
                                                        raise PortableFault(1, None)
                                                    value_280 = value_276.cells[value_279].get()
                                                    value_281 = value_280 != 58.0
                                                    value_274 = value_281
                                                value_282 = value_274
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_282:
                                                break
                                            try:
                                                def value_283():
                                                    nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202
                                                    try:
                                                        value_284 = local_t2p_l9297_eb6dbbdd84_146
                                                        value_285 = value_284 + 1.0
                                                        local_t2p_l9297_eb6dbbdd84_146 = value_285
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_283()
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
                                    _stmt_stack.append([])
                                    try:
                                        value_286 = local_t2p_l9286_11346070f3_16.get()
                                        _stmt_stack[-1].append(value_286)
                                        if value_286 is None:
                                            raise PortableFault(1, None)
                                        value_287 = value_286.get()
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = local_t2p_l9295_6f90c359ac_144
                                        value_289 = value_288
                                        if math.isnan(value_289):
                                            value_289 = 0
                                        elif math.isinf(value_289):
                                            value_289 = ((1 << 64) - 1) if value_289 > 0 else 0
                                        else:
                                            value_289 = int(value_289)
                                        value_290 = int(value_289) & ((1 << 64) - 1)
                                        value_291 = local_t2p_l9297_eb6dbbdd84_146
                                        value_292 = value_291
                                        if math.isnan(value_292):
                                            value_292 = 0
                                        elif math.isinf(value_292):
                                            value_292 = ((1 << 64) - 1) if value_292 > 0 else 0
                                        else:
                                            value_292 = int(value_292)
                                        value_293 = int(value_292) & ((1 << 64) - 1)
                                        if value_290 < 0 or value_293 < value_290 or value_293 > len(value_287.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_294 = _roots.keep(bytearray())
                                        for value_295 in range(value_290, value_293):
                                            value_296 = _roots.keep(value_287.cells[value_295].get())
                                            if not (0 <= value_296 <= 65535) or int(value_296) != value_296:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_297 = int(value_296)
                                            value_294.append(value_297 & 255)
                                            value_294.append(value_297 >> 8)
                                        try:
                                            value_298 = value_294.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        local_t2p_l9299_3f7b5718ec_298 = value_298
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
                                        value_300 = local_t2p_l9299_3f7b5718ec_298
                                        value_301 = value_300 == ":root"
                                        value_302 = value_301
                                        if not value_301:
                                            value_303 = local_t2p_l9299_3f7b5718ec_298
                                            value_304 = value_303 == ":scope"
                                            value_302 = value_304
                                        if value_302:
                                            def value_305():
                                                nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9299_3f7b5718ec_298
                                                with _roots.heap.statement_context:
                                                    value_306 = local_t2p_l9284_d0593e1fc9_8.get()
                                                    _stmt_stack[-1].append(value_306)
                                                    if value_306 is None:
                                                        raise PortableFault(1, None)
                                                    value_307 = value_306.get()
                                                    _stmt_stack[-1].append(value_307)
                                                    value_308 = (value_307._fields[5].get() if value_307._addressed & (1 << 5) else value_307._fields[5])
                                                    value_309 = value_308 != 0.0
                                                    if value_309:
                                                        with _roots.heap.statement_context:
                                                            value_310 = -(1.0)
                                                            return (value_310,)
                                                    else:
                                                        pass
                                                try:
                                                    value_311 = local_t2p_l9296_e918c2a0c2_145
                                                    value_312 = value_311 + 1024.0
                                                    local_t2p_l9296_e918c2a0c2_145 = value_312
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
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
                                            _forwarded = value_305()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_313 = local_t2p_l9299_3f7b5718ec_298
                                        value_314 = value_313 == ":disabled"
                                        value_315 = value_314
                                        if not value_314:
                                            value_316 = local_t2p_l9299_3f7b5718ec_298
                                            value_317 = value_316 == ":enabled"
                                            value_315 = value_317
                                        if value_315:
                                            def value_318():
                                                nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9299_3f7b5718ec_298
                                                with _roots.heap.statement_context:
                                                    value_319 = local_t2p_l9281_503d2dd323_0.get()
                                                    _stmt_stack[-1].append(value_319)
                                                    value_320 = _Cell(value_319)
                                                    _stmt_stack[-1].append(value_320)
                                                    value_321 = local_t2p_l9282_5ba6447dbd_1.get()
                                                    value_322 = _Cell(value_321)
                                                    _stmt_stack[-1].append(value_322)
                                                    value_323 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssControlState__530a1e0426(state, value_320, value_322)
                                                    value_324 = local_t2p_l9299_3f7b5718ec_298
                                                    value_325 = value_324 == ":disabled"
                                                    if value_325:
                                                        value_326 = 1.0
                                                    else:
                                                        value_326 = 0.0
                                                    value_327 = value_323 != value_326
                                                    if value_327:
                                                        with _roots.heap.statement_context:
                                                            value_328 = -(1.0)
                                                            return (value_328,)
                                                    else:
                                                        pass
                                                try:
                                                    value_329 = local_t2p_l9296_e918c2a0c2_145
                                                    value_330 = value_329 + 1024.0
                                                    local_t2p_l9296_e918c2a0c2_145 = value_330
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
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
                                            _forwarded = value_318()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_331 = local_t2p_l9299_3f7b5718ec_298
                                        value_332 = value_331 == ":empty"
                                        if value_332:
                                            def value_333():
                                                nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9299_3f7b5718ec_298
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l9300_ed10f2a5f7_333 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_335 = local_t2p_l9300_ed10f2a5f7_333
                                                                value_336 = local_t2p_l9284_d0593e1fc9_8.get()
                                                                if value_336 is None:
                                                                    raise PortableFault(1, None)
                                                                value_337 = value_336.get()
                                                                value_338 = (value_337._fields[6].get() if value_337._addressed & (1 << 6) else value_337._fields[6])
                                                                if value_338 is None:
                                                                    raise PortableFault(1, None)
                                                                value_339 = value_338.get()
                                                                value_340 = len(value_339.cells)
                                                                value_341 = int(value_340) & ((1 << 64) - 1)
                                                                value_342 = float(value_341)
                                                                value_343 = value_335 < value_342
                                                                value_344 = value_343
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_344:
                                                                break
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_345 = local_t2p_l9281_503d2dd323_0.get()
                                                                        _stmt_stack[-1].append(value_345)
                                                                        value_346 = _Cell(value_345)
                                                                        _stmt_stack[-1].append(value_346)
                                                                        value_347 = local_t2p_l9284_d0593e1fc9_8.get()
                                                                        _stmt_stack[-1].append(value_347)
                                                                        if value_347 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_348 = value_347.get()
                                                                        _stmt_stack[-1].append(value_348)
                                                                        value_349 = (value_348._fields[6].get() if value_348._addressed & (1 << 6) else value_348._fields[6])
                                                                        _stmt_stack[-1].append(value_349)
                                                                        if value_349 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_350 = value_349.get()
                                                                        _stmt_stack[-1].append(value_350)
                                                                        value_351 = local_t2p_l9300_ed10f2a5f7_333
                                                                        value_352 = value_351
                                                                        if math.isnan(value_352):
                                                                            value_352 = 0
                                                                        elif math.isinf(value_352):
                                                                            value_352 = ((1 << 64) - 1) if value_352 > 0 else 0
                                                                        else:
                                                                            value_352 = int(value_352)
                                                                        value_353 = int(value_352) & ((1 << 64) - 1)
                                                                        if value_353 < 0 or value_353 >= len(value_350.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_354 = value_350.cells[value_353].get()
                                                                        value_355 = _Cell(value_354)
                                                                        _stmt_stack[-1].append(value_355)
                                                                        value_356 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_346, value_355)
                                                                        _stmt_stack[-1].append(value_356)
                                                                        local_t2p_l9301_85341629fb_356 = value_356
                                                                        _roots.scopes[-1].append(local_t2p_l9301_85341629fb_356)
                                                                    with _roots.heap.statement_context:
                                                                        value_358 = local_t2p_l9301_85341629fb_356
                                                                        if value_358 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_359 = value_358.get()
                                                                        _stmt_stack[-1].append(value_359)
                                                                        value_360 = (value_359._fields[2].get() if value_359._addressed & (1 << 2) else value_359._fields[2])
                                                                        value_361 = value_360 != ""
                                                                        value_362 = value_361
                                                                        if not value_361:
                                                                            value_363 = local_t2p_l9301_85341629fb_356
                                                                            if value_363 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_364 = value_363.get()
                                                                            _stmt_stack[-1].append(value_364)
                                                                            value_365 = (value_364._fields[1].get() if value_364._addressed & (1 << 1) else value_364._fields[1])
                                                                            value_366 = value_365 == "#text"
                                                                            value_367 = value_366
                                                                            if value_366:
                                                                                value_368 = local_t2p_l9301_85341629fb_356
                                                                                if value_368 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_369 = value_368.get()
                                                                                _stmt_stack[-1].append(value_369)
                                                                                value_370 = (value_369._fields[4].get() if value_369._addressed & (1 << 4) else value_369._fields[4])
                                                                                value_371 = value_370 != ""
                                                                                value_367 = value_371
                                                                            value_362 = value_367
                                                                        if value_362:
                                                                            with _roots.heap.statement_context:
                                                                                value_372 = -(1.0)
                                                                                return (value_372,)
                                                                        else:
                                                                            pass
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_373 = local_t2p_l9300_ed10f2a5f7_333
                                                                    value_374 = value_373 + 1.0
                                                                    local_t2p_l9300_ed10f2a5f7_333 = value_374
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                try:
                                                    value_375 = local_t2p_l9296_e918c2a0c2_145
                                                    value_376 = value_375 + 1024.0
                                                    local_t2p_l9296_e918c2a0c2_145 = value_376
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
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
                                            _forwarded = value_333()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_377 = local_t2p_l9299_3f7b5718ec_298
                                        value_378 = value_377 != ":where"
                                        value_379 = value_378
                                        if not value_378:
                                            value_380 = local_t2p_l9297_eb6dbbdd84_146
                                            value_381 = local_t2p_l9286_11346070f3_16.get()
                                            _stmt_stack[-1].append(value_381)
                                            if value_381 is None:
                                                raise PortableFault(1, None)
                                            value_382 = value_381.get()
                                            _stmt_stack[-1].append(value_382)
                                            value_383 = len(value_382.cells)
                                            value_384 = int(value_383) & ((1 << 64) - 1)
                                            value_385 = float(value_384)
                                            value_386 = value_380 == value_385
                                            value_379 = value_386
                                        value_387 = value_379
                                        if not value_379:
                                            value_388 = local_t2p_l9286_11346070f3_16.get()
                                            _stmt_stack[-1].append(value_388)
                                            if value_388 is None:
                                                raise PortableFault(1, None)
                                            value_389 = value_388.get()
                                            _stmt_stack[-1].append(value_389)
                                            value_390 = local_t2p_l9297_eb6dbbdd84_146
                                            value_391 = value_390
                                            if math.isnan(value_391):
                                                value_391 = 0
                                            elif math.isinf(value_391):
                                                value_391 = ((1 << 64) - 1) if value_391 > 0 else 0
                                            else:
                                                value_391 = int(value_391)
                                            value_392 = int(value_391) & ((1 << 64) - 1)
                                            if value_392 < 0 or value_392 >= len(value_389.cells):
                                                raise PortableFault(1, None)
                                            value_393 = value_389.cells[value_392].get()
                                            value_394 = value_393 != 40.0
                                            value_387 = value_394
                                        if value_387:
                                            def value_395():
                                                nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9299_3f7b5718ec_298
                                                _stmt_stack.append([])
                                                try:
                                                    value_396 = -(1.0)
                                                    return (value_396,)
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
                                            _forwarded = value_395()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                                        value_397 = local_t2p_l9297_eb6dbbdd84_146
                                        value_398 = value_397 + 1.0
                                        local_t2p_l9297_eb6dbbdd84_146 = value_398
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_399 = local_t2p_l9297_eb6dbbdd84_146
                                        local_t2p_l9295_6f90c359ac_144 = value_399
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l9302_88fe43a65b_399 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l9303_03f8baecda_400 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_402 = local_t2p_l9297_eb6dbbdd84_146
                                                value_403 = local_t2p_l9286_11346070f3_16.get()
                                                if value_403 is None:
                                                    raise PortableFault(1, None)
                                                value_404 = value_403.get()
                                                value_405 = len(value_404.cells)
                                                value_406 = int(value_405) & ((1 << 64) - 1)
                                                value_407 = float(value_406)
                                                value_408 = value_402 < value_407
                                                value_409 = value_408
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_409:
                                                break
                                            try:
                                                def value_410():
                                                    nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9299_3f7b5718ec_298, local_t2p_l9302_88fe43a65b_399, local_t2p_l9303_03f8baecda_400
                                                    try:
                                                        value_411 = local_t2p_l9286_11346070f3_16.get()
                                                        if value_411 is None:
                                                            raise PortableFault(1, None)
                                                        value_412 = value_411.get()
                                                        value_413 = local_t2p_l9297_eb6dbbdd84_146
                                                        value_414 = value_413
                                                        if math.isnan(value_414):
                                                            value_414 = 0
                                                        elif math.isinf(value_414):
                                                            value_414 = ((1 << 64) - 1) if value_414 > 0 else 0
                                                        else:
                                                            value_414 = int(value_414)
                                                        value_415 = int(value_414) & ((1 << 64) - 1)
                                                        if value_415 < 0 or value_415 >= len(value_412.cells):
                                                            raise PortableFault(1, None)
                                                        value_416 = value_412.cells[value_415].get()
                                                        local_t2p_l9304_83b8fea438_416 = value_416
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_418 = local_t2p_l9304_83b8fea438_416
                                                        value_419 = value_418 == 92.0
                                                        if value_419:
                                                            try:
                                                                value_420 = local_t2p_l9297_eb6dbbdd84_146
                                                                value_421 = value_420 + 2.0
                                                                local_t2p_l9297_eb6dbbdd84_146 = value_421
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_422 = local_t2p_l9303_03f8baecda_400
                                                        value_423 = value_422 != 0.0
                                                        if value_423:
                                                            with _roots.heap.statement_context:
                                                                value_424 = local_t2p_l9304_83b8fea438_416
                                                                value_425 = local_t2p_l9303_03f8baecda_400
                                                                value_426 = value_424 == value_425
                                                                if value_426:
                                                                    try:
                                                                        local_t2p_l9303_03f8baecda_400 = 0.0
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    pass
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_427 = local_t2p_l9304_83b8fea438_416
                                                                value_428 = value_427 == 34.0
                                                                value_429 = value_428
                                                                if not value_428:
                                                                    value_430 = local_t2p_l9304_83b8fea438_416
                                                                    value_431 = value_430 == 39.0
                                                                    value_429 = value_431
                                                                if value_429:
                                                                    try:
                                                                        value_432 = local_t2p_l9304_83b8fea438_416
                                                                        local_t2p_l9303_03f8baecda_400 = value_432
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_433 = local_t2p_l9304_83b8fea438_416
                                                                        value_434 = value_433 == 40.0
                                                                        if value_434:
                                                                            try:
                                                                                value_435 = local_t2p_l9302_88fe43a65b_399
                                                                                value_436 = value_435 + 1.0
                                                                                local_t2p_l9302_88fe43a65b_399 = value_436
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_437 = local_t2p_l9304_83b8fea438_416
                                                                                value_438 = value_437 == 41.0
                                                                                if value_438:
                                                                                    try:
                                                                                        value_439 = local_t2p_l9302_88fe43a65b_399
                                                                                        value_440 = value_439 - 1.0
                                                                                        local_t2p_l9302_88fe43a65b_399 = value_440
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_441 = local_t2p_l9302_88fe43a65b_399
                                                                                        value_442 = value_441 == 0.0
                                                                                        if value_442:
                                                                                            def value_443():
                                                                                                nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9299_3f7b5718ec_298, local_t2p_l9302_88fe43a65b_399, local_t2p_l9303_03f8baecda_400, local_t2p_l9304_83b8fea438_416
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Break()
                                                                                            value_443()
                                                                                        else:
                                                                                            pass
                                                                                else:
                                                                                    pass
                                                    try:
                                                        value_444 = local_t2p_l9297_eb6dbbdd84_146
                                                        value_445 = value_444 + 1.0
                                                        local_t2p_l9297_eb6dbbdd84_146 = value_445
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_410()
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
                                    _stmt_stack.append([])
                                    try:
                                        value_446 = local_t2p_l9297_eb6dbbdd84_146
                                        value_447 = local_t2p_l9286_11346070f3_16.get()
                                        _stmt_stack[-1].append(value_447)
                                        if value_447 is None:
                                            raise PortableFault(1, None)
                                        value_448 = value_447.get()
                                        _stmt_stack[-1].append(value_448)
                                        value_449 = len(value_448.cells)
                                        value_450 = int(value_449) & ((1 << 64) - 1)
                                        value_451 = float(value_450)
                                        value_452 = value_446 >= value_451
                                        value_453 = value_452
                                        if not value_452:
                                            value_454 = local_t2p_l9281_503d2dd323_0.get()
                                            _stmt_stack[-1].append(value_454)
                                            value_455 = _Cell(value_454)
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = local_t2p_l9282_5ba6447dbd_1.get()
                                            value_457 = _Cell(value_456)
                                            _stmt_stack[-1].append(value_457)
                                            value_458 = local_t2p_l9286_11346070f3_16.get()
                                            _stmt_stack[-1].append(value_458)
                                            value_459 = _Cell(value_458)
                                            _stmt_stack[-1].append(value_459)
                                            value_460 = local_t2p_l9295_6f90c359ac_144
                                            value_461 = _Cell(value_460)
                                            _stmt_stack[-1].append(value_461)
                                            value_462 = local_t2p_l9297_eb6dbbdd84_146
                                            value_463 = _Cell(value_462)
                                            _stmt_stack[-1].append(value_463)
                                            value_464 = fn_t2p_rt_browser_style_ts_surfaceWhere_206_3edc124d99(state, value_455, value_457, value_459, value_461, value_463)
                                            value_465 = not (value_464)
                                            value_453 = value_465
                                        if value_453:
                                            def value_466():
                                                nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9299_3f7b5718ec_298, local_t2p_l9302_88fe43a65b_399, local_t2p_l9303_03f8baecda_400
                                                _stmt_stack.append([])
                                                try:
                                                    value_467 = -(1.0)
                                                    return (value_467,)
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
                                            _forwarded = value_466()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                                        value_468 = local_t2p_l9297_eb6dbbdd84_146
                                        value_469 = value_468 + 1.0
                                        local_t2p_l9297_eb6dbbdd84_146 = value_469
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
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
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_470 = local_t2p_l9286_11346070f3_16.get()
                                _stmt_stack[-1].append(value_470)
                                if value_470 is None:
                                    raise PortableFault(1, None)
                                value_471 = value_470.get()
                                _stmt_stack[-1].append(value_471)
                                value_472 = local_t2p_l9297_eb6dbbdd84_146
                                value_473 = value_472
                                if math.isnan(value_473):
                                    value_473 = 0
                                elif math.isinf(value_473):
                                    value_473 = ((1 << 64) - 1) if value_473 > 0 else 0
                                else:
                                    value_473 = int(value_473)
                                value_474 = int(value_473) & ((1 << 64) - 1)
                                if value_474 < 0 or value_474 >= len(value_471.cells):
                                    raise PortableFault(1, None)
                                value_475 = value_471.cells[value_474].get()
                                value_476 = value_475 == 46.0
                                value_477 = value_476
                                if not value_476:
                                    value_478 = local_t2p_l9286_11346070f3_16.get()
                                    _stmt_stack[-1].append(value_478)
                                    if value_478 is None:
                                        raise PortableFault(1, None)
                                    value_479 = value_478.get()
                                    _stmt_stack[-1].append(value_479)
                                    value_480 = local_t2p_l9297_eb6dbbdd84_146
                                    value_481 = value_480
                                    if math.isnan(value_481):
                                        value_481 = 0
                                    elif math.isinf(value_481):
                                        value_481 = ((1 << 64) - 1) if value_481 > 0 else 0
                                    else:
                                        value_481 = int(value_481)
                                    value_482 = int(value_481) & ((1 << 64) - 1)
                                    if value_482 < 0 or value_482 >= len(value_479.cells):
                                        raise PortableFault(1, None)
                                    value_483 = value_479.cells[value_482].get()
                                    value_484 = value_483 == 35.0
                                    value_477 = value_484
                                if value_477:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_485 = local_t2p_l9286_11346070f3_16.get()
                                            if value_485 is None:
                                                raise PortableFault(1, None)
                                            value_486 = value_485.get()
                                            value_487 = local_t2p_l9297_eb6dbbdd84_146
                                            value_488 = value_487
                                            if math.isnan(value_488):
                                                value_488 = 0
                                            elif math.isinf(value_488):
                                                value_488 = ((1 << 64) - 1) if value_488 > 0 else 0
                                            else:
                                                value_488 = int(value_488)
                                            value_489 = int(value_488) & ((1 << 64) - 1)
                                            if value_489 < 0 or value_489 >= len(value_486.cells):
                                                raise PortableFault(1, None)
                                            value_490 = value_486.cells[value_489].get()
                                            value_491 = value_490 == 35.0
                                            local_t2p_l9305_f8829de7e8_491 = value_491
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_493 = local_t2p_l9297_eb6dbbdd84_146
                                            value_494 = value_493 + 1.0
                                            local_t2p_l9297_eb6dbbdd84_146 = value_494
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_495 = local_t2p_l9297_eb6dbbdd84_146
                                            local_t2p_l9295_6f90c359ac_144 = value_495
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            while True:
                                                try:
                                                    value_496 = local_t2p_l9297_eb6dbbdd84_146
                                                    value_497 = local_t2p_l9286_11346070f3_16.get()
                                                    if value_497 is None:
                                                        raise PortableFault(1, None)
                                                    value_498 = value_497.get()
                                                    value_499 = len(value_498.cells)
                                                    value_500 = int(value_499) & ((1 << 64) - 1)
                                                    value_501 = float(value_500)
                                                    value_502 = value_496 < value_501
                                                    value_503 = value_502
                                                    if value_502:
                                                        value_504 = local_t2p_l9286_11346070f3_16.get()
                                                        if value_504 is None:
                                                            raise PortableFault(1, None)
                                                        value_505 = value_504.get()
                                                        value_506 = local_t2p_l9297_eb6dbbdd84_146
                                                        value_507 = value_506
                                                        if math.isnan(value_507):
                                                            value_507 = 0
                                                        elif math.isinf(value_507):
                                                            value_507 = ((1 << 64) - 1) if value_507 > 0 else 0
                                                        else:
                                                            value_507 = int(value_507)
                                                        value_508 = int(value_507) & ((1 << 64) - 1)
                                                        if value_508 < 0 or value_508 >= len(value_505.cells):
                                                            raise PortableFault(1, None)
                                                        value_509 = value_505.cells[value_508].get()
                                                        value_510 = value_509 != 91.0
                                                        value_503 = value_510
                                                    value_511 = value_503
                                                    if value_503:
                                                        value_512 = local_t2p_l9286_11346070f3_16.get()
                                                        if value_512 is None:
                                                            raise PortableFault(1, None)
                                                        value_513 = value_512.get()
                                                        value_514 = local_t2p_l9297_eb6dbbdd84_146
                                                        value_515 = value_514
                                                        if math.isnan(value_515):
                                                            value_515 = 0
                                                        elif math.isinf(value_515):
                                                            value_515 = ((1 << 64) - 1) if value_515 > 0 else 0
                                                        else:
                                                            value_515 = int(value_515)
                                                        value_516 = int(value_515) & ((1 << 64) - 1)
                                                        if value_516 < 0 or value_516 >= len(value_513.cells):
                                                            raise PortableFault(1, None)
                                                        value_517 = value_513.cells[value_516].get()
                                                        value_518 = value_517 != 46.0
                                                        value_511 = value_518
                                                    value_519 = value_511
                                                    if value_511:
                                                        value_520 = local_t2p_l9286_11346070f3_16.get()
                                                        if value_520 is None:
                                                            raise PortableFault(1, None)
                                                        value_521 = value_520.get()
                                                        value_522 = local_t2p_l9297_eb6dbbdd84_146
                                                        value_523 = value_522
                                                        if math.isnan(value_523):
                                                            value_523 = 0
                                                        elif math.isinf(value_523):
                                                            value_523 = ((1 << 64) - 1) if value_523 > 0 else 0
                                                        else:
                                                            value_523 = int(value_523)
                                                        value_524 = int(value_523) & ((1 << 64) - 1)
                                                        if value_524 < 0 or value_524 >= len(value_521.cells):
                                                            raise PortableFault(1, None)
                                                        value_525 = value_521.cells[value_524].get()
                                                        value_526 = value_525 != 35.0
                                                        value_519 = value_526
                                                    value_527 = value_519
                                                    if value_519:
                                                        value_528 = local_t2p_l9286_11346070f3_16.get()
                                                        if value_528 is None:
                                                            raise PortableFault(1, None)
                                                        value_529 = value_528.get()
                                                        value_530 = local_t2p_l9297_eb6dbbdd84_146
                                                        value_531 = value_530
                                                        if math.isnan(value_531):
                                                            value_531 = 0
                                                        elif math.isinf(value_531):
                                                            value_531 = ((1 << 64) - 1) if value_531 > 0 else 0
                                                        else:
                                                            value_531 = int(value_531)
                                                        value_532 = int(value_531) & ((1 << 64) - 1)
                                                        if value_532 < 0 or value_532 >= len(value_529.cells):
                                                            raise PortableFault(1, None)
                                                        value_533 = value_529.cells[value_532].get()
                                                        value_534 = value_533 != 58.0
                                                        value_527 = value_534
                                                    value_535 = value_527
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_535:
                                                    break
                                                try:
                                                    def value_536():
                                                        nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9305_f8829de7e8_491
                                                        try:
                                                            value_537 = local_t2p_l9297_eb6dbbdd84_146
                                                            value_538 = value_537 + 1.0
                                                            local_t2p_l9297_eb6dbbdd84_146 = value_538
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    value_536()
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
                                        _stmt_stack.append([])
                                        try:
                                            value_539 = local_t2p_l9281_503d2dd323_0.get()
                                            _stmt_stack[-1].append(value_539)
                                            value_540 = _Cell(value_539)
                                            _stmt_stack[-1].append(value_540)
                                            value_541 = local_t2p_l9282_5ba6447dbd_1.get()
                                            value_542 = _Cell(value_541)
                                            _stmt_stack[-1].append(value_542)
                                            value_543 = local_t2p_l9305_f8829de7e8_491
                                            if value_543:
                                                value_544 = "id"
                                            else:
                                                value_544 = "class"
                                            value_545 = _Cell(value_544)
                                            _stmt_stack[-1].append(value_545)
                                            value_546 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994(state, value_540, value_542, value_545)
                                            _stmt_stack[-1].append(value_546)
                                            local_t2p_l9306_2883f67704_546 = _roots.bind(_Cell(value_546))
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
                                            value_548 = local_t2p_l9306_2883f67704_546.get()
                                            _stmt_stack[-1].append(value_548)
                                            value_549 = _storage._read_tag_722c8d56560652(value_548, _roots.operands[-1])
                                            value_550 = value_549 != 4
                                            value_551 = value_550
                                            if not value_550:
                                                value_552 = local_t2p_l9297_eb6dbbdd84_146
                                                value_553 = local_t2p_l9295_6f90c359ac_144
                                                value_554 = value_552 == value_553
                                                value_551 = value_554
                                            if value_551:
                                                def value_555():
                                                    nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9305_f8829de7e8_491
                                                    with _roots.heap.statement_context:
                                                        value_556 = -(1.0)
                                                        return (value_556,)
                                                _forwarded = value_555()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_557 = local_t2p_l9286_11346070f3_16.get()
                                            _stmt_stack[-1].append(value_557)
                                            if value_557 is None:
                                                raise PortableFault(1, None)
                                            value_558 = value_557.get()
                                            _stmt_stack[-1].append(value_558)
                                            value_559 = local_t2p_l9295_6f90c359ac_144
                                            value_560 = value_559
                                            if math.isnan(value_560):
                                                value_560 = 0
                                            elif math.isinf(value_560):
                                                value_560 = ((1 << 64) - 1) if value_560 > 0 else 0
                                            else:
                                                value_560 = int(value_560)
                                            value_561 = int(value_560) & ((1 << 64) - 1)
                                            value_562 = local_t2p_l9297_eb6dbbdd84_146
                                            value_563 = value_562
                                            if math.isnan(value_563):
                                                value_563 = 0
                                            elif math.isinf(value_563):
                                                value_563 = ((1 << 64) - 1) if value_563 > 0 else 0
                                            else:
                                                value_563 = int(value_563)
                                            value_564 = int(value_563) & ((1 << 64) - 1)
                                            if value_561 < 0 or value_564 < value_561 or value_564 > len(value_558.cells):
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_565 = _roots.keep(bytearray())
                                            for value_566 in range(value_561, value_564):
                                                value_567 = _roots.keep(value_558.cells[value_566].get())
                                                if not (0 <= value_567 <= 65535) or int(value_567) != value_567:
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_568 = int(value_567)
                                                value_565.append(value_568 & 255)
                                                value_565.append(value_568 >> 8)
                                            try:
                                                value_569 = value_565.decode('utf-16-le')
                                            except UnicodeDecodeError:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            local_t2p_l9307_af8b23156b_569 = value_569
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
                                            value_571 = local_t2p_l9305_f8829de7e8_491
                                            if value_571:
                                                def value_572():
                                                    nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9305_f8829de7e8_491, local_t2p_l9307_af8b23156b_569
                                                    with _roots.heap.statement_context:
                                                        value_573 = local_t2p_l9306_2883f67704_546.get()
                                                        _stmt_stack[-1].append(value_573)
                                                        if value_573.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_574 = value_573._read(0)
                                                        value_575 = local_t2p_l9307_af8b23156b_569
                                                        value_576 = value_574 != value_575
                                                        if value_576:
                                                            with _roots.heap.statement_context:
                                                                value_577 = -(1.0)
                                                                return (value_577,)
                                                        else:
                                                            pass
                                                    try:
                                                        value_578 = local_t2p_l9296_e918c2a0c2_145
                                                        value_579 = value_578 + 1048576.0
                                                        local_t2p_l9296_e918c2a0c2_145 = value_579
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                _forwarded = value_572()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                def value_580():
                                                    nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202, local_t2p_l9305_f8829de7e8_491, local_t2p_l9307_af8b23156b_569
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_581 = local_t2p_l9306_2883f67704_546.get()
                                                                    if value_581.tag != 4:
                                                                        raise PortableFault(1, None)
                                                                    value_582 = value_581._read(0)
                                                                    value_583 = value_582.encode('utf-16-le')
                                                                    def value_584(raw):
                                                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                    value_585 = value_584(value_583)
                                                                    local_t2p_l9308_156e8402fb_585 = _roots.bind(_Cell(value_585))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_587 = _roots.keep(local_t2p_l9308_156e8402fb_585)
                                                                value_588 = value_587
                                                            local_t2p_l9309_bb0e13c891_588 = value_588
                                                            _roots.scopes[-1].append(local_t2p_l9309_bb0e13c891_588)
                                                        try:
                                                            local_t2p_l9310_9927d1926c_589 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            local_t2p_l9311_0d7eb7fa99_590 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l9312_3040d5aed2_591 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_593 = local_t2p_l9312_3040d5aed2_591
                                                                        value_594 = local_t2p_l9309_bb0e13c891_588
                                                                        if value_594 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_595 = value_594.get()
                                                                        value_596 = len(value_595.cells)
                                                                        value_597 = int(value_596) & ((1 << 64) - 1)
                                                                        value_598 = float(value_597)
                                                                        value_599 = value_593 <= value_598
                                                                        value_600 = value_599
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_600:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_601 = local_t2p_l9312_3040d5aed2_591
                                                                            value_602 = local_t2p_l9309_bb0e13c891_588
                                                                            if value_602 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_603 = value_602.get()
                                                                            _stmt_stack[-1].append(value_603)
                                                                            value_604 = len(value_603.cells)
                                                                            value_605 = int(value_604) & ((1 << 64) - 1)
                                                                            value_606 = float(value_605)
                                                                            value_607 = value_601 == value_606
                                                                            value_608 = value_607
                                                                            if not value_607:
                                                                                value_609 = local_t2p_l9309_bb0e13c891_588
                                                                                if value_609 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_610 = value_609.get()
                                                                                _stmt_stack[-1].append(value_610)
                                                                                value_611 = local_t2p_l9312_3040d5aed2_591
                                                                                value_612 = value_611
                                                                                if math.isnan(value_612):
                                                                                    value_612 = 0
                                                                                elif math.isinf(value_612):
                                                                                    value_612 = ((1 << 64) - 1) if value_612 > 0 else 0
                                                                                else:
                                                                                    value_612 = int(value_612)
                                                                                value_613 = int(value_612) & ((1 << 64) - 1)
                                                                                if value_613 < 0 or value_613 >= len(value_610.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_614 = value_610.cells[value_613].get()
                                                                                value_615 = _Cell(value_614)
                                                                                _stmt_stack[-1].append(value_615)
                                                                                value_616 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_615)
                                                                                value_608 = value_616
                                                                            if value_608:
                                                                                with _roots.heap.statement_context:
                                                                                    value_617 = local_t2p_l9310_9927d1926c_589
                                                                                    value_618 = local_t2p_l9312_3040d5aed2_591
                                                                                    value_619 = value_617 < value_618
                                                                                    value_620 = value_619
                                                                                    if value_619:
                                                                                        value_621 = local_t2p_l9309_bb0e13c891_588
                                                                                        if value_621 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_622 = value_621.get()
                                                                                        _stmt_stack[-1].append(value_622)
                                                                                        value_623 = local_t2p_l9310_9927d1926c_589
                                                                                        value_624 = value_623
                                                                                        if math.isnan(value_624):
                                                                                            value_624 = 0
                                                                                        elif math.isinf(value_624):
                                                                                            value_624 = ((1 << 64) - 1) if value_624 > 0 else 0
                                                                                        else:
                                                                                            value_624 = int(value_624)
                                                                                        value_625 = int(value_624) & ((1 << 64) - 1)
                                                                                        value_626 = local_t2p_l9312_3040d5aed2_591
                                                                                        value_627 = value_626
                                                                                        if math.isnan(value_627):
                                                                                            value_627 = 0
                                                                                        elif math.isinf(value_627):
                                                                                            value_627 = ((1 << 64) - 1) if value_627 > 0 else 0
                                                                                        else:
                                                                                            value_627 = int(value_627)
                                                                                        value_628 = int(value_627) & ((1 << 64) - 1)
                                                                                        if value_625 < 0 or value_628 < value_625 or value_628 > len(value_622.cells):
                                                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                        value_629 = _roots.keep(bytearray())
                                                                                        for value_630 in range(value_625, value_628):
                                                                                            value_631 = _roots.keep(value_622.cells[value_630].get())
                                                                                            if not (0 <= value_631 <= 65535) or int(value_631) != value_631:
                                                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                            value_632 = int(value_631)
                                                                                            value_629.append(value_632 & 255)
                                                                                            value_629.append(value_632 >> 8)
                                                                                        try:
                                                                                            value_633 = value_629.decode('utf-16-le')
                                                                                        except UnicodeDecodeError:
                                                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                        value_634 = local_t2p_l9307_af8b23156b_569
                                                                                        value_635 = value_633 == value_634
                                                                                        value_620 = value_635
                                                                                    if value_620:
                                                                                        try:
                                                                                            local_t2p_l9311_0d7eb7fa99_590 = True
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                    else:
                                                                                        pass
                                                                                try:
                                                                                    value_636 = local_t2p_l9312_3040d5aed2_591
                                                                                    value_637 = value_636 + 1.0
                                                                                    local_t2p_l9310_9927d1926c_589 = value_637
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                pass
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_638 = local_t2p_l9312_3040d5aed2_591
                                                                            value_639 = value_638 + 1.0
                                                                            local_t2p_l9312_3040d5aed2_591 = value_639
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    except _Continue:
                                                                        continue
                                                                    except _Break:
                                                                        break
                                                        with _roots.heap.statement_context:
                                                            value_640 = local_t2p_l9311_0d7eb7fa99_590
                                                            value_641 = not (value_640)
                                                            if value_641:
                                                                with _roots.heap.statement_context:
                                                                    value_642 = -(1.0)
                                                                    raise _Return(value_642)
                                                            else:
                                                                pass
                                                        try:
                                                            value_643 = local_t2p_l9296_e918c2a0c2_145
                                                            value_644 = value_643 + 1024.0
                                                            local_t2p_l9296_e918c2a0c2_145 = value_644
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                value_580()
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
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_645 = local_t2p_l9286_11346070f3_16.get()
                                _stmt_stack[-1].append(value_645)
                                if value_645 is None:
                                    raise PortableFault(1, None)
                                value_646 = value_645.get()
                                _stmt_stack[-1].append(value_646)
                                value_647 = local_t2p_l9297_eb6dbbdd84_146
                                value_648 = value_647
                                if math.isnan(value_648):
                                    value_648 = 0
                                elif math.isinf(value_648):
                                    value_648 = ((1 << 64) - 1) if value_648 > 0 else 0
                                else:
                                    value_648 = int(value_648)
                                value_649 = int(value_648) & ((1 << 64) - 1)
                                if value_649 < 0 or value_649 >= len(value_646.cells):
                                    raise PortableFault(1, None)
                                value_650 = value_646.cells[value_649].get()
                                value_651 = value_650 != 91.0
                                if value_651:
                                    try:
                                        value_652 = -(1.0)
                                        return value_652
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
                                value_653 = local_t2p_l9297_eb6dbbdd84_146
                                value_654 = value_653 + 1.0
                                local_t2p_l9297_eb6dbbdd84_146 = value_654
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_655 = local_t2p_l9297_eb6dbbdd84_146
                                local_t2p_l9295_6f90c359ac_144 = value_655
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                while True:
                                    try:
                                        value_656 = local_t2p_l9297_eb6dbbdd84_146
                                        value_657 = local_t2p_l9286_11346070f3_16.get()
                                        if value_657 is None:
                                            raise PortableFault(1, None)
                                        value_658 = value_657.get()
                                        value_659 = len(value_658.cells)
                                        value_660 = int(value_659) & ((1 << 64) - 1)
                                        value_661 = float(value_660)
                                        value_662 = value_656 < value_661
                                        value_663 = value_662
                                        if value_662:
                                            value_664 = local_t2p_l9286_11346070f3_16.get()
                                            if value_664 is None:
                                                raise PortableFault(1, None)
                                            value_665 = value_664.get()
                                            value_666 = local_t2p_l9297_eb6dbbdd84_146
                                            value_667 = value_666
                                            if math.isnan(value_667):
                                                value_667 = 0
                                            elif math.isinf(value_667):
                                                value_667 = ((1 << 64) - 1) if value_667 > 0 else 0
                                            else:
                                                value_667 = int(value_667)
                                            value_668 = int(value_667) & ((1 << 64) - 1)
                                            if value_668 < 0 or value_668 >= len(value_665.cells):
                                                raise PortableFault(1, None)
                                            value_669 = value_665.cells[value_668].get()
                                            value_670 = value_669 != 93.0
                                            value_663 = value_670
                                        value_671 = value_663
                                        if value_663:
                                            value_672 = local_t2p_l9286_11346070f3_16.get()
                                            if value_672 is None:
                                                raise PortableFault(1, None)
                                            value_673 = value_672.get()
                                            value_674 = local_t2p_l9297_eb6dbbdd84_146
                                            value_675 = value_674
                                            if math.isnan(value_675):
                                                value_675 = 0
                                            elif math.isinf(value_675):
                                                value_675 = ((1 << 64) - 1) if value_675 > 0 else 0
                                            else:
                                                value_675 = int(value_675)
                                            value_676 = int(value_675) & ((1 << 64) - 1)
                                            if value_676 < 0 or value_676 >= len(value_673.cells):
                                                raise PortableFault(1, None)
                                            value_677 = value_673.cells[value_676].get()
                                            value_678 = value_677 != 61.0
                                            value_671 = value_678
                                        value_679 = value_671
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_679:
                                        break
                                    try:
                                        def value_680():
                                            nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202
                                            try:
                                                value_681 = local_t2p_l9297_eb6dbbdd84_146
                                                value_682 = value_681 + 1.0
                                                local_t2p_l9297_eb6dbbdd84_146 = value_682
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_680()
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
                            _stmt_stack.append([])
                            try:
                                value_683 = local_t2p_l9297_eb6dbbdd84_146
                                value_684 = local_t2p_l9286_11346070f3_16.get()
                                _stmt_stack[-1].append(value_684)
                                if value_684 is None:
                                    raise PortableFault(1, None)
                                value_685 = value_684.get()
                                _stmt_stack[-1].append(value_685)
                                value_686 = len(value_685.cells)
                                value_687 = int(value_686) & ((1 << 64) - 1)
                                value_688 = float(value_687)
                                value_689 = value_683 >= value_688
                                if value_689:
                                    try:
                                        value_690 = -(1.0)
                                        return value_690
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
                                value_691 = local_t2p_l9281_503d2dd323_0.get()
                                _stmt_stack[-1].append(value_691)
                                value_692 = _Cell(value_691)
                                _stmt_stack[-1].append(value_692)
                                value_693 = local_t2p_l9282_5ba6447dbd_1.get()
                                value_694 = _Cell(value_693)
                                _stmt_stack[-1].append(value_694)
                                value_695 = local_t2p_l9286_11346070f3_16.get()
                                _stmt_stack[-1].append(value_695)
                                value_696 = _Cell(value_695)
                                _stmt_stack[-1].append(value_696)
                                value_697 = local_t2p_l9295_6f90c359ac_144
                                value_698 = _Cell(value_697)
                                _stmt_stack[-1].append(value_698)
                                value_699 = local_t2p_l9297_eb6dbbdd84_146
                                value_700 = _Cell(value_699)
                                _stmt_stack[-1].append(value_700)
                                value_701 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_696, value_698, value_700)
                                value_702 = _Cell(value_701)
                                _stmt_stack[-1].append(value_702)
                                value_703 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_selectorAttribut_6236df1994(state, value_692, value_694, value_702)
                                _stmt_stack[-1].append(value_703)
                                local_t2p_l9313_ff89789414_703 = _roots.bind(_Cell(value_703))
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
                                value_705 = local_t2p_l9313_ff89789414_703.get()
                                _stmt_stack[-1].append(value_705)
                                value_706 = _storage._read_tag_722c8d56560652(value_705, _roots.operands[-1])
                                value_707 = value_706 != 4
                                if value_707:
                                    try:
                                        value_708 = -(1.0)
                                        return value_708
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
                            with _roots.heap.statement_context:
                                value_709 = local_t2p_l9286_11346070f3_16.get()
                                _stmt_stack[-1].append(value_709)
                                if value_709 is None:
                                    raise PortableFault(1, None)
                                value_710 = value_709.get()
                                _stmt_stack[-1].append(value_710)
                                value_711 = local_t2p_l9297_eb6dbbdd84_146
                                value_712 = value_711
                                if math.isnan(value_712):
                                    value_712 = 0
                                elif math.isinf(value_712):
                                    value_712 = ((1 << 64) - 1) if value_712 > 0 else 0
                                else:
                                    value_712 = int(value_712)
                                value_713 = int(value_712) & ((1 << 64) - 1)
                                if value_713 < 0 or value_713 >= len(value_710.cells):
                                    raise PortableFault(1, None)
                                value_714 = value_710.cells[value_713].get()
                                value_715 = value_714 == 61.0
                                if value_715:
                                    try:
                                        value_716 = local_t2p_l9297_eb6dbbdd84_146
                                        value_717 = value_716 + 1.0
                                        local_t2p_l9297_eb6dbbdd84_146 = value_717
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_718 = local_t2p_l9297_eb6dbbdd84_146
                                        local_t2p_l9295_6f90c359ac_144 = value_718
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_719 = local_t2p_l9297_eb6dbbdd84_146
                                                value_720 = local_t2p_l9286_11346070f3_16.get()
                                                if value_720 is None:
                                                    raise PortableFault(1, None)
                                                value_721 = value_720.get()
                                                value_722 = len(value_721.cells)
                                                value_723 = int(value_722) & ((1 << 64) - 1)
                                                value_724 = float(value_723)
                                                value_725 = value_719 < value_724
                                                value_726 = value_725
                                                if value_725:
                                                    value_727 = local_t2p_l9286_11346070f3_16.get()
                                                    if value_727 is None:
                                                        raise PortableFault(1, None)
                                                    value_728 = value_727.get()
                                                    value_729 = local_t2p_l9297_eb6dbbdd84_146
                                                    value_730 = value_729
                                                    if math.isnan(value_730):
                                                        value_730 = 0
                                                    elif math.isinf(value_730):
                                                        value_730 = ((1 << 64) - 1) if value_730 > 0 else 0
                                                    else:
                                                        value_730 = int(value_730)
                                                    value_731 = int(value_730) & ((1 << 64) - 1)
                                                    if value_731 < 0 or value_731 >= len(value_728.cells):
                                                        raise PortableFault(1, None)
                                                    value_732 = value_728.cells[value_731].get()
                                                    value_733 = value_732 != 93.0
                                                    value_726 = value_733
                                                value_734 = value_726
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_734:
                                                break
                                            try:
                                                def value_735():
                                                    nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202
                                                    try:
                                                        value_736 = local_t2p_l9297_eb6dbbdd84_146
                                                        value_737 = value_736 + 1.0
                                                        local_t2p_l9297_eb6dbbdd84_146 = value_737
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_735()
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
                                    _stmt_stack.append([])
                                    try:
                                        value_738 = local_t2p_l9297_eb6dbbdd84_146
                                        value_739 = local_t2p_l9286_11346070f3_16.get()
                                        _stmt_stack[-1].append(value_739)
                                        if value_739 is None:
                                            raise PortableFault(1, None)
                                        value_740 = value_739.get()
                                        _stmt_stack[-1].append(value_740)
                                        value_741 = len(value_740.cells)
                                        value_742 = int(value_741) & ((1 << 64) - 1)
                                        value_743 = float(value_742)
                                        value_744 = value_738 >= value_743
                                        if value_744:
                                            def value_745():
                                                nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202
                                                _stmt_stack.append([])
                                                try:
                                                    value_746 = -(1.0)
                                                    return (value_746,)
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
                                            _forwarded = value_745()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                                        value_747 = local_t2p_l9295_6f90c359ac_144
                                        value_748 = value_747 + 1.0
                                        value_749 = local_t2p_l9297_eb6dbbdd84_146
                                        value_750 = value_748 < value_749
                                        value_751 = value_750
                                        if value_750:
                                            value_752 = local_t2p_l9286_11346070f3_16.get()
                                            _stmt_stack[-1].append(value_752)
                                            if value_752 is None:
                                                raise PortableFault(1, None)
                                            value_753 = value_752.get()
                                            _stmt_stack[-1].append(value_753)
                                            value_754 = local_t2p_l9295_6f90c359ac_144
                                            value_755 = value_754
                                            if math.isnan(value_755):
                                                value_755 = 0
                                            elif math.isinf(value_755):
                                                value_755 = ((1 << 64) - 1) if value_755 > 0 else 0
                                            else:
                                                value_755 = int(value_755)
                                            value_756 = int(value_755) & ((1 << 64) - 1)
                                            if value_756 < 0 or value_756 >= len(value_753.cells):
                                                raise PortableFault(1, None)
                                            value_757 = value_753.cells[value_756].get()
                                            value_758 = value_757 == 34.0
                                            value_759 = value_758
                                            if not value_758:
                                                value_760 = local_t2p_l9286_11346070f3_16.get()
                                                _stmt_stack[-1].append(value_760)
                                                if value_760 is None:
                                                    raise PortableFault(1, None)
                                                value_761 = value_760.get()
                                                _stmt_stack[-1].append(value_761)
                                                value_762 = local_t2p_l9295_6f90c359ac_144
                                                value_763 = value_762
                                                if math.isnan(value_763):
                                                    value_763 = 0
                                                elif math.isinf(value_763):
                                                    value_763 = ((1 << 64) - 1) if value_763 > 0 else 0
                                                else:
                                                    value_763 = int(value_763)
                                                value_764 = int(value_763) & ((1 << 64) - 1)
                                                if value_764 < 0 or value_764 >= len(value_761.cells):
                                                    raise PortableFault(1, None)
                                                value_765 = value_761.cells[value_764].get()
                                                value_766 = value_765 == 39.0
                                                value_759 = value_766
                                            value_751 = value_759
                                        value_767 = value_751
                                        if value_751:
                                            value_768 = local_t2p_l9286_11346070f3_16.get()
                                            _stmt_stack[-1].append(value_768)
                                            if value_768 is None:
                                                raise PortableFault(1, None)
                                            value_769 = value_768.get()
                                            _stmt_stack[-1].append(value_769)
                                            value_770 = local_t2p_l9297_eb6dbbdd84_146
                                            value_771 = value_770 - 1.0
                                            value_772 = value_771
                                            if math.isnan(value_772):
                                                value_772 = 0
                                            elif math.isinf(value_772):
                                                value_772 = ((1 << 64) - 1) if value_772 > 0 else 0
                                            else:
                                                value_772 = int(value_772)
                                            value_773 = int(value_772) & ((1 << 64) - 1)
                                            if value_773 < 0 or value_773 >= len(value_769.cells):
                                                raise PortableFault(1, None)
                                            value_774 = value_769.cells[value_773].get()
                                            value_775 = local_t2p_l9286_11346070f3_16.get()
                                            _stmt_stack[-1].append(value_775)
                                            if value_775 is None:
                                                raise PortableFault(1, None)
                                            value_776 = value_775.get()
                                            _stmt_stack[-1].append(value_776)
                                            value_777 = local_t2p_l9295_6f90c359ac_144
                                            value_778 = value_777
                                            if math.isnan(value_778):
                                                value_778 = 0
                                            elif math.isinf(value_778):
                                                value_778 = ((1 << 64) - 1) if value_778 > 0 else 0
                                            else:
                                                value_778 = int(value_778)
                                            value_779 = int(value_778) & ((1 << 64) - 1)
                                            if value_779 < 0 or value_779 >= len(value_776.cells):
                                                raise PortableFault(1, None)
                                            value_780 = value_776.cells[value_779].get()
                                            value_781 = value_774 == value_780
                                            value_767 = value_781
                                        if value_767:
                                            def value_782():
                                                nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202
                                                with _roots.heap.statement_context:
                                                    value_783 = local_t2p_l9313_ff89789414_703.get()
                                                    _stmt_stack[-1].append(value_783)
                                                    if value_783.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_784 = value_783._read(0)
                                                    value_785 = local_t2p_l9286_11346070f3_16.get()
                                                    _stmt_stack[-1].append(value_785)
                                                    if value_785 is None:
                                                        raise PortableFault(1, None)
                                                    value_786 = value_785.get()
                                                    _stmt_stack[-1].append(value_786)
                                                    value_787 = local_t2p_l9295_6f90c359ac_144
                                                    value_788 = value_787 + 1.0
                                                    value_789 = value_788
                                                    if math.isnan(value_789):
                                                        value_789 = 0
                                                    elif math.isinf(value_789):
                                                        value_789 = ((1 << 64) - 1) if value_789 > 0 else 0
                                                    else:
                                                        value_789 = int(value_789)
                                                    value_790 = int(value_789) & ((1 << 64) - 1)
                                                    value_791 = local_t2p_l9297_eb6dbbdd84_146
                                                    value_792 = value_791 - 1.0
                                                    value_793 = value_792
                                                    if math.isnan(value_793):
                                                        value_793 = 0
                                                    elif math.isinf(value_793):
                                                        value_793 = ((1 << 64) - 1) if value_793 > 0 else 0
                                                    else:
                                                        value_793 = int(value_793)
                                                    value_794 = int(value_793) & ((1 << 64) - 1)
                                                    if value_790 < 0 or value_794 < value_790 or value_794 > len(value_786.cells):
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_795 = _roots.keep(bytearray())
                                                    for value_796 in range(value_790, value_794):
                                                        value_797 = _roots.keep(value_786.cells[value_796].get())
                                                        if not (0 <= value_797 <= 65535) or int(value_797) != value_797:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_798 = int(value_797)
                                                        value_795.append(value_798 & 255)
                                                        value_795.append(value_798 >> 8)
                                                    try:
                                                        value_799 = value_795.decode('utf-16-le')
                                                    except UnicodeDecodeError:
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_800 = value_784 != value_799
                                                    if value_800:
                                                        with _roots.heap.statement_context:
                                                            value_801 = -(1.0)
                                                            return (value_801,)
                                                    else:
                                                        pass
                                            _forwarded = value_782()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            def value_802():
                                                nonlocal local_t2p_l9287_853e6e5306_25, local_t2p_l9295_6f90c359ac_144, local_t2p_l9296_e918c2a0c2_145, local_t2p_l9297_eb6dbbdd84_146, local_t2p_l9298_a8df5d23ba_202
                                                with _roots.heap.statement_context:
                                                    value_803 = local_t2p_l9313_ff89789414_703.get()
                                                    _stmt_stack[-1].append(value_803)
                                                    if value_803.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_804 = value_803._read(0)
                                                    value_805 = local_t2p_l9286_11346070f3_16.get()
                                                    _stmt_stack[-1].append(value_805)
                                                    value_806 = _Cell(value_805)
                                                    _stmt_stack[-1].append(value_806)
                                                    value_807 = local_t2p_l9295_6f90c359ac_144
                                                    value_808 = _Cell(value_807)
                                                    _stmt_stack[-1].append(value_808)
                                                    value_809 = local_t2p_l9297_eb6dbbdd84_146
                                                    value_810 = _Cell(value_809)
                                                    _stmt_stack[-1].append(value_810)
                                                    value_811 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_806, value_808, value_810)
                                                    value_812 = value_804 != value_811
                                                    if value_812:
                                                        with _roots.heap.statement_context:
                                                            value_813 = -(1.0)
                                                            return (value_813,)
                                                    else:
                                                        pass
                                            _forwarded = value_802()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                else:
                                    pass
                            try:
                                value_814 = local_t2p_l9296_e918c2a0c2_145
                                value_815 = value_814 + 1024.0
                                local_t2p_l9296_e918c2a0c2_145 = value_815
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_816 = local_t2p_l9297_eb6dbbdd84_146
                                value_817 = value_816 + 1.0
                                local_t2p_l9297_eb6dbbdd84_146 = value_817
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
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            try:
                value_818 = local_t2p_l9296_e918c2a0c2_145
                return value_818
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

_linked_fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742 = False
def fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742(state, local_t2p_l9388_6f33e457a0_0, local_t2p_l9389_e90ef48aa0_1, local_t2p_l9390_8e6dcef773_2) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742"
    global _linked_fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742, unit_9d7bd3f8a7be, unit_ca9d0aa8d6b4
    if not _linked_fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        _linked_fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742 = True
    with state._heap.frame(state, (local_t2p_l9388_6f33e457a0_0, local_t2p_l9389_e90ef48aa0_1, local_t2p_l9390_8e6dcef773_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9388_6f33e457a0_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l9389_e90ef48aa0_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l9390_8e6dcef773_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = value_13.clone() if value_13 is not None else None
                        value_15 = _Cell(value_14)
                        return value_10(value_12, value_15)
                    return _Function(unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58, invoke, clone, state._function_code(unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58), (state, capture0, capture1,))
                value_16 = _roots.keep(value_10(value_7, value_9))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d(state, value_5, value_17)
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

_linked_fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e = False
def fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e(state, local_t2p_l9466_5980928689_0, local_t2p_l9467_bf97c7c8e6_1, local_t2p_l9468_c1b6093ec3_2, local_t2p_l9469_52c3fe665d_3):
    "Generated function: fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e"
    global _linked_fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e, unit_0e067794d24b, unit_6246d272c105, unit_79b938eedb28, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e = True
    with state._heap.frame(state, (local_t2p_l9466_5980928689_0, local_t2p_l9467_bf97c7c8e6_1, local_t2p_l9468_c1b6093ec3_2, local_t2p_l9469_52c3fe665d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l9470_5c74c86327_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l9470_5c74c86327_5)
                    value_8 = value_7
                local_t2p_l9471_8955404d3c_8 = _roots.bind(_Cell(value_8))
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
                    try:
                        value_10 = [_Cell(item) for item in ("display", "width", "height", "margin", "padding", "border", "position", "transform", "max-width", "max-height", "min-width", "min-height",)]
                        value_11 = _Vector(value_10, 12)
                        local_t2p_l9472_6b29a1c496_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l9472_6b29a1c496_11)
                    value_14 = value_13
                local_t2p_l9473_97ae6c749f_14 = _roots.bind(_Cell(value_14))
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
                    local_t2p_l9474_99cd528d73_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l9474_99cd528d73_15
                            value_18 = local_t2p_l9468_c1b6093ec3_2.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = local_t2p_l9468_c1b6093ec3_2.get()
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l9474_99cd528d73_15
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    local_t2p_l9475_3a3a8eaff4_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l9475_3a3a8eaff4_30.get()
                                    _stmt_stack[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                                    _stmt_stack[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.invoke()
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
                                        try:
                                            value_36 = local_t2p_l9475_3a3a8eaff4_30.get()
                                            if value_36 is None:
                                                raise PortableFault(1, None)
                                            value_37 = value_36.get()
                                            value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                                            if value_38 is None:
                                                raise PortableFault(1, None)
                                            value_39 = value_38.get()
                                            value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                                            value_41 = local_t2p_l9475_3a3a8eaff4_30.get()
                                            if value_41 is None:
                                                raise PortableFault(1, None)
                                            value_42 = value_41.get()
                                            value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                                            if value_43 is None:
                                                raise PortableFault(1, None)
                                            value_44 = value_43.get()
                                            value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                                            value_46 = local_t2p_l9469_52c3fe665d_3.get()
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            value_48 = (value_47._fields[5].get() if value_47._addressed & (1 << 5) else value_47._fields[5])
                                            value_49 = local_t2p_l9469_52c3fe665d_3.get()
                                            if value_49 is None:
                                                raise PortableFault(1, None)
                                            value_50 = value_49.get()
                                            value_51 = (value_50._fields[6].get() if value_50._addressed & (1 << 6) else value_50._fields[6])
                                            value_52 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_782_763c25e2c9(value_40, value_45, value_48, value_51)
                                            local_t2p_l9476_cf6d8fec33_52 = _roots.bind(_Cell(value_52))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_54 = _roots.keep(local_t2p_l9476_cf6d8fec33_52)
                                        value_55 = value_54
                                    local_t2p_l9477_6e60da2962_55 = _roots.bind(_Cell(value_55))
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
                                        local_t2p_l9478_f547fdc96f_56 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_58 = local_t2p_l9478_f547fdc96f_56
                                                value_59 = local_t2p_l9473_97ae6c749f_14.get()
                                                if value_59 is None:
                                                    raise PortableFault(1, None)
                                                value_60 = value_59.get()
                                                value_61 = len(value_60.cells)
                                                value_62 = int(value_61) & ((1 << 64) - 1)
                                                value_63 = float(value_62)
                                                value_64 = value_58 < value_63
                                                value_65 = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_65:
                                                break
                                            try:
                                                def value_66():
                                                    nonlocal local_t2p_l9474_99cd528d73_15, local_t2p_l9478_f547fdc96f_56
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_67 = local_t2p_l9473_97ae6c749f_14.get()
                                                            if value_67 is None:
                                                                raise PortableFault(1, None)
                                                            value_68 = value_67.get()
                                                            value_69 = local_t2p_l9478_f547fdc96f_56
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
                                                            local_t2p_l9479_be1f83c591_72 = value_72
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_74 = local_t2p_l9475_3a3a8eaff4_30.get()
                                                            _stmt_stack[-1].append(value_74)
                                                            if value_74 is None:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = _Cell(value_76)
                                                            _stmt_stack[-1].append(value_77)
                                                            value_78 = local_t2p_l9466_5980928689_0.get()
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = _Cell(value_78)
                                                            _stmt_stack[-1].append(value_79)
                                                            value_80 = local_t2p_l9467_bf97c7c8e6_1.get()
                                                            value_81 = _Cell(value_80)
                                                            _stmt_stack[-1].append(value_81)
                                                            value_82 = local_t2p_l9479_be1f83c591_72
                                                            value_83 = _Cell(value_82)
                                                            _stmt_stack[-1].append(value_83)
                                                            value_84 = local_t2p_l9477_6e60da2962_55.get()
                                                            _stmt_stack[-1].append(value_84)
                                                            value_85 = _Cell(value_84)
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_e811c4e963(state, value_77, value_79, value_81, value_83, value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            local_t2p_l9480_684a1ad1bf_86 = value_86
                                                            _roots.scopes[-1].append(local_t2p_l9480_684a1ad1bf_86)
                                                        with _roots.heap.statement_context:
                                                            value_88 = local_t2p_l9480_684a1ad1bf_86
                                                            if value_88 is None:
                                                                raise PortableFault(1, None)
                                                            value_89 = value_88.get()
                                                            _stmt_stack[-1].append(value_89)
                                                            value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                                                            value_91 = not (value_90)
                                                            if value_91:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                        try:
                                                            value_92 = local_t2p_l9480_684a1ad1bf_86
                                                            if value_92 is None:
                                                                raise PortableFault(1, None)
                                                            value_93 = value_92.get()
                                                            value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                                                            local_t2p_l9481_4aa293631b_94 = value_94
                                                            _roots.scopes[-1].append(local_t2p_l9481_4aa293631b_94)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_96 = local_t2p_l9481_4aa293631b_94
                                                            value_97 = _Cell(value_96)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = local_t2p_l9480_684a1ad1bf_86
                                                            if value_98 is None:
                                                                raise PortableFault(1, None)
                                                            value_99 = value_98.get()
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = (value_99._fields[2].get() if value_99._addressed & (1 << 2) else value_99._fields[2])
                                                            value_101 = _Cell(value_100)
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = _Cell("value")
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_97, value_101, value_102)
                                                            local_t2p_l9482_782e24c13b_103 = value_103
                                                        with _roots.heap.statement_context:
                                                            value_105 = local_t2p_l9481_4aa293631b_94
                                                            value_106 = _Cell(value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = local_t2p_l9481_4aa293631b_94
                                                            value_108 = _Cell(value_107)
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = local_t2p_l9482_782e24c13b_103
                                                            value_110 = _Cell(value_109)
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = _Cell("children")
                                                            _stmt_stack[-1].append(value_111)
                                                            value_112 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_108, value_110, value_111)
                                                            value_113 = _Cell(value_112)
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_106, value_113)
                                                            _stmt_stack[-1].append(value_114)
                                                            local_t2p_l9483_3e949f7756_114 = value_114
                                                            _roots.scopes[-1].append(local_t2p_l9483_3e949f7756_114)
                                                        try:
                                                            local_t2p_l9484_4112133a3a_115 = "unsupported"
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_117 = local_t2p_l9483_3e949f7756_114
                                                            if value_117 is None:
                                                                raise PortableFault(1, None)
                                                            value_118 = value_117.get()
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = len(value_118.cells)
                                                            value_120 = int(value_119) & ((1 << 64) - 1)
                                                            value_121 = float(value_120)
                                                            value_122 = value_121 == 1.0
                                                            if value_122:
                                                                try:
                                                                    value_123 = local_t2p_l9483_3e949f7756_114
                                                                    if value_123 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_124 = value_123.get()
                                                                    value_125 = 0.0
                                                                    if math.isnan(value_125):
                                                                        value_125 = 0
                                                                    elif math.isinf(value_125):
                                                                        value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                                                                    else:
                                                                        value_125 = int(value_125)
                                                                    value_126 = int(value_125) & ((1 << 64) - 1)
                                                                    if value_126 < 0 or value_126 >= len(value_124.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_127 = value_124.cells[value_126].get()
                                                                    local_t2p_l9485_bd986de494_127 = value_127
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_129 = local_t2p_l9481_4aa293631b_94
                                                                    value_130 = _Cell(value_129)
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = local_t2p_l9485_bd986de494_127
                                                                    value_132 = _Cell(value_131)
                                                                    _stmt_stack[-1].append(value_132)
                                                                    value_133 = _Cell("type")
                                                                    _stmt_stack[-1].append(value_133)
                                                                    value_134 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_130, value_132, value_133)
                                                                    local_t2p_l9486_20bc6db1d7_134 = value_134
                                                                with _roots.heap.statement_context:
                                                                    value_136 = local_t2p_l9486_20bc6db1d7_134
                                                                    value_137 = value_136 == "Identifier"
                                                                    if value_137:
                                                                        with _roots.heap.statement_context:
                                                                            value_138 = local_t2p_l9481_4aa293631b_94
                                                                            value_139 = _Cell(value_138)
                                                                            _stmt_stack[-1].append(value_139)
                                                                            value_140 = local_t2p_l9485_bd986de494_127
                                                                            value_141 = _Cell(value_140)
                                                                            _stmt_stack[-1].append(value_141)
                                                                            value_142 = _Cell("name")
                                                                            _stmt_stack[-1].append(value_142)
                                                                            value_143 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_139, value_141, value_142)
                                                                            local_t2p_l9484_4112133a3a_115 = value_143
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_144 = local_t2p_l9486_20bc6db1d7_134
                                                                    value_145 = value_144 == "Number"
                                                                    if value_145:
                                                                        with _roots.heap.statement_context:
                                                                            value_146 = local_t2p_l9481_4aa293631b_94
                                                                            value_147 = _Cell(value_146)
                                                                            _stmt_stack[-1].append(value_147)
                                                                            value_148 = local_t2p_l9485_bd986de494_127
                                                                            value_149 = _Cell(value_148)
                                                                            _stmt_stack[-1].append(value_149)
                                                                            value_150 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_150)
                                                                            value_151 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_147, value_149, value_150)
                                                                            local_t2p_l9484_4112133a3a_115 = value_151
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_152 = local_t2p_l9486_20bc6db1d7_134
                                                                    value_153 = value_152 == "Percentage"
                                                                    if value_153:
                                                                        with _roots.heap.statement_context:
                                                                            value_154 = local_t2p_l9481_4aa293631b_94
                                                                            value_155 = _Cell(value_154)
                                                                            _stmt_stack[-1].append(value_155)
                                                                            value_156 = local_t2p_l9485_bd986de494_127
                                                                            value_157 = _Cell(value_156)
                                                                            _stmt_stack[-1].append(value_157)
                                                                            value_158 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_158)
                                                                            value_159 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_155, value_157, value_158)
                                                                            value_160 = value_159 + "%"
                                                                            local_t2p_l9484_4112133a3a_115 = value_160
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_161 = local_t2p_l9486_20bc6db1d7_134
                                                                    value_162 = value_161 == "Dimension"
                                                                    if value_162:
                                                                        with _roots.heap.statement_context:
                                                                            value_163 = local_t2p_l9481_4aa293631b_94
                                                                            value_164 = _Cell(value_163)
                                                                            _stmt_stack[-1].append(value_164)
                                                                            value_165 = local_t2p_l9485_bd986de494_127
                                                                            value_166 = _Cell(value_165)
                                                                            _stmt_stack[-1].append(value_166)
                                                                            value_167 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_167)
                                                                            value_168 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_164, value_166, value_167)
                                                                            value_169 = local_t2p_l9481_4aa293631b_94
                                                                            value_170 = _Cell(value_169)
                                                                            _stmt_stack[-1].append(value_170)
                                                                            value_171 = local_t2p_l9485_bd986de494_127
                                                                            value_172 = _Cell(value_171)
                                                                            _stmt_stack[-1].append(value_172)
                                                                            value_173 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_173)
                                                                            value_174 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_170, value_172, value_173)
                                                                            value_175 = value_168 + value_174
                                                                            local_t2p_l9484_4112133a3a_115 = value_175
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        try:
                                                            value_176 = local_t2p_l9480_684a1ad1bf_86
                                                            if value_176 is None:
                                                                raise PortableFault(1, None)
                                                            value_177 = value_176.get()
                                                            value_178 = (value_177._fields[3].get() if value_177._addressed & (1 << 3) else value_177._fields[3])
                                                            local_t2p_l9487_9fafe1403a_178 = value_178
                                                            _roots.scopes[-1].append(local_t2p_l9487_9fafe1403a_178)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_180 = local_t2p_l9471_8955404d3c_8.get()
                                                            _stmt_stack[-1].append(value_180)
                                                            if value_180 is None:
                                                                raise PortableFault(1, None)
                                                            value_181 = value_180.get()
                                                            _stmt_stack[-1].append(value_181)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_182 = local_t2p_l9487_9fafe1403a_178
                                                                    if value_182 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_183 = value_182.get()
                                                                    _stmt_stack[-1].append(value_183)
                                                                    value_184 = (value_183._fields[0].get() if value_183._addressed & (1 << 0) else value_183._fields[0])
                                                                    value_185 = value_184 * 1048576.0
                                                                    value_186 = local_t2p_l9487_9fafe1403a_178
                                                                    if value_186 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_187 = value_186.get()
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = (value_187._fields[1].get() if value_187._addressed & (1 << 1) else value_187._fields[1])
                                                                    value_189 = value_188 * 1024.0
                                                                    value_190 = value_185 + value_189
                                                                    value_191 = local_t2p_l9487_9fafe1403a_178
                                                                    if value_191 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_192 = value_191.get()
                                                                    _stmt_stack[-1].append(value_192)
                                                                    value_193 = (value_192._fields[2].get() if value_192._addressed & (1 << 2) else value_192._fields[2])
                                                                    value_194 = value_190 + value_193
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_195 = local_t2p_l9479_be1f83c591_72
                                                                                    value_196 = local_t2p_l9484_4112133a3a_115
                                                                                    value_197 = local_t2p_l9480_684a1ad1bf_86
                                                                                    if value_197 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_198 = value_197.get()
                                                                                    value_199 = (value_198._fields[4].get() if value_198._addressed & (1 << 4) else value_198._fields[4])
                                                                                    value_200 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Declaration_1647_ecb98acd84(value_195, value_196, value_199)
                                                                                    local_t2p_l9488_7449c829d1_200 = _roots.bind(_Cell(value_200))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_202 = _roots.keep(local_t2p_l9488_7449c829d1_200)
                                                                                value_203 = value_202
                                                                            value_204 = _Cell(value_203)
                                                                            _stmt_stack[-1].append(value_204)
                                                                            value_205 = _roots.keep(_Vector([value_204], 1))
                                                                            local_t2p_l9489_68336e8d16_205 = _roots.bind(_Cell(value_205))
                                                                        value_207 = _roots.keep(local_t2p_l9489_68336e8d16_205)
                                                                        value_208 = value_207
                                                                    value_209 = _roots.keep(unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", value_194, value_208))
                                                                    local_t2p_l9490_f598c64e5e_209 = _roots.bind(_Cell(value_209))
                                                                value_211 = _roots.keep(local_t2p_l9490_f598c64e5e_209)
                                                                value_212 = value_211
                                                            value_213 = value_181.capacity
                                                            try:
                                                                value_181.cells.append(_Cell(value_212))
                                                                value_214 = len(value_181.cells)
                                                                value_181.capacity = value_213 if value_214 <= value_213 else max(value_214, max(1, value_213 * 2))
                                                                if value_181.capacity != value_213:
                                                                    value_181.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                value_66()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_215():
                                                    nonlocal local_t2p_l9474_99cd528d73_15, local_t2p_l9478_f547fdc96f_56
                                                    try:
                                                        value_216 = local_t2p_l9478_f547fdc96f_56
                                                        value_217 = value_216 + 1.0
                                                        local_t2p_l9478_f547fdc96f_56 = value_217
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_215()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_218 = local_t2p_l9474_99cd528d73_15
                                value_219 = value_218 + 1.0
                                local_t2p_l9474_99cd528d73_15 = value_219
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_220 = local_t2p_l9466_5980928689_0.get()
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = local_t2p_l9467_bf97c7c8e6_1.get()
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = local_t2p_l9468_c1b6093ec3_2.get()
                _stmt_stack[-1].append(value_224)
                if value_224 is None:
                    raise PortableFault(1, None)
                value_225 = value_224.get()
                _stmt_stack[-1].append(value_225)
                value_226 = len(value_225.cells)
                value_227 = int(value_226) & ((1 << 64) - 1)
                value_228 = float(value_227)
                value_229 = value_228 > 0.0
                value_230 = value_229
                if value_229:
                    value_231 = local_t2p_l9468_c1b6093ec3_2.get()
                    _stmt_stack[-1].append(value_231)
                    if value_231 is None:
                        raise PortableFault(1, None)
                    value_232 = value_231.get()
                    _stmt_stack[-1].append(value_232)
                    value_233 = 0.0
                    if math.isnan(value_233):
                        value_233 = 0
                    elif math.isinf(value_233):
                        value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
                    else:
                        value_233 = int(value_233)
                    value_234 = int(value_233) & ((1 << 64) - 1)
                    if value_234 < 0 or value_234 >= len(value_232.cells):
                        raise PortableFault(1, None)
                    value_235 = value_232.cells[value_234].get()
                    _stmt_stack[-1].append(value_235)
                    if value_235 is None:
                        raise PortableFault(1, None)
                    value_236 = value_235.get()
                    _stmt_stack[-1].append(value_236)
                    value_237 = (value_236._fields[2].get() if value_236._addressed & (1 << 2) else value_236._fields[2])
                    _stmt_stack[-1].append(value_237)
                    if value_237 is None:
                        raise PortableFault(1, None)
                    value_238 = value_237.get()
                    _stmt_stack[-1].append(value_238)
                    value_239 = (value_238._fields[0].get() if value_238._addressed & (1 << 0) else value_238._fields[0])
                    value_230 = value_239
                value_240 = _Cell(value_230)
                _stmt_stack[-1].append(value_240)
                value_241 = local_t2p_l9471_8955404d3c_8.get()
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478(state, value_221, value_223, value_240, value_242)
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
                value_244 = local_t2p_l9471_8955404d3c_8.get()
                _roots.operands[0].append(value_244)
                return value_244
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

_linked_fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a = False
def fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a(state, local_t2p_l9491_0ed53447c8_0, local_t2p_l9492_c4d876bf40_1, local_t2p_l9493_d4c943b999_2) -> float:
    "Generated function: fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a"
    global _linked_fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_style_ts_blockLength_4111_b08318052a = True
    with state._heap.frame(state, (local_t2p_l9491_0ed53447c8_0, local_t2p_l9492_c4d876bf40_1, local_t2p_l9493_d4c943b999_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9491_0ed53447c8_0.get()
                value_5 = value_4 == ""
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l9491_0ed53447c8_0.get()
                    value_8 = value_7 == "auto"
                    value_6 = value_8
                if value_6:
                    try:
                        value_9 = local_t2p_l9493_d4c943b999_2.get()
                        return value_9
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
                value_10 = local_t2p_l9491_0ed53447c8_0.get()
                value_11 = value_10 == "0"
                if value_11:
                    try:
                        return 0.0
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
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l9491_0ed53447c8_0.get()
                        value_13 = value_12.encode('utf-16-le')
                        def value_14(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_15 = value_14(value_13)
                        local_t2p_l9494_7a18936468_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l9494_7a18936468_15)
                    value_18 = value_17
                local_t2p_l9495_f1fcbf1995_18 = value_18
                _roots.scopes[-1].append(local_t2p_l9495_f1fcbf1995_18)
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
                value_20 = local_t2p_l9495_f1fcbf1995_18
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                local_t2p_l9496_7180a42c8d_24 = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_26 = -(1.0)
                local_t2p_l9497_d57e66ce00_26 = value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9498_1d2679b2d0_27 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l9496_7180a42c8d_24
                value_30 = value_29 > 1.0
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l9495_f1fcbf1995_18
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l9496_7180a42c8d_24
                    value_35 = value_34 - 1.0
                    value_36 = value_35
                    if math.isnan(value_36):
                        value_36 = 0
                    elif math.isinf(value_36):
                        value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                    else:
                        value_36 = int(value_36)
                    value_37 = int(value_36) & ((1 << 64) - 1)
                    if value_37 < 0 or value_37 >= len(value_33.cells):
                        raise PortableFault(1, None)
                    value_38 = value_33.cells[value_37].get()
                    value_39 = value_38 == 37.0
                    value_31 = value_39
                if value_31:
                    try:
                        value_40 = local_t2p_l9492_c4d876bf40_1.get()
                        local_t2p_l9497_d57e66ce00_26 = value_40
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l9498_1d2679b2d0_27 = 1.0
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
                value_41 = local_t2p_l9496_7180a42c8d_24
                value_42 = value_41 > 2.0
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l9495_f1fcbf1995_18
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l9496_7180a42c8d_24
                    value_47 = value_46 - 2.0
                    value_48 = value_47
                    if math.isnan(value_48):
                        value_48 = 0
                    elif math.isinf(value_48):
                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                    else:
                        value_48 = int(value_48)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    if value_49 < 0 or value_49 >= len(value_45.cells):
                        raise PortableFault(1, None)
                    value_50 = value_45.cells[value_49].get()
                    value_51 = value_50 == 112.0
                    value_43 = value_51
                value_52 = value_43
                if value_43:
                    value_53 = local_t2p_l9495_f1fcbf1995_18
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l9496_7180a42c8d_24
                    value_56 = value_55 - 1.0
                    value_57 = value_56
                    if math.isnan(value_57):
                        value_57 = 0
                    elif math.isinf(value_57):
                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                    else:
                        value_57 = int(value_57)
                    value_58 = int(value_57) & ((1 << 64) - 1)
                    if value_58 < 0 or value_58 >= len(value_54.cells):
                        raise PortableFault(1, None)
                    value_59 = value_54.cells[value_58].get()
                    value_60 = value_59 == 120.0
                    value_52 = value_60
                if value_52:
                    try:
                        local_t2p_l9497_d57e66ce00_26 = 1.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l9498_1d2679b2d0_27 = 2.0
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
                value_61 = local_t2p_l9497_d57e66ce00_26
                value_62 = value_61 < 0.0
                if value_62:
                    try:
                        value_63 = -(1.0)
                        return value_63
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
                value_64 = local_t2p_l9495_f1fcbf1995_18
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = 0.0
                if math.isnan(value_66):
                    value_66 = 0
                elif math.isinf(value_66):
                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                else:
                    value_66 = int(value_66)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = local_t2p_l9496_7180a42c8d_24
                value_69 = local_t2p_l9498_1d2679b2d0_27
                value_70 = value_68 - value_69
                value_71 = value_70
                if math.isnan(value_71):
                    value_71 = 0
                elif math.isinf(value_71):
                    value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                else:
                    value_71 = int(value_71)
                value_72 = int(value_71) & ((1 << 64) - 1)
                if value_67 < 0 or value_72 < value_67 or value_72 > len(value_65.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_73 = _roots.keep(bytearray())
                for value_74 in range(value_67, value_72):
                    value_75 = _roots.keep(value_65.cells[value_74].get())
                    if not (0 <= value_75 <= 65535) or int(value_75) != value_75:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_76 = int(value_75)
                    value_73.append(value_76 & 255)
                    value_73.append(value_76 >> 8)
                try:
                    value_77 = value_73.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_80)
                local_t2p_l9499_50919b359f_81 = value_81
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
                value_83 = local_t2p_l9499_50919b359f_81
                value_84 = value_83 >= 0.0
                if value_84:
                    value_86 = local_t2p_l9499_50919b359f_81
                    value_87 = local_t2p_l9497_d57e66ce00_26
                    value_88 = value_86 * value_87
                    value_89 = local_t2p_l9498_1d2679b2d0_27
                    value_90 = value_89 == 1.0
                    if value_90:
                        value_91 = 100.0
                    else:
                        value_91 = 1.0
                    if value_91 == 0.0:
                        value_92 = float('nan') if value_88 == 0.0 or math.isnan(value_88) else math.copysign(float('inf'), value_88 * math.copysign(1.0, value_91))
                    else:
                        value_92 = value_88 / value_91
                    value_85 = value_92
                else:
                    value_93 = -(1.0)
                    value_85 = value_93
                return value_85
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790(state, local_t2p_l9595_3148ec6ae1_0, local_t2p_l9596_7d4a3d94f6_1, local_t2p_l9597_8381708be0_2):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790, unit_6246d272c105, unit_9d7bd3f8a7be, unit_c5fed1039dd5, unit_f3e69b8f1871, unit_f6a110660695
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_d as unit_f6a110660695
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_ef73529790 = True
    with state._heap.frame(state, (local_t2p_l9595_3148ec6ae1_0, local_t2p_l9596_7d4a3d94f6_1, local_t2p_l9597_8381708be0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9595_3148ec6ae1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l9596_7d4a3d94f6_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l9598_5a532278e5_8 = _roots.bind(_Cell(value_8))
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
                value_10 = local_t2p_l9597_8381708be0_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                value_12 = value_11 == 4
                if value_12:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l9599_799eee246b_12 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_14 = local_t2p_l9599_799eee246b_12
                                    value_15 = local_t2p_l9598_5a532278e5_8.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = len(value_16.cells)
                                    value_18 = int(value_17) & ((1 << 64) - 1)
                                    value_19 = float(value_18)
                                    value_20 = value_14 < value_19
                                    value_21 = value_20
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_21:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        def value_22():
                                            nonlocal local_t2p_l9599_799eee246b_12
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_23 = local_t2p_l9599_799eee246b_12
                                                    local_t2p_l9600_1cfa07d651_23 = value_23
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_25 = local_t2p_l9600_1cfa07d651_23
                                                value_26 = value_25 == 0.0
                                                if value_26:
                                                    value_27 = "0"
                                                else:
                                                    value_28 = local_t2p_l9600_1cfa07d651_23
                                                    value_29 = _roots.keep(_t2p_float_text(value_28, 64, "Decimal"))
                                                    value_27 = value_29
                                                value_30 = _roots.keep(value_27)
                                            return value_30
                                        value_31 = _roots.keep(value_22())
                                        value_32 = "" + value_31
                                        value_33 = local_t2p_l9597_8381708be0_2.get()
                                        _stmt_stack[-1].append(value_33)
                                        if value_33.tag != 4:
                                            raise PortableFault(1, None)
                                        value_34 = value_33._read(0)
                                        value_35 = value_32 == value_34
                                        if value_35:
                                            def value_36():
                                                nonlocal local_t2p_l9599_799eee246b_12
                                                with _roots.heap.statement_context:
                                                    value_37 = local_t2p_l9598_5a532278e5_8.get()
                                                    _stmt_stack[-1].append(value_37)
                                                    if value_37 is None:
                                                        raise PortableFault(1, None)
                                                    value_38 = value_37.get()
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = local_t2p_l9599_799eee246b_12
                                                    value_40 = value_39
                                                    if math.isnan(value_40):
                                                        value_40 = 0
                                                    elif math.isinf(value_40):
                                                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                                    else:
                                                        value_40 = int(value_40)
                                                    value_41 = int(value_40) & ((1 << 64) - 1)
                                                    if value_41 < 0 or value_41 >= len(value_38.cells):
                                                        raise PortableFault(1, None)
                                                    value_42 = value_38.cells[value_41].get()
                                                    _stmt_stack[-1].append(value_42)
                                                    if value_42 is None:
                                                        raise PortableFault(1, None)
                                                    value_43 = value_42.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    _roots.operands[0].append(value_46)
                                                    return (value_46,)
                                            _forwarded = value_36()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_47 = local_t2p_l9599_799eee246b_12
                                        value_48 = value_47 + 1.0
                                        local_t2p_l9599_799eee246b_12 = value_48
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_49 = local_t2p_l9597_8381708be0_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _storage._read_tag_722c8d56560652(value_49, _roots.operands[-1])
                value_51 = value_50 == 4
                if value_51:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l9601_b807146459_51 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_53 = local_t2p_l9601_b807146459_51
                                    value_54 = local_t2p_l9595_3148ec6ae1_0.get()
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    value_58 = len(value_57.cells)
                                    value_59 = int(value_58) & ((1 << 64) - 1)
                                    value_60 = float(value_59)
                                    value_61 = value_53 < value_60
                                    value_62 = value_61
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_62:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_63 = local_t2p_l9595_3148ec6ae1_0.get()
                                        _stmt_stack[-1].append(value_63)
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
                                        _stmt_stack[-1].append(value_65)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_66 = value_65.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = local_t2p_l9601_b807146459_51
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
                                        value_71 = local_t2p_l9597_8381708be0_2.get()
                                        _stmt_stack[-1].append(value_71)
                                        if value_71.tag != 4:
                                            raise PortableFault(1, None)
                                        value_72 = value_71._read(0)
                                        value_73 = value_70 == value_72
                                        if value_73:
                                            def value_74():
                                                nonlocal local_t2p_l9601_b807146459_51
                                                with _roots.heap.statement_context:
                                                    value_75 = local_t2p_l9598_5a532278e5_8.get()
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = local_t2p_l9597_8381708be0_2.get()
                                                    _stmt_stack[-1].append(value_77)
                                                    if value_77.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_78 = value_77._read(0)
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_cssName_11753____a87eb0678c(state, value_79)
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = unit_f6a110660695.fn_t2p_rt_browser_style_ts_namedValue_10027_253a800ef9(state, value_76, value_81)
                                                    value_83 = _Cell(value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_83)
                                                    _stmt_stack[-1].append(value_84)
                                                    _roots.operands[0].append(value_84)
                                                    return (value_84,)
                                            _forwarded = value_74()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_85 = local_t2p_l9601_b807146459_51
                                        value_86 = value_85 + 1.0
                                        local_t2p_l9601_b807146459_51 = value_86
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_87)
                _roots.operands[0].append(value_87)
                return value_87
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6(state, local_t2p_l9810_a544ece10c_0, local_t2p_l9811_72303f29ef_1, local_t2p_l9812_3cb0d00195_2) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6, unit_98bdfc8f3ce0, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6 = True
    with state._heap.frame(state, (local_t2p_l9810_a544ece10c_0, local_t2p_l9811_72303f29ef_1, local_t2p_l9812_3cb0d00195_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l9813_a543bc2a9c_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l9813_a543bc2a9c_4)
                    value_7 = value_6
                local_t2p_l9814_b55307d0d5_7 = value_7
                _roots.scopes[-1].append(local_t2p_l9814_b55307d0d5_7)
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
                    local_t2p_l9815_d0d9ffd0ac_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l9815_d0d9ffd0ac_8
                            value_11 = local_t2p_l9811_72303f29ef_1.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_10 < value_15
                            value_17 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_17:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l9814_b55307d0d5_7
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l9811_72303f29ef_1.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l9815_d0d9ffd0ac_8
                                value_23 = value_22
                                if math.isnan(value_23):
                                    value_23 = 0
                                elif math.isinf(value_23):
                                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                else:
                                    value_23 = int(value_23)
                                value_24 = int(value_23) & ((1 << 64) - 1)
                                if value_24 < 0 or value_24 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_25 = value_21.cells[value_24].get()
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43(state, value_26)
                                value_28 = value_19.capacity
                                try:
                                    value_19.cells.append(_Cell(value_27))
                                    value_29 = len(value_19.cells)
                                    value_19.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                                    if value_19.capacity != value_28:
                                        value_19.owner = object()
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
                                value_30 = local_t2p_l9815_d0d9ffd0ac_8
                                value_31 = value_30 + 1.0
                                local_t2p_l9815_d0d9ffd0ac_8 = value_31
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
                value_32 = local_t2p_l9810_a544ece10c_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l9811_72303f29ef_1.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l9814_b55307d0d5_7
                        value_36 = local_t2p_l9812_3cb0d00195_2.get()
                        with _roots.heap.scope_context:
                            try:
                                value_37 = _Vector([], 0)
                                local_t2p_l9816_a8b48cd50d_37 = _roots.bind(_Cell(value_37))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_39 = _roots.keep(local_t2p_l9816_a8b48cd50d_37)
                            value_40 = value_39
                        value_41 = _roots.keep(unit_b1718dedae56.Type_t2p_rt_browser_style_ts_LiveRule_46168___7649426a62(value_34, value_35, value_36, False, value_40))
                        local_t2p_l9817_b0f1493fd9_41 = _roots.bind(_Cell(value_41))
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
                    value_43 = _roots.keep(local_t2p_l9817_b0f1493fd9_41)
                    value_44 = value_43
                value_45 = value_33.capacity
                try:
                    value_33.cells.append(_Cell(value_44))
                    value_46 = len(value_33.cells)
                    value_33.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
                    if value_33.capacity != value_45:
                        value_33.owner = object()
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
            return None
        except _Return as returned:
            return returned.value
