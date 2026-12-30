# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_style_ts_gridAxis_1955____f6f21b95ae(state, local_t2p_l9087_ec677f0f77_0) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_gridAxis_1955____f6f21b95ae"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l9087_ec677f0f77_0.get()
            value_3 = value_2 == "grid-row"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l9087_ec677f0f77_0.get()
                value_6 = value_5 == "grid-column"
                value_4 = value_6
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l9087_ec677f0f77_0, _leaf_result))

_linked_fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36 = False
def fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36(state, local_t2p_l9157_38e42c5609_0):
    "Generated function: fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36"
    global _linked_fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36, unit_2287a2607fec, unit_42e4f92d4c43, unit_98bdfc8f3ce0, unit_9c9d60352db0, unit_ca9d0aa8d6b4, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36 = True
    with state._heap.frame(state, (local_t2p_l9157_38e42c5609_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l9157_38e42c5609_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l9158_5472d421f7_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l9158_5472d421f7_5)
                    value_8 = value_7
                local_t2p_l9159_be17f81614_8 = value_8
                _roots.scopes[-1].append(local_t2p_l9159_be17f81614_8)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = _Vector([], 0)
                        local_t2p_l9160_96eb405dc3_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l9160_96eb405dc3_10)
                    value_13 = value_12
                local_t2p_l9161_787a29d988_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = _Vector([], 0)
                        local_t2p_l9162_cb997b9e13_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l9162_cb997b9e13_15)
                    value_18 = value_17
                local_t2p_l9163_ce97d360e1_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l9164_624d10dd62_19 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9165_861c2a3722_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_22 = local_t2p_l9165_861c2a3722_20
                            value_23 = local_t2p_l9159_be17f81614_8
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_22 <= value_27
                            value_29 = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l9165_861c2a3722_20
                                value_31 = local_t2p_l9159_be17f81614_8
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = len(value_32.cells)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                value_35 = float(value_34)
                                value_36 = value_30 < value_35
                                value_37 = value_36
                                if value_36:
                                    value_38 = local_t2p_l9159_be17f81614_8
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l9165_861c2a3722_20
                                    value_41 = value_40
                                    if math.isnan(value_41):
                                        value_41 = 0
                                    elif math.isinf(value_41):
                                        value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                    else:
                                        value_41 = int(value_41)
                                    value_42 = int(value_41) & ((1 << 64) - 1)
                                    if value_42 < 0 or value_42 >= len(value_39.cells):
                                        raise PortableFault(1, None)
                                    value_43 = value_39.cells[value_42].get()
                                    value_44 = value_43 != 59.0
                                    value_37 = value_44
                                if value_37:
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
                                value_45 = local_t2p_l9164_624d10dd62_19
                                local_t2p_l9166_20c952cb08_45 = value_45
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                while True:
                                    try:
                                        value_47 = local_t2p_l9166_20c952cb08_45
                                        value_48 = local_t2p_l9165_861c2a3722_20
                                        value_49 = value_47 < value_48
                                        value_50 = value_49
                                        if value_49:
                                            value_51 = local_t2p_l9159_be17f81614_8
                                            if value_51 is None:
                                                raise PortableFault(1, None)
                                            value_52 = value_51.get()
                                            value_53 = local_t2p_l9166_20c952cb08_45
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
                                            value_57 = value_56 != 58.0
                                            value_50 = value_57
                                        value_58 = value_50
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_58:
                                        break
                                    try:
                                        def value_59():
                                            nonlocal local_t2p_l9164_624d10dd62_19, local_t2p_l9165_861c2a3722_20, local_t2p_l9166_20c952cb08_45
                                            try:
                                                value_60 = local_t2p_l9166_20c952cb08_45
                                                value_61 = value_60 + 1.0
                                                local_t2p_l9166_20c952cb08_45 = value_61
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_59()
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
                            with _roots.heap.statement_context:
                                value_62 = local_t2p_l9166_20c952cb08_45
                                value_63 = local_t2p_l9165_861c2a3722_20
                                value_64 = value_62 < value_63
                                if value_64:
                                    _stmt_stack.append([])
                                    try:
                                        value_65 = local_t2p_l9159_be17f81614_8
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = local_t2p_l9164_624d10dd62_19
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = local_t2p_l9166_20c952cb08_45
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_66, value_68, value_70)
                                        local_t2p_l9167_99a3a9db11_71 = value_71
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_73 = local_t2p_l9167_99a3a9db11_71
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_74)
                                        if value_75:
                                            value_77 = local_t2p_l9167_99a3a9db11_71
                                            value_76 = value_77
                                        else:
                                            value_78 = local_t2p_l9167_99a3a9db11_71
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_79)
                                            value_76 = value_80
                                        local_t2p_l9168_e6e9b75ae8_80 = value_76
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_82 = local_t2p_l9166_20c952cb08_45
                                        value_83 = value_82 + 1.0
                                        local_t2p_l9169_207db8dc79_83 = value_83
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_85 = local_t2p_l9169_207db8dc79_83
                                                value_86 = local_t2p_l9165_861c2a3722_20
                                                value_87 = value_85 < value_86
                                                value_88 = value_87
                                                if value_87:
                                                    value_89 = local_t2p_l9159_be17f81614_8
                                                    if value_89 is None:
                                                        raise PortableFault(1, None)
                                                    value_90 = value_89.get()
                                                    value_91 = local_t2p_l9169_207db8dc79_83
                                                    value_92 = value_91
                                                    if math.isnan(value_92):
                                                        value_92 = 0
                                                    elif math.isinf(value_92):
                                                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                                    else:
                                                        value_92 = int(value_92)
                                                    value_93 = int(value_92) & ((1 << 64) - 1)
                                                    if value_93 < 0 or value_93 >= len(value_90.cells):
                                                        raise PortableFault(1, None)
                                                    value_94 = value_90.cells[value_93].get()
                                                    value_95 = value_94 != 33.0
                                                    value_88 = value_95
                                                value_96 = value_88
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_96:
                                                break
                                            try:
                                                def value_97():
                                                    nonlocal local_t2p_l9164_624d10dd62_19, local_t2p_l9165_861c2a3722_20, local_t2p_l9166_20c952cb08_45, local_t2p_l9167_99a3a9db11_71, local_t2p_l9168_e6e9b75ae8_80, local_t2p_l9169_207db8dc79_83
                                                    try:
                                                        value_98 = local_t2p_l9169_207db8dc79_83
                                                        value_99 = value_98 + 1.0
                                                        local_t2p_l9169_207db8dc79_83 = value_99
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
                                    _stmt_stack.append([])
                                    try:
                                        value_100 = local_t2p_l9159_be17f81614_8
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = local_t2p_l9166_20c952cb08_45
                                        value_103 = value_102 + 1.0
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l9169_207db8dc79_83
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_101, value_104, value_106)
                                        local_t2p_l9170_a2156f9dcc_107 = value_107
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_109 = local_t2p_l9169_207db8dc79_83
                                        value_110 = local_t2p_l9165_861c2a3722_20
                                        value_111 = value_109 < value_110
                                        value_112 = value_111
                                        if value_111:
                                            value_113 = local_t2p_l9159_be17f81614_8
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = local_t2p_l9169_207db8dc79_83
                                            value_116 = value_115 + 1.0
                                            value_117 = _Cell(value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = local_t2p_l9165_861c2a3722_20
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_114, value_117, value_119)
                                            value_121 = _Cell(value_120)
                                            _stmt_stack[-1].append(value_121)
                                            value_122 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_121)
                                            value_123 = value_122 == "important"
                                            value_112 = value_123
                                        local_t2p_l9171_34df25cc0a_123 = value_112
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_125 = local_t2p_l9168_e6e9b75ae8_80
                                        value_126 = value_125 != ""
                                        value_127 = value_126
                                        if value_126:
                                            value_128 = local_t2p_l9170_a2156f9dcc_107
                                            value_129 = value_128 != ""
                                            value_127 = value_129
                                        value_130 = value_127
                                        if value_127:
                                            value_131 = local_t2p_l9169_207db8dc79_83
                                            value_132 = local_t2p_l9165_861c2a3722_20
                                            value_133 = value_131 == value_132
                                            value_134 = value_133
                                            if not value_133:
                                                value_135 = local_t2p_l9171_34df25cc0a_123
                                                value_134 = value_135
                                            value_130 = value_134
                                        if value_130:
                                            def value_136():
                                                nonlocal local_t2p_l9164_624d10dd62_19, local_t2p_l9165_861c2a3722_20, local_t2p_l9166_20c952cb08_45, local_t2p_l9167_99a3a9db11_71, local_t2p_l9168_e6e9b75ae8_80, local_t2p_l9169_207db8dc79_83, local_t2p_l9170_a2156f9dcc_107, local_t2p_l9171_34df25cc0a_123
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_137 = local_t2p_l9171_34df25cc0a_123
                                                        if value_137:
                                                            value_139 = local_t2p_l9163_ce97d360e1_18.get()
                                                            _stmt_stack[-1].append(value_139)
                                                            value_138 = value_139
                                                        else:
                                                            value_140 = local_t2p_l9161_787a29d988_13.get()
                                                            _stmt_stack[-1].append(value_140)
                                                            value_138 = value_140
                                                        local_t2p_l9172_ee85a8db4e_140 = value_138
                                                        _roots.scopes[-1].append(local_t2p_l9172_ee85a8db4e_140)
                                                    with _roots.heap.statement_context:
                                                        value_142 = local_t2p_l9168_e6e9b75ae8_80
                                                        value_143 = _Cell(value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b(state, value_143)
                                                        if value_144:
                                                            with _roots.heap.statement_context:
                                                                value_145 = local_t2p_l9172_ee85a8db4e_140
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = local_t2p_l9168_e6e9b75ae8_80
                                                                value_148 = _Cell(value_147)
                                                                _stmt_stack[-1].append(value_148)
                                                                value_149 = local_t2p_l9170_a2156f9dcc_107
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = local_t2p_l9171_34df25cc0a_123
                                                                value_152 = _Cell(value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978(state, value_146, value_148, value_150, value_152)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_154 = local_t2p_l9168_e6e9b75ae8_80
                                                                value_155 = _Cell(value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = local_t2p_l9170_a2156f9dcc_107
                                                                value_157 = _Cell(value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = unit_2287a2607fec.fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491(state, value_155, value_157)
                                                                local_t2p_l9173_74ced12a2b_158 = value_158
                                                            with _roots.heap.statement_context:
                                                                value_160 = local_t2p_l9168_e6e9b75ae8_80
                                                                value_161 = value_160 == "overflow"
                                                                if value_161:
                                                                    with _roots.heap.statement_context:
                                                                        value_162 = local_t2p_l9172_ee85a8db4e_140
                                                                        value_163 = _Cell(value_162)
                                                                        _stmt_stack[-1].append(value_163)
                                                                        value_164 = _Cell("overflow-x")
                                                                        _stmt_stack[-1].append(value_164)
                                                                        value_165 = local_t2p_l9173_74ced12a2b_158
                                                                        value_166 = _Cell(value_165)
                                                                        _stmt_stack[-1].append(value_166)
                                                                        value_167 = local_t2p_l9171_34df25cc0a_123
                                                                        value_168 = _Cell(value_167)
                                                                        _stmt_stack[-1].append(value_168)
                                                                        value_169 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_put_7687____064277be36(state, value_163, value_164, value_166, value_168)
                                                                    with _roots.heap.statement_context:
                                                                        value_170 = local_t2p_l9172_ee85a8db4e_140
                                                                        value_171 = _Cell(value_170)
                                                                        _stmt_stack[-1].append(value_171)
                                                                        value_172 = _Cell("overflow-y")
                                                                        _stmt_stack[-1].append(value_172)
                                                                        value_173 = local_t2p_l9173_74ced12a2b_158
                                                                        value_174 = _Cell(value_173)
                                                                        _stmt_stack[-1].append(value_174)
                                                                        value_175 = local_t2p_l9171_34df25cc0a_123
                                                                        value_176 = _Cell(value_175)
                                                                        _stmt_stack[-1].append(value_176)
                                                                        value_177 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_put_7687____064277be36(state, value_171, value_172, value_174, value_176)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_178 = local_t2p_l9173_74ced12a2b_158
                                                                        value_179 = value_178 != ""
                                                                        if value_179:
                                                                            with _roots.heap.statement_context:
                                                                                value_180 = local_t2p_l9172_ee85a8db4e_140
                                                                                value_181 = _Cell(value_180)
                                                                                _stmt_stack[-1].append(value_181)
                                                                                value_182 = local_t2p_l9168_e6e9b75ae8_80
                                                                                value_183 = _Cell(value_182)
                                                                                _stmt_stack[-1].append(value_183)
                                                                                value_184 = local_t2p_l9173_74ced12a2b_158
                                                                                value_185 = _Cell(value_184)
                                                                                _stmt_stack[-1].append(value_185)
                                                                                value_186 = local_t2p_l9171_34df25cc0a_123
                                                                                value_187 = _Cell(value_186)
                                                                                _stmt_stack[-1].append(value_187)
                                                                                value_188 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_put_7687____064277be36(state, value_181, value_183, value_185, value_187)
                                                                        else:
                                                                            pass
                                            value_136()
                                        else:
                                            pass
                                else:
                                    pass
                            try:
                                value_189 = local_t2p_l9165_861c2a3722_20
                                value_190 = value_189 + 1.0
                                local_t2p_l9164_624d10dd62_19 = value_190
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
                                value_191 = local_t2p_l9165_861c2a3722_20
                                value_192 = value_191 + 1.0
                                local_t2p_l9165_861c2a3722_20 = value_192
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
                with _roots.heap.scope_context:
                    try:
                        value_193 = _Vector([], 0)
                        local_t2p_l9174_10fac6f855_193 = _roots.bind(_Cell(value_193))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_195 = _roots.keep(local_t2p_l9174_10fac6f855_193)
                    value_196 = value_195
                local_t2p_l9175_9532f25f03_196 = value_196
                _roots.scopes[-1].append(local_t2p_l9175_9532f25f03_196)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l9176_3731b9050e_197 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_199 = local_t2p_l9176_3731b9050e_197
                            value_200 = local_t2p_l9161_787a29d988_13.get()
                            if value_200 is None:
                                raise PortableFault(1, None)
                            value_201 = value_200.get()
                            value_202 = len(value_201.cells)
                            value_203 = int(value_202) & ((1 << 64) - 1)
                            value_204 = float(value_203)
                            value_205 = value_199 < value_204
                            value_206 = value_205
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_206:
                            break
                        try:
                            try:
                                local_t2p_l9177_1aee9ccc52_206 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l9178_258d5d6fcc_207 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_209 = local_t2p_l9178_258d5d6fcc_207
                                            value_210 = local_t2p_l9163_ce97d360e1_18.get()
                                            if value_210 is None:
                                                raise PortableFault(1, None)
                                            value_211 = value_210.get()
                                            value_212 = len(value_211.cells)
                                            value_213 = int(value_212) & ((1 << 64) - 1)
                                            value_214 = float(value_213)
                                            value_215 = value_209 < value_214
                                            value_216 = value_215
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_216:
                                            break
                                        try:
                                            def value_217():
                                                nonlocal local_t2p_l9164_624d10dd62_19, local_t2p_l9176_3731b9050e_197, local_t2p_l9177_1aee9ccc52_206, local_t2p_l9178_258d5d6fcc_207
                                                with _roots.heap.statement_context:
                                                    value_218 = local_t2p_l9161_787a29d988_13.get()
                                                    _stmt_stack[-1].append(value_218)
                                                    if value_218 is None:
                                                        raise PortableFault(1, None)
                                                    value_219 = value_218.get()
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = local_t2p_l9176_3731b9050e_197
                                                    value_221 = value_220
                                                    if math.isnan(value_221):
                                                        value_221 = 0
                                                    elif math.isinf(value_221):
                                                        value_221 = ((1 << 64) - 1) if value_221 > 0 else 0
                                                    else:
                                                        value_221 = int(value_221)
                                                    value_222 = int(value_221) & ((1 << 64) - 1)
                                                    if value_222 < 0 or value_222 >= len(value_219.cells):
                                                        raise PortableFault(1, None)
                                                    value_223 = value_219.cells[value_222].get()
                                                    _stmt_stack[-1].append(value_223)
                                                    if value_223 is None:
                                                        raise PortableFault(1, None)
                                                    value_224 = value_223.get()
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = (value_224._fields[0].get() if value_224._addressed & (1 << 0) else value_224._fields[0])
                                                    value_226 = local_t2p_l9163_ce97d360e1_18.get()
                                                    _stmt_stack[-1].append(value_226)
                                                    if value_226 is None:
                                                        raise PortableFault(1, None)
                                                    value_227 = value_226.get()
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = local_t2p_l9178_258d5d6fcc_207
                                                    value_229 = value_228
                                                    if math.isnan(value_229):
                                                        value_229 = 0
                                                    elif math.isinf(value_229):
                                                        value_229 = ((1 << 64) - 1) if value_229 > 0 else 0
                                                    else:
                                                        value_229 = int(value_229)
                                                    value_230 = int(value_229) & ((1 << 64) - 1)
                                                    if value_230 < 0 or value_230 >= len(value_227.cells):
                                                        raise PortableFault(1, None)
                                                    value_231 = value_227.cells[value_230].get()
                                                    _stmt_stack[-1].append(value_231)
                                                    if value_231 is None:
                                                        raise PortableFault(1, None)
                                                    value_232 = value_231.get()
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = (value_232._fields[0].get() if value_232._addressed & (1 << 0) else value_232._fields[0])
                                                    value_234 = value_225 == value_233
                                                    if value_234:
                                                        try:
                                                            local_t2p_l9177_1aee9ccc52_206 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_217()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_235():
                                                nonlocal local_t2p_l9164_624d10dd62_19, local_t2p_l9176_3731b9050e_197, local_t2p_l9177_1aee9ccc52_206, local_t2p_l9178_258d5d6fcc_207
                                                try:
                                                    value_236 = local_t2p_l9178_258d5d6fcc_207
                                                    value_237 = value_236 + 1.0
                                                    local_t2p_l9178_258d5d6fcc_207 = value_237
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_235()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_238 = local_t2p_l9177_1aee9ccc52_206
                                value_239 = not (value_238)
                                if value_239:
                                    _stmt_stack.append([])
                                    try:
                                        value_240 = local_t2p_l9175_9532f25f03_196
                                        if value_240 is None:
                                            raise PortableFault(1, None)
                                        value_241 = value_240.get()
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = local_t2p_l9161_787a29d988_13.get()
                                        _stmt_stack[-1].append(value_242)
                                        if value_242 is None:
                                            raise PortableFault(1, None)
                                        value_243 = value_242.get()
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = local_t2p_l9176_3731b9050e_197
                                        value_245 = value_244
                                        if math.isnan(value_245):
                                            value_245 = 0
                                        elif math.isinf(value_245):
                                            value_245 = ((1 << 64) - 1) if value_245 > 0 else 0
                                        else:
                                            value_245 = int(value_245)
                                        value_246 = int(value_245) & ((1 << 64) - 1)
                                        if value_246 < 0 or value_246 >= len(value_243.cells):
                                            raise PortableFault(1, None)
                                        value_247 = value_243.cells[value_246].get()
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = value_241.capacity
                                        try:
                                            value_241.cells.append(_Cell(value_247))
                                            value_249 = len(value_241.cells)
                                            value_241.capacity = value_248 if value_249 <= value_248 else max(value_249, max(1, value_248 * 2))
                                            if value_241.capacity != value_248:
                                                value_241.owner = object()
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
                                value_250 = local_t2p_l9176_3731b9050e_197
                                value_251 = value_250 + 1.0
                                local_t2p_l9176_3731b9050e_197 = value_251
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
                try:
                    local_t2p_l9179_c95f08c213_251 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_253 = local_t2p_l9179_c95f08c213_251
                            value_254 = local_t2p_l9163_ce97d360e1_18.get()
                            if value_254 is None:
                                raise PortableFault(1, None)
                            value_255 = value_254.get()
                            value_256 = len(value_255.cells)
                            value_257 = int(value_256) & ((1 << 64) - 1)
                            value_258 = float(value_257)
                            value_259 = value_253 < value_258
                            value_260 = value_259
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_260:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_261 = local_t2p_l9175_9532f25f03_196
                                if value_261 is None:
                                    raise PortableFault(1, None)
                                value_262 = value_261.get()
                                _stmt_stack[-1].append(value_262)
                                value_263 = local_t2p_l9163_ce97d360e1_18.get()
                                _stmt_stack[-1].append(value_263)
                                if value_263 is None:
                                    raise PortableFault(1, None)
                                value_264 = value_263.get()
                                _stmt_stack[-1].append(value_264)
                                value_265 = local_t2p_l9179_c95f08c213_251
                                value_266 = value_265
                                if math.isnan(value_266):
                                    value_266 = 0
                                elif math.isinf(value_266):
                                    value_266 = ((1 << 64) - 1) if value_266 > 0 else 0
                                else:
                                    value_266 = int(value_266)
                                value_267 = int(value_266) & ((1 << 64) - 1)
                                if value_267 < 0 or value_267 >= len(value_264.cells):
                                    raise PortableFault(1, None)
                                value_268 = value_264.cells[value_267].get()
                                _stmt_stack[-1].append(value_268)
                                value_269 = value_262.capacity
                                try:
                                    value_262.cells.append(_Cell(value_268))
                                    value_270 = len(value_262.cells)
                                    value_262.capacity = value_269 if value_270 <= value_269 else max(value_270, max(1, value_269 * 2))
                                    if value_262.capacity != value_269:
                                        value_262.owner = object()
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
                                value_271 = local_t2p_l9179_c95f08c213_251
                                value_272 = value_271 + 1.0
                                local_t2p_l9179_c95f08c213_251 = value_272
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
                value_273 = local_t2p_l9175_9532f25f03_196
                _roots.operands[0].append(value_273)
                return value_273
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

_linked_fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3 = False
def fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, local_t2p_l9180_603ee8bddd_0, local_t2p_l9181_b306dc2b9e_1):
    "Generated function: fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3"
    global _linked_fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3 = True
    with state._heap.frame(state, (local_t2p_l9180_603ee8bddd_0, local_t2p_l9181_b306dc2b9e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9180_603ee8bddd_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9181_b306dc2b9e_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("style")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_10, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l9182_6ac18b5e81_14 = value_14
                _roots.scopes[-1].append(local_t2p_l9182_6ac18b5e81_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l9182_6ac18b5e81_14
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 == 4
                if value_18:
                    value_20 = local_t2p_l9182_6ac18b5e81_14
                    if value_20.tag != 4:
                        raise PortableFault(1, None)
                    value_21 = value_20._read(0)
                    value_19 = value_21
                else:
                    value_19 = ""
                local_t2p_l9183_034b56cb10_21 = value_19
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l9184_f8535c583c_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l9184_f8535c583c_22
                            value_25 = local_t2p_l9180_603ee8bddd_0.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_24 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_34 = local_t2p_l9180_603ee8bddd_0.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l9184_f8535c583c_22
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
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                                value_44 = local_t2p_l9181_b306dc2b9e_1.get()
                                value_45 = value_43 == value_44
                                if value_45:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_46 = local_t2p_l9180_603ee8bddd_0.get()
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                            if value_48 is None:
                                                raise PortableFault(1, None)
                                            value_49 = value_48.get()
                                            value_50 = local_t2p_l9184_f8535c583c_22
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
                                            local_t2p_l9185_f5cfd502d5_53 = _roots.bind(_Cell(value_53))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_55 = local_t2p_l9185_f5cfd502d5_53.get()
                                            _stmt_stack[-1].append(value_55)
                                            if value_55 is None:
                                                raise PortableFault(1, None)
                                            value_56 = value_55.get()
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                                            value_58 = local_t2p_l9183_034b56cb10_21
                                            value_59 = value_57 != value_58
                                            if value_59:
                                                def value_60():
                                                    nonlocal local_t2p_l9183_034b56cb10_21, local_t2p_l9184_f8535c583c_22
                                                    with _roots.heap.statement_context:
                                                        value_61 = None
                                                        try:
                                                            value_63 = local_t2p_l9185_f5cfd502d5_53.get()
                                                            _stmt_stack[-1].append(value_63)
                                                            if value_63 is None:
                                                                raise PortableFault(1, None)
                                                            value_64 = value_63.get()
                                                            _stmt_stack[-1].append(value_64)
                                                            value_62 = value_64
                                                        except PortableFault as value_65:
                                                            value_61 = value_65
                                                            value_62 = None
                                                        value_66 = local_t2p_l9183_034b56cb10_21
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36(state, value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        if value_61 is not None:
                                                            raise value_61
                                                        value_62._cell(4).value = value_68
                                                    try:
                                                        value_69 = None
                                                        try:
                                                            value_71 = local_t2p_l9185_f5cfd502d5_53.get()
                                                            if value_71 is None:
                                                                raise PortableFault(1, None)
                                                            value_72 = value_71.get()
                                                            value_70 = value_72
                                                        except PortableFault as value_73:
                                                            value_69 = value_73
                                                            value_70 = None
                                                        value_74 = local_t2p_l9183_034b56cb10_21
                                                        if value_69 is not None:
                                                            raise value_69
                                                        value_70._cell(3).value = value_74
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_60()
                                            else:
                                                pass
                                        try:
                                            value_75 = local_t2p_l9185_f5cfd502d5_53.get()
                                            if value_75 is None:
                                                raise PortableFault(1, None)
                                            value_76 = value_75.get()
                                            value_77 = (value_76._fields[4].get() if value_76._addressed & (1 << 4) else value_76._fields[4])
                                            _roots.operands[0].append(value_77)
                                            return value_77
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
                                value_78 = local_t2p_l9184_f8535c583c_22
                                value_79 = value_78 + 1.0
                                local_t2p_l9184_f8535c583c_22 = value_79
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
                value_80 = local_t2p_l9183_034b56cb10_21
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = fn_t2p_rt_browser_style_ts_parseDeclaration_77bedf5f36(state, value_81)
                _stmt_stack[-1].append(value_82)
                _roots.operands[0].append(value_82)
                return value_82
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe = False
def fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe(state, local_t2p_l9215_558c680b41_0, local_t2p_l9216_9ccb021fbf_1, local_t2p_l9217_16caf90fe6_2, local_t2p_l9218_89beddb69b_3):
    "Generated function: fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe"
    global _linked_fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe, unit_1b75432f32d2, unit_2287a2607fec, unit_42e4f92d4c43, unit_4d89f1d7a209, unit_5d0161522735, unit_98bdfc8f3ce0, unit_9c9d60352db0, unit_b1718dedae56, unit_c5fed1039dd5, unit_ca9d0aa8d6b4, unit_d4a918f8e741, unit_eb89fb697373, unit_ec3a391ded23, unit_f3e69b8f1871, unit_f6a110660695
    if not _linked_fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_4 as unit_5d0161522735
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_d as unit_f6a110660695
        _linked_fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe = True
    with state._heap.frame(state, (local_t2p_l9215_558c680b41_0, local_t2p_l9216_9ccb021fbf_1, local_t2p_l9217_16caf90fe6_2, local_t2p_l9218_89beddb69b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l9215_558c680b41_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l9216_9ccb021fbf_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5d0161522735.fn_t2p_rt_browser_style_ts_state_10496____82d5921842(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l9219_030521e77e_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = _Cell("CSSStyleDeclaration")
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9217_16caf90fe6_2.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_12, value_14)
                local_t2p_l9220_635e064023_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l9218_89beddb69b_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l9217_16caf90fe6_2.get()
                value_20 = value_19 == "setProperty"
                if value_20:
                    value_21 = 2.0
                else:
                    value_21 = 1.0
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l9220_635e064023_15
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_18, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l9217_16caf90fe6_2.get()
                value_27 = value_26 == "item"
                if value_27:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l9218_89beddb69b_3.get()
                            _stmt_stack[-1].append(value_28)
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = 0.0
                            if math.isnan(value_30):
                                value_30 = 0
                            elif math.isinf(value_30):
                                value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                            else:
                                value_30 = int(value_30)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            if value_31 < 0 or value_31 >= len(value_29.cells):
                                raise PortableFault(1, None)
                            value_32 = value_29.cells[value_31].get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _storage._copy_722c8d56560652(value_32, False)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_34)
                            local_t2p_l9221_0fc4bb2dcc_35 = value_35
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_37 = local_t2p_l9215_558c680b41_0.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l9219_030521e77e_10.get()
                            _stmt_stack[-1].append(value_39)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_38, value_42)
                            _stmt_stack[-1].append(value_43)
                            local_t2p_l9222_6164ecb3ef_43 = value_43
                            _roots.scopes[-1].append(local_t2p_l9222_6164ecb3ef_43)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_45 = local_t2p_l9221_0fc4bb2dcc_35
                            value_46 = local_t2p_l9222_6164ecb3ef_43
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = len(value_47.cells)
                            value_49 = int(value_48) & ((1 << 64) - 1)
                            value_50 = float(value_49)
                            value_51 = value_45 < value_50
                            if value_51:
                                value_53 = local_t2p_l9222_6164ecb3ef_43
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l9221_0fc4bb2dcc_35
                                value_56 = value_55
                                if math.isnan(value_56):
                                    value_56 = 0
                                elif math.isinf(value_56):
                                    value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                else:
                                    value_56 = int(value_56)
                                value_57 = int(value_56) & ((1 << 64) - 1)
                                if value_57 < 0 or value_57 >= len(value_54.cells):
                                    raise PortableFault(1, None)
                                value_58 = value_54.cells[value_57].get()
                                _stmt_stack[-1].append(value_58)
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                _stmt_stack[-1].append(value_59)
                                value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                                value_52 = value_60
                            else:
                                value_52 = ""
                            value_61 = _Cell(value_52)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_61)
                            _stmt_stack[-1].append(value_62)
                            _roots.operands[0].append(value_62)
                            return value_62
                        except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l9218_89beddb69b_3.get()
                _stmt_stack[-1].append(value_63)
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = 0.0
                if math.isnan(value_65):
                    value_65 = 0
                elif math.isinf(value_65):
                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                else:
                    value_65 = int(value_65)
                value_66 = int(value_65) & ((1 << 64) - 1)
                if value_66 < 0 or value_66 >= len(value_64.cells):
                    raise PortableFault(1, None)
                value_67 = value_64.cells[value_66].get()
                _stmt_stack[-1].append(value_67)
                value_68 = _storage._copy_722c8d56560652(value_67, False)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l9220_635e064023_15
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_69, value_71)
                local_t2p_l9223_add4e3c8c9_72 = value_72
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l9223_add4e3c8c9_72
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_75)
                if value_76:
                    value_78 = local_t2p_l9223_add4e3c8c9_72
                    value_77 = value_78
                else:
                    value_79 = local_t2p_l9223_add4e3c8c9_72
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_80)
                    value_77 = value_81
                local_t2p_l9224_d414c61294_81 = value_77
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l9225_37ca09db07_82 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9226_552d994331_83 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l9217_16caf90fe6_2.get()
                value_86 = value_85 == "setProperty"
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l9218_89beddb69b_3.get()
                        _stmt_stack[-1].append(value_87)
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = 1.0
                        if math.isnan(value_89):
                            value_89 = 0
                        elif math.isinf(value_89):
                            value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                        else:
                            value_89 = int(value_89)
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        if value_90 < 0 or value_90 >= len(value_88.cells):
                            raise PortableFault(1, None)
                        value_91 = value_88.cells[value_90].get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _storage._read_tag_722c8d56560652(value_91, _roots.operands[-1])
                        value_93 = value_92 != 1
                        if value_93:
                            _stmt_stack.append([])
                            try:
                                value_94 = local_t2p_l9218_89beddb69b_3.get()
                                _stmt_stack[-1].append(value_94)
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                _stmt_stack[-1].append(value_95)
                                value_96 = 1.0
                                if math.isnan(value_96):
                                    value_96 = 0
                                elif math.isinf(value_96):
                                    value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                                else:
                                    value_96 = int(value_96)
                                value_97 = int(value_96) & ((1 << 64) - 1)
                                if value_97 < 0 or value_97 >= len(value_95.cells):
                                    raise PortableFault(1, None)
                                value_98 = value_95.cells[value_97].get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = _storage._copy_722c8d56560652(value_98, False)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l9220_635e064023_15
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_100, value_102)
                                local_t2p_l9225_37ca09db07_82 = value_103
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_104 = local_t2p_l9218_89beddb69b_3.get()
                        _stmt_stack[-1].append(value_104)
                        if value_104 is None:
                            raise PortableFault(1, None)
                        value_105 = value_104.get()
                        _stmt_stack[-1].append(value_105)
                        value_106 = len(value_105.cells)
                        value_107 = int(value_106) & ((1 << 64) - 1)
                        value_108 = float(value_107)
                        value_109 = value_108 > 2.0
                        value_110 = value_109
                        if value_109:
                            value_111 = local_t2p_l9218_89beddb69b_3.get()
                            _stmt_stack[-1].append(value_111)
                            if value_111 is None:
                                raise PortableFault(1, None)
                            value_112 = value_111.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = 2.0
                            if math.isnan(value_113):
                                value_113 = 0
                            elif math.isinf(value_113):
                                value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                            else:
                                value_113 = int(value_113)
                            value_114 = int(value_113) & ((1 << 64) - 1)
                            if value_114 < 0 or value_114 >= len(value_112.cells):
                                raise PortableFault(1, None)
                            value_115 = value_112.cells[value_114].get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = _storage._read_tag_722c8d56560652(value_115, _roots.operands[-1])
                            value_117 = value_116 != 1
                            value_110 = value_117
                        value_118 = value_110
                        if value_110:
                            value_119 = local_t2p_l9218_89beddb69b_3.get()
                            _stmt_stack[-1].append(value_119)
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            _stmt_stack[-1].append(value_120)
                            value_121 = 2.0
                            if math.isnan(value_121):
                                value_121 = 0
                            elif math.isinf(value_121):
                                value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                            else:
                                value_121 = int(value_121)
                            value_122 = int(value_121) & ((1 << 64) - 1)
                            if value_122 < 0 or value_122 >= len(value_120.cells):
                                raise PortableFault(1, None)
                            value_123 = value_120.cells[value_122].get()
                            _stmt_stack[-1].append(value_123)
                            value_124 = _storage._read_tag_722c8d56560652(value_123, _roots.operands[-1])
                            value_125 = value_124 != 0
                            value_118 = value_125
                        if value_118:
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l9218_89beddb69b_3.get()
                                _stmt_stack[-1].append(value_126)
                                if value_126 is None:
                                    raise PortableFault(1, None)
                                value_127 = value_126.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = 2.0
                                if math.isnan(value_128):
                                    value_128 = 0
                                elif math.isinf(value_128):
                                    value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                                else:
                                    value_128 = int(value_128)
                                value_129 = int(value_128) & ((1 << 64) - 1)
                                if value_129 < 0 or value_129 >= len(value_127.cells):
                                    raise PortableFault(1, None)
                                value_130 = value_127.cells[value_129].get()
                                _stmt_stack[-1].append(value_130)
                                value_131 = _storage._copy_722c8d56560652(value_130, False)
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = local_t2p_l9220_635e064023_15
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_132, value_134)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_136)
                                local_t2p_l9226_552d994331_83 = value_137
                            except (_Return, _Thrown) as _stmt_error:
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
                value_138 = local_t2p_l9215_558c680b41_0.get()
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = local_t2p_l9219_030521e77e_10.get()
                _stmt_stack[-1].append(value_140)
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140.get()
                _stmt_stack[-1].append(value_141)
                value_142 = (value_141._fields[2].get() if value_141._addressed & (1 << 2) else value_141._fields[2])
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_139, value_143)
                _stmt_stack[-1].append(value_144)
                local_t2p_l9227_a8dac0cd49_144 = _roots.bind(_Cell(value_144))
            except (_Return, _Thrown) as _stmt_error:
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
                value_146 = -(1.0)
                local_t2p_l9228_149bbefd0a_146 = value_146
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9229_de2a61dc92_147 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_149 = local_t2p_l9229_de2a61dc92_147
                            value_150 = local_t2p_l9227_a8dac0cd49_144.get()
                            if value_150 is None:
                                raise PortableFault(1, None)
                            value_151 = value_150.get()
                            value_152 = len(value_151.cells)
                            value_153 = int(value_152) & ((1 << 64) - 1)
                            value_154 = float(value_153)
                            value_155 = value_149 < value_154
                            value_156 = value_155
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_156:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_157 = local_t2p_l9227_a8dac0cd49_144.get()
                                _stmt_stack[-1].append(value_157)
                                if value_157 is None:
                                    raise PortableFault(1, None)
                                value_158 = value_157.get()
                                _stmt_stack[-1].append(value_158)
                                value_159 = local_t2p_l9229_de2a61dc92_147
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
                                _stmt_stack[-1].append(value_162)
                                if value_162 is None:
                                    raise PortableFault(1, None)
                                value_163 = value_162.get()
                                _stmt_stack[-1].append(value_163)
                                value_164 = (value_163._fields[0].get() if value_163._addressed & (1 << 0) else value_163._fields[0])
                                value_165 = local_t2p_l9224_d414c61294_81
                                value_166 = value_164 == value_165
                                if value_166:
                                    try:
                                        value_167 = local_t2p_l9229_de2a61dc92_147
                                        local_t2p_l9228_149bbefd0a_146 = value_167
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
                                value_168 = local_t2p_l9229_de2a61dc92_147
                                value_169 = value_168 + 1.0
                                local_t2p_l9229_de2a61dc92_147 = value_169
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
                value_170 = local_t2p_l9217_16caf90fe6_2.get()
                value_171 = value_170 == "getPropertyValue"
                if value_171:
                    _stmt_stack.append([])
                    try:
                        value_172 = local_t2p_l9227_a8dac0cd49_144.get()
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l9224_d414c61294_81
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_f6a110660695.fn_t2p_rt_browser_style_ts_namedValue_10027_253a800ef9(state, value_173, value_175)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_177)
                        _stmt_stack[-1].append(value_178)
                        _roots.operands[0].append(value_178)
                        return value_178
                    except (_Return, _Thrown) as _stmt_error:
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
                value_179 = local_t2p_l9224_d414c61294_81
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b(state, value_180)
                if value_181:
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l9217_16caf90fe6_2.get()
                        value_183 = value_182 == "getPropertyPriority"
                        if value_183:
                            _stmt_stack.append([])
                            try:
                                value_184 = local_t2p_l9227_a8dac0cd49_144.get()
                                _stmt_stack[-1].append(value_184)
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = local_t2p_l9224_d414c61294_81
                                value_187 = _Cell(value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell(True)
                                _stmt_stack[-1].append(value_188)
                                value_189 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_placement_2524___03cd137729(state, value_185, value_187, value_188)
                                value_190 = value_189 != ""
                                if value_190:
                                    value_191 = "important"
                                else:
                                    value_191 = ""
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_192)
                                _stmt_stack[-1].append(value_193)
                                _roots.operands[0].append(value_193)
                                return value_193
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_194 = local_t2p_l9228_149bbefd0a_146
                        value_195 = value_194 < 0.0
                        if value_195:
                            value_196 = ""
                        else:
                            value_197 = local_t2p_l9227_a8dac0cd49_144.get()
                            _stmt_stack[-1].append(value_197)
                            if value_197 is None:
                                raise PortableFault(1, None)
                            value_198 = value_197.get()
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l9228_149bbefd0a_146
                            value_200 = value_199
                            if math.isnan(value_200):
                                value_200 = 0
                            elif math.isinf(value_200):
                                value_200 = ((1 << 64) - 1) if value_200 > 0 else 0
                            else:
                                value_200 = int(value_200)
                            value_201 = int(value_200) & ((1 << 64) - 1)
                            if value_201 < 0 or value_201 >= len(value_198.cells):
                                raise PortableFault(1, None)
                            value_202 = value_198.cells[value_201].get()
                            _stmt_stack[-1].append(value_202)
                            if value_202 is None:
                                raise PortableFault(1, None)
                            value_203 = value_202.get()
                            _stmt_stack[-1].append(value_203)
                            value_204 = (value_203._fields[1].get() if value_203._addressed & (1 << 1) else value_203._fields[1])
                            value_196 = value_204
                        local_t2p_l9230_27eb8822a8_204 = value_196
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_206 = local_t2p_l9225_37ca09db07_82
                        value_207 = value_206 == ""
                        if value_207:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_208 = local_t2p_l9224_d414c61294_81
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_gridFields_2238__65842f6263(state, value_209)
                                    _stmt_stack[-1].append(value_210)
                                    local_t2p_l9231_81517b706f_210 = _roots.bind(_Cell(value_210))
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_212 = _Vector([], 0)
                                            local_t2p_l9232_6562acc677_212 = _roots.bind(_Cell(value_212))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_214 = _roots.keep(local_t2p_l9232_6562acc677_212)
                                        value_215 = value_214
                                    local_t2p_l9233_8b3f6a0b9a_215 = _roots.bind(_Cell(value_215))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l9234_e4a12f1257_216 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_218 = local_t2p_l9234_e4a12f1257_216
                                                value_219 = local_t2p_l9227_a8dac0cd49_144.get()
                                                if value_219 is None:
                                                    raise PortableFault(1, None)
                                                value_220 = value_219.get()
                                                value_221 = len(value_220.cells)
                                                value_222 = int(value_221) & ((1 << 64) - 1)
                                                value_223 = float(value_222)
                                                value_224 = value_218 < value_223
                                                value_225 = value_224
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_225:
                                                break
                                            try:
                                                def value_226():
                                                    nonlocal local_t2p_l9220_635e064023_15, local_t2p_l9223_add4e3c8c9_72, local_t2p_l9224_d414c61294_81, local_t2p_l9225_37ca09db07_82, local_t2p_l9226_552d994331_83, local_t2p_l9228_149bbefd0a_146, local_t2p_l9230_27eb8822a8_204, local_t2p_l9234_e4a12f1257_216
                                                    try:
                                                        local_t2p_l9235_36e0e83286_226 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l9236_ba7b8f3c57_227 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_229 = local_t2p_l9236_ba7b8f3c57_227
                                                                    value_230 = local_t2p_l9231_81517b706f_210.get()
                                                                    if value_230 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_231 = value_230.get()
                                                                    value_232 = len(value_231.cells)
                                                                    value_233 = int(value_232) & ((1 << 64) - 1)
                                                                    value_234 = float(value_233)
                                                                    value_235 = value_229 < value_234
                                                                    value_236 = value_235
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_236:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_237 = local_t2p_l9227_a8dac0cd49_144.get()
                                                                        _stmt_stack[-1].append(value_237)
                                                                        if value_237 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_238 = value_237.get()
                                                                        _stmt_stack[-1].append(value_238)
                                                                        value_239 = local_t2p_l9234_e4a12f1257_216
                                                                        value_240 = value_239
                                                                        if math.isnan(value_240):
                                                                            value_240 = 0
                                                                        elif math.isinf(value_240):
                                                                            value_240 = ((1 << 64) - 1) if value_240 > 0 else 0
                                                                        else:
                                                                            value_240 = int(value_240)
                                                                        value_241 = int(value_240) & ((1 << 64) - 1)
                                                                        if value_241 < 0 or value_241 >= len(value_238.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_242 = value_238.cells[value_241].get()
                                                                        _stmt_stack[-1].append(value_242)
                                                                        if value_242 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_243 = value_242.get()
                                                                        _stmt_stack[-1].append(value_243)
                                                                        value_244 = (value_243._fields[0].get() if value_243._addressed & (1 << 0) else value_243._fields[0])
                                                                        value_245 = local_t2p_l9231_81517b706f_210.get()
                                                                        _stmt_stack[-1].append(value_245)
                                                                        if value_245 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_246 = value_245.get()
                                                                        _stmt_stack[-1].append(value_246)
                                                                        value_247 = local_t2p_l9236_ba7b8f3c57_227
                                                                        value_248 = value_247
                                                                        if math.isnan(value_248):
                                                                            value_248 = 0
                                                                        elif math.isinf(value_248):
                                                                            value_248 = ((1 << 64) - 1) if value_248 > 0 else 0
                                                                        else:
                                                                            value_248 = int(value_248)
                                                                        value_249 = int(value_248) & ((1 << 64) - 1)
                                                                        if value_249 < 0 or value_249 >= len(value_246.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_250 = value_246.cells[value_249].get()
                                                                        value_251 = value_244 == value_250
                                                                        if value_251:
                                                                            try:
                                                                                local_t2p_l9235_36e0e83286_226 = False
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
                                                                        value_252 = local_t2p_l9236_ba7b8f3c57_227
                                                                        value_253 = value_252 + 1.0
                                                                        local_t2p_l9236_ba7b8f3c57_227 = value_253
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
                                                        value_254 = local_t2p_l9235_36e0e83286_226
                                                        if value_254:
                                                            with _roots.heap.statement_context:
                                                                value_255 = local_t2p_l9233_8b3f6a0b9a_215.get()
                                                                _stmt_stack[-1].append(value_255)
                                                                if value_255 is None:
                                                                    raise PortableFault(1, None)
                                                                value_256 = value_255.get()
                                                                _stmt_stack[-1].append(value_256)
                                                                value_257 = local_t2p_l9227_a8dac0cd49_144.get()
                                                                _stmt_stack[-1].append(value_257)
                                                                if value_257 is None:
                                                                    raise PortableFault(1, None)
                                                                value_258 = value_257.get()
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = local_t2p_l9234_e4a12f1257_216
                                                                value_260 = value_259
                                                                if math.isnan(value_260):
                                                                    value_260 = 0
                                                                elif math.isinf(value_260):
                                                                    value_260 = ((1 << 64) - 1) if value_260 > 0 else 0
                                                                else:
                                                                    value_260 = int(value_260)
                                                                value_261 = int(value_260) & ((1 << 64) - 1)
                                                                if value_261 < 0 or value_261 >= len(value_258.cells):
                                                                    raise PortableFault(1, None)
                                                                value_262 = value_258.cells[value_261].get()
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = value_256.capacity
                                                                try:
                                                                    value_256.cells.append(_Cell(value_262))
                                                                    value_264 = len(value_256.cells)
                                                                    value_256.capacity = value_263 if value_264 <= value_263 else max(value_264, max(1, value_263 * 2))
                                                                    if value_256.capacity != value_263:
                                                                        value_256.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_226()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_265():
                                                    nonlocal local_t2p_l9220_635e064023_15, local_t2p_l9223_add4e3c8c9_72, local_t2p_l9224_d414c61294_81, local_t2p_l9225_37ca09db07_82, local_t2p_l9226_552d994331_83, local_t2p_l9228_149bbefd0a_146, local_t2p_l9230_27eb8822a8_204, local_t2p_l9234_e4a12f1257_216
                                                    try:
                                                        value_266 = local_t2p_l9234_e4a12f1257_216
                                                        value_267 = value_266 + 1.0
                                                        local_t2p_l9234_e4a12f1257_216 = value_267
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_265()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_268 = local_t2p_l9233_8b3f6a0b9a_215.get()
                                    _stmt_stack[-1].append(value_268)
                                    if value_268 is None:
                                        raise PortableFault(1, None)
                                    value_269 = value_268.get()
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = len(value_269.cells)
                                    value_271 = int(value_270) & ((1 << 64) - 1)
                                    value_272 = float(value_271)
                                    value_273 = local_t2p_l9227_a8dac0cd49_144.get()
                                    _stmt_stack[-1].append(value_273)
                                    if value_273 is None:
                                        raise PortableFault(1, None)
                                    value_274 = value_273.get()
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = len(value_274.cells)
                                    value_276 = int(value_275) & ((1 << 64) - 1)
                                    value_277 = float(value_276)
                                    value_278 = value_272 != value_277
                                    if value_278:
                                        def value_279():
                                            nonlocal local_t2p_l9220_635e064023_15, local_t2p_l9223_add4e3c8c9_72, local_t2p_l9224_d414c61294_81, local_t2p_l9225_37ca09db07_82, local_t2p_l9226_552d994331_83, local_t2p_l9228_149bbefd0a_146, local_t2p_l9230_27eb8822a8_204
                                            try:
                                                value_280 = None
                                                try:
                                                    value_282 = local_t2p_l9219_030521e77e_10.get()
                                                    if value_282 is None:
                                                        raise PortableFault(1, None)
                                                    value_283 = value_282.get()
                                                    value_281 = value_283
                                                except PortableFault as value_284:
                                                    value_280 = value_284
                                                    value_281 = None
                                                value_285 = local_t2p_l9233_8b3f6a0b9a_215.get()
                                                if value_280 is not None:
                                                    raise value_280
                                                value_281._cell(4).value = value_285
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_286 = local_t2p_l9215_558c680b41_0.get()
                                                _stmt_stack[-1].append(value_286)
                                                value_287 = _Cell(value_286)
                                                _stmt_stack[-1].append(value_287)
                                                value_288 = local_t2p_l9219_030521e77e_10.get()
                                                _stmt_stack[-1].append(value_288)
                                                value_289 = _Cell(value_288)
                                                _stmt_stack[-1].append(value_289)
                                                value_290 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_publish_9586____05451b341a(state, value_287, value_289)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_279()
                                    else:
                                        pass
                        else:
                            _stmt_stack.append([])
                            try:
                                value_291 = local_t2p_l9226_552d994331_83
                                value_292 = value_291 == ""
                                value_293 = value_292
                                if not value_292:
                                    value_294 = local_t2p_l9226_552d994331_83
                                    value_295 = value_294 == "important"
                                    value_293 = value_295
                                value_296 = value_293
                                if value_293:
                                    value_297 = local_t2p_l9227_a8dac0cd49_144.get()
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = local_t2p_l9224_d414c61294_81
                                    value_300 = _Cell(value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = local_t2p_l9225_37ca09db07_82
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = local_t2p_l9226_552d994331_83
                                    value_304 = value_303 == "important"
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_putGrid_4657____c4965c6978(state, value_298, value_300, value_302, value_305)
                                    value_296 = value_306
                                if value_296:
                                    _stmt_stack.append([])
                                    try:
                                        value_307 = local_t2p_l9215_558c680b41_0.get()
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = _Cell(value_307)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = local_t2p_l9219_030521e77e_10.get()
                                        _stmt_stack[-1].append(value_309)
                                        value_310 = _Cell(value_309)
                                        _stmt_stack[-1].append(value_310)
                                        value_311 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_publish_9586____05451b341a(state, value_308, value_310)
                                    except (_Return, _Thrown) as _stmt_error:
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
                        value_312 = local_t2p_l9217_16caf90fe6_2.get()
                        value_313 = value_312 == "removeProperty"
                        if value_313:
                            value_315 = local_t2p_l9230_27eb8822a8_204
                            value_316 = _Cell(value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_316)
                            _stmt_stack[-1].append(value_317)
                            value_314 = value_317
                        else:
                            value_318 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_318)
                            value_314 = value_318
                        _roots.operands[0].append(value_314)
                        return value_314
                    except (_Return, _Thrown) as _stmt_error:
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
                value_319 = local_t2p_l9217_16caf90fe6_2.get()
                value_320 = value_319 == "getPropertyPriority"
                if value_320:
                    _stmt_stack.append([])
                    try:
                        value_321 = local_t2p_l9228_149bbefd0a_146
                        value_322 = value_321 >= 0.0
                        value_323 = value_322
                        if value_322:
                            value_324 = local_t2p_l9227_a8dac0cd49_144.get()
                            _stmt_stack[-1].append(value_324)
                            if value_324 is None:
                                raise PortableFault(1, None)
                            value_325 = value_324.get()
                            _stmt_stack[-1].append(value_325)
                            value_326 = local_t2p_l9228_149bbefd0a_146
                            value_327 = value_326
                            if math.isnan(value_327):
                                value_327 = 0
                            elif math.isinf(value_327):
                                value_327 = ((1 << 64) - 1) if value_327 > 0 else 0
                            else:
                                value_327 = int(value_327)
                            value_328 = int(value_327) & ((1 << 64) - 1)
                            if value_328 < 0 or value_328 >= len(value_325.cells):
                                raise PortableFault(1, None)
                            value_329 = value_325.cells[value_328].get()
                            _stmt_stack[-1].append(value_329)
                            if value_329 is None:
                                raise PortableFault(1, None)
                            value_330 = value_329.get()
                            _stmt_stack[-1].append(value_330)
                            value_331 = (value_330._fields[2].get() if value_330._addressed & (1 << 2) else value_330._fields[2])
                            value_323 = value_331
                        if value_323:
                            value_332 = "important"
                        else:
                            value_332 = ""
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_333)
                        _stmt_stack[-1].append(value_334)
                        _roots.operands[0].append(value_334)
                        return value_334
                    except (_Return, _Thrown) as _stmt_error:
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
                value_335 = local_t2p_l9228_149bbefd0a_146
                value_336 = value_335 < 0.0
                if value_336:
                    value_337 = ""
                else:
                    value_338 = local_t2p_l9227_a8dac0cd49_144.get()
                    _stmt_stack[-1].append(value_338)
                    if value_338 is None:
                        raise PortableFault(1, None)
                    value_339 = value_338.get()
                    _stmt_stack[-1].append(value_339)
                    value_340 = local_t2p_l9228_149bbefd0a_146
                    value_341 = value_340
                    if math.isnan(value_341):
                        value_341 = 0
                    elif math.isinf(value_341):
                        value_341 = ((1 << 64) - 1) if value_341 > 0 else 0
                    else:
                        value_341 = int(value_341)
                    value_342 = int(value_341) & ((1 << 64) - 1)
                    if value_342 < 0 or value_342 >= len(value_339.cells):
                        raise PortableFault(1, None)
                    value_343 = value_339.cells[value_342].get()
                    _stmt_stack[-1].append(value_343)
                    if value_343 is None:
                        raise PortableFault(1, None)
                    value_344 = value_343.get()
                    _stmt_stack[-1].append(value_344)
                    value_345 = (value_344._fields[1].get() if value_344._addressed & (1 << 1) else value_344._fields[1])
                    value_337 = value_345
                local_t2p_l9237_de426cfa2a_345 = value_337
            except (_Return, _Thrown) as _stmt_error:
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
                value_347 = local_t2p_l9225_37ca09db07_82
                value_348 = value_347 == ""
                if value_348:
                    with _roots.heap.statement_context:
                        value_349 = local_t2p_l9228_149bbefd0a_146
                        value_350 = value_349 >= 0.0
                        if value_350:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_351 = _Vector([], 0)
                                            local_t2p_l9238_c84f76c681_351 = _roots.bind(_Cell(value_351))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_353 = _roots.keep(local_t2p_l9238_c84f76c681_351)
                                        value_354 = value_353
                                    local_t2p_l9239_0d8b30be85_354 = _roots.bind(_Cell(value_354))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l9240_c475f27ae3_355 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_357 = local_t2p_l9240_c475f27ae3_355
                                                value_358 = local_t2p_l9227_a8dac0cd49_144.get()
                                                if value_358 is None:
                                                    raise PortableFault(1, None)
                                                value_359 = value_358.get()
                                                value_360 = len(value_359.cells)
                                                value_361 = int(value_360) & ((1 << 64) - 1)
                                                value_362 = float(value_361)
                                                value_363 = value_357 < value_362
                                                value_364 = value_363
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_364:
                                                break
                                            try:
                                                def value_365():
                                                    nonlocal local_t2p_l9220_635e064023_15, local_t2p_l9223_add4e3c8c9_72, local_t2p_l9224_d414c61294_81, local_t2p_l9225_37ca09db07_82, local_t2p_l9226_552d994331_83, local_t2p_l9228_149bbefd0a_146, local_t2p_l9237_de426cfa2a_345, local_t2p_l9240_c475f27ae3_355
                                                    with _roots.heap.statement_context:
                                                        value_366 = local_t2p_l9240_c475f27ae3_355
                                                        value_367 = local_t2p_l9228_149bbefd0a_146
                                                        value_368 = value_366 != value_367
                                                        if value_368:
                                                            with _roots.heap.statement_context:
                                                                value_369 = local_t2p_l9239_0d8b30be85_354.get()
                                                                _stmt_stack[-1].append(value_369)
                                                                if value_369 is None:
                                                                    raise PortableFault(1, None)
                                                                value_370 = value_369.get()
                                                                _stmt_stack[-1].append(value_370)
                                                                value_371 = local_t2p_l9227_a8dac0cd49_144.get()
                                                                _stmt_stack[-1].append(value_371)
                                                                if value_371 is None:
                                                                    raise PortableFault(1, None)
                                                                value_372 = value_371.get()
                                                                _stmt_stack[-1].append(value_372)
                                                                value_373 = local_t2p_l9240_c475f27ae3_355
                                                                value_374 = value_373
                                                                if math.isnan(value_374):
                                                                    value_374 = 0
                                                                elif math.isinf(value_374):
                                                                    value_374 = ((1 << 64) - 1) if value_374 > 0 else 0
                                                                else:
                                                                    value_374 = int(value_374)
                                                                value_375 = int(value_374) & ((1 << 64) - 1)
                                                                if value_375 < 0 or value_375 >= len(value_372.cells):
                                                                    raise PortableFault(1, None)
                                                                value_376 = value_372.cells[value_375].get()
                                                                _stmt_stack[-1].append(value_376)
                                                                value_377 = value_370.capacity
                                                                try:
                                                                    value_370.cells.append(_Cell(value_376))
                                                                    value_378 = len(value_370.cells)
                                                                    value_370.capacity = value_377 if value_378 <= value_377 else max(value_378, max(1, value_377 * 2))
                                                                    if value_370.capacity != value_377:
                                                                        value_370.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_365()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_379():
                                                    nonlocal local_t2p_l9220_635e064023_15, local_t2p_l9223_add4e3c8c9_72, local_t2p_l9224_d414c61294_81, local_t2p_l9225_37ca09db07_82, local_t2p_l9226_552d994331_83, local_t2p_l9228_149bbefd0a_146, local_t2p_l9237_de426cfa2a_345, local_t2p_l9240_c475f27ae3_355
                                                    try:
                                                        value_380 = local_t2p_l9240_c475f27ae3_355
                                                        value_381 = value_380 + 1.0
                                                        local_t2p_l9240_c475f27ae3_355 = value_381
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_379()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_382 = None
                                    try:
                                        value_384 = local_t2p_l9219_030521e77e_10.get()
                                        if value_384 is None:
                                            raise PortableFault(1, None)
                                        value_385 = value_384.get()
                                        value_383 = value_385
                                    except PortableFault as value_386:
                                        value_382 = value_386
                                        value_383 = None
                                    value_387 = local_t2p_l9239_0d8b30be85_354.get()
                                    if value_382 is not None:
                                        raise value_382
                                    value_383._cell(4).value = value_387
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            pass
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_388 = local_t2p_l9226_552d994331_83
                            value_389 = value_388 != ""
                            value_390 = value_389
                            if value_389:
                                value_391 = local_t2p_l9226_552d994331_83
                                value_392 = value_391 != "important"
                                value_390 = value_392
                            if value_390:
                                _stmt_stack.append([])
                                try:
                                    value_393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_393)
                                    _roots.operands[0].append(value_393)
                                    return value_393
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_394 = local_t2p_l9224_d414c61294_81
                            value_395 = _Cell(value_394)
                            _stmt_stack[-1].append(value_395)
                            value_396 = local_t2p_l9225_37ca09db07_82
                            value_397 = _Cell(value_396)
                            _stmt_stack[-1].append(value_397)
                            value_398 = unit_2287a2607fec.fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491(state, value_395, value_397)
                            local_t2p_l9225_37ca09db07_82 = value_398
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_399 = local_t2p_l9225_37ca09db07_82
                            value_400 = value_399 == ""
                            if value_400:
                                _stmt_stack.append([])
                                try:
                                    value_401 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_401)
                                    _roots.operands[0].append(value_401)
                                    return value_401
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_402 = local_t2p_l9224_d414c61294_81
                                    value_403 = local_t2p_l9225_37ca09db07_82
                                    value_404 = local_t2p_l9226_552d994331_83
                                    value_405 = value_404 == "important"
                                    value_406 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Declaration_1647_ecb98acd84(value_402, value_403, value_405)
                                    local_t2p_l9241_8c8ea00829_406 = _roots.bind(_Cell(value_406))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_408 = _roots.keep(local_t2p_l9241_8c8ea00829_406)
                                value_409 = value_408
                            local_t2p_l9242_00d4986395_409 = value_409
                            _roots.scopes[-1].append(local_t2p_l9242_00d4986395_409)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_411 = local_t2p_l9228_149bbefd0a_146
                            value_412 = value_411 < 0.0
                            if value_412:
                                _stmt_stack.append([])
                                try:
                                    value_413 = local_t2p_l9227_a8dac0cd49_144.get()
                                    _stmt_stack[-1].append(value_413)
                                    if value_413 is None:
                                        raise PortableFault(1, None)
                                    value_414 = value_413.get()
                                    _stmt_stack[-1].append(value_414)
                                    value_415 = local_t2p_l9242_00d4986395_409
                                    value_416 = value_414.capacity
                                    try:
                                        value_414.cells.append(_Cell(value_415))
                                        value_417 = len(value_414.cells)
                                        value_414.capacity = value_416 if value_417 <= value_416 else max(value_417, max(1, value_416 * 2))
                                        if value_414.capacity != value_416:
                                            value_414.owner = object()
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
                            else:
                                try:
                                    value_418 = None
                                    try:
                                        value_420 = local_t2p_l9227_a8dac0cd49_144.get()
                                        if value_420 is None:
                                            raise PortableFault(1, None)
                                        value_421 = value_420.get()
                                        value_419 = value_421
                                    except PortableFault as value_422:
                                        value_418 = value_422
                                        value_419 = None
                                    value_423 = local_t2p_l9228_149bbefd0a_146
                                    value_424 = value_423
                                    if math.isnan(value_424):
                                        value_424 = 0
                                    elif math.isinf(value_424):
                                        value_424 = ((1 << 64) - 1) if value_424 > 0 else 0
                                    else:
                                        value_424 = int(value_424)
                                    value_425 = int(value_424) & ((1 << 64) - 1)
                                    value_426 = local_t2p_l9242_00d4986395_409
                                    if value_418 is not None:
                                        raise value_418
                                    if value_425 < 0 or value_425 >= len(value_419.cells):
                                        raise PortableFault(1, None)
                                    value_419.cells[value_425].value = value_426
                                finally:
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
                value_427 = local_t2p_l9225_37ca09db07_82
                value_428 = value_427 != ""
                value_429 = value_428
                if not value_428:
                    value_430 = local_t2p_l9228_149bbefd0a_146
                    value_431 = value_430 >= 0.0
                    value_429 = value_431
                if value_429:
                    _stmt_stack.append([])
                    try:
                        value_432 = local_t2p_l9215_558c680b41_0.get()
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell(value_432)
                        _stmt_stack[-1].append(value_433)
                        value_434 = local_t2p_l9219_030521e77e_10.get()
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        value_436 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_publish_9586____05451b341a(state, value_433, value_435)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_437 = local_t2p_l9217_16caf90fe6_2.get()
                value_438 = value_437 == "removeProperty"
                if value_438:
                    value_440 = local_t2p_l9237_de426cfa2a_345
                    value_441 = _Cell(value_440)
                    _stmt_stack[-1].append(value_441)
                    value_442 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_441)
                    _stmt_stack[-1].append(value_442)
                    value_439 = value_442
                else:
                    value_443 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_443)
                    value_439 = value_443
                _roots.operands[0].append(value_439)
                return value_439
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478 = False
def fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478(state, local_t2p_l9399_b0c0ad2c9e_0, local_t2p_l9400_17ee4cb310_1, local_t2p_l9401_495499a7ae_2, local_t2p_l9402_7dd4111d32_3) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478"
    global _linked_fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478, unit_1b75432f32d2, unit_42e4f92d4c43, unit_71732140551d, unit_b1718dedae56, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_surfaceRules_305_7a05018478 = True
    with state._heap.frame(state, (local_t2p_l9399_b0c0ad2c9e_0, local_t2p_l9400_17ee4cb310_1, local_t2p_l9401_495499a7ae_2, local_t2p_l9402_7dd4111d32_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l9399_b0c0ad2c9e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l9401_495499a7ae_2.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9399_b0c0ad2c9e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9400_17ee4cb310_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9402_7dd4111d32_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture2.get()
                        value_21 = _Cell(value_20)
                        return value_15(value_17, value_19, value_21)
                    return _Function(unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02, invoke, clone, state._function_code(unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02), (state, capture0, capture1, capture2,))
                value_22 = _roots.keep(value_15(value_10, value_12, value_14))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_71732140551d.fn_t2p_rt_browser_style_ts_visitDocumentSty_74cb1e6742(state, value_6, value_8, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l9399_b0c0ad2c9e_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l9400_17ee4cb310_1.get()
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("style")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_26, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l9403_75bec1ea8e_30 = value_30
                _roots.scopes[-1].append(local_t2p_l9403_75bec1ea8e_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l9403_75bec1ea8e_30
                value_33 = _storage._read_tag_722c8d56560652(value_32, _roots.operands[-1])
                value_34 = value_33 == 4
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l9402_7dd4111d32_3.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l9403_75bec1ea8e_30
                                if value_37.tag != 4:
                                    raise PortableFault(1, None)
                                value_38 = value_37._read(0)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(False)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, value_39, value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _roots.keep(unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", 1073741824.0, value_41))
                                local_t2p_l9404_140a247c70_42 = _roots.bind(_Cell(value_42))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = _roots.keep(local_t2p_l9404_140a247c70_42)
                            value_45 = value_44
                        value_46 = value_36.capacity
                        try:
                            value_36.cells.append(_Cell(value_45))
                            value_47 = len(value_36.cells)
                            value_36.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
                            if value_36.capacity != value_46:
                                value_36.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c = False
def fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c(state, local_t2p_l9446_5c58b6d864_0, local_t2p_l9447_e6b3af3d9d_1, local_t2p_l9448_9a47d2d8f9_2, local_t2p_l9449_a5bdc42545_3, local_t2p_l9450_861c1f7aae_4):
    "Generated function: fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c"
    global _linked_fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c, unit_42e4f92d4c43, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_style_ts_computedProperty_272b432f5c = True
    with state._heap.frame(state, (local_t2p_l9446_5c58b6d864_0, local_t2p_l9447_e6b3af3d9d_1, local_t2p_l9448_9a47d2d8f9_2, local_t2p_l9449_a5bdc42545_3, local_t2p_l9450_861c1f7aae_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l9447_e6b3af3d9d_1.get()
                local_t2p_l9451_1031c45195_6 = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_8 = local_t2p_l9451_1031c45195_6
                        value_9 = value_8 > 0.0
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
                            value_11 = local_t2p_l9446_5c58b6d864_0.get()
                            _stmt_stack[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l9451_1031c45195_6
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_16)
                            _stmt_stack[-1].append(value_17)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                            local_t2p_l9451_1031c45195_6 = value_19
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l9451_1031c45195_6
                value_21 = value_20 < 0.0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                    except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l9447_e6b3af3d9d_1.get()
                local_t2p_l9452_ce072a826d_24 = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l9446_5c58b6d864_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9447_e6b3af3d9d_1.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l9448_9a47d2d8f9_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l9449_a5bdc42545_3.get()
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l9450_861c1f7aae_4.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e(state, value_27, value_29, value_31, value_33, value_35)
                local_t2p_l9453_4ba4b76a84_36 = value_36
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l9449_a5bdc42545_3.get()
                value_39 = value_38 == "visibility"
                if value_39:
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_40 = local_t2p_l9453_4ba4b76a84_36
                                value_41 = value_40 == ""
                                value_42 = value_41
                                if not value_41:
                                    value_43 = local_t2p_l9453_4ba4b76a84_36
                                    value_44 = value_43 == "inherit"
                                    value_42 = value_44
                                value_45 = value_42
                                if not value_42:
                                    value_46 = local_t2p_l9453_4ba4b76a84_36
                                    value_47 = value_46 == "unset"
                                    value_45 = value_47
                                value_48 = value_45
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_48:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l9446_5c58b6d864_0.get()
                                    _stmt_stack[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l9452_ce072a826d_24
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_52, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = (value_56._fields[5].get() if value_56._addressed & (1 << 5) else value_56._fields[5])
                                    local_t2p_l9452_ce072a826d_24 = value_57
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_58 = local_t2p_l9452_ce072a826d_24
                                    value_59 = value_58 <= 0.0
                                    if value_59:
                                        def value_60():
                                            nonlocal local_t2p_l9451_1031c45195_6, local_t2p_l9452_ce072a826d_24, local_t2p_l9453_4ba4b76a84_36
                                            with _roots.heap.statement_context:
                                                value_61 = _Cell("visible")
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_61)
                                                _stmt_stack[-1].append(value_62)
                                                _roots.operands[0].append(value_62)
                                                return (value_62,)
                                        _forwarded = value_60()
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
                                    value_63 = local_t2p_l9446_5c58b6d864_0.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l9452_ce072a826d_24
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l9448_9a47d2d8f9_2.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l9449_a5bdc42545_3.get()
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = local_t2p_l9450_861c1f7aae_4.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e(state, value_64, value_66, value_68, value_70, value_72)
                                    local_t2p_l9453_4ba4b76a84_36 = value_73
                                except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l9453_4ba4b76a84_36
                        value_75 = value_74 == "initial"
                        if value_75:
                            _stmt_stack.append([])
                            try:
                                value_76 = _Cell("visible")
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_76)
                                _stmt_stack[-1].append(value_77)
                                _roots.operands[0].append(value_77)
                                return value_77
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_78 = local_t2p_l9453_4ba4b76a84_36
                        value_79 = value_78 == "visible"
                        value_80 = value_79
                        if not value_79:
                            value_81 = local_t2p_l9453_4ba4b76a84_36
                            value_82 = value_81 == "hidden"
                            value_80 = value_82
                        value_83 = value_80
                        if not value_80:
                            value_84 = local_t2p_l9453_4ba4b76a84_36
                            value_85 = value_84 == "collapse"
                            value_83 = value_85
                        if value_83:
                            _stmt_stack.append([])
                            try:
                                value_86 = local_t2p_l9453_4ba4b76a84_36
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_87)
                                _stmt_stack[-1].append(value_88)
                                _roots.operands[0].append(value_88)
                                return value_88
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_89 = _Cell("t2p: unresolved computed visibility")
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_89)
                        _stmt_stack[-1].append(value_90)
                        _roots.operands[0].append(value_90)
                        return value_90
                    except (_Return, _Thrown) as _stmt_error:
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
                value_91 = local_t2p_l9453_4ba4b76a84_36
                value_92 = value_91 == ""
                value_93 = value_92
                if not value_92:
                    value_94 = local_t2p_l9453_4ba4b76a84_36
                    value_95 = value_94 == "auto"
                    value_93 = value_95
                value_96 = value_93
                if not value_93:
                    value_97 = local_t2p_l9453_4ba4b76a84_36
                    value_98 = value_97 == "initial"
                    value_96 = value_98
                value_99 = value_96
                if not value_96:
                    value_100 = local_t2p_l9453_4ba4b76a84_36
                    value_101 = value_100 == "unset"
                    value_99 = value_101
                if value_99:
                    _stmt_stack.append([])
                    try:
                        value_102 = _Cell("auto")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_102)
                        _stmt_stack[-1].append(value_103)
                        _roots.operands[0].append(value_103)
                        return value_103
                    except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l9453_4ba4b76a84_36
                value_105 = value_104 == "0"
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = _Cell("0px")
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_106)
                        _stmt_stack[-1].append(value_107)
                        _roots.operands[0].append(value_107)
                        return value_107
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_108 = local_t2p_l9453_4ba4b76a84_36
                        value_109 = value_108.encode('utf-16-le')
                        def value_110(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_111 = value_110(value_109)
                        local_t2p_l9454_656fcbbe8d_111 = _roots.bind(_Cell(value_111))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_113 = _roots.keep(local_t2p_l9454_656fcbbe8d_111)
                    value_114 = value_113
                local_t2p_l9455_c0366804c0_114 = value_114
                _roots.scopes[-1].append(local_t2p_l9455_c0366804c0_114)
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l9455_c0366804c0_114
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _stmt_stack[-1].append(value_117)
                value_118 = len(value_117.cells)
                value_119 = int(value_118) & ((1 << 64) - 1)
                value_120 = float(value_119)
                value_121 = value_120 > 0.0
                value_122 = value_121
                if value_121:
                    value_123 = local_t2p_l9455_c0366804c0_114
                    if value_123 is None:
                        raise PortableFault(1, None)
                    value_124 = value_123.get()
                    _stmt_stack[-1].append(value_124)
                    value_125 = local_t2p_l9455_c0366804c0_114
                    if value_125 is None:
                        raise PortableFault(1, None)
                    value_126 = value_125.get()
                    _stmt_stack[-1].append(value_126)
                    value_127 = len(value_126.cells)
                    value_128 = int(value_127) & ((1 << 64) - 1)
                    value_129 = float(value_128)
                    value_130 = value_129 - 1.0
                    value_131 = value_130
                    if math.isnan(value_131):
                        value_131 = 0
                    elif math.isinf(value_131):
                        value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                    else:
                        value_131 = int(value_131)
                    value_132 = int(value_131) & ((1 << 64) - 1)
                    if value_132 < 0 or value_132 >= len(value_124.cells):
                        raise PortableFault(1, None)
                    value_133 = value_124.cells[value_132].get()
                    value_134 = value_133 == 37.0
                    value_122 = value_134
                value_135 = value_122
                if not value_122:
                    value_136 = local_t2p_l9455_c0366804c0_114
                    if value_136 is None:
                        raise PortableFault(1, None)
                    value_137 = value_136.get()
                    _stmt_stack[-1].append(value_137)
                    value_138 = len(value_137.cells)
                    value_139 = int(value_138) & ((1 << 64) - 1)
                    value_140 = float(value_139)
                    value_141 = value_140 > 2.0
                    value_142 = value_141
                    if value_141:
                        value_143 = local_t2p_l9455_c0366804c0_114
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = local_t2p_l9455_c0366804c0_114
                        if value_145 is None:
                            raise PortableFault(1, None)
                        value_146 = value_145.get()
                        _stmt_stack[-1].append(value_146)
                        value_147 = len(value_146.cells)
                        value_148 = int(value_147) & ((1 << 64) - 1)
                        value_149 = float(value_148)
                        value_150 = value_149 - 2.0
                        value_151 = value_150
                        if math.isnan(value_151):
                            value_151 = 0
                        elif math.isinf(value_151):
                            value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                        else:
                            value_151 = int(value_151)
                        value_152 = int(value_151) & ((1 << 64) - 1)
                        if value_152 < 0 or value_152 >= len(value_144.cells):
                            raise PortableFault(1, None)
                        value_153 = value_144.cells[value_152].get()
                        value_154 = value_153 == 112.0
                        value_142 = value_154
                    value_155 = value_142
                    if value_142:
                        value_156 = local_t2p_l9455_c0366804c0_114
                        if value_156 is None:
                            raise PortableFault(1, None)
                        value_157 = value_156.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l9455_c0366804c0_114
                        if value_158 is None:
                            raise PortableFault(1, None)
                        value_159 = value_158.get()
                        _stmt_stack[-1].append(value_159)
                        value_160 = len(value_159.cells)
                        value_161 = int(value_160) & ((1 << 64) - 1)
                        value_162 = float(value_161)
                        value_163 = value_162 - 1.0
                        value_164 = value_163
                        if math.isnan(value_164):
                            value_164 = 0
                        elif math.isinf(value_164):
                            value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                        else:
                            value_164 = int(value_164)
                        value_165 = int(value_164) & ((1 << 64) - 1)
                        if value_165 < 0 or value_165 >= len(value_157.cells):
                            raise PortableFault(1, None)
                        value_166 = value_157.cells[value_165].get()
                        value_167 = value_166 == 120.0
                        value_155 = value_167
                    value_135 = value_155
                if value_135:
                    _stmt_stack.append([])
                    try:
                        value_168 = local_t2p_l9453_4ba4b76a84_36
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_169)
                        _stmt_stack[-1].append(value_170)
                        _roots.operands[0].append(value_170)
                        return value_170
                    except (_Return, _Thrown) as _stmt_error:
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
                value_171 = _Cell("t2p: relative scroll padding requires a resolved CSS length")
                _stmt_stack[-1].append(value_171)
                value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_171)
                _stmt_stack[-1].append(value_172)
                _roots.operands[0].append(value_172)
                return value_172
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe = False
def fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe(state, local_t2p_l9525_5b3cada924_0):
    "Generated function: fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe"
    global _linked_fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe, unit_73e301235121, unit_8bbb157562b1, unit_b1718dedae56, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe = True
    with state._heap.frame(state, (local_t2p_l9525_5b3cada924_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell(512.0)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf(state, value_2)
                _stmt_stack[-1].append(value_3)
                local_t2p_l9526_a2c53f4709_3 = _roots.bind(_Cell(value_3))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_5 = _Vector([], 0)
                        local_t2p_l9527_07c13327dd_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l9527_07c13327dd_5)
                    value_8 = value_7
                local_t2p_l9528_d7018e32c2_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = _Vector([], 0)
                        local_t2p_l9529_6a15f10ad6_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l9529_6a15f10ad6_10)
                    value_13 = value_12
                local_t2p_l9530_cd0bf03e56_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l9531_1d54a4e35d_14 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9532_7bd37020cc_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l9532_7bd37020cc_15
                            value_18 = local_t2p_l9525_5b3cada924_0.get()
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
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l9533_7846ba72e1_24 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_26 = local_t2p_l9533_7846ba72e1_24
                                            value_27 = local_t2p_l9525_5b3cada924_0.get()
                                            if value_27 is None:
                                                raise PortableFault(1, None)
                                            value_28 = value_27.get()
                                            value_29 = local_t2p_l9532_7bd37020cc_15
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
                                            if value_32 is None:
                                                raise PortableFault(1, None)
                                            value_33 = value_32.get()
                                            value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                                            if value_34 is None:
                                                raise PortableFault(1, None)
                                            value_35 = value_34.get()
                                            value_36 = len(value_35.cells)
                                            value_37 = int(value_36) & ((1 << 64) - 1)
                                            value_38 = float(value_37)
                                            value_39 = value_26 < value_38
                                            value_40 = value_39
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_40:
                                            break
                                        try:
                                            def value_41():
                                                nonlocal local_t2p_l9531_1d54a4e35d_14, local_t2p_l9532_7bd37020cc_15, local_t2p_l9533_7846ba72e1_24
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_42 = local_t2p_l9525_5b3cada924_0.get()
                                                        if value_42 is None:
                                                            raise PortableFault(1, None)
                                                        value_43 = value_42.get()
                                                        value_44 = local_t2p_l9532_7bd37020cc_15
                                                        value_45 = value_44
                                                        if math.isnan(value_45):
                                                            value_45 = 0
                                                        elif math.isinf(value_45):
                                                            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                                        else:
                                                            value_45 = int(value_45)
                                                        value_46 = int(value_45) & ((1 << 64) - 1)
                                                        if value_46 < 0 or value_46 >= len(value_43.cells):
                                                            raise PortableFault(1, None)
                                                        value_47 = value_43.cells[value_46].get()
                                                        if value_47 is None:
                                                            raise PortableFault(1, None)
                                                        value_48 = value_47.get()
                                                        value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                                                        if value_49 is None:
                                                            raise PortableFault(1, None)
                                                        value_50 = value_49.get()
                                                        value_51 = local_t2p_l9533_7846ba72e1_24
                                                        value_52 = value_51
                                                        if math.isnan(value_52):
                                                            value_52 = 0
                                                        elif math.isinf(value_52):
                                                            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                                        else:
                                                            value_52 = int(value_52)
                                                        value_53 = int(value_52) & ((1 << 64) - 1)
                                                        if value_53 < 0 or value_53 >= len(value_50.cells):
                                                            raise PortableFault(1, None)
                                                        value_54 = value_50.cells[value_53].get()
                                                        local_t2p_l9534_5e4df4c281_54 = value_54
                                                        _roots.scopes[-1].append(local_t2p_l9534_5e4df4c281_54)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l9535_271d7a0af5_55 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_57 = local_t2p_l9535_271d7a0af5_55
                                                                    value_58 = local_t2p_l9534_5e4df4c281_54
                                                                    if value_58 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_59 = value_58.get()
                                                                    value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                                                                    if value_60 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_61 = value_60.get()
                                                                    value_62 = len(value_61.cells)
                                                                    value_63 = int(value_62) & ((1 << 64) - 1)
                                                                    value_64 = float(value_63)
                                                                    value_65 = value_57 < value_64
                                                                    value_66 = value_65
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_66:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_67 = local_t2p_l9534_5e4df4c281_54
                                                                        if value_67 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_68 = value_67.get()
                                                                        value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                                                                        if value_69 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_70 = value_69.get()
                                                                        value_71 = local_t2p_l9535_271d7a0af5_55
                                                                        value_72 = value_71
                                                                        if math.isnan(value_72):
                                                                            value_72 = 0
                                                                        elif math.isinf(value_72):
                                                                            value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                                                        else:
                                                                            value_72 = int(value_72)
                                                                        value_73 = int(value_72) & ((1 << 64) - 1)
                                                                        if value_73 < 0 or value_73 >= len(value_70.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_74 = value_70.cells[value_73].get()
                                                                        local_t2p_l9536_797ec3e0b6_74 = value_74
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_76 = local_t2p_l9536_797ec3e0b6_74
                                                                        value_77 = value_76 == "::-webkit-scrollbar"
                                                                        if value_77:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_78 = local_t2p_l9534_5e4df4c281_54
                                                                                            if value_78 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_79 = value_78.get()
                                                                                            value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                                                                                            if value_80 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_81 = value_80.get()
                                                                                            value_82 = local_t2p_l9535_271d7a0af5_55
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
                                                                                            value_86 = value_85.encode('utf-16-le')
                                                                                            def value_87(raw):
                                                                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                                            value_88 = value_87(value_86)
                                                                                            local_t2p_l9537_203b7e0619_88 = _roots.bind(_Cell(value_88))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        value_90 = _roots.keep(local_t2p_l9537_203b7e0619_88)
                                                                                        value_91 = value_90
                                                                                    local_t2p_l9538_92e07f4010_91 = value_91
                                                                                    _roots.scopes[-1].append(local_t2p_l9538_92e07f4010_91)
                                                                                with _roots.heap.statement_context:
                                                                                    value_93 = local_t2p_l9538_92e07f4010_91
                                                                                    if value_93 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_94 = value_93.get()
                                                                                    _stmt_stack[-1].append(value_94)
                                                                                    value_95 = len(value_94.cells)
                                                                                    value_96 = int(value_95) & ((1 << 64) - 1)
                                                                                    value_97 = float(value_96)
                                                                                    value_98 = value_97 == 19.0
                                                                                    if value_98:
                                                                                        value_99 = "*"
                                                                                    else:
                                                                                        value_100 = local_t2p_l9538_92e07f4010_91
                                                                                        if value_100 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_101 = value_100.get()
                                                                                        _stmt_stack[-1].append(value_101)
                                                                                        value_102 = 0.0
                                                                                        if math.isnan(value_102):
                                                                                            value_102 = 0
                                                                                        elif math.isinf(value_102):
                                                                                            value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                                                                                        else:
                                                                                            value_102 = int(value_102)
                                                                                        value_103 = int(value_102) & ((1 << 64) - 1)
                                                                                        value_104 = local_t2p_l9538_92e07f4010_91
                                                                                        if value_104 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_105 = value_104.get()
                                                                                        _stmt_stack[-1].append(value_105)
                                                                                        value_106 = len(value_105.cells)
                                                                                        value_107 = int(value_106) & ((1 << 64) - 1)
                                                                                        value_108 = float(value_107)
                                                                                        value_109 = value_108 - 19.0
                                                                                        value_110 = value_109
                                                                                        if math.isnan(value_110):
                                                                                            value_110 = 0
                                                                                        elif math.isinf(value_110):
                                                                                            value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                                                                                        else:
                                                                                            value_110 = int(value_110)
                                                                                        value_111 = int(value_110) & ((1 << 64) - 1)
                                                                                        if value_103 < 0 or value_111 < value_103 or value_111 > len(value_101.cells):
                                                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                        value_112 = _roots.keep(bytearray())
                                                                                        for value_113 in range(value_103, value_111):
                                                                                            value_114 = _roots.keep(value_101.cells[value_113].get())
                                                                                            if not (0 <= value_114 <= 65535) or int(value_114) != value_114:
                                                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                            value_115 = int(value_114)
                                                                                            value_112.append(value_115 & 255)
                                                                                            value_112.append(value_115 >> 8)
                                                                                        try:
                                                                                            value_116 = value_112.decode('utf-16-le')
                                                                                        except UnicodeDecodeError:
                                                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                        value_99 = value_116
                                                                                    local_t2p_l9539_d1b06635d4_116 = value_99
                                                                                with _roots.heap.statement_context:
                                                                                    value_118 = local_t2p_l9530_cd0bf03e56_13.get()
                                                                                    _stmt_stack[-1].append(value_118)
                                                                                    if value_118 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_119 = value_118.get()
                                                                                    _stmt_stack[-1].append(value_119)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_120 = local_t2p_l9539_d1b06635d4_116
                                                                                            value_121 = local_t2p_l9534_5e4df4c281_54
                                                                                            value_122 = local_t2p_l9531_1d54a4e35d_14
                                                                                            value_123 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_IndexedSelector__c0ee4e6d52(value_120, value_121, value_122)
                                                                                            local_t2p_l9540_9a97621355_123 = _roots.bind(_Cell(value_123))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        value_125 = _roots.keep(local_t2p_l9540_9a97621355_123)
                                                                                        value_126 = value_125
                                                                                    value_127 = value_119.capacity
                                                                                    try:
                                                                                        value_119.cells.append(_Cell(value_126))
                                                                                        value_128 = len(value_119.cells)
                                                                                        value_119.capacity = value_127 if value_128 <= value_127 else max(value_128, max(1, value_127 * 2))
                                                                                        if value_119.capacity != value_127:
                                                                                            value_119.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Continue()
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_129 = local_t2p_l9536_797ec3e0b6_74
                                                                        value_130 = value_129 == ""
                                                                        if value_130:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Continue()
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_131 = local_t2p_l9526_a2c53f4709_3.get()
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = _Cell(value_131)
                                                                        _stmt_stack[-1].append(value_132)
                                                                        value_133 = local_t2p_l9536_797ec3e0b6_74
                                                                        value_134 = _Cell(value_133)
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_132, value_134)
                                                                        local_t2p_l9541_243313d2cc_135 = value_135
                                                                    with _roots.heap.statement_context:
                                                                        value_137 = local_t2p_l9541_243313d2cc_135
                                                                        value_138 = value_137 < 0.0
                                                                        if value_138:
                                                                            try:
                                                                                value_139 = local_t2p_l9528_d7018e32c2_8.get()
                                                                                if value_139 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_140 = value_139.get()
                                                                                value_141 = len(value_140.cells)
                                                                                value_142 = int(value_141) & ((1 << 64) - 1)
                                                                                value_143 = float(value_142)
                                                                                local_t2p_l9541_243313d2cc_135 = value_143
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_144 = local_t2p_l9526_a2c53f4709_3.get()
                                                                                _stmt_stack[-1].append(value_144)
                                                                                value_145 = _Cell(value_144)
                                                                                _stmt_stack[-1].append(value_145)
                                                                                value_146 = local_t2p_l9536_797ec3e0b6_74
                                                                                value_147 = _Cell(value_146)
                                                                                _stmt_stack[-1].append(value_147)
                                                                                value_148 = unit_73e301235121.fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_145, value_147)
                                                                            with _roots.heap.statement_context:
                                                                                value_149 = local_t2p_l9528_d7018e32c2_8.get()
                                                                                _stmt_stack[-1].append(value_149)
                                                                                if value_149 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_150 = value_149.get()
                                                                                _stmt_stack[-1].append(value_150)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_151 = _Vector([], 0)
                                                                                        local_t2p_l9542_08d6d37aa3_151 = _roots.bind(_Cell(value_151))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_153 = _roots.keep(local_t2p_l9542_08d6d37aa3_151)
                                                                                    value_154 = value_153
                                                                                value_155 = value_150.capacity
                                                                                try:
                                                                                    value_150.cells.append(_Cell(value_154))
                                                                                    value_156 = len(value_150.cells)
                                                                                    value_150.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                                                                                    if value_150.capacity != value_155:
                                                                                        value_150.owner = object()
                                                                                except (MemoryError, OverflowError):
                                                                                    raise PortableFault(1, None)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_157 = local_t2p_l9528_d7018e32c2_8.get()
                                                                        _stmt_stack[-1].append(value_157)
                                                                        if value_157 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_158 = value_157.get()
                                                                        _stmt_stack[-1].append(value_158)
                                                                        value_159 = local_t2p_l9541_243313d2cc_135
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
                                                                        _stmt_stack[-1].append(value_162)
                                                                        if value_162 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_163 = value_162.get()
                                                                        _stmt_stack[-1].append(value_163)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_164 = local_t2p_l9534_5e4df4c281_54
                                                                                if value_164 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_165 = value_164.get()
                                                                                value_166 = (value_165._fields[0].get() if value_165._addressed & (1 << 0) else value_165._fields[0])
                                                                                if value_166 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_167 = value_166.get()
                                                                                value_168 = local_t2p_l9535_271d7a0af5_55
                                                                                value_169 = value_168
                                                                                if math.isnan(value_169):
                                                                                    value_169 = 0
                                                                                elif math.isinf(value_169):
                                                                                    value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                                                                else:
                                                                                    value_169 = int(value_169)
                                                                                value_170 = int(value_169) & ((1 << 64) - 1)
                                                                                if value_170 < 0 or value_170 >= len(value_167.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_171 = value_167.cells[value_170].get()
                                                                                value_172 = local_t2p_l9534_5e4df4c281_54
                                                                                value_173 = local_t2p_l9531_1d54a4e35d_14
                                                                                value_174 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_IndexedSelector__c0ee4e6d52(value_171, value_172, value_173)
                                                                                local_t2p_l9543_3417cb676a_174 = _roots.bind(_Cell(value_174))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_176 = _roots.keep(local_t2p_l9543_3417cb676a_174)
                                                                            value_177 = value_176
                                                                        value_178 = value_163.capacity
                                                                        try:
                                                                            value_163.cells.append(_Cell(value_177))
                                                                            value_179 = len(value_163.cells)
                                                                            value_163.capacity = value_178 if value_179 <= value_178 else max(value_179, max(1, value_178 * 2))
                                                                            if value_163.capacity != value_178:
                                                                                value_163.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_180 = local_t2p_l9535_271d7a0af5_55
                                                                        value_181 = value_180 + 1.0
                                                                        local_t2p_l9535_271d7a0af5_55 = value_181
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
                                                        value_182 = local_t2p_l9531_1d54a4e35d_14
                                                        value_183 = value_182 + 1.0
                                                        local_t2p_l9531_1d54a4e35d_14 = value_183
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                            value_41()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_184():
                                                nonlocal local_t2p_l9531_1d54a4e35d_14, local_t2p_l9532_7bd37020cc_15, local_t2p_l9533_7846ba72e1_24
                                                try:
                                                    value_185 = local_t2p_l9533_7846ba72e1_24
                                                    value_186 = value_185 + 1.0
                                                    local_t2p_l9533_7846ba72e1_24 = value_186
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_184()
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
                                value_187 = local_t2p_l9532_7bd37020cc_15
                                value_188 = value_187 + 1.0
                                local_t2p_l9532_7bd37020cc_15 = value_188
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
                with _roots.heap.scope_context:
                    try:
                        value_189 = local_t2p_l9526_a2c53f4709_3.get()
                        value_190 = local_t2p_l9528_d7018e32c2_8.get()
                        value_191 = local_t2p_l9530_cd0bf03e56_13.get()
                        value_192 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SheetIndex_46342_e9dfdea090(value_189, value_190, value_191)
                        local_t2p_l9544_2419750622_192 = _roots.bind(_Cell(value_192))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_194 = _roots.keep(local_t2p_l9544_2419750622_192)
                    value_195 = value_194
                _roots.operands[0].append(value_195)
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

_linked_fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674 = False
def fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674(state, local_t2p_l9560_9cb96a6d6f_0, local_t2p_l9561_4fda1576ca_1, local_t2p_l9562_06ae1ef6e9_2):
    "Generated function: fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674"
    global _linked_fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674, unit_1b75432f32d2, unit_b1718dedae56, unit_bc6bfd611a40, unit_ca9d0aa8d6b4, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_style_ts_liveSubject_4876_aff8681674 = True
    with state._heap.frame(state, (local_t2p_l9560_9cb96a6d6f_0, local_t2p_l9561_4fda1576ca_1, local_t2p_l9562_06ae1ef6e9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l9560_9cb96a6d6f_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = local_t2p_l9561_4fda1576ca_1.get()
                value_9 = value_8
                if math.isnan(value_9):
                    value_9 = 0
                elif math.isinf(value_9):
                    value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                else:
                    value_9 = int(value_9)
                value_10 = int(value_9) & ((1 << 64) - 1)
                if value_10 < 0 or value_10 >= len(value_7.cells):
                    raise PortableFault(1, None)
                value_11 = value_7.cells[value_10].get()
                local_t2p_l9563_9324675532_11 = value_11
                _roots.scopes[-1].append(local_t2p_l9563_9324675532_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l9564_f4a64a3fcc_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l9564_f4a64a3fcc_13)
                    value_16 = value_15
                local_t2p_l9565_93804b041a_16 = value_16
                _roots.scopes[-1].append(local_t2p_l9565_93804b041a_16)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = _Vector([], 0)
                        local_t2p_l9566_8d5e09b927_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l9566_8d5e09b927_18)
                    value_21 = value_20
                local_t2p_l9567_1da2004c57_21 = value_21
                _roots.scopes[-1].append(local_t2p_l9567_1da2004c57_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l9561_4fda1576ca_1.get()
                local_t2p_l9568_f6f55f77b4_23 = value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_25 = local_t2p_l9568_f6f55f77b4_23
                        value_26 = value_25 > 0.0
                        value_27 = value_26
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_27:
                        break
                    try:
                        try:
                            value_28 = local_t2p_l9560_9cb96a6d6f_0.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = local_t2p_l9568_f6f55f77b4_23
                            value_33 = value_32
                            if math.isnan(value_33):
                                value_33 = 0
                            elif math.isinf(value_33):
                                value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                            else:
                                value_33 = int(value_33)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            if value_34 < 0 or value_34 >= len(value_31.cells):
                                raise PortableFault(1, None)
                            value_35 = value_31.cells[value_34].get()
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
                            local_t2p_l9568_f6f55f77b4_23 = value_37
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
                value_38 = local_t2p_l9560_9cb96a6d6f_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l9561_4fda1576ca_1.get()
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l9562_06ae1ef6e9_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l9565_93804b041a_16
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l9567_1da2004c57_21
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        return value_48(value_50, value_52, value_54, value_56, value_58)
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294), (state, capture0, capture1, capture2, capture3, capture4,))
                value_59 = _roots.keep(value_48(value_39, value_41, value_43, value_45, value_47))
                local_t2p_l9569_15c89a0bcf_59 = _roots.bind(_Cell(value_59))
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l9568_f6f55f77b4_23
                value_62 = value_61 == 0.0
                if value_62:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l9569_15c89a0bcf_59.get()
                        _stmt_stack[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.invoke("*")
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_65 = local_t2p_l9569_15c89a0bcf_59.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l9563_9324675532_11
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_69 = value_65.invoke(value_68)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_70 = local_t2p_l9563_9324675532_11
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = (value_71._fields[5].get() if value_71._addressed & (1 << 5) else value_71._fields[5])
                        value_73 = value_72 == 0.0
                        if value_73:
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l9569_15c89a0bcf_59.get()
                                _stmt_stack[-1].append(value_74)
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74.invoke(":root")
                            except (_Return, _Thrown) as _stmt_error:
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
                        try:
                            local_t2p_l9570_4105ebc12d_75 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_77 = local_t2p_l9570_4105ebc12d_75
                                    value_78 = local_t2p_l9563_9324675532_11
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    value_80 = (value_79._fields[8].get() if value_79._addressed & (1 << 8) else value_79._fields[8])
                                    if value_80 is None:
                                        raise PortableFault(1, None)
                                    value_81 = value_80.get()
                                    value_82 = len(value_81.cells)
                                    value_83 = int(value_82) & ((1 << 64) - 1)
                                    value_84 = float(value_83)
                                    value_85 = value_77 < value_84
                                    value_86 = value_85
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_86:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_87 = local_t2p_l9563_9324675532_11
                                            if value_87 is None:
                                                raise PortableFault(1, None)
                                            value_88 = value_87.get()
                                            value_89 = (value_88._fields[8].get() if value_88._addressed & (1 << 8) else value_88._fields[8])
                                            if value_89 is None:
                                                raise PortableFault(1, None)
                                            value_90 = value_89.get()
                                            value_91 = local_t2p_l9570_4105ebc12d_75
                                            value_92 = value_91
                                            if math.isnan(value_92):
                                                value_92 = 0
                                            elif math.isinf(value_92):
                                                value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                            else:
                                                value_92 = int(value_92)
                                            value_93 = int(value_92) & ((1 << 64) - 1)
                                            if value_93 < 0 or value_93 >= len(value_90.cells):
                                                raise PortableFault(1, None)
                                            value_94 = value_90.cells[value_93].get()
                                            local_t2p_l9571_347dc07a9b_94 = _roots.bind(_Cell(value_94))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_96 = local_t2p_l9569_15c89a0bcf_59.get()
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = local_t2p_l9571_347dc07a9b_94.get()
                                            _stmt_stack[-1].append(value_97)
                                            if value_97 is None:
                                                raise PortableFault(1, None)
                                            value_98 = value_97.get()
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                                            value_100 = "[" + value_99
                                            if value_96 is None:
                                                raise PortableFault(1, None)
                                            value_101 = value_96.invoke(value_100)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_102 = local_t2p_l9571_347dc07a9b_94.get()
                                            _stmt_stack[-1].append(value_102)
                                            if value_102 is None:
                                                raise PortableFault(1, None)
                                            value_103 = value_102.get()
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
                                            value_105 = value_104 == "id"
                                            if value_105:
                                                def value_106():
                                                    nonlocal local_t2p_l9568_f6f55f77b4_23, local_t2p_l9570_4105ebc12d_75
                                                    with _roots.heap.statement_context:
                                                        value_107 = local_t2p_l9569_15c89a0bcf_59.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = local_t2p_l9571_347dc07a9b_94.get()
                                                        _stmt_stack[-1].append(value_108)
                                                        if value_108 is None:
                                                            raise PortableFault(1, None)
                                                        value_109 = value_108.get()
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
                                                        value_111 = "#" + value_110
                                                        if value_107 is None:
                                                            raise PortableFault(1, None)
                                                        value_112 = value_107.invoke(value_111)
                                                value_106()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_113 = local_t2p_l9571_347dc07a9b_94.get()
                                            _stmt_stack[-1].append(value_113)
                                            if value_113 is None:
                                                raise PortableFault(1, None)
                                            value_114 = value_113.get()
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = (value_114._fields[0].get() if value_114._addressed & (1 << 0) else value_114._fields[0])
                                            value_116 = value_115 == "class"
                                            if value_116:
                                                def value_117():
                                                    nonlocal local_t2p_l9568_f6f55f77b4_23, local_t2p_l9570_4105ebc12d_75
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_118 = local_t2p_l9571_347dc07a9b_94.get()
                                                                    if value_118 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_119 = value_118.get()
                                                                    value_120 = (value_119._fields[1].get() if value_119._addressed & (1 << 1) else value_119._fields[1])
                                                                    value_121 = value_120.encode('utf-16-le')
                                                                    def value_122(raw):
                                                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                                    value_123 = value_122(value_121)
                                                                    local_t2p_l9572_f641a6989f_123 = _roots.bind(_Cell(value_123))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_125 = _roots.keep(local_t2p_l9572_f641a6989f_123)
                                                                value_126 = value_125
                                                            local_t2p_l9573_3950298219_126 = value_126
                                                            _roots.scopes[-1].append(local_t2p_l9573_3950298219_126)
                                                        try:
                                                            local_t2p_l9574_6b351eaf17_127 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l9575_dd658a1fb2_128 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_130 = local_t2p_l9575_dd658a1fb2_128
                                                                        value_131 = local_t2p_l9573_3950298219_126
                                                                        if value_131 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_132 = value_131.get()
                                                                        value_133 = len(value_132.cells)
                                                                        value_134 = int(value_133) & ((1 << 64) - 1)
                                                                        value_135 = float(value_134)
                                                                        value_136 = value_130 <= value_135
                                                                        value_137 = value_136
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_137:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_138 = local_t2p_l9575_dd658a1fb2_128
                                                                            value_139 = local_t2p_l9573_3950298219_126
                                                                            if value_139 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_140 = value_139.get()
                                                                            _stmt_stack[-1].append(value_140)
                                                                            value_141 = len(value_140.cells)
                                                                            value_142 = int(value_141) & ((1 << 64) - 1)
                                                                            value_143 = float(value_142)
                                                                            value_144 = value_138 == value_143
                                                                            value_145 = value_144
                                                                            if not value_144:
                                                                                value_146 = local_t2p_l9573_3950298219_126
                                                                                if value_146 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_147 = value_146.get()
                                                                                _stmt_stack[-1].append(value_147)
                                                                                value_148 = local_t2p_l9575_dd658a1fb2_128
                                                                                value_149 = value_148
                                                                                if math.isnan(value_149):
                                                                                    value_149 = 0
                                                                                elif math.isinf(value_149):
                                                                                    value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                                                                else:
                                                                                    value_149 = int(value_149)
                                                                                value_150 = int(value_149) & ((1 << 64) - 1)
                                                                                if value_150 < 0 or value_150 >= len(value_147.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_151 = value_147.cells[value_150].get()
                                                                                value_152 = _Cell(value_151)
                                                                                _stmt_stack[-1].append(value_152)
                                                                                value_153 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_152)
                                                                                value_145 = value_153
                                                                            if value_145:
                                                                                with _roots.heap.statement_context:
                                                                                    value_154 = local_t2p_l9574_6b351eaf17_127
                                                                                    value_155 = local_t2p_l9575_dd658a1fb2_128
                                                                                    value_156 = value_154 < value_155
                                                                                    if value_156:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_157 = local_t2p_l9569_15c89a0bcf_59.get()
                                                                                            _stmt_stack[-1].append(value_157)
                                                                                            value_158 = local_t2p_l9573_3950298219_126
                                                                                            if value_158 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_159 = value_158.get()
                                                                                            _stmt_stack[-1].append(value_159)
                                                                                            value_160 = local_t2p_l9574_6b351eaf17_127
                                                                                            value_161 = value_160
                                                                                            if math.isnan(value_161):
                                                                                                value_161 = 0
                                                                                            elif math.isinf(value_161):
                                                                                                value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                                                                                            else:
                                                                                                value_161 = int(value_161)
                                                                                            value_162 = int(value_161) & ((1 << 64) - 1)
                                                                                            value_163 = local_t2p_l9575_dd658a1fb2_128
                                                                                            value_164 = value_163
                                                                                            if math.isnan(value_164):
                                                                                                value_164 = 0
                                                                                            elif math.isinf(value_164):
                                                                                                value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                                                                                            else:
                                                                                                value_164 = int(value_164)
                                                                                            value_165 = int(value_164) & ((1 << 64) - 1)
                                                                                            if value_162 < 0 or value_165 < value_162 or value_165 > len(value_159.cells):
                                                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                            value_166 = _roots.keep(bytearray())
                                                                                            for value_167 in range(value_162, value_165):
                                                                                                value_168 = _roots.keep(value_159.cells[value_167].get())
                                                                                                if not (0 <= value_168 <= 65535) or int(value_168) != value_168:
                                                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                                value_169 = int(value_168)
                                                                                                value_166.append(value_169 & 255)
                                                                                                value_166.append(value_169 >> 8)
                                                                                            try:
                                                                                                value_170 = value_166.decode('utf-16-le')
                                                                                            except UnicodeDecodeError:
                                                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                                            value_171 = "." + value_170
                                                                                            if value_157 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_172 = value_157.invoke(value_171)
                                                                                    else:
                                                                                        pass
                                                                                try:
                                                                                    value_173 = local_t2p_l9575_dd658a1fb2_128
                                                                                    value_174 = value_173 + 1.0
                                                                                    local_t2p_l9574_6b351eaf17_127 = value_174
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
                                                                            value_175 = local_t2p_l9575_dd658a1fb2_128
                                                                            value_176 = value_175 + 1.0
                                                                            local_t2p_l9575_dd658a1fb2_128 = value_176
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    except _Continue:
                                                                        continue
                                                                    except _Break:
                                                                        break
                                                value_117()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_177 = local_t2p_l9570_4105ebc12d_75
                                        value_178 = value_177 + 1.0
                                        local_t2p_l9570_4105ebc12d_75 = value_178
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
                value_179 = local_t2p_l9560_9cb96a6d6f_0.get()
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = local_t2p_l9561_4fda1576ca_1.get()
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell("style")
                _stmt_stack[-1].append(value_183)
                value_184 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_180, value_182, value_183)
                _stmt_stack[-1].append(value_184)
                local_t2p_l9576_31d2a73af7_184 = value_184
                _roots.scopes[-1].append(local_t2p_l9576_31d2a73af7_184)
            except (_Return, _Thrown) as _stmt_error:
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
                value_186 = local_t2p_l9576_31d2a73af7_184
                value_187 = _storage._read_tag_722c8d56560652(value_186, _roots.operands[-1])
                value_188 = value_187 == 4
                if value_188:
                    _stmt_stack.append([])
                    try:
                        value_189 = local_t2p_l9565_93804b041a_16
                        if value_189 is None:
                            raise PortableFault(1, None)
                        value_190 = value_189.get()
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_191 = local_t2p_l9576_31d2a73af7_184
                                if value_191.tag != 4:
                                    raise PortableFault(1, None)
                                value_192 = value_191._read(0)
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = _Cell(True)
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, value_193, value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = _roots.keep(unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", 1073741824.0, value_195))
                                local_t2p_l9577_124fcbd474_196 = _roots.bind(_Cell(value_196))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = _roots.keep(local_t2p_l9577_124fcbd474_196)
                            value_199 = value_198
                        value_200 = value_190.capacity
                        try:
                            value_190.cells.append(_Cell(value_199))
                            value_201 = len(value_190.cells)
                            value_190.capacity = value_200 if value_201 <= value_200 else max(value_201, max(1, value_200 * 2))
                            if value_190.capacity != value_200:
                                value_190.owner = object()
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
                value_202 = local_t2p_l9568_f6f55f77b4_23
                value_203 = value_202 == 0.0
                value_204 = value_203
                if value_203:
                    value_205 = local_t2p_l9562_06ae1ef6e9_2.get()
                    _stmt_stack[-1].append(value_205)
                    if value_205 is None:
                        raise PortableFault(1, None)
                    value_206 = value_205.get()
                    _stmt_stack[-1].append(value_206)
                    value_207 = (value_206._fields[2].get() if value_206._addressed & (1 << 2) else value_206._fields[2])
                    _stmt_stack[-1].append(value_207)
                    if value_207 is None:
                        raise PortableFault(1, None)
                    value_208 = value_207.get()
                    _stmt_stack[-1].append(value_208)
                    value_209 = len(value_208.cells)
                    value_210 = int(value_209) & ((1 << 64) - 1)
                    value_211 = float(value_210)
                    value_212 = value_211 > 0.0
                    value_204 = value_212
                if value_204:
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l9560_9cb96a6d6f_0.get()
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = local_t2p_l9561_4fda1576ca_1.get()
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = local_t2p_l9562_06ae1ef6e9_2.get()
                        _stmt_stack[-1].append(value_217)
                        if value_217 is None:
                            raise PortableFault(1, None)
                        value_218 = value_217.get()
                        _stmt_stack[-1].append(value_218)
                        value_219 = (value_218._fields[2].get() if value_218._addressed & (1 << 2) else value_218._fields[2])
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = local_t2p_l9565_93804b041a_16
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_scrollbarRules_4_14c4ce2b2d(state, value_214, value_216, value_220, value_222)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_224 = local_t2p_l9565_93804b041a_16
                _roots.operands[0].append(value_224)
                return value_224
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294(state, local_t2p_l9794_a914788679_0, local_t2p_l9795_4b83474a23_1, local_t2p_l9796_af8b4af8c9_2, local_t2p_l9797_14f53df20c_3, local_t2p_l9798_e64dfe485d_4, local_t2p_l9799_4f82787447_5) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294, unit_1b75432f32d2, unit_71732140551d, unit_b1718dedae56, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_48_4abf671294 = True
    with state._heap.frame(state, (local_t2p_l9794_a914788679_0, local_t2p_l9795_4b83474a23_1, local_t2p_l9796_af8b4af8c9_2, local_t2p_l9797_14f53df20c_3, local_t2p_l9798_e64dfe485d_4, local_t2p_l9799_4f82787447_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9796_af8b4af8c9_2.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9799_4f82787447_5.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_10, value_12)
                local_t2p_l9800_690ab61bbe_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l9800_690ab61bbe_13
                value_16 = value_15 < 0.0
                if value_16:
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
                value_17 = local_t2p_l9796_af8b4af8c9_2.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = local_t2p_l9800_690ab61bbe_13
                value_22 = value_21
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                if value_23 < 0 or value_23 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_24 = value_20.cells[value_23].get()
                local_t2p_l9801_bab695cfe5_24 = value_24
                _roots.scopes[-1].append(local_t2p_l9801_bab695cfe5_24)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9802_68441c21cc_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l9802_68441c21cc_25
                            value_28 = local_t2p_l9801_bab695cfe5_24
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_35 = local_t2p_l9801_bab695cfe5_24
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    value_37 = local_t2p_l9802_68441c21cc_25
                                    value_38 = value_37
                                    if math.isnan(value_38):
                                        value_38 = 0
                                    elif math.isinf(value_38):
                                        value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                    else:
                                        value_38 = int(value_38)
                                    value_39 = int(value_38) & ((1 << 64) - 1)
                                    if value_39 < 0 or value_39 >= len(value_36.cells):
                                        raise PortableFault(1, None)
                                    value_40 = value_36.cells[value_39].get()
                                    local_t2p_l9803_72afc0ed8f_40 = value_40
                                    _roots.scopes[-1].append(local_t2p_l9803_72afc0ed8f_40)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_42 = local_t2p_l9794_a914788679_0.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l9795_4b83474a23_1.get()
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l9803_72afc0ed8f_40
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_71732140551d.fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_43, value_45, value_49)
                                    local_t2p_l9804_a3a4bb61be_50 = value_50
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_52 = local_t2p_l9804_a3a4bb61be_50
                                    value_53 = value_52 < 0.0
                                    if value_53:
                                        def value_54():
                                            nonlocal local_t2p_l9800_690ab61bbe_13, local_t2p_l9802_68441c21cc_25, local_t2p_l9804_a3a4bb61be_50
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
                                        value_54()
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
                                    value_55 = local_t2p_l9798_e64dfe485d_4.get()
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    value_57 = len(value_56.cells)
                                    value_58 = int(value_57) & ((1 << 64) - 1)
                                    value_59 = float(value_58)
                                    local_t2p_l9805_235935f642_59 = value_59
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    while True:
                                        try:
                                            value_61 = local_t2p_l9805_235935f642_59
                                            value_62 = value_61 > 0.0
                                            value_63 = value_62
                                            if value_62:
                                                value_64 = local_t2p_l9798_e64dfe485d_4.get()
                                                if value_64 is None:
                                                    raise PortableFault(1, None)
                                                value_65 = value_64.get()
                                                value_66 = local_t2p_l9805_235935f642_59
                                                value_67 = value_66 - 1.0
                                                value_68 = value_67
                                                if math.isnan(value_68):
                                                    value_68 = 0
                                                elif math.isinf(value_68):
                                                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                                else:
                                                    value_68 = int(value_68)
                                                value_69 = int(value_68) & ((1 << 64) - 1)
                                                if value_69 < 0 or value_69 >= len(value_65.cells):
                                                    raise PortableFault(1, None)
                                                value_70 = value_65.cells[value_69].get()
                                                value_71 = local_t2p_l9803_72afc0ed8f_40
                                                if value_71 is None:
                                                    raise PortableFault(1, None)
                                                value_72 = value_71.get()
                                                value_73 = (value_72._fields[2].get() if value_72._addressed & (1 << 2) else value_72._fields[2])
                                                value_74 = value_70 > value_73
                                                value_63 = value_74
                                            value_75 = value_63
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_75:
                                            break
                                        try:
                                            def value_76():
                                                nonlocal local_t2p_l9800_690ab61bbe_13, local_t2p_l9802_68441c21cc_25, local_t2p_l9804_a3a4bb61be_50, local_t2p_l9805_235935f642_59
                                                try:
                                                    value_77 = local_t2p_l9805_235935f642_59
                                                    value_78 = value_77 - 1.0
                                                    local_t2p_l9805_235935f642_59 = value_78
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_76()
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
                                with _roots.heap.statement_context:
                                    value_79 = local_t2p_l9805_235935f642_59
                                    value_80 = value_79 > 0.0
                                    value_81 = value_80
                                    if value_80:
                                        value_82 = local_t2p_l9798_e64dfe485d_4.get()
                                        _stmt_stack[-1].append(value_82)
                                        if value_82 is None:
                                            raise PortableFault(1, None)
                                        value_83 = value_82.get()
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = local_t2p_l9805_235935f642_59
                                        value_85 = value_84 - 1.0
                                        value_86 = value_85
                                        if math.isnan(value_86):
                                            value_86 = 0
                                        elif math.isinf(value_86):
                                            value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                        else:
                                            value_86 = int(value_86)
                                        value_87 = int(value_86) & ((1 << 64) - 1)
                                        if value_87 < 0 or value_87 >= len(value_83.cells):
                                            raise PortableFault(1, None)
                                        value_88 = value_83.cells[value_87].get()
                                        value_89 = local_t2p_l9803_72afc0ed8f_40
                                        if value_89 is None:
                                            raise PortableFault(1, None)
                                        value_90 = value_89.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = (value_90._fields[2].get() if value_90._addressed & (1 << 2) else value_90._fields[2])
                                        value_92 = value_88 == value_91
                                        value_81 = value_92
                                    if value_81:
                                        def value_93():
                                            nonlocal local_t2p_l9800_690ab61bbe_13, local_t2p_l9802_68441c21cc_25, local_t2p_l9804_a3a4bb61be_50, local_t2p_l9805_235935f642_59
                                            with _roots.heap.statement_context:
                                                value_94 = local_t2p_l9804_a3a4bb61be_50
                                                value_95 = local_t2p_l9797_14f53df20c_3.get()
                                                _stmt_stack[-1].append(value_95)
                                                if value_95 is None:
                                                    raise PortableFault(1, None)
                                                value_96 = value_95.get()
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = local_t2p_l9805_235935f642_59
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
                                                _stmt_stack[-1].append(value_101)
                                                if value_101 is None:
                                                    raise PortableFault(1, None)
                                                value_102 = value_101.get()
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                                                value_104 = value_94 > value_103
                                                if value_104:
                                                    try:
                                                        value_105 = None
                                                        try:
                                                            value_107 = local_t2p_l9797_14f53df20c_3.get()
                                                            if value_107 is None:
                                                                raise PortableFault(1, None)
                                                            value_108 = value_107.get()
                                                            value_109 = local_t2p_l9805_235935f642_59
                                                            value_110 = value_109 - 1.0
                                                            value_111 = value_110
                                                            if math.isnan(value_111):
                                                                value_111 = 0
                                                            elif math.isinf(value_111):
                                                                value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                                                            else:
                                                                value_111 = int(value_111)
                                                            value_112 = int(value_111) & ((1 << 64) - 1)
                                                            if value_112 < 0 or value_112 >= len(value_108.cells):
                                                                raise PortableFault(1, None)
                                                            value_113 = value_108.cells[value_112].get()
                                                            if value_113 is None:
                                                                raise PortableFault(1, None)
                                                            value_114 = value_113.get()
                                                            value_106 = value_114
                                                        except PortableFault as value_115:
                                                            value_105 = value_115
                                                            value_106 = None
                                                        value_116 = local_t2p_l9804_a3a4bb61be_50
                                                        if value_105 is not None:
                                                            raise value_105
                                                        value_106._cell(1).value = value_116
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
                                        value_93()
                                    else:
                                        pass
                                try:
                                    value_117 = local_t2p_l9803_72afc0ed8f_40
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    value_119 = (value_118._fields[1].get() if value_118._addressed & (1 << 1) else value_118._fields[1])
                                    local_t2p_l9806_2118e79ea7_119 = _roots.bind(_Cell(value_119))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_121 = local_t2p_l9806_2118e79ea7_119.get()
                                    _stmt_stack[-1].append(value_121)
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = (value_122._fields[3].get() if value_122._addressed & (1 << 3) else value_122._fields[3])
                                    value_124 = not (value_123)
                                    if value_124:
                                        def value_125():
                                            nonlocal local_t2p_l9800_690ab61bbe_13, local_t2p_l9802_68441c21cc_25, local_t2p_l9804_a3a4bb61be_50, local_t2p_l9805_235935f642_59
                                            with _roots.heap.statement_context:
                                                value_126 = None
                                                try:
                                                    value_128 = local_t2p_l9806_2118e79ea7_119.get()
                                                    _stmt_stack[-1].append(value_128)
                                                    if value_128 is None:
                                                        raise PortableFault(1, None)
                                                    value_129 = value_128.get()
                                                    _stmt_stack[-1].append(value_129)
                                                    value_127 = value_129
                                                except PortableFault as value_130:
                                                    value_126 = value_130
                                                    value_127 = None
                                                value_131 = local_t2p_l9806_2118e79ea7_119.get()
                                                _stmt_stack[-1].append(value_131)
                                                if value_131 is None:
                                                    raise PortableFault(1, None)
                                                value_132 = value_131.get()
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = (value_132._fields[2].get() if value_132._addressed & (1 << 2) else value_132._fields[2])
                                                value_134 = _Cell(value_133)
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = _Cell(True)
                                                _stmt_stack[-1].append(value_135)
                                                value_136 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, value_134, value_135)
                                                _stmt_stack[-1].append(value_136)
                                                if value_126 is not None:
                                                    raise value_126
                                                value_127._cell(4).value = value_136
                                            try:
                                                value_137 = None
                                                try:
                                                    value_139 = local_t2p_l9806_2118e79ea7_119.get()
                                                    if value_139 is None:
                                                        raise PortableFault(1, None)
                                                    value_140 = value_139.get()
                                                    value_138 = value_140
                                                except PortableFault as value_141:
                                                    value_137 = value_141
                                                    value_138 = None
                                                if value_137 is not None:
                                                    raise value_137
                                                value_138._cell(3).value = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_125()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_142 = local_t2p_l9804_a3a4bb61be_50
                                            value_143 = local_t2p_l9806_2118e79ea7_119.get()
                                            if value_143 is None:
                                                raise PortableFault(1, None)
                                            value_144 = value_143.get()
                                            value_145 = (value_144._fields[4].get() if value_144._addressed & (1 << 4) else value_144._fields[4])
                                            value_146 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", value_142, value_145)
                                            local_t2p_l9807_7b129187da_146 = _roots.bind(_Cell(value_146))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_148 = _roots.keep(local_t2p_l9807_7b129187da_146)
                                        value_149 = value_148
                                    local_t2p_l9808_c8212d25d1_149 = value_149
                                    _roots.scopes[-1].append(local_t2p_l9808_c8212d25d1_149)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_151 = local_t2p_l9798_e64dfe485d_4.get()
                                    _stmt_stack[-1].append(value_151)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_152 = value_151.get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = local_t2p_l9803_72afc0ed8f_40
                                    if value_153 is None:
                                        raise PortableFault(1, None)
                                    value_154 = value_153.get()
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = (value_154._fields[2].get() if value_154._addressed & (1 << 2) else value_154._fields[2])
                                    value_156 = value_152.capacity
                                    try:
                                        value_152.cells.append(_Cell(value_155))
                                        value_157 = len(value_152.cells)
                                        value_152.capacity = value_156 if value_157 <= value_156 else max(value_157, max(1, value_156 * 2))
                                        if value_152.capacity != value_156:
                                            value_152.owner = object()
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
                                    value_158 = local_t2p_l9797_14f53df20c_3.get()
                                    _stmt_stack[-1].append(value_158)
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158.get()
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = local_t2p_l9808_c8212d25d1_149
                                    value_161 = value_159.capacity
                                    try:
                                        value_159.cells.append(_Cell(value_160))
                                        value_162 = len(value_159.cells)
                                        value_159.capacity = value_161 if value_162 <= value_161 else max(value_162, max(1, value_161 * 2))
                                        if value_159.capacity != value_161:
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
                                with _roots.heap.statement_context:
                                    try:
                                        value_163 = local_t2p_l9798_e64dfe485d_4.get()
                                        if value_163 is None:
                                            raise PortableFault(1, None)
                                        value_164 = value_163.get()
                                        value_165 = len(value_164.cells)
                                        value_166 = int(value_165) & ((1 << 64) - 1)
                                        value_167 = float(value_166)
                                        value_168 = value_167 - 1.0
                                        local_t2p_l9809_e5ff7c2c6e_168 = value_168
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_170 = local_t2p_l9809_e5ff7c2c6e_168
                                                value_171 = local_t2p_l9805_235935f642_59
                                                value_172 = value_170 > value_171
                                                value_173 = value_172
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_173:
                                                break
                                            try:
                                                def value_174():
                                                    nonlocal local_t2p_l9800_690ab61bbe_13, local_t2p_l9802_68441c21cc_25, local_t2p_l9804_a3a4bb61be_50, local_t2p_l9805_235935f642_59, local_t2p_l9809_e5ff7c2c6e_168
                                                    try:
                                                        value_175 = None
                                                        try:
                                                            value_177 = local_t2p_l9798_e64dfe485d_4.get()
                                                            if value_177 is None:
                                                                raise PortableFault(1, None)
                                                            value_178 = value_177.get()
                                                            value_176 = value_178
                                                        except PortableFault as value_179:
                                                            value_175 = value_179
                                                            value_176 = None
                                                        value_180 = local_t2p_l9809_e5ff7c2c6e_168
                                                        value_181 = value_180
                                                        if math.isnan(value_181):
                                                            value_181 = 0
                                                        elif math.isinf(value_181):
                                                            value_181 = ((1 << 64) - 1) if value_181 > 0 else 0
                                                        else:
                                                            value_181 = int(value_181)
                                                        value_182 = int(value_181) & ((1 << 64) - 1)
                                                        value_183 = local_t2p_l9798_e64dfe485d_4.get()
                                                        if value_183 is None:
                                                            raise PortableFault(1, None)
                                                        value_184 = value_183.get()
                                                        value_185 = local_t2p_l9809_e5ff7c2c6e_168
                                                        value_186 = value_185 - 1.0
                                                        value_187 = value_186
                                                        if math.isnan(value_187):
                                                            value_187 = 0
                                                        elif math.isinf(value_187):
                                                            value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                                                        else:
                                                            value_187 = int(value_187)
                                                        value_188 = int(value_187) & ((1 << 64) - 1)
                                                        if value_188 < 0 or value_188 >= len(value_184.cells):
                                                            raise PortableFault(1, None)
                                                        value_189 = value_184.cells[value_188].get()
                                                        if value_175 is not None:
                                                            raise value_175
                                                        if value_182 < 0 or value_182 >= len(value_176.cells):
                                                            raise PortableFault(1, None)
                                                        value_176.cells[value_182].value = value_189
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_190 = None
                                                        try:
                                                            value_192 = local_t2p_l9797_14f53df20c_3.get()
                                                            if value_192 is None:
                                                                raise PortableFault(1, None)
                                                            value_193 = value_192.get()
                                                            value_191 = value_193
                                                        except PortableFault as value_194:
                                                            value_190 = value_194
                                                            value_191 = None
                                                        value_195 = local_t2p_l9809_e5ff7c2c6e_168
                                                        value_196 = value_195
                                                        if math.isnan(value_196):
                                                            value_196 = 0
                                                        elif math.isinf(value_196):
                                                            value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                                        else:
                                                            value_196 = int(value_196)
                                                        value_197 = int(value_196) & ((1 << 64) - 1)
                                                        value_198 = local_t2p_l9797_14f53df20c_3.get()
                                                        if value_198 is None:
                                                            raise PortableFault(1, None)
                                                        value_199 = value_198.get()
                                                        value_200 = local_t2p_l9809_e5ff7c2c6e_168
                                                        value_201 = value_200 - 1.0
                                                        value_202 = value_201
                                                        if math.isnan(value_202):
                                                            value_202 = 0
                                                        elif math.isinf(value_202):
                                                            value_202 = ((1 << 64) - 1) if value_202 > 0 else 0
                                                        else:
                                                            value_202 = int(value_202)
                                                        value_203 = int(value_202) & ((1 << 64) - 1)
                                                        if value_203 < 0 or value_203 >= len(value_199.cells):
                                                            raise PortableFault(1, None)
                                                        value_204 = value_199.cells[value_203].get()
                                                        if value_190 is not None:
                                                            raise value_190
                                                        if value_197 < 0 or value_197 >= len(value_191.cells):
                                                            raise PortableFault(1, None)
                                                        value_191.cells[value_197].value = value_204
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_174()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_205():
                                                    nonlocal local_t2p_l9800_690ab61bbe_13, local_t2p_l9802_68441c21cc_25, local_t2p_l9804_a3a4bb61be_50, local_t2p_l9805_235935f642_59, local_t2p_l9809_e5ff7c2c6e_168
                                                    try:
                                                        value_206 = local_t2p_l9809_e5ff7c2c6e_168
                                                        value_207 = value_206 - 1.0
                                                        local_t2p_l9809_e5ff7c2c6e_168 = value_207
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_205()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_208 = None
                                    try:
                                        value_210 = local_t2p_l9798_e64dfe485d_4.get()
                                        if value_210 is None:
                                            raise PortableFault(1, None)
                                        value_211 = value_210.get()
                                        value_209 = value_211
                                    except PortableFault as value_212:
                                        value_208 = value_212
                                        value_209 = None
                                    value_213 = local_t2p_l9805_235935f642_59
                                    value_214 = value_213
                                    if math.isnan(value_214):
                                        value_214 = 0
                                    elif math.isinf(value_214):
                                        value_214 = ((1 << 64) - 1) if value_214 > 0 else 0
                                    else:
                                        value_214 = int(value_214)
                                    value_215 = int(value_214) & ((1 << 64) - 1)
                                    value_216 = local_t2p_l9803_72afc0ed8f_40
                                    if value_216 is None:
                                        raise PortableFault(1, None)
                                    value_217 = value_216.get()
                                    value_218 = (value_217._fields[2].get() if value_217._addressed & (1 << 2) else value_217._fields[2])
                                    if value_208 is not None:
                                        raise value_208
                                    if value_215 < 0 or value_215 >= len(value_209.cells):
                                        raise PortableFault(1, None)
                                    value_209.cells[value_215].value = value_218
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_219 = None
                                    try:
                                        value_221 = local_t2p_l9797_14f53df20c_3.get()
                                        if value_221 is None:
                                            raise PortableFault(1, None)
                                        value_222 = value_221.get()
                                        value_220 = value_222
                                    except PortableFault as value_223:
                                        value_219 = value_223
                                        value_220 = None
                                    value_224 = local_t2p_l9805_235935f642_59
                                    value_225 = value_224
                                    if math.isnan(value_225):
                                        value_225 = 0
                                    elif math.isinf(value_225):
                                        value_225 = ((1 << 64) - 1) if value_225 > 0 else 0
                                    else:
                                        value_225 = int(value_225)
                                    value_226 = int(value_225) & ((1 << 64) - 1)
                                    value_227 = local_t2p_l9808_c8212d25d1_149
                                    if value_219 is not None:
                                        raise value_219
                                    if value_226 < 0 or value_226 >= len(value_220.cells):
                                        raise PortableFault(1, None)
                                    value_220.cells[value_226].value = value_227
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
                                value_228 = local_t2p_l9802_68441c21cc_25
                                value_229 = value_228 + 1.0
                                local_t2p_l9802_68441c21cc_25 = value_229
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
