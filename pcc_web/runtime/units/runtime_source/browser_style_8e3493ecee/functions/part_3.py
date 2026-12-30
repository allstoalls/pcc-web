# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca = False
def fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca(state, local_t2p_l9330_cda4d99a90_0) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca"
    global _linked_fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca, unit_42e4f92d4c43, unit_c5fed1039dd5, unit_ca9d0aa8d6b4, unit_eb829ee37b31, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_style_ts_surfaceSupports__36f9d6cdca = True
    with state._heap.frame(state, (local_t2p_l9330_cda4d99a90_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l9330_cda4d99a90_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l9331_d0abc7ef93_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l9331_d0abc7ef93_5)
                    value_8 = value_7
                local_t2p_l9332_3ebe42585f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l9332_3ebe42585f_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l9332_3ebe42585f_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 < 13.0
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l9332_3ebe42585f_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = 0.0
                    if math.isnan(value_19):
                        value_19 = 0
                    elif math.isinf(value_19):
                        value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                    else:
                        value_19 = int(value_19)
                    value_20 = int(value_19) & ((1 << 64) - 1)
                    value_21 = 9.0
                    if math.isnan(value_21):
                        value_21 = 0
                    elif math.isinf(value_21):
                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                    else:
                        value_21 = int(value_21)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    if value_20 < 0 or value_22 < value_20 or value_22 > len(value_18.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_23 = _roots.keep(bytearray())
                    for value_24 in range(value_20, value_22):
                        value_25 = _roots.keep(value_18.cells[value_24].get())
                        if not (0 <= value_25 <= 65535) or int(value_25) != value_25:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_26 = int(value_25)
                        value_23.append(value_26 & 255)
                        value_23.append(value_26 >> 8)
                    try:
                        value_27 = value_23.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_28 = value_27 != "@supports"
                    value_16 = value_28
                value_29 = value_16
                if not value_16:
                    value_30 = local_t2p_l9332_3ebe42585f_8
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l9332_3ebe42585f_8
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = len(value_33.cells)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    value_36 = float(value_35)
                    value_37 = value_36 - 1.0
                    value_38 = value_37
                    if math.isnan(value_38):
                        value_38 = 0
                    elif math.isinf(value_38):
                        value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                    else:
                        value_38 = int(value_38)
                    value_39 = int(value_38) & ((1 << 64) - 1)
                    if value_39 < 0 or value_39 >= len(value_31.cells):
                        raise PortableFault(1, None)
                    value_40 = value_31.cells[value_39].get()
                    value_41 = value_40 != 41.0
                    value_29 = value_41
                if value_29:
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
                local_t2p_l9333_21ab36bba2_41 = 9.0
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
                        value_43 = local_t2p_l9333_21ab36bba2_41
                        value_44 = local_t2p_l9332_3ebe42585f_8
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = len(value_45.cells)
                        value_47 = int(value_46) & ((1 << 64) - 1)
                        value_48 = float(value_47)
                        value_49 = value_43 < value_48
                        value_50 = value_49
                        if value_49:
                            value_51 = local_t2p_l9332_3ebe42585f_8
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l9333_21ab36bba2_41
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
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_57)
                            value_50 = value_58
                        value_59 = value_50
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_59:
                        break
                    try:
                        try:
                            value_60 = local_t2p_l9333_21ab36bba2_41
                            value_61 = value_60 + 1.0
                            local_t2p_l9333_21ab36bba2_41 = value_61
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
                value_62 = local_t2p_l9332_3ebe42585f_8
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l9333_21ab36bba2_41
                value_65 = value_64
                if math.isnan(value_65):
                    value_65 = 0
                elif math.isinf(value_65):
                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                else:
                    value_65 = int(value_65)
                value_66 = int(value_65) & ((1 << 64) - 1)
                if value_66 < 0 or value_66 >= len(value_63.cells):
                    raise PortableFault(1, None)
                value_67 = value_63.cells[value_66].get()
                value_68 = value_67 != 40.0
                if value_68:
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
                value_69 = local_t2p_l9333_21ab36bba2_41
                value_70 = value_69 + 1.0
                local_t2p_l9334_28629a63b6_70 = value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_72 = local_t2p_l9334_28629a63b6_70
                        value_73 = local_t2p_l9332_3ebe42585f_8
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73.get()
                        value_75 = len(value_74.cells)
                        value_76 = int(value_75) & ((1 << 64) - 1)
                        value_77 = float(value_76)
                        value_78 = value_72 < value_77
                        value_79 = value_78
                        if value_78:
                            value_80 = local_t2p_l9332_3ebe42585f_8
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            value_82 = local_t2p_l9334_28629a63b6_70
                            value_83 = value_82
                            if math.isnan(value_83):
                                value_83 = 0
                            elif math.isinf(value_83):
                                value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                            else:
                                value_83 = int(value_83)
                            value_84 = int(value_83) & ((1 << 64) - 1)
                            if value_84 < 0 or value_84 >= len(value_81.cells):
                                raise PortableFault(1, None)
                            value_85 = value_81.cells[value_84].get()
                            value_86 = value_85 != 58.0
                            value_79 = value_86
                        value_87 = value_79
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_87:
                        break
                    try:
                        try:
                            value_88 = local_t2p_l9334_28629a63b6_70
                            value_89 = value_88 + 1.0
                            local_t2p_l9334_28629a63b6_70 = value_89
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
                value_90 = local_t2p_l9334_28629a63b6_70
                value_91 = local_t2p_l9332_3ebe42585f_8
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91.get()
                _stmt_stack[-1].append(value_92)
                value_93 = len(value_92.cells)
                value_94 = int(value_93) & ((1 << 64) - 1)
                value_95 = float(value_94)
                value_96 = value_90 == value_95
                value_97 = value_96
                if not value_96:
                    value_98 = local_t2p_l9332_3ebe42585f_8
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = local_t2p_l9333_21ab36bba2_41
                    value_101 = value_100 + 1.0
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = local_t2p_l9334_28629a63b6_70
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_99, value_102, value_104)
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_106)
                    value_108 = value_107 != "corner-shape"
                    value_97 = value_108
                if value_97:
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
            _stmt_stack.append([])
            try:
                value_109 = local_t2p_l9332_3ebe42585f_8
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = local_t2p_l9334_28629a63b6_70
                value_112 = value_111 + 1.0
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l9332_3ebe42585f_8
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114.get()
                _stmt_stack[-1].append(value_115)
                value_116 = len(value_115.cells)
                value_117 = int(value_116) & ((1 << 64) - 1)
                value_118 = float(value_117)
                value_119 = value_118 - 1.0
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_110, value_113, value_120)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_122)
                local_t2p_l9335_a36d7aefd6_123 = value_123
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = local_t2p_l9335_a36d7aefd6_123
                value_126 = value_125 == "round"
                value_127 = value_126
                if not value_126:
                    value_128 = local_t2p_l9335_a36d7aefd6_123
                    value_129 = value_128 == "squircle"
                    value_127 = value_129
                if value_127:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_130 = local_t2p_l9335_a36d7aefd6_123
                        value_131 = value_130.encode('utf-16-le')
                        def value_132(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_133 = value_132(value_131)
                        local_t2p_l9336_1afba73ba2_133 = _roots.bind(_Cell(value_133))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_135 = _roots.keep(local_t2p_l9336_1afba73ba2_133)
                    value_136 = value_135
                local_t2p_l9337_10177eb7ce_136 = value_136
                _roots.scopes[-1].append(local_t2p_l9337_10177eb7ce_136)
            except (_Return, _Thrown) as _stmt_error:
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
                value_138 = local_t2p_l9337_10177eb7ce_136
                if value_138 is None:
                    raise PortableFault(1, None)
                value_139 = value_138.get()
                _stmt_stack[-1].append(value_139)
                value_140 = len(value_139.cells)
                value_141 = int(value_140) & ((1 << 64) - 1)
                value_142 = float(value_141)
                value_143 = value_142 < 15.0
                value_144 = value_143
                if not value_143:
                    value_145 = local_t2p_l9337_10177eb7ce_136
                    if value_145 is None:
                        raise PortableFault(1, None)
                    value_146 = value_145.get()
                    _stmt_stack[-1].append(value_146)
                    value_147 = 0.0
                    if math.isnan(value_147):
                        value_147 = 0
                    elif math.isinf(value_147):
                        value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                    else:
                        value_147 = int(value_147)
                    value_148 = int(value_147) & ((1 << 64) - 1)
                    value_149 = 13.0
                    if math.isnan(value_149):
                        value_149 = 0
                    elif math.isinf(value_149):
                        value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                    else:
                        value_149 = int(value_149)
                    value_150 = int(value_149) & ((1 << 64) - 1)
                    if value_148 < 0 or value_150 < value_148 or value_150 > len(value_146.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_151 = _roots.keep(bytearray())
                    for value_152 in range(value_148, value_150):
                        value_153 = _roots.keep(value_146.cells[value_152].get())
                        if not (0 <= value_153 <= 65535) or int(value_153) != value_153:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_154 = int(value_153)
                        value_151.append(value_154 & 255)
                        value_151.append(value_154 >> 8)
                    try:
                        value_155 = value_151.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_156 = value_155 != "superellipse("
                    value_144 = value_156
                value_157 = value_144
                if not value_144:
                    value_158 = local_t2p_l9337_10177eb7ce_136
                    if value_158 is None:
                        raise PortableFault(1, None)
                    value_159 = value_158.get()
                    _stmt_stack[-1].append(value_159)
                    value_160 = local_t2p_l9337_10177eb7ce_136
                    if value_160 is None:
                        raise PortableFault(1, None)
                    value_161 = value_160.get()
                    _stmt_stack[-1].append(value_161)
                    value_162 = len(value_161.cells)
                    value_163 = int(value_162) & ((1 << 64) - 1)
                    value_164 = float(value_163)
                    value_165 = value_164 - 1.0
                    value_166 = value_165
                    if math.isnan(value_166):
                        value_166 = 0
                    elif math.isinf(value_166):
                        value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                    else:
                        value_166 = int(value_166)
                    value_167 = int(value_166) & ((1 << 64) - 1)
                    if value_167 < 0 or value_167 >= len(value_159.cells):
                        raise PortableFault(1, None)
                    value_168 = value_159.cells[value_167].get()
                    value_169 = value_168 != 41.0
                    value_157 = value_169
                if value_157:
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
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l9337_10177eb7ce_136
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(13.0)
                _stmt_stack[-1].append(value_172)
                value_173 = local_t2p_l9337_10177eb7ce_136
                if value_173 is None:
                    raise PortableFault(1, None)
                value_174 = value_173.get()
                _stmt_stack[-1].append(value_174)
                value_175 = len(value_174.cells)
                value_176 = int(value_175) & ((1 << 64) - 1)
                value_177 = float(value_176)
                value_178 = value_177 - 1.0
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_171, value_172, value_179)
                local_t2p_l9338_ba94e39e4e_180 = value_180
            except (_Return, _Thrown) as _stmt_error:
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
                value_182 = local_t2p_l9338_ba94e39e4e_180
                value_183 = value_182 == ""
                if value_183:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_184 = local_t2p_l9338_ba94e39e4e_180
                        value_185 = value_184.encode('utf-16-le')
                        def value_186(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_187 = value_186(value_185)
                        local_t2p_l9339_f9f72921d9_187 = _roots.bind(_Cell(value_187))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = _roots.keep(local_t2p_l9339_f9f72921d9_187)
                    value_190 = value_189
                local_t2p_l9340_0cb725e9bf_190 = value_190
                _roots.scopes[-1].append(local_t2p_l9340_0cb725e9bf_190)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l9341_b8872be853_191 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9342_2e2895979d_192 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9343_6d2a56c4c7_193 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_195 = local_t2p_l9343_6d2a56c4c7_193
                            value_196 = local_t2p_l9340_0cb725e9bf_190
                            if value_196 is None:
                                raise PortableFault(1, None)
                            value_197 = value_196.get()
                            value_198 = len(value_197.cells)
                            value_199 = int(value_198) & ((1 << 64) - 1)
                            value_200 = float(value_199)
                            value_201 = value_195 < value_200
                            value_202 = value_201
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_202:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_203 = local_t2p_l9343_6d2a56c4c7_193
                                value_204 = value_203 == 0.0
                                value_205 = value_204
                                if value_204:
                                    value_206 = local_t2p_l9340_0cb725e9bf_190
                                    if value_206 is None:
                                        raise PortableFault(1, None)
                                    value_207 = value_206.get()
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = local_t2p_l9343_6d2a56c4c7_193
                                    value_209 = value_208
                                    if math.isnan(value_209):
                                        value_209 = 0
                                    elif math.isinf(value_209):
                                        value_209 = ((1 << 64) - 1) if value_209 > 0 else 0
                                    else:
                                        value_209 = int(value_209)
                                    value_210 = int(value_209) & ((1 << 64) - 1)
                                    if value_210 < 0 or value_210 >= len(value_207.cells):
                                        raise PortableFault(1, None)
                                    value_211 = value_207.cells[value_210].get()
                                    value_212 = value_211 == 43.0
                                    value_205 = value_212
                                if value_205:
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
                                value_213 = local_t2p_l9340_0cb725e9bf_190
                                if value_213 is None:
                                    raise PortableFault(1, None)
                                value_214 = value_213.get()
                                _stmt_stack[-1].append(value_214)
                                value_215 = local_t2p_l9343_6d2a56c4c7_193
                                value_216 = value_215
                                if math.isnan(value_216):
                                    value_216 = 0
                                elif math.isinf(value_216):
                                    value_216 = ((1 << 64) - 1) if value_216 > 0 else 0
                                else:
                                    value_216 = int(value_216)
                                value_217 = int(value_216) & ((1 << 64) - 1)
                                if value_217 < 0 or value_217 >= len(value_214.cells):
                                    raise PortableFault(1, None)
                                value_218 = value_214.cells[value_217].get()
                                value_219 = value_218 == 46.0
                                value_220 = value_219
                                if value_219:
                                    value_221 = local_t2p_l9341_b8872be853_191
                                    value_222 = not (value_221)
                                    value_220 = value_222
                                value_223 = value_220
                                if value_220:
                                    value_224 = local_t2p_l9343_6d2a56c4c7_193
                                    value_225 = value_224 + 1.0
                                    value_226 = local_t2p_l9340_0cb725e9bf_190
                                    if value_226 is None:
                                        raise PortableFault(1, None)
                                    value_227 = value_226.get()
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = len(value_227.cells)
                                    value_229 = int(value_228) & ((1 << 64) - 1)
                                    value_230 = float(value_229)
                                    value_231 = value_225 < value_230
                                    value_223 = value_231
                                if value_223:
                                    try:
                                        local_t2p_l9341_b8872be853_191 = True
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
                                value_232 = local_t2p_l9340_0cb725e9bf_190
                                if value_232 is None:
                                    raise PortableFault(1, None)
                                value_233 = value_232.get()
                                _stmt_stack[-1].append(value_233)
                                value_234 = local_t2p_l9343_6d2a56c4c7_193
                                value_235 = value_234
                                if math.isnan(value_235):
                                    value_235 = 0
                                elif math.isinf(value_235):
                                    value_235 = ((1 << 64) - 1) if value_235 > 0 else 0
                                else:
                                    value_235 = int(value_235)
                                value_236 = int(value_235) & ((1 << 64) - 1)
                                if value_236 < 0 or value_236 >= len(value_233.cells):
                                    raise PortableFault(1, None)
                                value_237 = value_233.cells[value_236].get()
                                value_238 = value_237 < 48.0
                                value_239 = value_238
                                if not value_238:
                                    value_240 = local_t2p_l9340_0cb725e9bf_190
                                    if value_240 is None:
                                        raise PortableFault(1, None)
                                    value_241 = value_240.get()
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = local_t2p_l9343_6d2a56c4c7_193
                                    value_243 = value_242
                                    if math.isnan(value_243):
                                        value_243 = 0
                                    elif math.isinf(value_243):
                                        value_243 = ((1 << 64) - 1) if value_243 > 0 else 0
                                    else:
                                        value_243 = int(value_243)
                                    value_244 = int(value_243) & ((1 << 64) - 1)
                                    if value_244 < 0 or value_244 >= len(value_241.cells):
                                        raise PortableFault(1, None)
                                    value_245 = value_241.cells[value_244].get()
                                    value_246 = value_245 > 57.0
                                    value_239 = value_246
                                if value_239:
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
                                value_247 = local_t2p_l9342_2e2895979d_192
                                value_248 = value_247 + 1.0
                                local_t2p_l9342_2e2895979d_192 = value_248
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
                                value_249 = local_t2p_l9343_6d2a56c4c7_193
                                value_250 = value_249 + 1.0
                                local_t2p_l9343_6d2a56c4c7_193 = value_250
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
                value_251 = local_t2p_l9342_2e2895979d_192
                value_252 = value_251 == 0.0
                if value_252:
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
            _stmt_stack.append([])
            try:
                value_253 = local_t2p_l9338_ba94e39e4e_180
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_256)
                local_t2p_l9344_c283ec7c2b_257 = value_257
            except (_Return, _Thrown) as _stmt_error:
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
                value_259 = local_t2p_l9344_c283ec7c2b_257
                value_260 = value_259 >= 0.0
                value_261 = value_260
                if value_260:
                    value_262 = local_t2p_l9344_c283ec7c2b_257
                    value_263 = value_262 <= 8.0
                    value_261 = value_263
                return value_261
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a(state, local_t2p_l9676_962fca6f0a_0, local_t2p_l9677_781eab052d_1, local_t2p_l9678_36e807c093_2, local_t2p_l9679_e5ce4b2083_3, local_t2p_l9680_baa2c24bad_4, local_t2p_l9681_a9c8bde7ce_5, local_t2p_l9682_078fa7f0bb_6):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a, unit_6246d272c105, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a = True
    with state._heap.frame(state, (local_t2p_l9676_962fca6f0a_0, local_t2p_l9677_781eab052d_1, local_t2p_l9678_36e807c093_2, local_t2p_l9679_e5ce4b2083_3, local_t2p_l9680_baa2c24bad_4, local_t2p_l9681_a9c8bde7ce_5, local_t2p_l9682_078fa7f0bb_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l9681_a9c8bde7ce_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9680_baa2c24bad_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_10, value_13)
                value_15 = not (value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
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
                value_18 = local_t2p_l9677_781eab052d_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9679_e5ce4b2083_3.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9676_962fca6f0a_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9682_078fa7f0bb_6.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9678_36e807c093_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c(state, value_19, value_21, value_23, value_25, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9(state, local_t2p_l9827_2e413aeb3d_0, local_t2p_l9828_42b72d4aff_1, local_t2p_l9829_bdd69b4d3d_2, local_t2p_l9830_2e01977217_3) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9 = True
    with state._heap.frame(state, (local_t2p_l9827_2e413aeb3d_0, local_t2p_l9828_42b72d4aff_1, local_t2p_l9829_bdd69b4d3d_2, local_t2p_l9830_2e01977217_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l9829_bdd69b4d3d_2.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l9827_2e413aeb3d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9830_2e01977217_3.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9828_42b72d4aff_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674(state, value_8, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = value_6.capacity
                try:
                    value_6.cells.append(_Cell(value_14))
                    value_16 = len(value_6.cells)
                    value_6.capacity = value_15 if value_16 <= value_15 else max(value_16, max(1, value_15 * 2))
                    if value_6.capacity != value_15:
                        value_6.owner = object()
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
