# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, local_t2p_l9116_0ac54827f6_0) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l9116_0ac54827f6_0.get()
            value_3 = value_2 == 32.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l9116_0ac54827f6_0.get()
                value_6 = value_5 == 9.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l9116_0ac54827f6_0.get()
                value_9 = value_8 == 10.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l9116_0ac54827f6_0.get()
                value_12 = value_11 == 12.0
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l9116_0ac54827f6_0.get()
                value_15 = value_14 == 13.0
                value_13 = value_15
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l9116_0ac54827f6_0, _leaf_result))

_linked_fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978 = False
def fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978(state, local_t2p_l9129_153c2b89ab_0, local_t2p_l9130_2bdd2a56ea_1, local_t2p_l9131_46c8215208_2, local_t2p_l9132_c52e9f3f56_3) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978"
    global _linked_fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978, unit_1b75432f32d2, unit_42e4f92d4c43, unit_9c9d60352db0, unit_bac604d1f20d
    if not _linked_fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_8 as unit_bac604d1f20d
        _linked_fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978 = True
    with state._heap.frame(state, (local_t2p_l9129_153c2b89ab_0, local_t2p_l9130_2bdd2a56ea_1, local_t2p_l9131_46c8215208_2, local_t2p_l9132_c52e9f3f56_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l9130_2bdd2a56ea_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l9133_04aafaba7f_7 = value_7
                _roots.scopes[-1].append(local_t2p_l9133_04aafaba7f_7)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = _Vector([], 0)
                        local_t2p_l9134_4c0550ff26_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l9134_4c0550ff26_9)
                    value_12 = value_11
                local_t2p_l9135_991b13b38f_12 = value_12
                _roots.scopes[-1].append(local_t2p_l9135_991b13b38f_12)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = local_t2p_l9131_46c8215208_2.get()
                        value_15 = value_14.encode('utf-16-le')
                        def value_16(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_17 = value_16(value_15)
                        local_t2p_l9136_bb6fcc0737_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l9136_bb6fcc0737_17)
                    value_20 = value_19
                local_t2p_l9137_7af054f0f1_20 = value_20
                _roots.scopes[-1].append(local_t2p_l9137_7af054f0f1_20)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l9138_0521af2003_21 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9139_1dd5cedf2a_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_24 = local_t2p_l9139_1dd5cedf2a_22
                            value_25 = local_t2p_l9137_7af054f0f1_20
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_24 <= value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l9139_1dd5cedf2a_22
                                value_33 = local_t2p_l9137_7af054f0f1_20
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = len(value_34.cells)
                                value_36 = int(value_35) & ((1 << 64) - 1)
                                value_37 = float(value_36)
                                value_38 = value_32 == value_37
                                value_39 = value_38
                                if not value_38:
                                    value_40 = local_t2p_l9137_7af054f0f1_20
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l9139_1dd5cedf2a_22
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
                                    value_46 = value_45 == 47.0
                                    value_39 = value_46
                                if value_39:
                                    with _roots.heap.statement_context:
                                        value_47 = local_t2p_l9135_991b13b38f_12
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = len(value_48.cells)
                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                        value_51 = float(value_50)
                                        value_52 = local_t2p_l9133_04aafaba7f_7
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_53 = value_52.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = len(value_53.cells)
                                        value_55 = int(value_54) & ((1 << 64) - 1)
                                        value_56 = float(value_55)
                                        value_57 = value_51 >= value_56
                                        if value_57:
                                            def value_58():
                                                nonlocal local_t2p_l9138_0521af2003_21, local_t2p_l9139_1dd5cedf2a_22
                                                with _roots.heap.statement_context:
                                                    raise _Return(False)
                                            value_58()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_59 = local_t2p_l9137_7af054f0f1_20
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = local_t2p_l9138_0521af2003_21
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = local_t2p_l9139_1dd5cedf2a_22
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_60, value_62, value_64)
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(True)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3(state, value_66, value_67)
                                        local_t2p_l9140_cd4eb2b2ce_68 = value_68
                                    with _roots.heap.statement_context:
                                        value_70 = local_t2p_l9140_cd4eb2b2ce_68
                                        value_71 = value_70 == ""
                                        if value_71:
                                            def value_72():
                                                nonlocal local_t2p_l9138_0521af2003_21, local_t2p_l9139_1dd5cedf2a_22, local_t2p_l9140_cd4eb2b2ce_68
                                                with _roots.heap.statement_context:
                                                    raise _Return(False)
                                            value_72()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_73 = local_t2p_l9135_991b13b38f_12
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l9140_cd4eb2b2ce_68
                                        value_76 = value_74.capacity
                                        try:
                                            value_74.cells.append(_Cell(value_75))
                                            value_77 = len(value_74.cells)
                                            value_74.capacity = value_76 if value_77 <= value_76 else max(value_77, max(1, value_76 * 2))
                                            if value_74.capacity != value_76:
                                                value_74.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        value_78 = local_t2p_l9139_1dd5cedf2a_22
                                        value_79 = value_78 + 1.0
                                        local_t2p_l9138_0521af2003_21 = value_79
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
                                value_80 = local_t2p_l9139_1dd5cedf2a_22
                                value_81 = value_80 + 1.0
                                local_t2p_l9139_1dd5cedf2a_22 = value_81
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
                try:
                    local_t2p_l9141_6e4d0bd1e1_81 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_83 = local_t2p_l9141_6e4d0bd1e1_81
                            value_84 = local_t2p_l9133_04aafaba7f_7
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84.get()
                            value_86 = len(value_85.cells)
                            value_87 = int(value_86) & ((1 << 64) - 1)
                            value_88 = float(value_87)
                            value_89 = value_83 < value_88
                            value_90 = value_89
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_90:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_91 = local_t2p_l9129_153c2b89ab_0.get()
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = local_t2p_l9133_04aafaba7f_7
                                if value_93 is None:
                                    raise PortableFault(1, None)
                                value_94 = value_93.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = local_t2p_l9141_6e4d0bd1e1_81
                                value_96 = value_95
                                if math.isnan(value_96):
                                    value_96 = 0
                                elif math.isinf(value_96):
                                    value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                                else:
                                    value_96 = int(value_96)
                                value_97 = int(value_96) & ((1 << 64) - 1)
                                if value_97 < 0 or value_97 >= len(value_94.cells):
                                    raise PortableFault(1, None)
                                value_98 = value_94.cells[value_97].get()
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = local_t2p_l9141_6e4d0bd1e1_81
                                value_101 = local_t2p_l9135_991b13b38f_12
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = len(value_102.cells)
                                value_104 = int(value_103) & ((1 << 64) - 1)
                                value_105 = float(value_104)
                                value_106 = value_100 < value_105
                                if value_106:
                                    value_108 = local_t2p_l9135_991b13b38f_12
                                    if value_108 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_108.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = local_t2p_l9141_6e4d0bd1e1_81
                                    value_111 = value_110
                                    if math.isnan(value_111):
                                        value_111 = 0
                                    elif math.isinf(value_111):
                                        value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                                    else:
                                        value_111 = int(value_111)
                                    value_112 = int(value_111) & ((1 << 64) - 1)
                                    if value_112 < 0 or value_112 >= len(value_109.cells):
                                        raise PortableFault(1, None)
                                    value_113 = value_109.cells[value_112].get()
                                    value_107 = value_113
                                else:
                                    value_107 = "auto"
                                value_114 = _Cell(value_107)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l9132_c52e9f3f56_3.get()
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_put_7687____064277be36(state, value_92, value_99, value_114, value_116)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_118 = local_t2p_l9141_6e4d0bd1e1_81
                                value_119 = value_118 + 1.0
                                local_t2p_l9141_6e4d0bd1e1_81 = value_119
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
                return True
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

