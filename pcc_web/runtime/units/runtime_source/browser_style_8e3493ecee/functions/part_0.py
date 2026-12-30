# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263 = False
def fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263(state, local_t2p_l9089_b71b7424f3_0):
    "Generated function: fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263"
    global _linked_fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263 = True
    with state._heap.frame(state, (local_t2p_l9089_b71b7424f3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l9089_b71b7424f3_0.get()
                value_3 = value_2 == "grid-area"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_4 = [_Cell(item) for item in ("grid-row-start", "grid-column-start", "grid-row-end", "grid-column-end",)]
                                value_5 = _Vector(value_4, 4)
                                local_t2p_l9090_4671bc6eab_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l9090_4671bc6eab_5)
                            value_8 = value_7
                        _roots.operands[0].append(value_8)
                        return value_8
                    except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l9089_b71b7424f3_0.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_gridAxis_1955____f6f21b95ae(state, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_12 = local_t2p_l9089_b71b7424f3_0.get()
                                value_13 = value_12 + "-start"
                                value_14 = _Cell(value_13)
                                value_15 = local_t2p_l9089_b71b7424f3_0.get()
                                value_16 = value_15 + "-end"
                                value_17 = _Cell(value_16)
                                value_18 = _Vector([value_14, value_17], 2)
                                local_t2p_l9091_abf3f3c501_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l9091_abf3f3c501_18)
                            value_21 = value_20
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
                        value_22 = local_t2p_l9089_b71b7424f3_0.get()
                        value_23 = _Cell(value_22)
                        value_24 = _Vector([value_23], 1)
                        local_t2p_l9092_a0f922d325_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l9092_a0f922d325_24)
                    value_27 = value_26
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

