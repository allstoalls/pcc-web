# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e = False
def fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e(state, local_t2p_l7603_11d80dcc8f_0, local_t2p_l7604_33df797eac_1):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e = True
    with state._heap.frame(state, (local_t2p_l7603_11d80dcc8f_0, local_t2p_l7604_33df797eac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7603_11d80dcc8f_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7604_33df797eac_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[8].get() if value_10._addressed & (1 << 8) else value_10._fields[8])
                _stmt_stack[-1].append(value_11)
                local_t2p_l7605_2fa8d1591f_11 = value_11
                _roots.scopes[-1].append(local_t2p_l7605_2fa8d1591f_11)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = _Vector([], 0)
                        local_t2p_l7606_3b423d3c4a_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l7606_3b423d3c4a_13)
                    value_16 = value_15
                local_t2p_l7607_5d46e960e2_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7608_3c5d8714bc_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_19 = local_t2p_l7608_3c5d8714bc_17
                            value_20 = local_t2p_l7605_2fa8d1591f_11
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_27 = local_t2p_l7605_2fa8d1591f_11
                                            if value_27 is None:
                                                raise PortableFault(1, None)
                                            value_28 = value_27.get()
                                            value_29 = local_t2p_l7608_3c5d8714bc_17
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
                                            value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                            value_35 = value_34.encode('utf-16-le')
                                            def value_36(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_37 = value_36(value_35)
                                            local_t2p_l7609_5787b92636_37 = _roots.bind(_Cell(value_37))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_39 = _roots.keep(local_t2p_l7609_5787b92636_37)
                                        value_40 = value_39
                                    local_t2p_l7610_3f0e55ba1a_40 = _roots.bind(_Cell(value_40))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_42 = local_t2p_l7610_3f0e55ba1a_40.get()
                                    _stmt_stack[-1].append(value_42)
                                    if value_42 is None:
                                        raise PortableFault(1, None)
                                    value_43 = value_42.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = len(value_43.cells)
                                    value_45 = int(value_44) & ((1 << 64) - 1)
                                    value_46 = float(value_45)
                                    value_47 = value_46 < 5.0
                                    value_48 = value_47
                                    if not value_47:
                                        value_49 = local_t2p_l7610_3f0e55ba1a_40.get()
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = 0.0
                                        if math.isnan(value_51):
                                            value_51 = 0
                                        elif math.isinf(value_51):
                                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                        else:
                                            value_51 = int(value_51)
                                        value_52 = int(value_51) & ((1 << 64) - 1)
                                        value_53 = 5.0
                                        if math.isnan(value_53):
                                            value_53 = 0
                                        elif math.isinf(value_53):
                                            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                        else:
                                            value_53 = int(value_53)
                                        value_54 = int(value_53) & ((1 << 64) - 1)
                                        if value_52 < 0 or value_54 < value_52 or value_54 > len(value_50.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_55 = _roots.keep(bytearray())
                                        for value_56 in range(value_52, value_54):
                                            value_57 = _roots.keep(value_50.cells[value_56].get())
                                            if not (0 <= value_57 <= 65535) or int(value_57) != value_57:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_58 = int(value_57)
                                            value_55.append(value_58 & 255)
                                            value_55.append(value_58 >> 8)
                                        try:
                                            value_59 = value_55.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_60 = value_59 != "data-"
                                        value_48 = value_60
                                    value_61 = value_48
                                    if not value_48:
                                        value_62 = local_t2p_l7605_2fa8d1591f_11
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = local_t2p_l7608_3c5d8714bc_17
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
                                        _stmt_stack[-1].append(value_67)
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                                        value_70 = value_69 != ""
                                        value_61 = value_70
                                    if value_61:
                                        def value_71():
                                            nonlocal local_t2p_l7608_3c5d8714bc_17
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
                                        value_71()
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
                                            value_72 = _Vector([], 0)
                                            local_t2p_l7611_abd3e85147_72 = _roots.bind(_Cell(value_72))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_74 = _roots.keep(local_t2p_l7611_abd3e85147_72)
                                        value_75 = value_74
                                    local_t2p_l7612_40e06dfb80_75 = _roots.bind(_Cell(value_75))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l7613_357a7b5549_76 = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l7614_85a8fbf879_77 = 5.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_79 = local_t2p_l7614_85a8fbf879_77
                                                value_80 = local_t2p_l7610_3f0e55ba1a_40.get()
                                                if value_80 is None:
                                                    raise PortableFault(1, None)
                                                value_81 = value_80.get()
                                                value_82 = len(value_81.cells)
                                                value_83 = int(value_82) & ((1 << 64) - 1)
                                                value_84 = float(value_83)
                                                value_85 = value_79 < value_84
                                                value_86 = value_85
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_86:
                                                break
                                            try:
                                                def value_87():
                                                    nonlocal local_t2p_l7608_3c5d8714bc_17, local_t2p_l7613_357a7b5549_76, local_t2p_l7614_85a8fbf879_77
                                                    try:
                                                        value_88 = local_t2p_l7610_3f0e55ba1a_40.get()
                                                        if value_88 is None:
                                                            raise PortableFault(1, None)
                                                        value_89 = value_88.get()
                                                        value_90 = local_t2p_l7614_85a8fbf879_77
                                                        value_91 = value_90
                                                        if math.isnan(value_91):
                                                            value_91 = 0
                                                        elif math.isinf(value_91):
                                                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                                        else:
                                                            value_91 = int(value_91)
                                                        value_92 = int(value_91) & ((1 << 64) - 1)
                                                        if value_92 < 0 or value_92 >= len(value_89.cells):
                                                            raise PortableFault(1, None)
                                                        value_93 = value_89.cells[value_92].get()
                                                        local_t2p_l7615_b9bbc6f955_93 = value_93
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_95 = local_t2p_l7615_b9bbc6f955_93
                                                        value_96 = value_95 >= 65.0
                                                        value_97 = value_96
                                                        if value_96:
                                                            value_98 = local_t2p_l7615_b9bbc6f955_93
                                                            value_99 = value_98 <= 90.0
                                                            value_97 = value_99
                                                        if value_97:
                                                            try:
                                                                local_t2p_l7613_357a7b5549_76 = False
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_100 = local_t2p_l7615_b9bbc6f955_93
                                                        value_101 = value_100 == 45.0
                                                        value_102 = value_101
                                                        if value_101:
                                                            value_103 = local_t2p_l7614_85a8fbf879_77
                                                            value_104 = value_103 + 1.0
                                                            value_105 = local_t2p_l7610_3f0e55ba1a_40.get()
                                                            _stmt_stack[-1].append(value_105)
                                                            if value_105 is None:
                                                                raise PortableFault(1, None)
                                                            value_106 = value_105.get()
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = len(value_106.cells)
                                                            value_108 = int(value_107) & ((1 << 64) - 1)
                                                            value_109 = float(value_108)
                                                            value_110 = value_104 < value_109
                                                            value_102 = value_110
                                                        value_111 = value_102
                                                        if value_102:
                                                            value_112 = local_t2p_l7610_3f0e55ba1a_40.get()
                                                            _stmt_stack[-1].append(value_112)
                                                            if value_112 is None:
                                                                raise PortableFault(1, None)
                                                            value_113 = value_112.get()
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = local_t2p_l7614_85a8fbf879_77
                                                            value_115 = value_114 + 1.0
                                                            value_116 = value_115
                                                            if math.isnan(value_116):
                                                                value_116 = 0
                                                            elif math.isinf(value_116):
                                                                value_116 = ((1 << 64) - 1) if value_116 > 0 else 0
                                                            else:
                                                                value_116 = int(value_116)
                                                            value_117 = int(value_116) & ((1 << 64) - 1)
                                                            if value_117 < 0 or value_117 >= len(value_113.cells):
                                                                raise PortableFault(1, None)
                                                            value_118 = value_113.cells[value_117].get()
                                                            value_119 = value_118 >= 97.0
                                                            value_111 = value_119
                                                        value_120 = value_111
                                                        if value_111:
                                                            value_121 = local_t2p_l7610_3f0e55ba1a_40.get()
                                                            _stmt_stack[-1].append(value_121)
                                                            if value_121 is None:
                                                                raise PortableFault(1, None)
                                                            value_122 = value_121.get()
                                                            _stmt_stack[-1].append(value_122)
                                                            value_123 = local_t2p_l7614_85a8fbf879_77
                                                            value_124 = value_123 + 1.0
                                                            value_125 = value_124
                                                            if math.isnan(value_125):
                                                                value_125 = 0
                                                            elif math.isinf(value_125):
                                                                value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                                                            else:
                                                                value_125 = int(value_125)
                                                            value_126 = int(value_125) & ((1 << 64) - 1)
                                                            if value_126 < 0 or value_126 >= len(value_122.cells):
                                                                raise PortableFault(1, None)
                                                            value_127 = value_122.cells[value_126].get()
                                                            value_128 = value_127 <= 122.0
                                                            value_120 = value_128
                                                        if value_120:
                                                            try:
                                                                value_129 = local_t2p_l7614_85a8fbf879_77
                                                                value_130 = value_129 + 1.0
                                                                local_t2p_l7614_85a8fbf879_77 = value_130
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_131 = local_t2p_l7612_40e06dfb80_75.get()
                                                                _stmt_stack[-1].append(value_131)
                                                                if value_131 is None:
                                                                    raise PortableFault(1, None)
                                                                value_132 = value_131.get()
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = local_t2p_l7610_3f0e55ba1a_40.get()
                                                                _stmt_stack[-1].append(value_133)
                                                                if value_133 is None:
                                                                    raise PortableFault(1, None)
                                                                value_134 = value_133.get()
                                                                _stmt_stack[-1].append(value_134)
                                                                value_135 = local_t2p_l7614_85a8fbf879_77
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
                                                                value_139 = value_138 - 32.0
                                                                value_140 = value_132.capacity
                                                                try:
                                                                    value_132.cells.append(_Cell(value_139))
                                                                    value_141 = len(value_132.cells)
                                                                    value_132.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                                                                    if value_132.capacity != value_140:
                                                                        value_132.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_142 = local_t2p_l7612_40e06dfb80_75.get()
                                                                _stmt_stack[-1].append(value_142)
                                                                if value_142 is None:
                                                                    raise PortableFault(1, None)
                                                                value_143 = value_142.get()
                                                                _stmt_stack[-1].append(value_143)
                                                                value_144 = local_t2p_l7615_b9bbc6f955_93
                                                                value_145 = value_143.capacity
                                                                try:
                                                                    value_143.cells.append(_Cell(value_144))
                                                                    value_146 = len(value_143.cells)
                                                                    value_143.capacity = value_145 if value_146 <= value_145 else max(value_146, max(1, value_145 * 2))
                                                                    if value_143.capacity != value_145:
                                                                        value_143.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                value_87()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_147():
                                                    nonlocal local_t2p_l7608_3c5d8714bc_17, local_t2p_l7613_357a7b5549_76, local_t2p_l7614_85a8fbf879_77
                                                    try:
                                                        value_148 = local_t2p_l7614_85a8fbf879_77
                                                        value_149 = value_148 + 1.0
                                                        local_t2p_l7614_85a8fbf879_77 = value_149
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_147()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_150 = local_t2p_l7613_357a7b5549_76
                                    if value_150:
                                        def value_151():
                                            nonlocal local_t2p_l7608_3c5d8714bc_17, local_t2p_l7613_357a7b5549_76
                                            with _roots.heap.statement_context:
                                                value_152 = local_t2p_l7607_5d46e960e2_16.get()
                                                _stmt_stack[-1].append(value_152)
                                                if value_152 is None:
                                                    raise PortableFault(1, None)
                                                value_153 = value_152.get()
                                                _stmt_stack[-1].append(value_153)
                                                value_154 = local_t2p_l7612_40e06dfb80_75.get()
                                                _stmt_stack[-1].append(value_154)
                                                if value_154 is None:
                                                    raise PortableFault(1, None)
                                                value_155 = value_154.get()
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = 0.0
                                                if math.isnan(value_156):
                                                    value_156 = 0
                                                elif math.isinf(value_156):
                                                    value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                                                else:
                                                    value_156 = int(value_156)
                                                value_157 = int(value_156) & ((1 << 64) - 1)
                                                value_158 = local_t2p_l7612_40e06dfb80_75.get()
                                                _stmt_stack[-1].append(value_158)
                                                if value_158 is None:
                                                    raise PortableFault(1, None)
                                                value_159 = value_158.get()
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = len(value_159.cells)
                                                value_161 = int(value_160) & ((1 << 64) - 1)
                                                value_162 = float(value_161)
                                                value_163 = value_162
                                                if math.isnan(value_163):
                                                    value_163 = 0
                                                elif math.isinf(value_163):
                                                    value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                                                else:
                                                    value_163 = int(value_163)
                                                value_164 = int(value_163) & ((1 << 64) - 1)
                                                if value_157 < 0 or value_164 < value_157 or value_164 > len(value_155.cells):
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_165 = _roots.keep(bytearray())
                                                for value_166 in range(value_157, value_164):
                                                    value_167 = _roots.keep(value_155.cells[value_166].get())
                                                    if not (0 <= value_167 <= 65535) or int(value_167) != value_167:
                                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                    value_168 = int(value_167)
                                                    value_165.append(value_168 & 255)
                                                    value_165.append(value_168 >> 8)
                                                try:
                                                    value_169 = value_165.decode('utf-16-le')
                                                except UnicodeDecodeError:
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_170 = value_153.capacity
                                                try:
                                                    value_153.cells.append(_Cell(value_169))
                                                    value_171 = len(value_153.cells)
                                                    value_153.capacity = value_170 if value_171 <= value_170 else max(value_171, max(1, value_170 * 2))
                                                    if value_153.capacity != value_170:
                                                        value_153.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_151()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_172 = local_t2p_l7608_3c5d8714bc_17
                                value_173 = value_172 + 1.0
                                local_t2p_l7608_3c5d8714bc_17 = value_173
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
                value_174 = local_t2p_l7607_5d46e960e2_16.get()
                _roots.operands[0].append(value_174)
                return value_174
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9(state, local_t2p_l7761_7d90275fb1_0, local_t2p_l7762_b28295596a_1, local_t2p_l7763_62980dd4fd_2, local_t2p_l7764_7f819c1617_3, local_t2p_l7765_ec8b1ff855_4) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1b715295a9 = True
    with state._heap.frame(state, (local_t2p_l7761_7d90275fb1_0, local_t2p_l7762_b28295596a_1, local_t2p_l7763_62980dd4fd_2, local_t2p_l7764_7f819c1617_3, local_t2p_l7765_ec8b1ff855_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7765_ec8b1ff855_4.get()
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l7764_7f819c1617_3.get()
                    value_9 = not (value_8)
                    value_7 = value_9
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: custom dataset descriptors need a named property descriptor")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l7761_7d90275fb1_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7762_b28295596a_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7763_62980dd4fd_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_17 = value_12.invoke(value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2(state, local_t2p_l7915_cc51c1e4b1_0, local_t2p_l7916_57c5b37271_1) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2 = True
    with state._heap.frame(state, (local_t2p_l7915_cc51c1e4b1_0, local_t2p_l7916_57c5b37271_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Cannot assign to a read-only NamedNodeMap index")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0(state, local_t2p_l7953_4564c29450_0, local_t2p_l7954_fe5a82550a_1, local_t2p_l7955_8aedf30841_2, local_t2p_l7956_577e4246f6_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_0c2894adc0 = True
    with state._heap.frame(state, (local_t2p_l7953_4564c29450_0, local_t2p_l7954_fe5a82550a_1, local_t2p_l7955_8aedf30841_2, local_t2p_l7956_577e4246f6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7953_4564c29450_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7955_8aedf30841_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7957_bfd9246e2c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7957_bfd9246e2c_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l7956_577e4246f6_3.get()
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
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Failed to execute 'getNamedItem' on 'NamedNodeMap': 1 argument required, but only 0 present.")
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
                value_18 = local_t2p_l7954_fe5a82550a_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7957_bfd9246e2c_8
                value_20 = local_t2p_l7956_577e4246f6_3.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = 0.0
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                if value_23 < 0 or value_23 >= len(value_21.cells):
                    raise PortableFault(1, None)
                value_24 = value_21.cells[value_23].get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("Failed to execute 'getNamedItem' on 'NamedNodeMap': ")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_26, value_27)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_29 = value_18.invoke(value_19, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7(state, local_t2p_l8026_16c53be827_0, local_t2p_l8027_effbc7f02f_1, local_t2p_l8028_c01bcf3527_2, local_t2p_l8029_102766c9fe_3) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7 = True
    with state._heap.frame(state, (local_t2p_l8026_16c53be827_0, local_t2p_l8027_effbc7f02f_1, local_t2p_l8028_c01bcf3527_2, local_t2p_l8029_102766c9fe_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: HTMLCollection expando definition needs Web IDL storage")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_5)
                _stmt_stack[-1].append(value_6)
            except (_Return, _Thrown) as _stmt_error:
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
