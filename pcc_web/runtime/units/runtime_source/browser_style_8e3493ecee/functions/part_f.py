# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_placement_2524___03cd137729 = False
def fn_t2p_rt_browser_style_ts_placement_2524___03cd137729(state, local_t2p_l9093_905030b0e9_0, local_t2p_l9094_0b6ee00181_1, local_t2p_l9095_9b13dc759f_2) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_placement_2524___03cd137729"
    global _linked_fn_t2p_rt_browser_style_ts_placement_2524___03cd137729, unit_1b75432f32d2
    if not _linked_fn_t2p_rt_browser_style_ts_placement_2524___03cd137729:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        _linked_fn_t2p_rt_browser_style_ts_placement_2524___03cd137729 = True
    with state._heap.frame(state, (local_t2p_l9093_905030b0e9_0, local_t2p_l9094_0b6ee00181_1, local_t2p_l9095_9b13dc759f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9094_0b6ee00181_1.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l9096_83e4ba2f26_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = _Vector([], 0)
                        local_t2p_l9097_33055544ff_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l9097_33055544ff_8)
                    value_11 = value_10
                local_t2p_l9098_a1be7ea301_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l9099_00278250c4_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l9099_00278250c4_12
                            value_15 = local_t2p_l9096_83e4ba2f26_6.get()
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
                                try:
                                    local_t2p_l9100_b646fbb3ca_21 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_23 = local_t2p_l9100_b646fbb3ca_21
                                            value_24 = local_t2p_l9093_905030b0e9_0.get()
                                            if value_24 is None:
                                                raise PortableFault(1, None)
                                            value_25 = value_24.get()
                                            value_26 = len(value_25.cells)
                                            value_27 = int(value_26) & ((1 << 64) - 1)
                                            value_28 = float(value_27)
                                            value_29 = value_23 < value_28
                                            value_30 = value_29
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_30:
                                            break
                                        try:
                                            def value_31():
                                                nonlocal local_t2p_l9099_00278250c4_12, local_t2p_l9100_b646fbb3ca_21
                                                with _roots.heap.statement_context:
                                                    value_32 = local_t2p_l9093_905030b0e9_0.get()
                                                    _stmt_stack[-1].append(value_32)
                                                    if value_32 is None:
                                                        raise PortableFault(1, None)
                                                    value_33 = value_32.get()
                                                    _stmt_stack[-1].append(value_33)
                                                    value_34 = local_t2p_l9100_b646fbb3ca_21
                                                    value_35 = value_34
                                                    if math.isnan(value_35):
                                                        value_35 = 0
                                                    elif math.isinf(value_35):
                                                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                                    else:
                                                        value_35 = int(value_35)
                                                    value_36 = int(value_35) & ((1 << 64) - 1)
                                                    if value_36 < 0 or value_36 >= len(value_33.cells):
                                                        raise PortableFault(1, None)
                                                    value_37 = value_33.cells[value_36].get()
                                                    _stmt_stack[-1].append(value_37)
                                                    if value_37 is None:
                                                        raise PortableFault(1, None)
                                                    value_38 = value_37.get()
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                                    value_40 = local_t2p_l9096_83e4ba2f26_6.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    if value_40 is None:
                                                        raise PortableFault(1, None)
                                                    value_41 = value_40.get()
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = local_t2p_l9099_00278250c4_12
                                                    value_43 = value_42
                                                    if math.isnan(value_43):
                                                        value_43 = 0
                                                    elif math.isinf(value_43):
                                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                                    else:
                                                        value_43 = int(value_43)
                                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                                    if value_44 < 0 or value_44 >= len(value_41.cells):
                                                        raise PortableFault(1, None)
                                                    value_45 = value_41.cells[value_44].get()
                                                    value_46 = value_39 == value_45
                                                    value_47 = value_46
                                                    if value_46:
                                                        value_48 = local_t2p_l9093_905030b0e9_0.get()
                                                        _stmt_stack[-1].append(value_48)
                                                        if value_48 is None:
                                                            raise PortableFault(1, None)
                                                        value_49 = value_48.get()
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = local_t2p_l9100_b646fbb3ca_21
                                                        value_51 = value_50
                                                        if math.isnan(value_51):
                                                            value_51 = 0
                                                        elif math.isinf(value_51):
                                                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                                        else:
                                                            value_51 = int(value_51)
                                                        value_52 = int(value_51) & ((1 << 64) - 1)
                                                        if value_52 < 0 or value_52 >= len(value_49.cells):
                                                            raise PortableFault(1, None)
                                                        value_53 = value_49.cells[value_52].get()
                                                        _stmt_stack[-1].append(value_53)
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                                                        value_56 = local_t2p_l9095_9b13dc759f_2.get()
                                                        value_57 = value_55 == value_56
                                                        value_47 = value_57
                                                    if value_47:
                                                        with _roots.heap.statement_context:
                                                            value_58 = local_t2p_l9098_a1be7ea301_11.get()
                                                            _stmt_stack[-1].append(value_58)
                                                            if value_58 is None:
                                                                raise PortableFault(1, None)
                                                            value_59 = value_58.get()
                                                            _stmt_stack[-1].append(value_59)
                                                            value_60 = local_t2p_l9093_905030b0e9_0.get()
                                                            _stmt_stack[-1].append(value_60)
                                                            if value_60 is None:
                                                                raise PortableFault(1, None)
                                                            value_61 = value_60.get()
                                                            _stmt_stack[-1].append(value_61)
                                                            value_62 = local_t2p_l9100_b646fbb3ca_21
                                                            value_63 = value_62
                                                            if math.isnan(value_63):
                                                                value_63 = 0
                                                            elif math.isinf(value_63):
                                                                value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                                            else:
                                                                value_63 = int(value_63)
                                                            value_64 = int(value_63) & ((1 << 64) - 1)
                                                            if value_64 < 0 or value_64 >= len(value_61.cells):
                                                                raise PortableFault(1, None)
                                                            value_65 = value_61.cells[value_64].get()
                                                            _stmt_stack[-1].append(value_65)
                                                            if value_65 is None:
                                                                raise PortableFault(1, None)
                                                            value_66 = value_65.get()
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                                                            value_68 = value_59.capacity
                                                            try:
                                                                value_59.cells.append(_Cell(value_67))
                                                                value_69 = len(value_59.cells)
                                                                value_59.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                                                                if value_59.capacity != value_68:
                                                                    value_59.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        pass
                                            value_31()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_70():
                                                nonlocal local_t2p_l9099_00278250c4_12, local_t2p_l9100_b646fbb3ca_21
                                                try:
                                                    value_71 = local_t2p_l9100_b646fbb3ca_21
                                                    value_72 = value_71 + 1.0
                                                    local_t2p_l9100_b646fbb3ca_21 = value_72
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_70()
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
                                value_73 = local_t2p_l9099_00278250c4_12
                                value_74 = value_73 + 1.0
                                local_t2p_l9099_00278250c4_12 = value_74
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
                value_75 = local_t2p_l9098_a1be7ea301_11.get()
                _stmt_stack[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = len(value_76.cells)
                value_78 = int(value_77) & ((1 << 64) - 1)
                value_79 = float(value_78)
                value_80 = local_t2p_l9096_83e4ba2f26_6.get()
                _stmt_stack[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = len(value_81.cells)
                value_83 = int(value_82) & ((1 << 64) - 1)
                value_84 = float(value_83)
                value_85 = value_79 != value_84
                if value_85:
                    try:
                        return ""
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
                value_86 = local_t2p_l9098_a1be7ea301_11.get()
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86.get()
                value_88 = len(value_87.cells)
                value_89 = int(value_88) & ((1 << 64) - 1)
                value_90 = float(value_89)
                local_t2p_l9101_943a69f000_90 = value_90
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_92 = local_t2p_l9101_943a69f000_90
                        value_93 = value_92 > 1.0
                        value_94 = value_93
                        if value_93:
                            value_95 = local_t2p_l9098_a1be7ea301_11.get()
                            if value_95 is None:
                                raise PortableFault(1, None)
                            value_96 = value_95.get()
                            value_97 = local_t2p_l9101_943a69f000_90
                            value_98 = value_97 - 1.0
                            value_99 = value_98
                            if math.isnan(value_99):
                                value_99 = 0
                            elif math.isinf(value_99):
                                value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                            else:
                                value_99 = int(value_99)
                            value_100 = int(value_99) & ((1 << 64) - 1)
                            if value_100 < 0 or value_100 >= len(value_96.cells):
                                raise PortableFault(1, None)
                            value_101 = value_96.cells[value_100].get()
                            value_102 = value_101 == "auto"
                            value_94 = value_102
                        value_103 = value_94
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_103:
                        break
                    try:
                        try:
                            value_104 = local_t2p_l9101_943a69f000_90
                            value_105 = value_104 - 1.0
                            local_t2p_l9101_943a69f000_90 = value_105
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
            try:
                value_106 = local_t2p_l9098_a1be7ea301_11.get()
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106.get()
                value_108 = 0.0
                if math.isnan(value_108):
                    value_108 = 0
                elif math.isinf(value_108):
                    value_108 = ((1 << 64) - 1) if value_108 > 0 else 0
                else:
                    value_108 = int(value_108)
                value_109 = int(value_108) & ((1 << 64) - 1)
                if value_109 < 0 or value_109 >= len(value_107.cells):
                    raise PortableFault(1, None)
                value_110 = value_107.cells[value_109].get()
                local_t2p_l9102_0890a41184_110 = value_110
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9103_122851c6bd_111 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_113 = local_t2p_l9103_122851c6bd_111
                            value_114 = local_t2p_l9101_943a69f000_90
                            value_115 = value_113 < value_114
                            value_116 = value_115
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_116:
                            break
                        try:
                            try:
                                value_117 = local_t2p_l9102_0890a41184_110
                                value_118 = local_t2p_l9098_a1be7ea301_11.get()
                                if value_118 is None:
                                    raise PortableFault(1, None)
                                value_119 = value_118.get()
                                value_120 = local_t2p_l9103_122851c6bd_111
                                value_121 = value_120
                                if math.isnan(value_121):
                                    value_121 = 0
                                elif math.isinf(value_121):
                                    value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                                else:
                                    value_121 = int(value_121)
                                value_122 = int(value_121) & ((1 << 64) - 1)
                                if value_122 < 0 or value_122 >= len(value_119.cells):
                                    raise PortableFault(1, None)
                                value_123 = value_119.cells[value_122].get()
                                value_124 = " / " + value_123
                                value_125 = value_117 + value_124
                                local_t2p_l9102_0890a41184_110 = value_125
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
                                value_126 = local_t2p_l9103_122851c6bd_111
                                value_127 = value_126 + 1.0
                                local_t2p_l9103_122851c6bd_111 = value_127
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
                value_128 = local_t2p_l9102_0890a41184_110
                return value_128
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

_linked_fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b = False
def fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b(state, local_t2p_l9104_96c1219560_0) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b"
    global _linked_fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b, unit_98bdfc8f3ce0
    if not _linked_fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        _linked_fn_t2p_rt_browser_style_ts_serialize_3013___cce28b946b = True
    with state._heap.frame(state, (local_t2p_l9104_96c1219560_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l9105_d39133d05d_1 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9106_6c3e68c85e_2 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9107_5b205ac13b_3 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9108_50412187c8_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_6 = local_t2p_l9108_50412187c8_4
                            value_7 = local_t2p_l9104_96c1219560_0.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 < value_11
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
                                    value_14 = local_t2p_l9104_96c1219560_0.get()
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = local_t2p_l9108_50412187c8_4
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
                                    local_t2p_l9109_a253bf6ab7_19 = _roots.bind(_Cell(value_19))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_21 = local_t2p_l9109_a253bf6ab7_19.get()
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                    local_t2p_l9110_8612205144_23 = value_23
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_25 = local_t2p_l9109_a253bf6ab7_19.get()
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                                    local_t2p_l9111_f554ad0202_27 = value_27
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_29 = local_t2p_l9110_8612205144_23
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b(state, value_30)
                                    if value_31:
                                        def value_32():
                                            nonlocal local_t2p_l9105_d39133d05d_1, local_t2p_l9106_6c3e68c85e_2, local_t2p_l9107_5b205ac13b_3, local_t2p_l9108_50412187c8_4, local_t2p_l9110_8612205144_23, local_t2p_l9111_f554ad0202_27
                                            try:
                                                value_33 = local_t2p_l9110_8612205144_23
                                                value_34 = value_33 == "grid-column-start"
                                                value_35 = value_34
                                                if not value_34:
                                                    value_36 = local_t2p_l9110_8612205144_23
                                                    value_37 = value_36 == "grid-column-end"
                                                    value_35 = value_37
                                                local_t2p_l9112_69e15aa25a_37 = value_35
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_39 = local_t2p_l9112_69e15aa25a_37
                                                if value_39:
                                                    value_41 = local_t2p_l9106_6c3e68c85e_2
                                                    value_40 = value_41
                                                else:
                                                    value_42 = local_t2p_l9107_5b205ac13b_3
                                                    value_40 = value_42
                                                if value_40:
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_43 = local_t2p_l9104_96c1219560_0.get()
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = _Cell(value_43)
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = _Cell("grid-area")
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = local_t2p_l9109_a253bf6ab7_19.get()
                                                _stmt_stack[-1].append(value_46)
                                                if value_46 is None:
                                                    raise PortableFault(1, None)
                                                value_47 = value_46.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                                value_49 = _Cell(value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = fn_t2p_rt_browser_style_ts_placement_2524___03cd137729(state, value_44, value_45, value_49)
                                                local_t2p_l9113_a17bb0009b_50 = value_50
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_52 = local_t2p_l9113_a17bb0009b_50
                                                value_53 = value_52 != ""
                                                if value_53:
                                                    try:
                                                        local_t2p_l9110_8612205144_23 = "grid-area"
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_54 = local_t2p_l9113_a17bb0009b_50
                                                        local_t2p_l9111_f554ad0202_27 = value_54
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l9106_6c3e68c85e_2 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l9107_5b205ac13b_3 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_55 = local_t2p_l9112_69e15aa25a_37
                                                        if value_55:
                                                            value_56 = "grid-column"
                                                        else:
                                                            value_56 = "grid-row"
                                                        local_t2p_l9114_03291ea5b4_56 = value_56
                                                    with _roots.heap.statement_context:
                                                        value_58 = local_t2p_l9104_96c1219560_0.get()
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = local_t2p_l9114_03291ea5b4_56
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = local_t2p_l9109_a253bf6ab7_19.get()
                                                        _stmt_stack[-1].append(value_62)
                                                        if value_62 is None:
                                                            raise PortableFault(1, None)
                                                        value_63 = value_62.get()
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = (value_63._fields[2].get() if value_63._addressed & (1 << 2) else value_63._fields[2])
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = fn_t2p_rt_browser_style_ts_placement_2524___03cd137729(state, value_59, value_61, value_65)
                                                        local_t2p_l9115_ada362fc1e_66 = value_66
                                                    with _roots.heap.statement_context:
                                                        value_68 = local_t2p_l9115_ada362fc1e_66
                                                        value_69 = value_68 != ""
                                                        if value_69:
                                                            try:
                                                                value_70 = local_t2p_l9114_03291ea5b4_56
                                                                local_t2p_l9110_8612205144_23 = value_70
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            try:
                                                                value_71 = local_t2p_l9115_ada362fc1e_66
                                                                local_t2p_l9111_f554ad0202_27 = value_71
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_72 = local_t2p_l9112_69e15aa25a_37
                                                                if value_72:
                                                                    try:
                                                                        local_t2p_l9106_6c3e68c85e_2 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    try:
                                                                        local_t2p_l9107_5b205ac13b_3 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                        else:
                                                            pass
                                        value_32()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_73 = local_t2p_l9110_8612205144_23
                                    value_74 = value_73 == "overflow-x"
                                    value_75 = value_74
                                    if value_74:
                                        value_76 = local_t2p_l9108_50412187c8_4
                                        value_77 = value_76 + 1.0
                                        value_78 = local_t2p_l9104_96c1219560_0.get()
                                        _stmt_stack[-1].append(value_78)
                                        if value_78 is None:
                                            raise PortableFault(1, None)
                                        value_79 = value_78.get()
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = len(value_79.cells)
                                        value_81 = int(value_80) & ((1 << 64) - 1)
                                        value_82 = float(value_81)
                                        value_83 = value_77 < value_82
                                        value_75 = value_83
                                    value_84 = value_75
                                    if value_75:
                                        value_85 = local_t2p_l9104_96c1219560_0.get()
                                        _stmt_stack[-1].append(value_85)
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85.get()
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = local_t2p_l9108_50412187c8_4
                                        value_88 = value_87 + 1.0
                                        value_89 = value_88
                                        if math.isnan(value_89):
                                            value_89 = 0
                                        elif math.isinf(value_89):
                                            value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                        else:
                                            value_89 = int(value_89)
                                        value_90 = int(value_89) & ((1 << 64) - 1)
                                        if value_90 < 0 or value_90 >= len(value_86.cells):
                                            raise PortableFault(1, None)
                                        value_91 = value_86.cells[value_90].get()
                                        _stmt_stack[-1].append(value_91)
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91.get()
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                                        value_94 = value_93 == "overflow-y"
                                        value_84 = value_94
                                    value_95 = value_84
                                    if value_84:
                                        value_96 = local_t2p_l9104_96c1219560_0.get()
                                        _stmt_stack[-1].append(value_96)
                                        if value_96 is None:
                                            raise PortableFault(1, None)
                                        value_97 = value_96.get()
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = local_t2p_l9108_50412187c8_4
                                        value_99 = value_98 + 1.0
                                        value_100 = value_99
                                        if math.isnan(value_100):
                                            value_100 = 0
                                        elif math.isinf(value_100):
                                            value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                        else:
                                            value_100 = int(value_100)
                                        value_101 = int(value_100) & ((1 << 64) - 1)
                                        if value_101 < 0 or value_101 >= len(value_97.cells):
                                            raise PortableFault(1, None)
                                        value_102 = value_97.cells[value_101].get()
                                        _stmt_stack[-1].append(value_102)
                                        if value_102 is None:
                                            raise PortableFault(1, None)
                                        value_103 = value_102.get()
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = (value_103._fields[2].get() if value_103._addressed & (1 << 2) else value_103._fields[2])
                                        value_105 = local_t2p_l9109_a253bf6ab7_19.get()
                                        _stmt_stack[-1].append(value_105)
                                        if value_105 is None:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = (value_106._fields[2].get() if value_106._addressed & (1 << 2) else value_106._fields[2])
                                        value_108 = value_104 == value_107
                                        value_95 = value_108
                                    if value_95:
                                        def value_109():
                                            nonlocal local_t2p_l9105_d39133d05d_1, local_t2p_l9106_6c3e68c85e_2, local_t2p_l9107_5b205ac13b_3, local_t2p_l9108_50412187c8_4, local_t2p_l9110_8612205144_23, local_t2p_l9111_f554ad0202_27
                                            try:
                                                local_t2p_l9110_8612205144_23 = "overflow"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_110 = local_t2p_l9108_50412187c8_4
                                                value_111 = value_110 + 1.0
                                                local_t2p_l9108_50412187c8_4 = value_111
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_112 = local_t2p_l9104_96c1219560_0.get()
                                                _stmt_stack[-1].append(value_112)
                                                if value_112 is None:
                                                    raise PortableFault(1, None)
                                                value_113 = value_112.get()
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = local_t2p_l9108_50412187c8_4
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
                                                _stmt_stack[-1].append(value_117)
                                                if value_117 is None:
                                                    raise PortableFault(1, None)
                                                value_118 = value_117.get()
                                                _stmt_stack[-1].append(value_118)
                                                value_119 = (value_118._fields[1].get() if value_118._addressed & (1 << 1) else value_118._fields[1])
                                                value_120 = local_t2p_l9111_f554ad0202_27
                                                value_121 = value_119 != value_120
                                                if value_121:
                                                    try:
                                                        value_122 = local_t2p_l9111_f554ad0202_27
                                                        value_123 = local_t2p_l9104_96c1219560_0.get()
                                                        if value_123 is None:
                                                            raise PortableFault(1, None)
                                                        value_124 = value_123.get()
                                                        value_125 = local_t2p_l9108_50412187c8_4
                                                        value_126 = value_125
                                                        if math.isnan(value_126):
                                                            value_126 = 0
                                                        elif math.isinf(value_126):
                                                            value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                                        else:
                                                            value_126 = int(value_126)
                                                        value_127 = int(value_126) & ((1 << 64) - 1)
                                                        if value_127 < 0 or value_127 >= len(value_124.cells):
                                                            raise PortableFault(1, None)
                                                        value_128 = value_124.cells[value_127].get()
                                                        if value_128 is None:
                                                            raise PortableFault(1, None)
                                                        value_129 = value_128.get()
                                                        value_130 = (value_129._fields[1].get() if value_129._addressed & (1 << 1) else value_129._fields[1])
                                                        value_131 = " " + value_130
                                                        value_132 = value_122 + value_131
                                                        local_t2p_l9111_f554ad0202_27 = value_132
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_109()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l9105_d39133d05d_1
                                    value_134 = local_t2p_l9105_d39133d05d_1
                                    value_135 = value_134 == ""
                                    if value_135:
                                        value_136 = ""
                                    else:
                                        value_136 = " "
                                    value_137 = local_t2p_l9110_8612205144_23
                                    value_138 = value_136 + value_137
                                    value_139 = value_138 + ": "
                                    value_140 = local_t2p_l9111_f554ad0202_27
                                    value_141 = value_139 + value_140
                                    value_142 = local_t2p_l9109_a253bf6ab7_19.get()
                                    _stmt_stack[-1].append(value_142)
                                    if value_142 is None:
                                        raise PortableFault(1, None)
                                    value_143 = value_142.get()
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = (value_143._fields[2].get() if value_143._addressed & (1 << 2) else value_143._fields[2])
                                    if value_144:
                                        value_145 = " !important"
                                    else:
                                        value_145 = ""
                                    value_146 = value_141 + value_145
                                    value_147 = value_146 + ";"
                                    value_148 = value_133 + value_147
                                    local_t2p_l9105_d39133d05d_1 = value_148
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_149 = local_t2p_l9108_50412187c8_4
                                value_150 = value_149 + 1.0
                                local_t2p_l9108_50412187c8_4 = value_150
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
                value_151 = local_t2p_l9105_d39133d05d_1
                return value_151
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

def fn_t2p_rt_browser_style_ts_jsBrowserStylesR_d95ef3a9b3(state, local_t2p_l9263_280e652946_0) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserStylesR_d95ef3a9b3"
    with state._heap.frame(state, (local_t2p_l9263_280e652946_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l9263_280e652946_0.get()
                    _stmt_stack[-1].append(value_4)
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    _stmt_stack[-1].append(value_5)
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l9264_63a9babdc8_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l9264_63a9babdc8_7)
                    value_10 = value_9
                if value_2 is not None:
                    raise value_2
                value_3._cell(1).value = value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5 = False
def fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5(state, local_t2p_l9345_86437bda7f_0, local_t2p_l9346_730ce153c9_1, local_t2p_l9347_08f796977e_2) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5"
    global _linked_fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5, unit_42e4f92d4c43, unit_abede5e06c06
    if not _linked_fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_3 as unit_abede5e06c06
        _linked_fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5 = True
    with state._heap.frame(state, (local_t2p_l9345_86437bda7f_0, local_t2p_l9346_730ce153c9_1, local_t2p_l9347_08f796977e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l9345_86437bda7f_0.get()
                        value_5 = value_4.encode('utf-16-le')
                        def value_6(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_7 = value_6(value_5)
                        local_t2p_l9348_f171b4551f_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l9348_f171b4551f_7)
                    value_10 = value_9
                local_t2p_l9349_cb3103f01b_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l9350_6576b5f3dc_11 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9351_b1c3a84e69_12 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9352_8658ee23c7_13 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9353_e00b0c981a_14 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9354_c2138e0eed_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l9354_c2138e0eed_15
                            value_18 = local_t2p_l9349_cb3103f01b_10.get()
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
                            try:
                                value_25 = local_t2p_l9349_cb3103f01b_10.get()
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                value_27 = local_t2p_l9354_c2138e0eed_15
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
                                local_t2p_l9355_116729bf56_30 = value_30
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l9355_116729bf56_30
                                value_33 = value_32 == 92.0
                                if value_33:
                                    try:
                                        value_34 = local_t2p_l9354_c2138e0eed_15
                                        value_35 = value_34 + 1.0
                                        local_t2p_l9354_c2138e0eed_15 = value_35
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
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_36 = local_t2p_l9353_e00b0c981a_14
                                value_37 = value_36 != 0.0
                                if value_37:
                                    _stmt_stack.append([])
                                    try:
                                        value_38 = local_t2p_l9355_116729bf56_30
                                        value_39 = local_t2p_l9353_e00b0c981a_14
                                        value_40 = value_38 == value_39
                                        if value_40:
                                            def value_41():
                                                nonlocal local_t2p_l9350_6576b5f3dc_11, local_t2p_l9351_b1c3a84e69_12, local_t2p_l9352_8658ee23c7_13, local_t2p_l9353_e00b0c981a_14, local_t2p_l9354_c2138e0eed_15, local_t2p_l9355_116729bf56_30
                                                try:
                                                    local_t2p_l9353_e00b0c981a_14 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_41()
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
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_42 = local_t2p_l9355_116729bf56_30
                                value_43 = value_42 == 34.0
                                value_44 = value_43
                                if not value_43:
                                    value_45 = local_t2p_l9355_116729bf56_30
                                    value_46 = value_45 == 39.0
                                    value_44 = value_46
                                if value_44:
                                    try:
                                        value_47 = local_t2p_l9355_116729bf56_30
                                        local_t2p_l9353_e00b0c981a_14 = value_47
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
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_48 = local_t2p_l9355_116729bf56_30
                                value_49 = value_48 == 47.0
                                value_50 = value_49
                                if value_49:
                                    value_51 = local_t2p_l9354_c2138e0eed_15
                                    value_52 = value_51 + 1.0
                                    value_53 = local_t2p_l9349_cb3103f01b_10.get()
                                    _stmt_stack[-1].append(value_53)
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = len(value_54.cells)
                                    value_56 = int(value_55) & ((1 << 64) - 1)
                                    value_57 = float(value_56)
                                    value_58 = value_52 < value_57
                                    value_50 = value_58
                                value_59 = value_50
                                if value_50:
                                    value_60 = local_t2p_l9349_cb3103f01b_10.get()
                                    _stmt_stack[-1].append(value_60)
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l9354_c2138e0eed_15
                                    value_63 = value_62 + 1.0
                                    value_64 = value_63
                                    if math.isnan(value_64):
                                        value_64 = 0
                                    elif math.isinf(value_64):
                                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                    else:
                                        value_64 = int(value_64)
                                    value_65 = int(value_64) & ((1 << 64) - 1)
                                    if value_65 < 0 or value_65 >= len(value_61.cells):
                                        raise PortableFault(1, None)
                                    value_66 = value_61.cells[value_65].get()
                                    value_67 = value_66 == 42.0
                                    value_59 = value_67
                                if value_59:
                                    try:
                                        value_68 = local_t2p_l9354_c2138e0eed_15
                                        value_69 = value_68 + 2.0
                                        local_t2p_l9354_c2138e0eed_15 = value_69
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_70 = local_t2p_l9354_c2138e0eed_15
                                                value_71 = value_70 + 1.0
                                                value_72 = local_t2p_l9349_cb3103f01b_10.get()
                                                if value_72 is None:
                                                    raise PortableFault(1, None)
                                                value_73 = value_72.get()
                                                value_74 = len(value_73.cells)
                                                value_75 = int(value_74) & ((1 << 64) - 1)
                                                value_76 = float(value_75)
                                                value_77 = value_71 < value_76
                                                value_78 = value_77
                                                if value_77:
                                                    value_79 = local_t2p_l9349_cb3103f01b_10.get()
                                                    if value_79 is None:
                                                        raise PortableFault(1, None)
                                                    value_80 = value_79.get()
                                                    value_81 = local_t2p_l9354_c2138e0eed_15
                                                    value_82 = value_81
                                                    if math.isnan(value_82):
                                                        value_82 = 0
                                                    elif math.isinf(value_82):
                                                        value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                                    else:
                                                        value_82 = int(value_82)
                                                    value_83 = int(value_82) & ((1 << 64) - 1)
                                                    if value_83 < 0 or value_83 >= len(value_80.cells):
                                                        raise PortableFault(1, None)
                                                    value_84 = value_80.cells[value_83].get()
                                                    value_85 = value_84 == 42.0
                                                    value_86 = value_85
                                                    if value_85:
                                                        value_87 = local_t2p_l9349_cb3103f01b_10.get()
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        value_89 = local_t2p_l9354_c2138e0eed_15
                                                        value_90 = value_89 + 1.0
                                                        value_91 = value_90
                                                        if math.isnan(value_91):
                                                            value_91 = 0
                                                        elif math.isinf(value_91):
                                                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                                        else:
                                                            value_91 = int(value_91)
                                                        value_92 = int(value_91) & ((1 << 64) - 1)
                                                        if value_92 < 0 or value_92 >= len(value_88.cells):
                                                            raise PortableFault(1, None)
                                                        value_93 = value_88.cells[value_92].get()
                                                        value_94 = value_93 == 47.0
                                                        value_86 = value_94
                                                    value_95 = not (value_86)
                                                    value_78 = value_95
                                                value_96 = value_78
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_96:
                                                break
                                            try:
                                                def value_97():
                                                    nonlocal local_t2p_l9350_6576b5f3dc_11, local_t2p_l9351_b1c3a84e69_12, local_t2p_l9352_8658ee23c7_13, local_t2p_l9353_e00b0c981a_14, local_t2p_l9354_c2138e0eed_15, local_t2p_l9355_116729bf56_30
                                                    try:
                                                        value_98 = local_t2p_l9354_c2138e0eed_15
                                                        value_99 = value_98 + 1.0
                                                        local_t2p_l9354_c2138e0eed_15 = value_99
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_97()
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
                                        value_100 = local_t2p_l9354_c2138e0eed_15
                                        value_101 = value_100 + 1.0
                                        local_t2p_l9354_c2138e0eed_15 = value_101
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_102 = local_t2p_l9351_b1c3a84e69_12
                                        value_103 = value_102 == 0.0
                                        if value_103:
                                            def value_104():
                                                nonlocal local_t2p_l9350_6576b5f3dc_11, local_t2p_l9351_b1c3a84e69_12, local_t2p_l9352_8658ee23c7_13, local_t2p_l9353_e00b0c981a_14, local_t2p_l9354_c2138e0eed_15, local_t2p_l9355_116729bf56_30
                                                try:
                                                    value_105 = local_t2p_l9354_c2138e0eed_15
                                                    value_106 = value_105 + 1.0
                                                    local_t2p_l9350_6576b5f3dc_11 = value_106
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_104()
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
                                value_107 = local_t2p_l9355_116729bf56_30
                                value_108 = value_107 == 59.0
                                value_109 = value_108
                                if value_108:
                                    value_110 = local_t2p_l9351_b1c3a84e69_12
                                    value_111 = value_110 == 0.0
                                    value_109 = value_111
                                if value_109:
                                    try:
                                        value_112 = local_t2p_l9354_c2138e0eed_15
                                        value_113 = value_112 + 1.0
                                        local_t2p_l9350_6576b5f3dc_11 = value_113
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
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_114 = local_t2p_l9355_116729bf56_30
                                value_115 = value_114 == 123.0
                                if value_115:
                                    _stmt_stack.append([])
                                    try:
                                        value_116 = local_t2p_l9351_b1c3a84e69_12
                                        value_117 = value_116 == 0.0
                                        if value_117:
                                            def value_118():
                                                nonlocal local_t2p_l9350_6576b5f3dc_11, local_t2p_l9351_b1c3a84e69_12, local_t2p_l9352_8658ee23c7_13, local_t2p_l9353_e00b0c981a_14, local_t2p_l9354_c2138e0eed_15, local_t2p_l9355_116729bf56_30
                                                try:
                                                    value_119 = local_t2p_l9354_c2138e0eed_15
                                                    local_t2p_l9352_8658ee23c7_13 = value_119
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_118()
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
                                        value_120 = local_t2p_l9351_b1c3a84e69_12
                                        value_121 = value_120 + 1.0
                                        local_t2p_l9351_b1c3a84e69_12 = value_121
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
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_122 = local_t2p_l9355_116729bf56_30
                                value_123 = value_122 != 125.0
                                value_124 = value_123
                                if not value_123:
                                    value_125 = local_t2p_l9351_b1c3a84e69_12
                                    value_126 = value_125 == 0.0
                                    value_124 = value_126
                                if value_124:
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
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_127 = local_t2p_l9351_b1c3a84e69_12
                                value_128 = value_127 - 1.0
                                local_t2p_l9351_b1c3a84e69_12 = value_128
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_129 = local_t2p_l9351_b1c3a84e69_12
                                value_130 = value_129 != 0.0
                                if value_130:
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
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_131 = local_t2p_l9349_cb3103f01b_10.get()
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = local_t2p_l9350_6576b5f3dc_11
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l9352_8658ee23c7_13
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_132, value_134, value_136)
                                local_t2p_l9356_5bd1d9da74_137 = value_137
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_139 = local_t2p_l9356_5bd1d9da74_137
                                value_140 = value_139 == "@media(prefers-color-scheme:dark)"
                                value_141 = value_140
                                if not value_140:
                                    value_142 = local_t2p_l9356_5bd1d9da74_137
                                    value_143 = value_142 == "@media(prefers-color-scheme:light)"
                                    value_141 = value_143
                                if value_141:
                                    with _roots.heap.statement_context:
                                        value_144 = local_t2p_l9346_730ce153c9_1.get()
                                        value_145 = local_t2p_l9356_5bd1d9da74_137
                                        value_146 = value_145 == "@media(prefers-color-scheme:dark)"
                                        value_147 = value_144 == value_146
                                        if value_147:
                                            def value_148():
                                                nonlocal local_t2p_l9350_6576b5f3dc_11, local_t2p_l9351_b1c3a84e69_12, local_t2p_l9352_8658ee23c7_13, local_t2p_l9353_e00b0c981a_14, local_t2p_l9354_c2138e0eed_15, local_t2p_l9355_116729bf56_30, local_t2p_l9356_5bd1d9da74_137
                                                with _roots.heap.statement_context:
                                                    value_149 = local_t2p_l9349_cb3103f01b_10.get()
                                                    _stmt_stack[-1].append(value_149)
                                                    if value_149 is None:
                                                        raise PortableFault(1, None)
                                                    value_150 = value_149.get()
                                                    _stmt_stack[-1].append(value_150)
                                                    value_151 = local_t2p_l9352_8658ee23c7_13
                                                    value_152 = value_151 + 1.0
                                                    value_153 = value_152
                                                    if math.isnan(value_153):
                                                        value_153 = 0
                                                    elif math.isinf(value_153):
                                                        value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                                    else:
                                                        value_153 = int(value_153)
                                                    value_154 = int(value_153) & ((1 << 64) - 1)
                                                    value_155 = local_t2p_l9354_c2138e0eed_15
                                                    value_156 = value_155
                                                    if math.isnan(value_156):
                                                        value_156 = 0
                                                    elif math.isinf(value_156):
                                                        value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                                                    else:
                                                        value_156 = int(value_156)
                                                    value_157 = int(value_156) & ((1 << 64) - 1)
                                                    if value_154 < 0 or value_157 < value_154 or value_157 > len(value_150.cells):
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_158 = _roots.keep(bytearray())
                                                    for value_159 in range(value_154, value_157):
                                                        value_160 = _roots.keep(value_150.cells[value_159].get())
                                                        if not (0 <= value_160 <= 65535) or int(value_160) != value_160:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_161 = int(value_160)
                                                        value_158.append(value_161 & 255)
                                                        value_158.append(value_161 >> 8)
                                                    try:
                                                        value_162 = value_158.decode('utf-16-le')
                                                    except UnicodeDecodeError:
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_163 = _Cell(value_162)
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = local_t2p_l9346_730ce153c9_1.get()
                                                    value_165 = _Cell(value_164)
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = local_t2p_l9347_08f796977e_2.get()
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5(state, value_163, value_165, value_167)
                                            value_148()
                                        else:
                                            pass
                                else:
                                    with _roots.heap.statement_context:
                                        value_169 = local_t2p_l9356_5bd1d9da74_137
                                        value_170 = value_169 != ""
                                        value_171 = value_170
                                        if value_170:
                                            value_172 = local_t2p_l9349_cb3103f01b_10.get()
                                            _stmt_stack[-1].append(value_172)
                                            if value_172 is None:
                                                raise PortableFault(1, None)
                                            value_173 = value_172.get()
                                            _stmt_stack[-1].append(value_173)
                                            value_174 = local_t2p_l9350_6576b5f3dc_11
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
                                            value_178 = value_177 == 64.0
                                            value_171 = value_178
                                        value_179 = value_171
                                        if value_171:
                                            value_180 = local_t2p_l9356_5bd1d9da74_137
                                            value_181 = _Cell(value_180)
                                            _stmt_stack[-1].append(value_181)
                                            value_182 = unit_abede5e06c06.fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca(state, value_181)
                                            value_179 = value_182
                                        if value_179:
                                            def value_183():
                                                nonlocal local_t2p_l9350_6576b5f3dc_11, local_t2p_l9351_b1c3a84e69_12, local_t2p_l9352_8658ee23c7_13, local_t2p_l9353_e00b0c981a_14, local_t2p_l9354_c2138e0eed_15, local_t2p_l9355_116729bf56_30, local_t2p_l9356_5bd1d9da74_137
                                                with _roots.heap.statement_context:
                                                    value_184 = local_t2p_l9349_cb3103f01b_10.get()
                                                    _stmt_stack[-1].append(value_184)
                                                    if value_184 is None:
                                                        raise PortableFault(1, None)
                                                    value_185 = value_184.get()
                                                    _stmt_stack[-1].append(value_185)
                                                    value_186 = local_t2p_l9352_8658ee23c7_13
                                                    value_187 = value_186 + 1.0
                                                    value_188 = value_187
                                                    if math.isnan(value_188):
                                                        value_188 = 0
                                                    elif math.isinf(value_188):
                                                        value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                                                    else:
                                                        value_188 = int(value_188)
                                                    value_189 = int(value_188) & ((1 << 64) - 1)
                                                    value_190 = local_t2p_l9354_c2138e0eed_15
                                                    value_191 = value_190
                                                    if math.isnan(value_191):
                                                        value_191 = 0
                                                    elif math.isinf(value_191):
                                                        value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                                                    else:
                                                        value_191 = int(value_191)
                                                    value_192 = int(value_191) & ((1 << 64) - 1)
                                                    if value_189 < 0 or value_192 < value_189 or value_192 > len(value_185.cells):
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_193 = _roots.keep(bytearray())
                                                    for value_194 in range(value_189, value_192):
                                                        value_195 = _roots.keep(value_185.cells[value_194].get())
                                                        if not (0 <= value_195 <= 65535) or int(value_195) != value_195:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_196 = int(value_195)
                                                        value_193.append(value_196 & 255)
                                                        value_193.append(value_196 >> 8)
                                                    try:
                                                        value_197 = value_193.decode('utf-16-le')
                                                    except UnicodeDecodeError:
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_198 = _Cell(value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = local_t2p_l9346_730ce153c9_1.get()
                                                    value_200 = _Cell(value_199)
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = local_t2p_l9347_08f796977e_2.get()
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = _Cell(value_201)
                                                    _stmt_stack[-1].append(value_202)
                                                    value_203 = fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5(state, value_198, value_200, value_202)
                                            value_183()
                                        else:
                                            def value_204():
                                                nonlocal local_t2p_l9350_6576b5f3dc_11, local_t2p_l9351_b1c3a84e69_12, local_t2p_l9352_8658ee23c7_13, local_t2p_l9353_e00b0c981a_14, local_t2p_l9354_c2138e0eed_15, local_t2p_l9355_116729bf56_30, local_t2p_l9356_5bd1d9da74_137
                                                with _roots.heap.statement_context:
                                                    value_205 = local_t2p_l9356_5bd1d9da74_137
                                                    value_206 = value_205 != ""
                                                    value_207 = value_206
                                                    if value_206:
                                                        value_208 = local_t2p_l9349_cb3103f01b_10.get()
                                                        _stmt_stack[-1].append(value_208)
                                                        if value_208 is None:
                                                            raise PortableFault(1, None)
                                                        value_209 = value_208.get()
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = local_t2p_l9350_6576b5f3dc_11
                                                        value_211 = value_210
                                                        if math.isnan(value_211):
                                                            value_211 = 0
                                                        elif math.isinf(value_211):
                                                            value_211 = ((1 << 64) - 1) if value_211 > 0 else 0
                                                        else:
                                                            value_211 = int(value_211)
                                                        value_212 = int(value_211) & ((1 << 64) - 1)
                                                        if value_212 < 0 or value_212 >= len(value_209.cells):
                                                            raise PortableFault(1, None)
                                                        value_213 = value_209.cells[value_212].get()
                                                        value_214 = value_213 != 64.0
                                                        value_207 = value_214
                                                    if value_207:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_215 = _Vector([], 0)
                                                                        local_t2p_l9357_4a8383c31b_215 = _roots.bind(_Cell(value_215))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_217 = _roots.keep(local_t2p_l9357_4a8383c31b_215)
                                                                    value_218 = value_217
                                                                local_t2p_l9358_0f865eaa63_218 = _roots.bind(_Cell(value_218))
                                                            try:
                                                                local_t2p_l9359_14b86dae3a_219 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                try:
                                                                    value_221 = local_t2p_l9350_6576b5f3dc_11
                                                                    local_t2p_l9360_0c45a3ba2c_221 = value_221
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_223 = local_t2p_l9360_0c45a3ba2c_221
                                                                            value_224 = local_t2p_l9352_8658ee23c7_13
                                                                            value_225 = value_223 <= value_224
                                                                            value_226 = value_225
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        if not value_226:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_227 = local_t2p_l9349_cb3103f01b_10.get()
                                                                                _stmt_stack[-1].append(value_227)
                                                                                if value_227 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_228 = value_227.get()
                                                                                _stmt_stack[-1].append(value_228)
                                                                                value_229 = local_t2p_l9360_0c45a3ba2c_221
                                                                                value_230 = value_229
                                                                                if math.isnan(value_230):
                                                                                    value_230 = 0
                                                                                elif math.isinf(value_230):
                                                                                    value_230 = ((1 << 64) - 1) if value_230 > 0 else 0
                                                                                else:
                                                                                    value_230 = int(value_230)
                                                                                value_231 = int(value_230) & ((1 << 64) - 1)
                                                                                if value_231 < 0 or value_231 >= len(value_228.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_232 = value_228.cells[value_231].get()
                                                                                value_233 = value_232 == 40.0
                                                                                value_234 = value_233
                                                                                if not value_233:
                                                                                    value_235 = local_t2p_l9349_cb3103f01b_10.get()
                                                                                    _stmt_stack[-1].append(value_235)
                                                                                    if value_235 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_236 = value_235.get()
                                                                                    _stmt_stack[-1].append(value_236)
                                                                                    value_237 = local_t2p_l9360_0c45a3ba2c_221
                                                                                    value_238 = value_237
                                                                                    if math.isnan(value_238):
                                                                                        value_238 = 0
                                                                                    elif math.isinf(value_238):
                                                                                        value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
                                                                                    else:
                                                                                        value_238 = int(value_238)
                                                                                    value_239 = int(value_238) & ((1 << 64) - 1)
                                                                                    if value_239 < 0 or value_239 >= len(value_236.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_240 = value_236.cells[value_239].get()
                                                                                    value_241 = value_240 == 91.0
                                                                                    value_234 = value_241
                                                                                if value_234:
                                                                                    try:
                                                                                        value_242 = local_t2p_l9359_14b86dae3a_219
                                                                                        value_243 = value_242 + 1.0
                                                                                        local_t2p_l9359_14b86dae3a_219 = value_243
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                else:
                                                                                    pass
                                                                            with _roots.heap.statement_context:
                                                                                value_244 = local_t2p_l9349_cb3103f01b_10.get()
                                                                                _stmt_stack[-1].append(value_244)
                                                                                if value_244 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_245 = value_244.get()
                                                                                _stmt_stack[-1].append(value_245)
                                                                                value_246 = local_t2p_l9360_0c45a3ba2c_221
                                                                                value_247 = value_246
                                                                                if math.isnan(value_247):
                                                                                    value_247 = 0
                                                                                elif math.isinf(value_247):
                                                                                    value_247 = ((1 << 64) - 1) if value_247 > 0 else 0
                                                                                else:
                                                                                    value_247 = int(value_247)
                                                                                value_248 = int(value_247) & ((1 << 64) - 1)
                                                                                if value_248 < 0 or value_248 >= len(value_245.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_249 = value_245.cells[value_248].get()
                                                                                value_250 = value_249 == 41.0
                                                                                value_251 = value_250
                                                                                if not value_250:
                                                                                    value_252 = local_t2p_l9349_cb3103f01b_10.get()
                                                                                    _stmt_stack[-1].append(value_252)
                                                                                    if value_252 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_253 = value_252.get()
                                                                                    _stmt_stack[-1].append(value_253)
                                                                                    value_254 = local_t2p_l9360_0c45a3ba2c_221
                                                                                    value_255 = value_254
                                                                                    if math.isnan(value_255):
                                                                                        value_255 = 0
                                                                                    elif math.isinf(value_255):
                                                                                        value_255 = ((1 << 64) - 1) if value_255 > 0 else 0
                                                                                    else:
                                                                                        value_255 = int(value_255)
                                                                                    value_256 = int(value_255) & ((1 << 64) - 1)
                                                                                    if value_256 < 0 or value_256 >= len(value_253.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_257 = value_253.cells[value_256].get()
                                                                                    value_258 = value_257 == 93.0
                                                                                    value_251 = value_258
                                                                                if value_251:
                                                                                    try:
                                                                                        value_259 = local_t2p_l9359_14b86dae3a_219
                                                                                        value_260 = value_259 - 1.0
                                                                                        local_t2p_l9359_14b86dae3a_219 = value_260
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                else:
                                                                                    pass
                                                                            with _roots.heap.statement_context:
                                                                                value_261 = local_t2p_l9360_0c45a3ba2c_221
                                                                                value_262 = local_t2p_l9352_8658ee23c7_13
                                                                                value_263 = value_261 == value_262
                                                                                value_264 = value_263
                                                                                if not value_263:
                                                                                    value_265 = local_t2p_l9349_cb3103f01b_10.get()
                                                                                    _stmt_stack[-1].append(value_265)
                                                                                    if value_265 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_266 = value_265.get()
                                                                                    _stmt_stack[-1].append(value_266)
                                                                                    value_267 = local_t2p_l9360_0c45a3ba2c_221
                                                                                    value_268 = value_267
                                                                                    if math.isnan(value_268):
                                                                                        value_268 = 0
                                                                                    elif math.isinf(value_268):
                                                                                        value_268 = ((1 << 64) - 1) if value_268 > 0 else 0
                                                                                    else:
                                                                                        value_268 = int(value_268)
                                                                                    value_269 = int(value_268) & ((1 << 64) - 1)
                                                                                    if value_269 < 0 or value_269 >= len(value_266.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_270 = value_266.cells[value_269].get()
                                                                                    value_271 = value_270 == 44.0
                                                                                    value_272 = value_271
                                                                                    if value_271:
                                                                                        value_273 = local_t2p_l9359_14b86dae3a_219
                                                                                        value_274 = value_273 == 0.0
                                                                                        value_272 = value_274
                                                                                    value_264 = value_272
                                                                                if value_264:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_275 = local_t2p_l9349_cb3103f01b_10.get()
                                                                                        _stmt_stack[-1].append(value_275)
                                                                                        value_276 = _Cell(value_275)
                                                                                        _stmt_stack[-1].append(value_276)
                                                                                        value_277 = local_t2p_l9350_6576b5f3dc_11
                                                                                        value_278 = _Cell(value_277)
                                                                                        _stmt_stack[-1].append(value_278)
                                                                                        value_279 = local_t2p_l9360_0c45a3ba2c_221
                                                                                        value_280 = _Cell(value_279)
                                                                                        _stmt_stack[-1].append(value_280)
                                                                                        value_281 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_276, value_278, value_280)
                                                                                        local_t2p_l9361_f51f671bf7_281 = value_281
                                                                                    with _roots.heap.statement_context:
                                                                                        value_283 = local_t2p_l9361_f51f671bf7_281
                                                                                        value_284 = value_283 != ""
                                                                                        if value_284:
                                                                                            def value_285():
                                                                                                nonlocal local_t2p_l9350_6576b5f3dc_11, local_t2p_l9351_b1c3a84e69_12, local_t2p_l9352_8658ee23c7_13, local_t2p_l9353_e00b0c981a_14, local_t2p_l9354_c2138e0eed_15, local_t2p_l9355_116729bf56_30, local_t2p_l9356_5bd1d9da74_137, local_t2p_l9359_14b86dae3a_219, local_t2p_l9360_0c45a3ba2c_221, local_t2p_l9361_f51f671bf7_281
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_286 = local_t2p_l9358_0f865eaa63_218.get()
                                                                                                    _stmt_stack[-1].append(value_286)
                                                                                                    if value_286 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_287 = value_286.get()
                                                                                                    _stmt_stack[-1].append(value_287)
                                                                                                    value_288 = local_t2p_l9361_f51f671bf7_281
                                                                                                    value_289 = value_287.capacity
                                                                                                    try:
                                                                                                        value_287.cells.append(_Cell(value_288))
                                                                                                        value_290 = len(value_287.cells)
                                                                                                        value_287.capacity = value_289 if value_290 <= value_289 else max(value_290, max(1, value_289 * 2))
                                                                                                        if value_287.capacity != value_289:
                                                                                                            value_287.owner = object()
                                                                                                    except (MemoryError, OverflowError):
                                                                                                        raise PortableFault(1, None)
                                                                                            value_285()
                                                                                        else:
                                                                                            pass
                                                                                    try:
                                                                                        value_291 = local_t2p_l9360_0c45a3ba2c_221
                                                                                        value_292 = value_291 + 1.0
                                                                                        local_t2p_l9350_6576b5f3dc_11 = value_292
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
                                                                                value_293 = local_t2p_l9360_0c45a3ba2c_221
                                                                                value_294 = value_293 + 1.0
                                                                                local_t2p_l9360_0c45a3ba2c_221 = value_294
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
                                                                value_295 = local_t2p_l9347_08f796977e_2.get()
                                                                _stmt_stack[-1].append(value_295)
                                                                value_296 = local_t2p_l9358_0f865eaa63_218.get()
                                                                _stmt_stack[-1].append(value_296)
                                                                value_297 = local_t2p_l9349_cb3103f01b_10.get()
                                                                _stmt_stack[-1].append(value_297)
                                                                if value_297 is None:
                                                                    raise PortableFault(1, None)
                                                                value_298 = value_297.get()
                                                                _stmt_stack[-1].append(value_298)
                                                                value_299 = local_t2p_l9352_8658ee23c7_13
                                                                value_300 = value_299 + 1.0
                                                                value_301 = value_300
                                                                if math.isnan(value_301):
                                                                    value_301 = 0
                                                                elif math.isinf(value_301):
                                                                    value_301 = ((1 << 64) - 1) if value_301 > 0 else 0
                                                                else:
                                                                    value_301 = int(value_301)
                                                                value_302 = int(value_301) & ((1 << 64) - 1)
                                                                value_303 = local_t2p_l9354_c2138e0eed_15
                                                                value_304 = value_303
                                                                if math.isnan(value_304):
                                                                    value_304 = 0
                                                                elif math.isinf(value_304):
                                                                    value_304 = ((1 << 64) - 1) if value_304 > 0 else 0
                                                                else:
                                                                    value_304 = int(value_304)
                                                                value_305 = int(value_304) & ((1 << 64) - 1)
                                                                if value_302 < 0 or value_305 < value_302 or value_305 > len(value_298.cells):
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                value_306 = _roots.keep(bytearray())
                                                                for value_307 in range(value_302, value_305):
                                                                    value_308 = _roots.keep(value_298.cells[value_307].get())
                                                                    if not (0 <= value_308 <= 65535) or int(value_308) != value_308:
                                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                    value_309 = int(value_308)
                                                                    value_306.append(value_309 & 255)
                                                                    value_306.append(value_309 >> 8)
                                                                try:
                                                                    value_310 = value_306.decode('utf-16-le')
                                                                except UnicodeDecodeError:
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                if value_295 is None:
                                                                    raise PortableFault(1, None)
                                                                value_311 = value_295.invoke(value_296, value_310)
                                                    else:
                                                        pass
                                            value_204()
                            try:
                                value_312 = local_t2p_l9354_c2138e0eed_15
                                value_313 = value_312 + 1.0
                                local_t2p_l9350_6576b5f3dc_11 = value_313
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
                                value_314 = local_t2p_l9354_c2138e0eed_15
                                value_315 = value_314 + 1.0
                                local_t2p_l9354_c2138e0eed_15 = value_315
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

_linked_fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d = False
def fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d(state, local_t2p_l9545_3683cfe09b_0, local_t2p_l9546_7c141ea3fd_1, local_t2p_l9547_a88180bef9_2, local_t2p_l9548_b30054f7b3_3) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d"
    global _linked_fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d, unit_1b75432f32d2, unit_71732140551d, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d = True
    with state._heap.frame(state, (local_t2p_l9545_3683cfe09b_0, local_t2p_l9546_7c141ea3fd_1, local_t2p_l9547_a88180bef9_2, local_t2p_l9548_b30054f7b3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l9549_9a2f893d59_4 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9550_0de48d373d_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l9550_0de48d373d_5
                            value_8 = local_t2p_l9548_b30054f7b3_3.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
                            value_14 = value_13
                            if value_13:
                                value_15 = local_t2p_l9549_9a2f893d59_4
                                value_16 = not (value_15)
                                value_14 = value_16
                            value_17 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_17:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_18 = local_t2p_l9548_b30054f7b3_3.get()
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = local_t2p_l9550_0de48d373d_5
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
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                                    local_t2p_l9551_8350928ae4_25 = _roots.bind(_Cell(value_25))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l9552_3f7940f449_26 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_28 = local_t2p_l9552_3f7940f449_26
                                                value_29 = local_t2p_l9551_8350928ae4_25.get()
                                                if value_29 is None:
                                                    raise PortableFault(1, None)
                                                value_30 = value_29.get()
                                                value_31 = len(value_30.cells)
                                                value_32 = int(value_31) & ((1 << 64) - 1)
                                                value_33 = float(value_32)
                                                value_34 = value_28 < value_33
                                                value_35 = value_34
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_35:
                                                break
                                            try:
                                                def value_36():
                                                    nonlocal local_t2p_l9549_9a2f893d59_4, local_t2p_l9550_0de48d373d_5, local_t2p_l9552_3f7940f449_26
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_37 = local_t2p_l9551_8350928ae4_25.get()
                                                            if value_37 is None:
                                                                raise PortableFault(1, None)
                                                            value_38 = value_37.get()
                                                            value_39 = local_t2p_l9552_3f7940f449_26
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
                                                            local_t2p_l9553_d574305d58_42 = value_42
                                                            _roots.scopes[-1].append(local_t2p_l9553_d574305d58_42)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_44 = local_t2p_l9553_d574305d58_42
                                                            if value_44 is None:
                                                                raise PortableFault(1, None)
                                                            value_45 = value_44.get()
                                                            _stmt_stack[-1].append(value_45)
                                                            value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                                            value_47 = value_46 == "scrollbar-gutter"
                                                            value_48 = value_47
                                                            if not value_47:
                                                                value_49 = local_t2p_l9553_d574305d58_42
                                                                if value_49 is None:
                                                                    raise PortableFault(1, None)
                                                                value_50 = value_49.get()
                                                                _stmt_stack[-1].append(value_50)
                                                                value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                                                value_52 = value_51 == "overflow"
                                                                value_53 = value_52
                                                                if not value_52:
                                                                    value_54 = local_t2p_l9553_d574305d58_42
                                                                    if value_54 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_55 = value_54.get()
                                                                    _stmt_stack[-1].append(value_55)
                                                                    value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                                                    value_57 = value_56 == "overflow-y"
                                                                    value_53 = value_57
                                                                value_58 = value_53
                                                                if value_53:
                                                                    value_59 = local_t2p_l9553_d574305d58_42
                                                                    if value_59 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_60 = value_59.get()
                                                                    _stmt_stack[-1].append(value_60)
                                                                    value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                                                                    value_62 = value_61 == "scroll"
                                                                    value_58 = value_62
                                                                value_48 = value_58
                                                            if value_48:
                                                                try:
                                                                    local_t2p_l9549_9a2f893d59_4 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                                value_36()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_63():
                                                    nonlocal local_t2p_l9549_9a2f893d59_4, local_t2p_l9550_0de48d373d_5, local_t2p_l9552_3f7940f449_26
                                                    try:
                                                        value_64 = local_t2p_l9552_3f7940f449_26
                                                        value_65 = value_64 + 1.0
                                                        local_t2p_l9552_3f7940f449_26 = value_65
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_63()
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
                                value_66 = local_t2p_l9550_0de48d373d_5
                                value_67 = value_66 + 1.0
                                local_t2p_l9550_0de48d373d_5 = value_67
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
                value_68 = local_t2p_l9549_9a2f893d59_4
                value_69 = not (value_68)
                if value_69:
                    try:
                        return None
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
                value_70 = -(1.0)
                local_t2p_l9554_90b25362a0_70 = value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9555_b7c6c7dac6_71 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_73 = local_t2p_l9555_b7c6c7dac6_71
                            value_74 = local_t2p_l9547_a88180bef9_2.get()
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            value_76 = len(value_75.cells)
                            value_77 = int(value_76) & ((1 << 64) - 1)
                            value_78 = float(value_77)
                            value_79 = value_73 < value_78
                            value_80 = value_79
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_80:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_81 = local_t2p_l9547_a88180bef9_2.get()
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    value_83 = local_t2p_l9555_b7c6c7dac6_71
                                    value_84 = value_83
                                    if math.isnan(value_84):
                                        value_84 = 0
                                    elif math.isinf(value_84):
                                        value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                                    else:
                                        value_84 = int(value_84)
                                    value_85 = int(value_84) & ((1 << 64) - 1)
                                    if value_85 < 0 or value_85 >= len(value_82.cells):
                                        raise PortableFault(1, None)
                                    value_86 = value_82.cells[value_85].get()
                                    local_t2p_l9556_acc8b0c502_86 = value_86
                                    _roots.scopes[-1].append(local_t2p_l9556_acc8b0c502_86)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l9556_acc8b0c502_86
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                                    value_91 = value_90 == "*"
                                    if value_91:
                                        value_92 = 0.0
                                    else:
                                        value_93 = local_t2p_l9545_3683cfe09b_0.get()
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = local_t2p_l9546_7c141ea3fd_1.get()
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = local_t2p_l9556_acc8b0c502_86
                                        if value_97 is None:
                                            raise PortableFault(1, None)
                                        value_98 = value_97.get()
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_71732140551d.fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_94, value_96, value_100)
                                        value_92 = value_101
                                    local_t2p_l9557_95cf376922_101 = value_92
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_103 = local_t2p_l9557_95cf376922_101
                                    value_104 = value_103 < 0.0
                                    if value_104:
                                        def value_105():
                                            nonlocal local_t2p_l9549_9a2f893d59_4, local_t2p_l9554_90b25362a0_70, local_t2p_l9555_b7c6c7dac6_71, local_t2p_l9557_95cf376922_101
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
                                        value_105()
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
                                    value_106 = local_t2p_l9556_acc8b0c502_86
                                    if value_106 is None:
                                        raise PortableFault(1, None)
                                    value_107 = value_106.get()
                                    value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                                    local_t2p_l9558_64a9309ce4_108 = _roots.bind(_Cell(value_108))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_110 = local_t2p_l9554_90b25362a0_70
                                    value_111 = local_t2p_l9556_acc8b0c502_86
                                    if value_111 is None:
                                        raise PortableFault(1, None)
                                    value_112 = value_111.get()
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = (value_112._fields[2].get() if value_112._addressed & (1 << 2) else value_112._fields[2])
                                    value_114 = value_110 == value_113
                                    if value_114:
                                        def value_115():
                                            nonlocal local_t2p_l9549_9a2f893d59_4, local_t2p_l9554_90b25362a0_70, local_t2p_l9555_b7c6c7dac6_71, local_t2p_l9557_95cf376922_101
                                            with _roots.heap.statement_context:
                                                value_116 = local_t2p_l9557_95cf376922_101
                                                value_117 = value_116 + 1.0
                                                value_118 = local_t2p_l9548_b30054f7b3_3.get()
                                                _stmt_stack[-1].append(value_118)
                                                if value_118 is None:
                                                    raise PortableFault(1, None)
                                                value_119 = value_118.get()
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = local_t2p_l9548_b30054f7b3_3.get()
                                                _stmt_stack[-1].append(value_120)
                                                if value_120 is None:
                                                    raise PortableFault(1, None)
                                                value_121 = value_120.get()
                                                _stmt_stack[-1].append(value_121)
                                                value_122 = len(value_121.cells)
                                                value_123 = int(value_122) & ((1 << 64) - 1)
                                                value_124 = float(value_123)
                                                value_125 = value_124 - 1.0
                                                value_126 = value_125
                                                if math.isnan(value_126):
                                                    value_126 = 0
                                                elif math.isinf(value_126):
                                                    value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                                else:
                                                    value_126 = int(value_126)
                                                value_127 = int(value_126) & ((1 << 64) - 1)
                                                if value_127 < 0 or value_127 >= len(value_119.cells):
                                                    raise PortableFault(1, None)
                                                value_128 = value_119.cells[value_127].get()
                                                _stmt_stack[-1].append(value_128)
                                                if value_128 is None:
                                                    raise PortableFault(1, None)
                                                value_129 = value_128.get()
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = (value_129._fields[1].get() if value_129._addressed & (1 << 1) else value_129._fields[1])
                                                value_131 = value_117 > value_130
                                                if value_131:
                                                    try:
                                                        value_132 = None
                                                        try:
                                                            value_134 = local_t2p_l9548_b30054f7b3_3.get()
                                                            if value_134 is None:
                                                                raise PortableFault(1, None)
                                                            value_135 = value_134.get()
                                                            value_136 = local_t2p_l9548_b30054f7b3_3.get()
                                                            if value_136 is None:
                                                                raise PortableFault(1, None)
                                                            value_137 = value_136.get()
                                                            value_138 = len(value_137.cells)
                                                            value_139 = int(value_138) & ((1 << 64) - 1)
                                                            value_140 = float(value_139)
                                                            value_141 = value_140 - 1.0
                                                            value_142 = value_141
                                                            if math.isnan(value_142):
                                                                value_142 = 0
                                                            elif math.isinf(value_142):
                                                                value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                                            else:
                                                                value_142 = int(value_142)
                                                            value_143 = int(value_142) & ((1 << 64) - 1)
                                                            if value_143 < 0 or value_143 >= len(value_135.cells):
                                                                raise PortableFault(1, None)
                                                            value_144 = value_135.cells[value_143].get()
                                                            if value_144 is None:
                                                                raise PortableFault(1, None)
                                                            value_145 = value_144.get()
                                                            value_133 = value_145
                                                        except PortableFault as value_146:
                                                            value_132 = value_146
                                                            value_133 = None
                                                        value_147 = local_t2p_l9557_95cf376922_101
                                                        value_148 = value_147 + 1.0
                                                        if value_132 is not None:
                                                            raise value_132
                                                        value_133._cell(1).value = value_148
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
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
                                        value_115()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_149 = local_t2p_l9558_64a9309ce4_108.get()
                                    _stmt_stack[-1].append(value_149)
                                    if value_149 is None:
                                        raise PortableFault(1, None)
                                    value_150 = value_149.get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = (value_150._fields[3].get() if value_150._addressed & (1 << 3) else value_150._fields[3])
                                    value_152 = not (value_151)
                                    if value_152:
                                        def value_153():
                                            nonlocal local_t2p_l9549_9a2f893d59_4, local_t2p_l9554_90b25362a0_70, local_t2p_l9555_b7c6c7dac6_71, local_t2p_l9557_95cf376922_101
                                            with _roots.heap.statement_context:
                                                value_154 = None
                                                try:
                                                    value_156 = local_t2p_l9558_64a9309ce4_108.get()
                                                    _stmt_stack[-1].append(value_156)
                                                    if value_156 is None:
                                                        raise PortableFault(1, None)
                                                    value_157 = value_156.get()
                                                    _stmt_stack[-1].append(value_157)
                                                    value_155 = value_157
                                                except PortableFault as value_158:
                                                    value_154 = value_158
                                                    value_155 = None
                                                value_159 = local_t2p_l9558_64a9309ce4_108.get()
                                                _stmt_stack[-1].append(value_159)
                                                if value_159 is None:
                                                    raise PortableFault(1, None)
                                                value_160 = value_159.get()
                                                _stmt_stack[-1].append(value_160)
                                                value_161 = (value_160._fields[2].get() if value_160._addressed & (1 << 2) else value_160._fields[2])
                                                value_162 = _Cell(value_161)
                                                _stmt_stack[-1].append(value_162)
                                                value_163 = _Cell(True)
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, value_162, value_163)
                                                _stmt_stack[-1].append(value_164)
                                                if value_154 is not None:
                                                    raise value_154
                                                value_155._cell(4).value = value_164
                                            try:
                                                value_165 = None
                                                try:
                                                    value_167 = local_t2p_l9558_64a9309ce4_108.get()
                                                    if value_167 is None:
                                                        raise PortableFault(1, None)
                                                    value_168 = value_167.get()
                                                    value_166 = value_168
                                                except PortableFault as value_169:
                                                    value_165 = value_169
                                                    value_166 = None
                                                if value_165 is not None:
                                                    raise value_165
                                                value_166._cell(3).value = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_153()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_170 = local_t2p_l9548_b30054f7b3_3.get()
                                    _stmt_stack[-1].append(value_170)
                                    if value_170 is None:
                                        raise PortableFault(1, None)
                                    value_171 = value_170.get()
                                    _stmt_stack[-1].append(value_171)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_172 = local_t2p_l9557_95cf376922_101
                                            value_173 = value_172 + 1.0
                                            value_174 = local_t2p_l9558_64a9309ce4_108.get()
                                            if value_174 is None:
                                                raise PortableFault(1, None)
                                            value_175 = value_174.get()
                                            value_176 = (value_175._fields[4].get() if value_175._addressed & (1 << 4) else value_175._fields[4])
                                            value_177 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("::-webkit-scrollbar", value_173, value_176)
                                            local_t2p_l9559_081e026a80_177 = _roots.bind(_Cell(value_177))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_179 = _roots.keep(local_t2p_l9559_081e026a80_177)
                                        value_180 = value_179
                                    value_181 = value_171.capacity
                                    try:
                                        value_171.cells.append(_Cell(value_180))
                                        value_182 = len(value_171.cells)
                                        value_171.capacity = value_181 if value_182 <= value_181 else max(value_182, max(1, value_181 * 2))
                                        if value_171.capacity != value_181:
                                            value_171.owner = object()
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
                                    value_183 = local_t2p_l9556_acc8b0c502_86
                                    if value_183 is None:
                                        raise PortableFault(1, None)
                                    value_184 = value_183.get()
                                    value_185 = (value_184._fields[2].get() if value_184._addressed & (1 << 2) else value_184._fields[2])
                                    local_t2p_l9554_90b25362a0_70 = value_185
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
                                value_186 = local_t2p_l9555_b7c6c7dac6_71
                                value_187 = value_186 + 1.0
                                local_t2p_l9555_b7c6c7dac6_71 = value_187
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc(state, local_t2p_l9619_2d3ca77753_0, local_t2p_l9620_f73597e8b6_1, local_t2p_l9621_4ad2054c92_2, local_t2p_l9622_cf1e337cdf_3) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc, unit_2287a2607fec
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_e39a2cddfc = True
    with state._heap.frame(state, (local_t2p_l9619_2d3ca77753_0, local_t2p_l9620_f73597e8b6_1, local_t2p_l9621_4ad2054c92_2, local_t2p_l9622_cf1e337cdf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_2287a2607fec.fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a(state)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca(state, local_t2p_l9737_4abce5e651_0, local_t2p_l9738_8be0b7b034_1, local_t2p_l9739_dace57e27e_2, local_t2p_l9740_a895ada979_3, local_t2p_l9741_db6846ac31_4, local_t2p_l9742_57c01e29e9_5):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca, unit_71732140551d
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca = True
    with state._heap.frame(state, (local_t2p_l9737_4abce5e651_0, local_t2p_l9738_8be0b7b034_1, local_t2p_l9739_dace57e27e_2, local_t2p_l9740_a895ada979_3, local_t2p_l9741_db6846ac31_4, local_t2p_l9742_57c01e29e9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9743_260b7d964f_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l9743_260b7d964f_6
                            value_9 = local_t2p_l9740_a895ada979_3.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l9740_a895ada979_3.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l9743_260b7d964f_6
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
                                value_22 = local_t2p_l9742_57c01e29e9_5.get()
                                value_23 = value_21 == value_22
                                if value_23:
                                    try:
                                        value_24 = local_t2p_l9741_db6846ac31_4.get()
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = local_t2p_l9743_260b7d964f_6
                                        value_27 = value_26
                                        if math.isnan(value_27):
                                            value_27 = 0
                                        elif math.isinf(value_27):
                                            value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                        else:
                                            value_27 = int(value_27)
                                        value_28 = int(value_27) & ((1 << 64) - 1)
                                        if value_28 < 0 or value_28 >= len(value_25.cells):
                                            raise PortableFault(1, None)
                                        value_29 = value_25.cells[value_28].get()
                                        _roots.operands[0].append(value_29)
                                        return value_29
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
                                value_30 = local_t2p_l9743_260b7d964f_6
                                value_31 = value_30 + 1.0
                                local_t2p_l9743_260b7d964f_6 = value_31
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
                value_32 = local_t2p_l9737_4abce5e651_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l9742_57c01e29e9_5.get()
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l9738_8be0b7b034_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l9739_dace57e27e_2.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_71732140551d.fn_t2p_rt_browser_style_ts_blockRules_39702_307364345e(state, value_33, value_35, value_37, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l9744_f80982f2d5_40 = value_40
                _roots.scopes[-1].append(local_t2p_l9744_f80982f2d5_40)
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l9740_a895ada979_3.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l9742_57c01e29e9_5.get()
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
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l9741_db6846ac31_4.get()
                _stmt_stack[-1].append(value_47)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9744_f80982f2d5_40
                value_50 = value_48.capacity
                try:
                    value_48.cells.append(_Cell(value_49))
                    value_51 = len(value_48.cells)
                    value_48.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                    if value_48.capacity != value_50:
                        value_48.owner = object()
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
                value_52 = local_t2p_l9744_f80982f2d5_40
                _roots.operands[0].append(value_52)
                return value_52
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