_linked_fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885 = False
def fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, local_t2p_l9314_27fce25c28_0, local_t2p_l9315_cf30ec6a5e_1):
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885"
    global _linked_fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885, unit_39a64f92dd72, unit_42e4f92d4c43, unit_b1718dedae56, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885 = True
    with state._heap.frame(state, (local_t2p_l9314_27fce25c28_0, local_t2p_l9315_cf30ec6a5e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l9316_c1c7d6bf72_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l9316_c1c7d6bf72_3)
                    value_6 = value_5
                local_t2p_l9317_a74baf440c_6 = value_6
                _roots.scopes[-1].append(local_t2p_l9317_a74baf440c_6)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l9314_27fce25c28_0.get()
                        value_9 = value_8.encode('utf-16-le')
                        def value_10(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_11 = value_10(value_9)
                        local_t2p_l9318_d24b610eff_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l9318_d24b610eff_11)
                    value_14 = value_13
                local_t2p_l9319_4ce66b1a08_14 = value_14
                _roots.scopes[-1].append(local_t2p_l9319_4ce66b1a08_14)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l9320_766fec8417_15 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9321_fb23d49c72_16 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9322_735cefe206_17 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9323_d367667964_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l9323_d367667964_18
                            value_21 = local_t2p_l9319_4ce66b1a08_14
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 <= value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l9323_d367667964_18
                                value_29 = local_t2p_l9319_4ce66b1a08_14
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = len(value_30.cells)
                                value_32 = int(value_31) & ((1 << 64) - 1)
                                value_33 = float(value_32)
                                value_34 = value_28 == value_33
                                if value_34:
                                    value_35 = 59.0
                                else:
                                    value_36 = local_t2p_l9319_4ce66b1a08_14
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = local_t2p_l9323_d367667964_18
                                    value_39 = value_38
                                    if math.isnan(value_39):
                                        value_39 = 0
                                    elif math.isinf(value_39):
                                        value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                    else:
                                        value_39 = int(value_39)
                                    value_40 = int(value_39) & ((1 << 64) - 1)
                                    if value_40 < 0 or value_40 >= len(value_37.cells):
                                        raise PortableFault(1, None)
                                    value_41 = value_37.cells[value_40].get()
                                    value_35 = value_41
                                local_t2p_l9324_d958ad92e6_41 = value_35
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_43 = local_t2p_l9324_d958ad92e6_41
                                value_44 = value_43 == 92.0
                                if value_44:
                                    try:
                                        value_45 = local_t2p_l9323_d367667964_18
                                        value_46 = value_45 + 1.0
                                        local_t2p_l9323_d367667964_18 = value_46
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
                                value_47 = local_t2p_l9321_fb23d49c72_16
                                value_48 = value_47 != 0.0
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l9324_d958ad92e6_41
                                        value_50 = local_t2p_l9321_fb23d49c72_16
                                        value_51 = value_49 == value_50
                                        if value_51:
                                            def value_52():
                                                nonlocal local_t2p_l9320_766fec8417_15, local_t2p_l9321_fb23d49c72_16, local_t2p_l9322_735cefe206_17, local_t2p_l9323_d367667964_18, local_t2p_l9324_d958ad92e6_41
                                                try:
                                                    local_t2p_l9321_fb23d49c72_16 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_52()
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
                                value_53 = local_t2p_l9324_d958ad92e6_41
                                value_54 = value_53 == 34.0
                                value_55 = value_54
                                if not value_54:
                                    value_56 = local_t2p_l9324_d958ad92e6_41
                                    value_57 = value_56 == 39.0
                                    value_55 = value_57
                                if value_55:
                                    try:
                                        value_58 = local_t2p_l9324_d958ad92e6_41
                                        local_t2p_l9321_fb23d49c72_16 = value_58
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
                                value_59 = local_t2p_l9324_d958ad92e6_41
                                value_60 = value_59 == 40.0
                                if value_60:
                                    try:
                                        value_61 = local_t2p_l9322_735cefe206_17
                                        value_62 = value_61 + 1.0
                                        local_t2p_l9322_735cefe206_17 = value_62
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
                                value_63 = local_t2p_l9324_d958ad92e6_41
                                value_64 = value_63 == 41.0
                                if value_64:
                                    try:
                                        value_65 = local_t2p_l9322_735cefe206_17
                                        value_66 = value_65 - 1.0
                                        local_t2p_l9322_735cefe206_17 = value_66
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
                                value_67 = local_t2p_l9324_d958ad92e6_41
                                value_68 = value_67 != 59.0
                                value_69 = value_68
                                if not value_68:
                                    value_70 = local_t2p_l9322_735cefe206_17
                                    value_71 = value_70 != 0.0
                                    value_69 = value_71
                                if value_69:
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
                            try:
                                value_72 = local_t2p_l9320_766fec8417_15
                                local_t2p_l9325_98d00a77dd_72 = value_72
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                while True:
                                    try:
                                        value_74 = local_t2p_l9325_98d00a77dd_72
                                        value_75 = local_t2p_l9323_d367667964_18
                                        value_76 = value_74 < value_75
                                        value_77 = value_76
                                        if value_76:
                                            value_78 = local_t2p_l9319_4ce66b1a08_14
                                            if value_78 is None:
                                                raise PortableFault(1, None)
                                            value_79 = value_78.get()
                                            value_80 = local_t2p_l9325_98d00a77dd_72
                                            value_81 = value_80
                                            if math.isnan(value_81):
                                                value_81 = 0
                                            elif math.isinf(value_81):
                                                value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                            else:
                                                value_81 = int(value_81)
                                            value_82 = int(value_81) & ((1 << 64) - 1)
                                            if value_82 < 0 or value_82 >= len(value_79.cells):
                                                raise PortableFault(1, None)
                                            value_83 = value_79.cells[value_82].get()
                                            value_84 = value_83 != 58.0
                                            value_77 = value_84
                                        value_85 = value_77
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_85:
                                        break
                                    try:
                                        def value_86():
                                            nonlocal local_t2p_l9320_766fec8417_15, local_t2p_l9321_fb23d49c72_16, local_t2p_l9322_735cefe206_17, local_t2p_l9323_d367667964_18, local_t2p_l9324_d958ad92e6_41, local_t2p_l9325_98d00a77dd_72
                                            try:
                                                value_87 = local_t2p_l9325_98d00a77dd_72
                                                value_88 = value_87 + 1.0
                                                local_t2p_l9325_98d00a77dd_72 = value_88
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_86()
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
                                value_89 = local_t2p_l9319_4ce66b1a08_14
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = local_t2p_l9320_766fec8417_15
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = local_t2p_l9325_98d00a77dd_72
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_90, value_92, value_94)
                                local_t2p_l9326_5453479b4a_95 = value_95
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_97 = local_t2p_l9323_d367667964_18
                                value_98 = value_97 + 1.0
                                local_t2p_l9320_766fec8417_15 = value_98
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_99 = local_t2p_l9325_98d00a77dd_72
                                value_100 = local_t2p_l9323_d367667964_18
                                value_101 = value_99 == value_100
                                value_102 = value_101
                                if not value_101:
                                    value_103 = local_t2p_l9326_5453479b4a_95
                                    value_104 = value_103 == ""
                                    value_102 = value_104
                                value_105 = value_102
                                if not value_102:
                                    value_106 = local_t2p_l9315_cf30ec6a5e_1.get()
                                    value_107 = not (value_106)
                                    value_108 = value_107
                                    if value_107:
                                        value_109 = local_t2p_l9326_5453479b4a_95
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_110)
                                        value_112 = value_111
                                        if not value_111:
                                            value_113 = local_t2p_l9326_5453479b4a_95
                                            value_114 = value_113 == "background-color"
                                            value_112 = value_114
                                        value_115 = value_112
                                        if not value_112:
                                            value_116 = local_t2p_l9326_5453479b4a_95
                                            value_117 = value_116 == "background"
                                            value_115 = value_117
                                        value_118 = value_115
                                        if not value_115:
                                            value_119 = local_t2p_l9326_5453479b4a_95
                                            value_120 = _Cell(value_119)
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_boxProperty_3912_4ca47e92aa(state, value_120)
                                            value_118 = value_121
                                        value_122 = not (value_118)
                                        value_108 = value_122
                                    value_105 = value_108
                                if value_105:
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
                            try:
                                value_123 = local_t2p_l9323_d367667964_18
                                local_t2p_l9327_6b13289177_123 = value_123
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                while True:
                                    try:
                                        value_125 = local_t2p_l9327_6b13289177_123
                                        value_126 = local_t2p_l9325_98d00a77dd_72
                                        value_127 = value_126 + 1.0
                                        value_128 = value_125 > value_127
                                        value_129 = value_128
                                        if value_128:
                                            value_130 = local_t2p_l9319_4ce66b1a08_14
                                            if value_130 is None:
                                                raise PortableFault(1, None)
                                            value_131 = value_130.get()
                                            value_132 = local_t2p_l9327_6b13289177_123
                                            value_133 = value_132 - 1.0
                                            value_134 = value_133
                                            if math.isnan(value_134):
                                                value_134 = 0
                                            elif math.isinf(value_134):
                                                value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                            else:
                                                value_134 = int(value_134)
                                            value_135 = int(value_134) & ((1 << 64) - 1)
                                            if value_135 < 0 or value_135 >= len(value_131.cells):
                                                raise PortableFault(1, None)
                                            value_136 = value_131.cells[value_135].get()
                                            value_137 = value_136 != 33.0
                                            value_129 = value_137
                                        value_138 = value_129
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_138:
                                        break
                                    try:
                                        def value_139():
                                            nonlocal local_t2p_l9320_766fec8417_15, local_t2p_l9321_fb23d49c72_16, local_t2p_l9322_735cefe206_17, local_t2p_l9323_d367667964_18, local_t2p_l9324_d958ad92e6_41, local_t2p_l9325_98d00a77dd_72, local_t2p_l9326_5453479b4a_95, local_t2p_l9327_6b13289177_123
                                            try:
                                                value_140 = local_t2p_l9327_6b13289177_123
                                                value_141 = value_140 - 1.0
                                                local_t2p_l9327_6b13289177_123 = value_141
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_139()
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
                                value_142 = local_t2p_l9327_6b13289177_123
                                value_143 = local_t2p_l9325_98d00a77dd_72
                                value_144 = value_143 + 1.0
                                value_145 = value_142 > value_144
                                value_146 = value_145
                                if value_145:
                                    value_147 = local_t2p_l9319_4ce66b1a08_14
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = local_t2p_l9327_6b13289177_123
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = local_t2p_l9323_d367667964_18
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_148, value_150, value_152)
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_154)
                                    value_156 = value_155 == "important"
                                    value_146 = value_156
                                local_t2p_l9328_7a6ca016d6_156 = value_146
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_158 = local_t2p_l9317_a74baf440c_6
                                if value_158 is None:
                                    raise PortableFault(1, None)
                                value_159 = value_158.get()
                                _stmt_stack[-1].append(value_159)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_160 = local_t2p_l9315_cf30ec6a5e_1.get()
                                        value_161 = not (value_160)
                                        value_162 = value_161
                                        if value_161:
                                            value_163 = local_t2p_l9326_5453479b4a_95
                                            value_164 = value_163 == "background"
                                            value_162 = value_164
                                        if value_162:
                                            value_165 = "background-color"
                                        else:
                                            value_166 = local_t2p_l9326_5453479b4a_95
                                            value_165 = value_166
                                        value_167 = local_t2p_l9319_4ce66b1a08_14
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = local_t2p_l9325_98d00a77dd_72
                                        value_170 = value_169 + 1.0
                                        value_171 = _Cell(value_170)
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = local_t2p_l9328_7a6ca016d6_156
                                        if value_172:
                                            value_174 = local_t2p_l9327_6b13289177_123
                                            value_175 = value_174 - 1.0
                                            value_173 = value_175
                                        else:
                                            value_176 = local_t2p_l9323_d367667964_18
                                            value_173 = value_176
                                        value_177 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_168, value_171, value_177)
                                        value_179 = local_t2p_l9328_7a6ca016d6_156
                                        value_180 = _roots.keep(unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Declaration_1647_ecb98acd84(value_165, value_178, value_179))
                                        local_t2p_l9329_e0d7827c94_180 = _roots.bind(_Cell(value_180))
                                    value_182 = _roots.keep(local_t2p_l9329_e0d7827c94_180)
                                    value_183 = value_182
                                value_184 = value_159.capacity
                                try:
                                    value_159.cells.append(_Cell(value_183))
                                    value_185 = len(value_159.cells)
                                    value_159.capacity = value_184 if value_185 <= value_184 else max(value_185, max(1, value_184 * 2))
                                    if value_159.capacity != value_184:
                                        value_159.owner = object()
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
                                value_186 = local_t2p_l9323_d367667964_18
                                value_187 = value_186 + 1.0
                                local_t2p_l9323_d367667964_18 = value_187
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
                value_188 = local_t2p_l9317_a74baf440c_6
                _roots.operands[0].append(value_188)
                return value_188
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