_linked_fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5 = False
def fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5(state, local_t2p_l9188_1d1f635cc5_0, local_t2p_l9189_1005c18876_1, local_t2p_l9190_a8baf958f8_2) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5"
    global _linked_fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5, unit_6246d272c105, unit_9c9d60352db0, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5 = True
    with state._heap.frame(state, (local_t2p_l9188_1d1f635cc5_0, local_t2p_l9189_1005c18876_1, local_t2p_l9190_a8baf958f8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9190_a8baf958f8_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 1
                if value_6:
                    value_7 = ""
                else:
                    value_8 = local_t2p_l9190_a8baf958f8_2.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._copy_722c8d56560652(value_8, False)
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell("Failed to set the 'cssText' property on 'CSSStyleDeclaration': ")
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_10, value_11)
                    value_7 = value_12
                local_t2p_l9191_7aa0eb56ba_12 = value_7
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = None
                try:
                    value_16 = local_t2p_l9189_1005c18876_1.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l9191_7aa0eb56ba_12
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36(state, value_20)
                _stmt_stack[-1].append(value_21)
                if value_14 is not None:
                    raise value_14
                value_15._cell(4).value = value_21
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l9188_1d1f635cc5_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9189_1005c18876_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_publish_9586____05451b341a(state, value_23, value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58(state, local_t2p_l9655_622f52aea5_0, local_t2p_l9656_e915c8ff15_1, local_t2p_l9657_35ef3e114e_2) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_29_f750a34f58 = True
    with state._heap.frame(state, (local_t2p_l9655_622f52aea5_0, local_t2p_l9656_e915c8ff15_1, local_t2p_l9657_35ef3e114e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9657_35ef3e114e_2.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l9655_622f52aea5_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l9656_e915c8ff15_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5(state, value_5, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
