# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b = False
def fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b(state, local_t2p_l9088_419e889a83_0) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b"
    global _linked_fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b = True
    with state._heap.frame(state, (local_t2p_l9088_419e889a83_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l9088_419e889a83_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_gridAxis_1955____f6f21b95ae(state, value_3)
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l9088_419e889a83_0.get()
                    value_7 = value_6 == "grid-area"
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l9088_419e889a83_0.get()
                    value_10 = value_9 == "grid-column-start"
                    value_8 = value_10
                value_11 = value_8
                if not value_8:
                    value_12 = local_t2p_l9088_419e889a83_0.get()
                    value_13 = value_12 == "grid-column-end"
                    value_11 = value_13
                value_14 = value_11
                if not value_11:
                    value_15 = local_t2p_l9088_419e889a83_0.get()
                    value_16 = value_15 == "grid-row-start"
                    value_14 = value_16
                value_17 = value_14
                if not value_14:
                    value_18 = local_t2p_l9088_419e889a83_0.get()
                    value_19 = value_18 == "grid-row-end"
                    value_17 = value_19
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

_linked_fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43 = False
def fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43(state, local_t2p_l9519_419d5f513f_0) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43"
    global _linked_fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43, unit_9c9d60352db0
    if not _linked_fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        _linked_fn_t2p_rt_browser_style_ts_subjectKey_45274_2d7acdde43 = True
    with state._heap.frame(state, (local_t2p_l9519_419d5f513f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l9519_419d5f513f_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l9520_f3418bde9d_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l9520_f3418bde9d_5)
                    value_8 = value_7
                local_t2p_l9521_b39e5eb52e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l9521_b39e5eb52e_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l9521_b39e5eb52e_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 >= 19.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l9521_b39e5eb52e_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = local_t2p_l9521_b39e5eb52e_8
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = len(value_20.cells)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    value_23 = float(value_22)
                    value_24 = value_23 - 19.0
                    value_25 = value_24
                    if math.isnan(value_25):
                        value_25 = 0
                    elif math.isinf(value_25):
                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                    else:
                        value_25 = int(value_25)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    value_27 = local_t2p_l9521_b39e5eb52e_8
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = len(value_28.cells)
                    value_30 = int(value_29) & ((1 << 64) - 1)
                    value_31 = float(value_30)
                    value_32 = value_31
                    if math.isnan(value_32):
                        value_32 = 0
                    elif math.isinf(value_32):
                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                    else:
                        value_32 = int(value_32)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    if value_26 < 0 or value_33 < value_26 or value_33 > len(value_18.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_34 = _roots.keep(bytearray())
                    for value_35 in range(value_26, value_33):
                        value_36 = _roots.keep(value_18.cells[value_35].get())
                        if not (0 <= value_36 <= 65535) or int(value_36) != value_36:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_37 = int(value_36)
                        value_34.append(value_37 & 255)
                        value_34.append(value_37 >> 8)
                    try:
                        value_38 = value_34.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_39 = value_38 == "::-webkit-scrollbar"
                    value_16 = value_39
                if value_16:
                    try:
                        return "::-webkit-scrollbar"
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
                value_40 = local_t2p_l9521_b39e5eb52e_8
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_surfaceRelation__fa5a47c0d6(state, value_41)
                value_43 = value_42 + 1.0
                local_t2p_l9522_8dec0ef0b2_43 = value_43
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l9522_8dec0ef0b2_43
                value_46 = local_t2p_l9521_b39e5eb52e_8
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = len(value_47.cells)
                value_49 = int(value_48) & ((1 << 64) - 1)
                value_50 = float(value_49)
                value_51 = value_45 >= value_50
                if value_51:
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
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l9521_b39e5eb52e_8
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l9522_8dec0ef0b2_43
                value_55 = value_54
                if math.isnan(value_55):
                    value_55 = 0
                elif math.isinf(value_55):
                    value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                else:
                    value_55 = int(value_55)
                value_56 = int(value_55) & ((1 << 64) - 1)
                if value_56 < 0 or value_56 >= len(value_53.cells):
                    raise PortableFault(1, None)
                value_57 = value_53.cells[value_56].get()
                value_58 = value_57 == 58.0
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l9519_419d5f513f_0.get()
                        value_60 = value_59 == ":root"
                        value_61 = value_60
                        if not value_60:
                            value_62 = local_t2p_l9519_419d5f513f_0.get()
                            value_63 = value_62 == ":scope"
                            value_61 = value_63
                        if value_61:
                            try:
                                return ":root"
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
                        value_64 = local_t2p_l9521_b39e5eb52e_8
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l9522_8dec0ef0b2_43
                        value_67 = value_66
                        if math.isnan(value_67):
                            value_67 = 0
                        elif math.isinf(value_67):
                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                        else:
                            value_67 = int(value_67)
                        value_68 = int(value_67) & ((1 << 64) - 1)
                        value_69 = local_t2p_l9521_b39e5eb52e_8
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = len(value_70.cells)
                        value_72 = int(value_71) & ((1 << 64) - 1)
                        value_73 = float(value_72)
                        value_74 = value_73
                        if math.isnan(value_74):
                            value_74 = 0
                        elif math.isinf(value_74):
                            value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                        else:
                            value_74 = int(value_74)
                        value_75 = int(value_74) & ((1 << 64) - 1)
                        if value_68 < 0 or value_75 < value_68 or value_75 > len(value_65.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_76 = _roots.keep(bytearray())
                        for value_77 in range(value_68, value_75):
                            value_78 = _roots.keep(value_65.cells[value_77].get())
                            if not (0 <= value_78 <= 65535) or int(value_78) != value_78:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_79 = int(value_78)
                            value_76.append(value_79 & 255)
                            value_76.append(value_79 >> 8)
                        try:
                            value_80 = value_76.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        local_t2p_l9523_a6556bbe1a_80 = value_80
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = local_t2p_l9523_a6556bbe1a_80
                        value_83 = value_82 == ":empty"
                        value_84 = value_83
                        if not value_83:
                            value_85 = local_t2p_l9523_a6556bbe1a_80
                            value_86 = value_85 == ":disabled"
                            value_84 = value_86
                        value_87 = value_84
                        if not value_84:
                            value_88 = local_t2p_l9523_a6556bbe1a_80
                            value_89 = value_88 == ":enabled"
                            value_87 = value_89
                        value_90 = value_87
                        if not value_87:
                            value_91 = local_t2p_l9522_8dec0ef0b2_43
                            value_92 = value_91 + 7.0
                            value_93 = local_t2p_l9521_b39e5eb52e_8
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = len(value_94.cells)
                            value_96 = int(value_95) & ((1 << 64) - 1)
                            value_97 = float(value_96)
                            value_98 = value_92 <= value_97
                            value_99 = value_98
                            if value_98:
                                value_100 = local_t2p_l9521_b39e5eb52e_8
                                if value_100 is None:
                                    raise PortableFault(1, None)
                                value_101 = value_100.get()
                                _stmt_stack[-1].append(value_101)
                                value_102 = local_t2p_l9522_8dec0ef0b2_43
                                value_103 = value_102
                                if math.isnan(value_103):
                                    value_103 = 0
                                elif math.isinf(value_103):
                                    value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                                else:
                                    value_103 = int(value_103)
                                value_104 = int(value_103) & ((1 << 64) - 1)
                                value_105 = local_t2p_l9522_8dec0ef0b2_43
                                value_106 = value_105 + 7.0
                                value_107 = value_106
                                if math.isnan(value_107):
                                    value_107 = 0
                                elif math.isinf(value_107):
                                    value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                                else:
                                    value_107 = int(value_107)
                                value_108 = int(value_107) & ((1 << 64) - 1)
                                if value_104 < 0 or value_108 < value_104 or value_108 > len(value_101.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_109 = _roots.keep(bytearray())
                                for value_110 in range(value_104, value_108):
                                    value_111 = _roots.keep(value_101.cells[value_110].get())
                                    if not (0 <= value_111 <= 65535) or int(value_111) != value_111:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_112 = int(value_111)
                                    value_109.append(value_112 & 255)
                                    value_109.append(value_112 >> 8)
                                try:
                                    value_113 = value_109.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_114 = value_113 == ":where("
                                value_99 = value_114
                            value_90 = value_99
                        if value_90:
                            try:
                                return "*"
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
            _stmt_stack.append([])
            try:
                value_115 = local_t2p_l9521_b39e5eb52e_8
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.get()
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l9522_8dec0ef0b2_43
                value_118 = value_117
                if math.isnan(value_118):
                    value_118 = 0
                elif math.isinf(value_118):
                    value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                else:
                    value_118 = int(value_118)
                value_119 = int(value_118) & ((1 << 64) - 1)
                if value_119 < 0 or value_119 >= len(value_116.cells):
                    raise PortableFault(1, None)
                value_120 = value_116.cells[value_119].get()
                value_121 = value_120 == 42.0
                if value_121:
                    try:
                        return "*"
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
                value_122 = local_t2p_l9522_8dec0ef0b2_43
                value_123 = value_122 + 1.0
                local_t2p_l9524_4d70b2983f_123 = value_123
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_125 = local_t2p_l9524_4d70b2983f_123
                        value_126 = local_t2p_l9521_b39e5eb52e_8
                        if value_126 is None:
                            raise PortableFault(1, None)
                        value_127 = value_126.get()
                        value_128 = len(value_127.cells)
                        value_129 = int(value_128) & ((1 << 64) - 1)
                        value_130 = float(value_129)
                        value_131 = value_125 < value_130
                        value_132 = value_131
                        if value_131:
                            value_133 = local_t2p_l9521_b39e5eb52e_8
                            if value_133 is None:
                                raise PortableFault(1, None)
                            value_134 = value_133.get()
                            value_135 = local_t2p_l9524_4d70b2983f_123
                            value_136 = value_135
                            if math.isnan(value_136):
                                value_136 = 0
                            elif math.isinf(value_136):
                                value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                            else:
                                value_136 = int(value_136)
                            value_137 = int(value_136) & ((1 << 64) - 1)
                            if value_137 < 0 or value_137 >= len(value_134.cells):
                                raise PortableFault(1, None)
                            value_138 = value_134.cells[value_137].get()
                            value_139 = value_138 != 46.0
                            value_132 = value_139
                        value_140 = value_132
                        if value_132:
                            value_141 = local_t2p_l9521_b39e5eb52e_8
                            if value_141 is None:
                                raise PortableFault(1, None)
                            value_142 = value_141.get()
                            value_143 = local_t2p_l9524_4d70b2983f_123
                            value_144 = value_143
                            if math.isnan(value_144):
                                value_144 = 0
                            elif math.isinf(value_144):
                                value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                            else:
                                value_144 = int(value_144)
                            value_145 = int(value_144) & ((1 << 64) - 1)
                            if value_145 < 0 or value_145 >= len(value_142.cells):
                                raise PortableFault(1, None)
                            value_146 = value_142.cells[value_145].get()
                            value_147 = value_146 != 35.0
                            value_140 = value_147
                        value_148 = value_140
                        if value_140:
                            value_149 = local_t2p_l9521_b39e5eb52e_8
                            if value_149 is None:
                                raise PortableFault(1, None)
                            value_150 = value_149.get()
                            value_151 = local_t2p_l9524_4d70b2983f_123
                            value_152 = value_151
                            if math.isnan(value_152):
                                value_152 = 0
                            elif math.isinf(value_152):
                                value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                            else:
                                value_152 = int(value_152)
                            value_153 = int(value_152) & ((1 << 64) - 1)
                            if value_153 < 0 or value_153 >= len(value_150.cells):
                                raise PortableFault(1, None)
                            value_154 = value_150.cells[value_153].get()
                            value_155 = value_154 != 91.0
                            value_148 = value_155
                        value_156 = value_148
                        if value_148:
                            value_157 = local_t2p_l9521_b39e5eb52e_8
                            if value_157 is None:
                                raise PortableFault(1, None)
                            value_158 = value_157.get()
                            value_159 = local_t2p_l9524_4d70b2983f_123
                            value_160 = value_159
                            if math.isnan(value_160):
                                value_160 = 0
                            elif math.isinf(value_160):
                                value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                            else:
                                value_160 = int(value_160)
                            value_161 = int(value_160) & ((1 << 64) - 1)
                            if value_161 < 0 or value_161 >= len(value_158.cells):
                                raise PortableFault(1, None)
                            value_162 = value_158.cells[value_161].get()
                            value_163 = value_162 != 58.0
                            value_156 = value_163
                        value_164 = value_156
                        if value_156:
                            value_165 = local_t2p_l9521_b39e5eb52e_8
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165.get()
                            value_167 = local_t2p_l9524_4d70b2983f_123
                            value_168 = value_167
                            if math.isnan(value_168):
                                value_168 = 0
                            elif math.isinf(value_168):
                                value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                            else:
                                value_168 = int(value_168)
                            value_169 = int(value_168) & ((1 << 64) - 1)
                            if value_169 < 0 or value_169 >= len(value_166.cells):
                                raise PortableFault(1, None)
                            value_170 = value_166.cells[value_169].get()
                            value_171 = value_170 != 61.0
                            value_164 = value_171
                        value_172 = value_164
                        if value_164:
                            value_173 = local_t2p_l9521_b39e5eb52e_8
                            if value_173 is None:
                                raise PortableFault(1, None)
                            value_174 = value_173.get()
                            value_175 = local_t2p_l9524_4d70b2983f_123
                            value_176 = value_175
                            if math.isnan(value_176):
                                value_176 = 0
                            elif math.isinf(value_176):
                                value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                            else:
                                value_176 = int(value_176)
                            value_177 = int(value_176) & ((1 << 64) - 1)
                            if value_177 < 0 or value_177 >= len(value_174.cells):
                                raise PortableFault(1, None)
                            value_178 = value_174.cells[value_177].get()
                            value_179 = value_178 != 93.0
                            value_172 = value_179
                        value_180 = value_172
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_180:
                        break
                    try:
                        try:
                            value_181 = local_t2p_l9524_4d70b2983f_123
                            value_182 = value_181 + 1.0
                            local_t2p_l9524_4d70b2983f_123 = value_182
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
                value_183 = local_t2p_l9521_b39e5eb52e_8
                if value_183 is None:
                    raise PortableFault(1, None)
                value_184 = value_183.get()
                _stmt_stack[-1].append(value_184)
                value_185 = local_t2p_l9522_8dec0ef0b2_43
                value_186 = value_185
                if math.isnan(value_186):
                    value_186 = 0
                elif math.isinf(value_186):
                    value_186 = ((1 << 64) - 1) if value_186 > 0 else 0
                else:
                    value_186 = int(value_186)
                value_187 = int(value_186) & ((1 << 64) - 1)
                value_188 = local_t2p_l9524_4d70b2983f_123
                value_189 = value_188
                if math.isnan(value_189):
                    value_189 = 0
                elif math.isinf(value_189):
                    value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                else:
                    value_189 = int(value_189)
                value_190 = int(value_189) & ((1 << 64) - 1)
                if value_187 < 0 or value_190 < value_187 or value_190 > len(value_184.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_191 = _roots.keep(bytearray())
                for value_192 in range(value_187, value_190):
                    value_193 = _roots.keep(value_184.cells[value_192].get())
                    if not (0 <= value_193 <= 65535) or int(value_193) != value_193:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_194 = int(value_193)
                    value_191.append(value_194 & 255)
                    value_191.append(value_194 >> 8)
                try:
                    value_195 = value_191.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_195
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d(state, local_t2p_l9608_bc1ec22ebd_0) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d, unit_2287a2607fec
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_17_1eb10af67d = True
    with state._heap.frame(state, (local_t2p_l9608_bc1ec22ebd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_2287a2607fec.fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a(state)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786(state, local_t2p_l9636_1e30f60dc4_0, local_t2p_l9637_88d43a482c_1, local_t2p_l9638_266b00fd9c_2, local_t2p_l9639_1bb1ba498a_3, local_t2p_l9640_04cbc1d247_4):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786, unit_557cc4ea44b0, unit_5d0161522735, unit_a3f5c78ce292, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_ca9d0aa8d6b4, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_4 as unit_5d0161522735
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_627836c786 = True
    with state._heap.frame(state, (local_t2p_l9636_1e30f60dc4_0, local_t2p_l9637_88d43a482c_1, local_t2p_l9638_266b00fd9c_2, local_t2p_l9639_1bb1ba498a_3, local_t2p_l9640_04cbc1d247_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l9637_88d43a482c_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l9639_1bb1ba498a_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("Element")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_7, value_10, value_11)
                local_t2p_l9641_86c12bef86_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l9637_88d43a482c_1.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9641_86c12bef86_12
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                value_23 = local_t2p_l9638_266b00fd9c_2.get()
                value_24 = value_22 != value_23
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l9639_1bb1ba498a_3.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("style")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l9642_db9d99bce9_31 = value_31
                _roots.scopes[-1].append(local_t2p_l9642_db9d99bce9_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l9636_1e30f60dc4_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9636_1e30f60dc4_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9642_db9d99bce9_31
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_5d0161522735.fn_t2p_rt_browser_style_ts_state_10496____82d5921842(state, value_36, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l9640_04cbc1d247_4.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = 0.0
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_46 = value_43.cells[value_45].get()
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5(state, value_34, value_41, value_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_50)
                _roots.operands[0].append(value_50)
                return value_50
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9(state, local_t2p_l9708_659ef8ce7c_0, local_t2p_l9709_58fc0a4ad9_1, local_t2p_l9710_0e8eb1da1c_2, local_t2p_l9711_8d8e62898b_3, local_t2p_l9712_fc14757a25_4, local_t2p_l9713_4c608c8910_5):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9, unit_51fda80c043a, unit_978244ecfe9e, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9 = True
    with state._heap.frame(state, (local_t2p_l9708_659ef8ce7c_0, local_t2p_l9709_58fc0a4ad9_1, local_t2p_l9710_0e8eb1da1c_2, local_t2p_l9711_8d8e62898b_3, local_t2p_l9712_fc14757a25_4, local_t2p_l9713_4c608c8910_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9713_4c608c8910_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_11, value_12)
                local_t2p_l9714_4094e9e605_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l9714_4094e9e605_13
                value_16 = value_15 == "background-color"
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l9708_659ef8ce7c_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l9712_fc14757a25_4.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_20 = value_17.invoke(value_19)
                        _stmt_stack[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l9714_4094e9e605_13
                value_22 = value_21 == "visibility"
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l9714_4094e9e605_13
                    value_25 = value_24 == "scroll-padding-top"
                    value_23 = value_25
                value_26 = value_23
                if not value_23:
                    value_27 = local_t2p_l9714_4094e9e605_13
                    value_28 = value_27 == "scroll-padding-bottom"
                    value_26 = value_28
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l9709_58fc0a4ad9_1.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l9712_fc14757a25_4.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l9714_4094e9e605_13
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_33 = value_29.invoke(value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        _roots.operands[0].append(value_33)
                        return value_33
                    except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l9715_81875d1ff7_33 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_35 = local_t2p_l9715_81875d1ff7_33
                            value_36 = local_t2p_l9710_0e8eb1da1c_2.get()
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = len(value_37.cells)
                            value_39 = int(value_38) & ((1 << 64) - 1)
                            value_40 = float(value_39)
                            value_41 = value_35 < value_40
                            value_42 = value_41
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_42:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l9714_4094e9e605_13
                                value_44 = local_t2p_l9710_0e8eb1da1c_2.get()
                                _stmt_stack[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l9715_81875d1ff7_33
                                value_47 = value_46
                                if math.isnan(value_47):
                                    value_47 = 0
                                elif math.isinf(value_47):
                                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                else:
                                    value_47 = int(value_47)
                                value_48 = int(value_47) & ((1 << 64) - 1)
                                if value_48 < 0 or value_48 >= len(value_45.cells):
                                    raise PortableFault(1, None)
                                value_49 = value_45.cells[value_48].get()
                                value_50 = value_43 == value_49
                                if value_50:
                                    with _roots.heap.statement_context:
                                        value_51 = local_t2p_l9711_8d8e62898b_3.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l9712_fc14757a25_4.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l9715_81875d1ff7_33
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_51.invoke(value_53, value_54)
                                        _stmt_stack[-1].append(value_55)
                                        _roots.operands[0].append(value_55)
                                        return value_55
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
                                value_56 = local_t2p_l9715_81875d1ff7_33
                                value_57 = value_56 + 1.0
                                local_t2p_l9715_81875d1ff7_33 = value_57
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
                value_58 = _Cell("t2p: requested computed CSS property is not bound")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_58)
                _stmt_stack[-1].append(value_59)
                _roots.operands[0].append(value_59)
                return value_59
            except (_Return, _Thrown) as _stmt_error:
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