_linked_fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289 = False
def fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289(state, local_t2p_l9456_8b215d408c_0, local_t2p_l9457_f3ed07d2a3_1, local_t2p_l9458_61a6f83ac8_2) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289"
    global _linked_fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289, unit_39a64f92dd72, unit_978244ecfe9e, unit_ac2a4879f67a, unit_bac604d1f20d
    if not _linked_fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_8 as unit_bac604d1f20d
        _linked_fn_t2p_rt_browser_style_ts_jsBrowserCompute_683f218289 = True
    with state._heap.frame(state, (local_t2p_l9456_8b215d408c_0, local_t2p_l9457_f3ed07d2a3_1, local_t2p_l9458_61a6f83ac8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l9456_8b215d408c_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                local_t2p_l9459_b8e381ecb3_7 = value_7
                _roots.scopes[-1].append(local_t2p_l9459_b8e381ecb3_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l9456_8b215d408c_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                local_t2p_l9460_bc6a0f3163_11 = value_11
                _roots.scopes[-1].append(local_t2p_l9460_bc6a0f3163_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l9460_bc6a0f3163_11
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f(state, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l9461_1de0301d0e_17 = value_17
                _roots.scopes[-1].append(local_t2p_l9461_1de0301d0e_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = _Cell("getComputedStyle")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("function getComputedStyle() { [native code] }")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9457_f3ed07d2a3_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9458_61a6f83ac8_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9459_b8e381ecb3_7
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9460_bc6a0f3163_11
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9461_1de0301d0e_17
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = value_38.clone() if value_38 is not None else None
                        value_40 = _Cell(value_39)
                        value_41 = capture2.get()
                        value_42 = _storage._copy_722c8d56560652(value_41, True)
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = value_46.clone() if value_46 is not None else None
                        value_48 = _Cell(value_47)
                        return value_35(value_37, value_40, value_43, value_45, value_48)
                    return _Function(unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978, invoke, clone, state._function_code(unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978), (state, capture0, capture1, capture2, capture3, capture4,))
                value_49 = _roots.keep(value_35(value_25, value_27, value_30, value_32, value_34))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_19, value_20, value_21, value_22, value_23, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l9462_8788436e64_51 = _roots.bind(_Cell(value_51))
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l9459_b8e381ecb3_7
                value_54 = _storage._read_tag_722c8d56560652(value_53, _roots.operands[-1])
                value_55 = value_54 == 7
                if value_55:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l9463_2eae7aa1c2_55 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_57 = local_t2p_l9463_2eae7aa1c2_55
                                    value_58 = local_t2p_l9459_b8e381ecb3_7
                                    if value_58.tag != 7:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    if value_59 is None:
                                        raise PortableFault(1, None)
                                    value_60 = value_59.get()
                                    value_61 = (value_60._fields[3].get() if value_60._addressed & (1 << 3) else value_60._fields[3])
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    value_63 = len(value_62.cells)
                                    value_64 = int(value_63) & ((1 << 64) - 1)
                                    value_65 = float(value_64)
                                    value_66 = value_57 < value_65
                                    value_67 = value_66
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_67:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_68 = local_t2p_l9459_b8e381ecb3_7
                                            if value_68.tag != 7:
                                                raise PortableFault(1, None)
                                            value_69 = value_68._read(0)
                                            if value_69 is None:
                                                raise PortableFault(1, None)
                                            value_70 = value_69.get()
                                            value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
                                            if value_71 is None:
                                                raise PortableFault(1, None)
                                            value_72 = value_71.get()
                                            value_73 = local_t2p_l9463_2eae7aa1c2_55
                                            value_74 = value_73
                                            if math.isnan(value_74):
                                                value_74 = 0
                                            elif math.isinf(value_74):
                                                value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                            else:
                                                value_74 = int(value_74)
                                            value_75 = int(value_74) & ((1 << 64) - 1)
                                            if value_75 < 0 or value_75 >= len(value_72.cells):
                                                raise PortableFault(1, None)
                                            value_76 = value_72.cells[value_75].get()
                                            local_t2p_l9464_2e18119709_76 = _roots.bind(_Cell(value_76))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_78 = local_t2p_l9464_2e18119709_76.get()
                                            _stmt_stack[-1].append(value_78)
                                            if value_78 is None:
                                                raise PortableFault(1, None)
                                            value_79 = value_78.get()
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _storage._read_tag_722c8d56560652(value_80, _roots.operands[-1])
                                            value_82 = value_81 == 4
                                            value_83 = value_82
                                            if value_82:
                                                value_84 = local_t2p_l9464_2e18119709_76.get()
                                                _stmt_stack[-1].append(value_84)
                                                if value_84 is None:
                                                    raise PortableFault(1, None)
                                                value_85 = value_84.get()
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                                                _stmt_stack[-1].append(value_86)
                                                if value_86.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_87 = value_86._read(0)
                                                value_88 = value_87 == "getComputedStyle"
                                                value_83 = value_88
                                            if value_83:
                                                def value_89():
                                                    nonlocal local_t2p_l9463_2eae7aa1c2_55
                                                    try:
                                                        value_90 = None
                                                        try:
                                                            value_92 = local_t2p_l9464_2e18119709_76.get()
                                                            if value_92 is None:
                                                                raise PortableFault(1, None)
                                                            value_93 = value_92.get()
                                                            value_91 = value_93
                                                        except PortableFault as value_94:
                                                            value_90 = value_94
                                                            value_91 = None
                                                        value_95 = local_t2p_l9462_8788436e64_51.get()
                                                        value_96 = _storage._copy_722c8d56560652(value_95, False)
                                                        if value_90 is not None:
                                                            raise value_90
                                                        value_91._cell(1).value = _storage._store_722c8d56560652(value_91._cell(1).value, value_96)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_97 = None
                                                        try:
                                                            value_99 = local_t2p_l9464_2e18119709_76.get()
                                                            if value_99 is None:
                                                                raise PortableFault(1, None)
                                                            value_100 = value_99.get()
                                                            value_98 = value_100
                                                        except PortableFault as value_101:
                                                            value_97 = value_101
                                                            value_98 = None
                                                        if value_97 is not None:
                                                            raise value_97
                                                        value_98._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                value_89()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_102 = local_t2p_l9463_2eae7aa1c2_55
                                        value_103 = value_102 + 1.0
                                        local_t2p_l9463_2eae7aa1c2_55 = value_103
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
                value_104 = _Cell("t2p: original Window getComputedStyle descriptor absent")
                _stmt_stack[-1].append(value_104)
                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_104)
                _stmt_stack[-1].append(value_105)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4 = False
def fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4(state, local_t2p_l9506_e119c943aa_0, local_t2p_l9507_5df003c22c_1, local_t2p_l9508_3b708f8514_2):
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4"
    global _linked_fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4, unit_39a64f92dd72, unit_9d7bd3f8a7be, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_6 as unit_39a64f92dd72
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_style_ts_jsBrowserBlockMe_be943d7cf4 = True
    with state._heap.frame(state, (local_t2p_l9506_e119c943aa_0, local_t2p_l9507_5df003c22c_1, local_t2p_l9508_3b708f8514_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = -(1.0)
                local_t2p_l9509_0de0e29da7_4 = _roots.bind(_Cell(value_4))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = -(1.0)
                local_t2p_l9510_24237ae127_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = -(1.0)
                local_t2p_l9511_5b7bc94e02_8 = _roots.bind(_Cell(value_8))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = -(1.0)
                local_t2p_l9512_695ec753ad_10 = _roots.bind(_Cell(value_10))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l9513_7617645372_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l9513_7617645372_12)
                    value_15 = value_14
                local_t2p_l9514_1476cc652c_15 = value_15
                _roots.scopes[-1].append(local_t2p_l9514_1476cc652c_15)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = _Vector([], 0)
                        local_t2p_l9515_fdc9adbb9a_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l9515_fdc9adbb9a_17)
                    value_20 = value_19
                local_t2p_l9516_0e72132e82_20 = value_20
                _roots.scopes[-1].append(local_t2p_l9516_0e72132e82_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l9506_e119c943aa_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9507_5df003c22c_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9508_3b708f8514_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9514_1476cc652c_15
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l9516_0e72132e82_20
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture2.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture3.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture4.get()
                        value_42 = _Cell(value_41)
                        return value_32(value_34, value_36, value_38, value_40, value_42)
                    return _Function(unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca, invoke, clone, state._function_code(unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_24f20b3eca), (state, capture0, capture1, capture2, capture3, capture4,))
                value_43 = _roots.keep(value_32(value_23, value_25, value_27, value_29, value_31))
                local_t2p_l9517_63e59f8910_43 = value_43
                _roots.scopes[-1].append(local_t2p_l9517_63e59f8910_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l9506_e119c943aa_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9517_63e59f8910_43
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49(capture0, capture1):
                    def invoke(argument2):
                        return unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = value_52.clone() if value_52 is not None else None
                        value_54 = _Cell(value_53)
                        return value_49(value_51, value_54)
                    return _Function(unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7, invoke, clone, state._function_code(unit_39a64f92dd72.fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7), (state, capture0, capture1,))
                value_55 = _roots.keep(value_49(value_46, value_48))
                local_t2p_l9518_ae6dcf63da_55 = value_55
                _roots.scopes[-1].append(local_t2p_l9518_ae6dcf63da_55)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l9506_e119c943aa_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9507_5df003c22c_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9508_3b708f8514_2.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _roots.keep(local_t2p_l9509_0de0e29da7_4)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _roots.keep(local_t2p_l9510_24237ae127_6)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _roots.keep(local_t2p_l9511_5b7bc94e02_8)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _roots.keep(local_t2p_l9512_695ec753ad_10)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l9514_1476cc652c_15
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l9516_0e72132e82_20
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l9517_63e59f8910_43
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l9518_ae6dcf63da_55
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                def value_79(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_80 = capture0.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture1.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture2.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture3.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture4.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture5.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture6.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture7.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture8.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture9.get()
                        value_99 = value_98.clone() if value_98 is not None else None
                        value_100 = _Cell(value_99)
                        value_101 = capture10.get()
                        value_102 = value_101.clone() if value_101 is not None else None
                        value_103 = _Cell(value_102)
                        return value_79(value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_100, value_103)
                    return _Function(unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2, invoke, clone, state._function_code(unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_t2p_static_fn_43_84f0ed79e2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_104 = _roots.keep(value_79(value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78))
                _roots.operands[0].append(value_104)
                return value_104
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_style_ts_t2p_static_fn_36_95650047d1(state, local_t2p_l9683_46b9e3415b_0, local_t2p_l9684_415a6ead42_1, local_t2p_l9685_8542712f49_2):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_36_95650047d1"
    with state._heap.frame(state, (local_t2p_l9683_46b9e3415b_0, local_t2p_l9684_415a6ead42_1, local_t2p_l9685_8542712f49_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9683_46b9e3415b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l9684_415a6ead42_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6, "visibility")
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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
