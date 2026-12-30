# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491 = False
def fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491(state, local_t2p_l9142_ccbac68904_0, local_t2p_l9143_3a8ac63c88_1) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491"
    global _linked_fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491, unit_42e4f92d4c43, unit_71732140551d, unit_978244ecfe9e, unit_bac604d1f20d, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_8 as unit_bac604d1f20d
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491 = True
    with state._heap.frame(state, (local_t2p_l9142_ccbac68904_0, local_t2p_l9143_3a8ac63c88_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9142_ccbac68904_0.get()
                value_4 = value_3 == "order"
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l9143_3a8ac63c88_1.get()
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3(state, value_6, value_7)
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
                value_9 = local_t2p_l9142_ccbac68904_0.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_10)
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l9143_3a8ac63c88_1.get()
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_71732140551d.fn_t2p_rt_browser_style_ts_compoundValue_11_10f0dc5673(state, value_14)
                    value_12 = value_15
                if value_12:
                    try:
                        value_16 = local_t2p_l9143_3a8ac63c88_1.get()
                        return value_16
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
                value_17 = local_t2p_l9143_3a8ac63c88_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_18)
                local_t2p_l9144_51c61b8c83_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l9142_ccbac68904_0.get()
                value_22 = value_21 == "visibility"
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l9144_51c61b8c83_19
                        value_24 = value_23 == "visible"
                        value_25 = value_24
                        if not value_24:
                            value_26 = local_t2p_l9144_51c61b8c83_19
                            value_27 = value_26 == "hidden"
                            value_25 = value_27
                        value_28 = value_25
                        if not value_25:
                            value_29 = local_t2p_l9144_51c61b8c83_19
                            value_30 = value_29 == "collapse"
                            value_28 = value_30
                        value_31 = value_28
                        if not value_28:
                            value_32 = local_t2p_l9144_51c61b8c83_19
                            value_33 = value_32 == "inherit"
                            value_31 = value_33
                        value_34 = value_31
                        if not value_31:
                            value_35 = local_t2p_l9144_51c61b8c83_19
                            value_36 = value_35 == "initial"
                            value_34 = value_36
                        value_37 = value_34
                        if not value_34:
                            value_38 = local_t2p_l9144_51c61b8c83_19
                            value_39 = value_38 == "unset"
                            value_37 = value_39
                        if value_37:
                            value_41 = local_t2p_l9144_51c61b8c83_19
                            value_40 = value_41
                        else:
                            value_40 = ""
                        return value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l9142_ccbac68904_0.get()
                value_43 = value_42 == "user-select"
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l9144_51c61b8c83_19
                        value_45 = value_44 == "auto"
                        value_46 = value_45
                        if not value_45:
                            value_47 = local_t2p_l9144_51c61b8c83_19
                            value_48 = value_47 == "none"
                            value_46 = value_48
                        value_49 = value_46
                        if not value_46:
                            value_50 = local_t2p_l9144_51c61b8c83_19
                            value_51 = value_50 == "text"
                            value_49 = value_51
                        value_52 = value_49
                        if not value_49:
                            value_53 = local_t2p_l9144_51c61b8c83_19
                            value_54 = value_53 == "all"
                            value_52 = value_54
                        if value_52:
                            value_56 = local_t2p_l9144_51c61b8c83_19
                            value_55 = value_56
                        else:
                            value_55 = ""
                        return value_55
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l9142_ccbac68904_0.get()
                value_58 = value_57 == "white-space"
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l9144_51c61b8c83_19
                        value_60 = value_59 == "normal"
                        value_61 = value_60
                        if not value_60:
                            value_62 = local_t2p_l9144_51c61b8c83_19
                            value_63 = value_62 == "pre"
                            value_61 = value_63
                        value_64 = value_61
                        if not value_61:
                            value_65 = local_t2p_l9144_51c61b8c83_19
                            value_66 = value_65 == "pre-wrap"
                            value_64 = value_66
                        value_67 = value_64
                        if not value_64:
                            value_68 = local_t2p_l9144_51c61b8c83_19
                            value_69 = value_68 == "pre-line"
                            value_67 = value_69
                        value_70 = value_67
                        if not value_67:
                            value_71 = local_t2p_l9144_51c61b8c83_19
                            value_72 = value_71 == "nowrap"
                            value_70 = value_72
                        value_73 = value_70
                        if not value_70:
                            value_74 = local_t2p_l9144_51c61b8c83_19
                            value_75 = value_74 == "break-spaces"
                            value_73 = value_75
                        if value_73:
                            value_77 = local_t2p_l9144_51c61b8c83_19
                            value_76 = value_77
                        else:
                            value_76 = ""
                        return value_76
                    except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l9142_ccbac68904_0.get()
                value_79 = value_78 == "word-break"
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l9144_51c61b8c83_19
                        value_81 = value_80 == "normal"
                        value_82 = value_81
                        if not value_81:
                            value_83 = local_t2p_l9144_51c61b8c83_19
                            value_84 = value_83 == "break-all"
                            value_82 = value_84
                        value_85 = value_82
                        if not value_82:
                            value_86 = local_t2p_l9144_51c61b8c83_19
                            value_87 = value_86 == "keep-all"
                            value_85 = value_87
                        value_88 = value_85
                        if not value_85:
                            value_89 = local_t2p_l9144_51c61b8c83_19
                            value_90 = value_89 == "break-word"
                            value_88 = value_90
                        if value_88:
                            value_92 = local_t2p_l9144_51c61b8c83_19
                            value_91 = value_92
                        else:
                            value_91 = ""
                        return value_91
                    except (_Return, _Thrown) as _stmt_error:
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
                value_93 = local_t2p_l9142_ccbac68904_0.get()
                value_94 = value_93 == "scroll-behavior"
                if value_94:
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l9144_51c61b8c83_19
                        value_96 = value_95 == "auto"
                        value_97 = value_96
                        if not value_96:
                            value_98 = local_t2p_l9144_51c61b8c83_19
                            value_99 = value_98 == "smooth"
                            value_97 = value_99
                        if value_97:
                            value_101 = local_t2p_l9144_51c61b8c83_19
                            value_100 = value_101
                        else:
                            value_100 = ""
                        return value_100
                    except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l9142_ccbac68904_0.get()
                value_103 = value_102 == "overflow-anchor"
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l9144_51c61b8c83_19
                        value_105 = value_104 == "auto"
                        value_106 = value_105
                        if not value_105:
                            value_107 = local_t2p_l9144_51c61b8c83_19
                            value_108 = value_107 == "none"
                            value_106 = value_108
                        if value_106:
                            value_110 = local_t2p_l9144_51c61b8c83_19
                            value_109 = value_110
                        else:
                            value_109 = ""
                        return value_109
                    except (_Return, _Thrown) as _stmt_error:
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
                value_111 = local_t2p_l9142_ccbac68904_0.get()
                value_112 = value_111 == "color-scheme"
                value_113 = value_112
                if value_112:
                    value_114 = local_t2p_l9144_51c61b8c83_19
                    value_115 = value_114 == "dark"
                    value_116 = value_115
                    if not value_115:
                        value_117 = local_t2p_l9144_51c61b8c83_19
                        value_118 = value_117 == "light"
                        value_116 = value_118
                    value_119 = value_116
                    if not value_116:
                        value_120 = local_t2p_l9144_51c61b8c83_19
                        value_121 = value_120 == "normal"
                        value_119 = value_121
                    value_122 = value_119
                    if not value_119:
                        value_123 = local_t2p_l9144_51c61b8c83_19
                        value_124 = value_123 == "light dark"
                        value_122 = value_124
                    value_125 = value_122
                    if not value_122:
                        value_126 = local_t2p_l9144_51c61b8c83_19
                        value_127 = value_126 == "dark light"
                        value_125 = value_127
                    value_113 = value_125
                if value_113:
                    try:
                        value_128 = local_t2p_l9144_51c61b8c83_19
                        return value_128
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
                value_129 = local_t2p_l9142_ccbac68904_0.get()
                value_130 = value_129 == "position"
                value_131 = value_130
                if value_130:
                    value_132 = local_t2p_l9144_51c61b8c83_19
                    value_133 = value_132 == "absolute"
                    value_134 = value_133
                    if not value_133:
                        value_135 = local_t2p_l9144_51c61b8c83_19
                        value_136 = value_135 == "relative"
                        value_134 = value_136
                    value_137 = value_134
                    if not value_134:
                        value_138 = local_t2p_l9144_51c61b8c83_19
                        value_139 = value_138 == "fixed"
                        value_137 = value_139
                    value_140 = value_137
                    if not value_137:
                        value_141 = local_t2p_l9144_51c61b8c83_19
                        value_142 = value_141 == "sticky"
                        value_140 = value_142
                    value_143 = value_140
                    if not value_140:
                        value_144 = local_t2p_l9144_51c61b8c83_19
                        value_145 = value_144 == "static"
                        value_143 = value_145
                    value_131 = value_143
                if value_131:
                    try:
                        value_146 = local_t2p_l9144_51c61b8c83_19
                        return value_146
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
                value_147 = local_t2p_l9142_ccbac68904_0.get()
                value_148 = value_147 == "overflow"
                value_149 = value_148
                if not value_148:
                    value_150 = local_t2p_l9142_ccbac68904_0.get()
                    value_151 = value_150 == "overflow-x"
                    value_149 = value_151
                value_152 = value_149
                if not value_149:
                    value_153 = local_t2p_l9142_ccbac68904_0.get()
                    value_154 = value_153 == "overflow-y"
                    value_152 = value_154
                if value_152:
                    _stmt_stack.append([])
                    try:
                        value_155 = local_t2p_l9144_51c61b8c83_19
                        value_156 = value_155 == "hidden"
                        value_157 = value_156
                        if not value_156:
                            value_158 = local_t2p_l9144_51c61b8c83_19
                            value_159 = value_158 == "visible"
                            value_157 = value_159
                        value_160 = value_157
                        if not value_157:
                            value_161 = local_t2p_l9144_51c61b8c83_19
                            value_162 = value_161 == "clip"
                            value_160 = value_162
                        value_163 = value_160
                        if not value_160:
                            value_164 = local_t2p_l9144_51c61b8c83_19
                            value_165 = value_164 == "auto"
                            value_163 = value_165
                        value_166 = value_163
                        if not value_163:
                            value_167 = local_t2p_l9144_51c61b8c83_19
                            value_168 = value_167 == "scroll"
                            value_166 = value_168
                        if value_166:
                            try:
                                value_169 = local_t2p_l9144_51c61b8c83_19
                                return value_169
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
                value_170 = local_t2p_l9142_ccbac68904_0.get()
                value_171 = value_170 == "display"
                value_172 = value_171
                if value_171:
                    value_173 = local_t2p_l9144_51c61b8c83_19
                    value_174 = value_173 == "none"
                    value_175 = value_174
                    if not value_174:
                        value_176 = local_t2p_l9144_51c61b8c83_19
                        value_177 = value_176 == "contents"
                        value_175 = value_177
                    value_178 = value_175
                    if not value_175:
                        value_179 = local_t2p_l9144_51c61b8c83_19
                        value_180 = value_179 == "block"
                        value_178 = value_180
                    value_181 = value_178
                    if not value_178:
                        value_182 = local_t2p_l9144_51c61b8c83_19
                        value_183 = value_182 == "inline"
                        value_181 = value_183
                    value_184 = value_181
                    if not value_181:
                        value_185 = local_t2p_l9144_51c61b8c83_19
                        value_186 = value_185 == "inline-block"
                        value_184 = value_186
                    value_187 = value_184
                    if not value_184:
                        value_188 = local_t2p_l9144_51c61b8c83_19
                        value_189 = value_188 == "flex"
                        value_187 = value_189
                    value_190 = value_187
                    if not value_187:
                        value_191 = local_t2p_l9144_51c61b8c83_19
                        value_192 = value_191 == "inline-flex"
                        value_190 = value_192
                    value_193 = value_190
                    if not value_190:
                        value_194 = local_t2p_l9144_51c61b8c83_19
                        value_195 = value_194 == "grid"
                        value_193 = value_195
                    value_196 = value_193
                    if not value_193:
                        value_197 = local_t2p_l9144_51c61b8c83_19
                        value_198 = value_197 == "inline-grid"
                        value_196 = value_198
                    value_172 = value_196
                if value_172:
                    try:
                        value_199 = local_t2p_l9144_51c61b8c83_19
                        return value_199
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
                value_200 = local_t2p_l9142_ccbac68904_0.get()
                value_201 = value_200 == "anchor-name"
                value_202 = value_201
                if not value_201:
                    value_203 = local_t2p_l9142_ccbac68904_0.get()
                    value_204 = value_203 == "position-anchor"
                    value_202 = value_204
                value_205 = value_202
                if value_202:
                    value_206 = local_t2p_l9143_3a8ac63c88_1.get()
                    value_207 = _Cell(value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_207)
                    value_209 = value_208
                    if not value_208:
                        value_210 = local_t2p_l9144_51c61b8c83_19
                        value_211 = value_210 == "none"
                        value_209 = value_211
                    value_212 = value_209
                    if not value_209:
                        value_213 = local_t2p_l9144_51c61b8c83_19
                        value_214 = value_213 == "auto"
                        value_212 = value_214
                    value_205 = value_212
                if value_205:
                    try:
                        value_215 = local_t2p_l9143_3a8ac63c88_1.get()
                        return value_215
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
                value_216 = local_t2p_l9142_ccbac68904_0.get()
                value_217 = value_216 == "grid-template-columns"
                value_218 = value_217
                if not value_217:
                    value_219 = local_t2p_l9142_ccbac68904_0.get()
                    value_220 = value_219 == "grid-template-rows"
                    value_218 = value_220
                value_221 = value_218
                if value_218:
                    value_222 = local_t2p_l9143_3a8ac63c88_1.get()
                    value_223 = _Cell(value_222)
                    _stmt_stack[-1].append(value_223)
                    value_224 = unit_71732140551d.fn_t2p_rt_browser_style_ts_compoundValue_11_10f0dc5673(state, value_223)
                    value_221 = value_224
                if value_221:
                    try:
                        value_225 = local_t2p_l9143_3a8ac63c88_1.get()
                        return value_225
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
                value_226 = local_t2p_l9142_ccbac68904_0.get()
                value_227 = value_226 == "width"
                value_228 = value_227
                if not value_227:
                    value_229 = local_t2p_l9142_ccbac68904_0.get()
                    value_230 = value_229 == "height"
                    value_228 = value_230
                value_231 = value_228
                if not value_228:
                    value_232 = local_t2p_l9142_ccbac68904_0.get()
                    value_233 = value_232 == "min-width"
                    value_231 = value_233
                value_234 = value_231
                if not value_231:
                    value_235 = local_t2p_l9142_ccbac68904_0.get()
                    value_236 = value_235 == "min-height"
                    value_234 = value_236
                value_237 = value_234
                if not value_234:
                    value_238 = local_t2p_l9142_ccbac68904_0.get()
                    value_239 = value_238 == "max-width"
                    value_237 = value_239
                value_240 = value_237
                if not value_237:
                    value_241 = local_t2p_l9142_ccbac68904_0.get()
                    value_242 = value_241 == "max-height"
                    value_240 = value_242
                value_243 = value_240
                if not value_240:
                    value_244 = local_t2p_l9142_ccbac68904_0.get()
                    value_245 = value_244 == "top"
                    value_243 = value_245
                value_246 = value_243
                if not value_243:
                    value_247 = local_t2p_l9142_ccbac68904_0.get()
                    value_248 = value_247 == "bottom"
                    value_246 = value_248
                value_249 = value_246
                if not value_246:
                    value_250 = local_t2p_l9142_ccbac68904_0.get()
                    value_251 = value_250 == "right"
                    value_249 = value_251
                value_252 = value_249
                if not value_249:
                    value_253 = local_t2p_l9142_ccbac68904_0.get()
                    value_254 = value_253 == "left"
                    value_252 = value_254
                if value_252:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_255 = local_t2p_l9144_51c61b8c83_19
                            value_256 = value_255 == "0"
                            if value_256:
                                try:
                                    return "0px"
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
                            value_257 = local_t2p_l9144_51c61b8c83_19
                            value_258 = value_257 == "auto"
                            if value_258:
                                try:
                                    value_259 = local_t2p_l9144_51c61b8c83_19
                                    return value_259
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
                                    value_260 = local_t2p_l9144_51c61b8c83_19
                                    value_261 = value_260.encode('utf-16-le')
                                    def value_262(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_263 = value_262(value_261)
                                    local_t2p_l9145_f5630f3ab8_263 = _roots.bind(_Cell(value_263))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_265 = _roots.keep(local_t2p_l9145_f5630f3ab8_263)
                                value_266 = value_265
                            local_t2p_l9146_c52f336163_266 = value_266
                            _roots.scopes[-1].append(local_t2p_l9146_c52f336163_266)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_268 = local_t2p_l9146_c52f336163_266
                            if value_268 is None:
                                raise PortableFault(1, None)
                            value_269 = value_268.get()
                            _stmt_stack[-1].append(value_269)
                            value_270 = len(value_269.cells)
                            value_271 = int(value_270) & ((1 << 64) - 1)
                            value_272 = float(value_271)
                            value_273 = value_272 > 0.0
                            value_274 = value_273
                            if value_273:
                                value_275 = local_t2p_l9146_c52f336163_266
                                if value_275 is None:
                                    raise PortableFault(1, None)
                                value_276 = value_275.get()
                                _stmt_stack[-1].append(value_276)
                                value_277 = 0.0
                                if math.isnan(value_277):
                                    value_277 = 0
                                elif math.isinf(value_277):
                                    value_277 = ((1 << 64) - 1) if value_277 > 0 else 0
                                else:
                                    value_277 = int(value_277)
                                value_278 = int(value_277) & ((1 << 64) - 1)
                                if value_278 < 0 or value_278 >= len(value_276.cells):
                                    raise PortableFault(1, None)
                                value_279 = value_276.cells[value_278].get()
                                value_280 = value_279 == 45.0
                                value_274 = value_280
                            if value_274:
                                value_281 = 1.0
                            else:
                                value_281 = 0.0
                            local_t2p_l9147_e0e6aae0d7_281 = value_281
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_283 = local_t2p_l9147_e0e6aae0d7_281
                            local_t2p_l9148_eceb0b5464_283 = value_283
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_285 = local_t2p_l9147_e0e6aae0d7_281
                                    value_286 = local_t2p_l9146_c52f336163_266
                                    if value_286 is None:
                                        raise PortableFault(1, None)
                                    value_287 = value_286.get()
                                    value_288 = len(value_287.cells)
                                    value_289 = int(value_288) & ((1 << 64) - 1)
                                    value_290 = float(value_289)
                                    value_291 = value_285 < value_290
                                    value_292 = value_291
                                    if value_291:
                                        value_293 = local_t2p_l9146_c52f336163_266
                                        if value_293 is None:
                                            raise PortableFault(1, None)
                                        value_294 = value_293.get()
                                        value_295 = local_t2p_l9147_e0e6aae0d7_281
                                        value_296 = value_295
                                        if math.isnan(value_296):
                                            value_296 = 0
                                        elif math.isinf(value_296):
                                            value_296 = ((1 << 64) - 1) if value_296 > 0 else 0
                                        else:
                                            value_296 = int(value_296)
                                        value_297 = int(value_296) & ((1 << 64) - 1)
                                        if value_297 < 0 or value_297 >= len(value_294.cells):
                                            raise PortableFault(1, None)
                                        value_298 = value_294.cells[value_297].get()
                                        value_299 = value_298 >= 48.0
                                        value_292 = value_299
                                    value_300 = value_292
                                    if value_292:
                                        value_301 = local_t2p_l9146_c52f336163_266
                                        if value_301 is None:
                                            raise PortableFault(1, None)
                                        value_302 = value_301.get()
                                        value_303 = local_t2p_l9147_e0e6aae0d7_281
                                        value_304 = value_303
                                        if math.isnan(value_304):
                                            value_304 = 0
                                        elif math.isinf(value_304):
                                            value_304 = ((1 << 64) - 1) if value_304 > 0 else 0
                                        else:
                                            value_304 = int(value_304)
                                        value_305 = int(value_304) & ((1 << 64) - 1)
                                        if value_305 < 0 or value_305 >= len(value_302.cells):
                                            raise PortableFault(1, None)
                                        value_306 = value_302.cells[value_305].get()
                                        value_307 = value_306 <= 57.0
                                        value_300 = value_307
                                    value_308 = value_300
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_308:
                                    break
                                try:
                                    try:
                                        value_309 = local_t2p_l9147_e0e6aae0d7_281
                                        value_310 = value_309 + 1.0
                                        local_t2p_l9147_e0e6aae0d7_281 = value_310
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
                            value_311 = local_t2p_l9147_e0e6aae0d7_281
                            value_312 = local_t2p_l9146_c52f336163_266
                            if value_312 is None:
                                raise PortableFault(1, None)
                            value_313 = value_312.get()
                            _stmt_stack[-1].append(value_313)
                            value_314 = len(value_313.cells)
                            value_315 = int(value_314) & ((1 << 64) - 1)
                            value_316 = float(value_315)
                            value_317 = value_311 < value_316
                            value_318 = value_317
                            if value_317:
                                value_319 = local_t2p_l9146_c52f336163_266
                                if value_319 is None:
                                    raise PortableFault(1, None)
                                value_320 = value_319.get()
                                _stmt_stack[-1].append(value_320)
                                value_321 = local_t2p_l9147_e0e6aae0d7_281
                                value_322 = value_321
                                if math.isnan(value_322):
                                    value_322 = 0
                                elif math.isinf(value_322):
                                    value_322 = ((1 << 64) - 1) if value_322 > 0 else 0
                                else:
                                    value_322 = int(value_322)
                                value_323 = int(value_322) & ((1 << 64) - 1)
                                if value_323 < 0 or value_323 >= len(value_320.cells):
                                    raise PortableFault(1, None)
                                value_324 = value_320.cells[value_323].get()
                                value_325 = value_324 == 46.0
                                value_318 = value_325
                            if value_318:
                                try:
                                    value_326 = local_t2p_l9147_e0e6aae0d7_281
                                    value_327 = value_326 + 1.0
                                    local_t2p_l9147_e0e6aae0d7_281 = value_327
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    while True:
                                        try:
                                            value_328 = local_t2p_l9147_e0e6aae0d7_281
                                            value_329 = local_t2p_l9146_c52f336163_266
                                            if value_329 is None:
                                                raise PortableFault(1, None)
                                            value_330 = value_329.get()
                                            value_331 = len(value_330.cells)
                                            value_332 = int(value_331) & ((1 << 64) - 1)
                                            value_333 = float(value_332)
                                            value_334 = value_328 < value_333
                                            value_335 = value_334
                                            if value_334:
                                                value_336 = local_t2p_l9146_c52f336163_266
                                                if value_336 is None:
                                                    raise PortableFault(1, None)
                                                value_337 = value_336.get()
                                                value_338 = local_t2p_l9147_e0e6aae0d7_281
                                                value_339 = value_338
                                                if math.isnan(value_339):
                                                    value_339 = 0
                                                elif math.isinf(value_339):
                                                    value_339 = ((1 << 64) - 1) if value_339 > 0 else 0
                                                else:
                                                    value_339 = int(value_339)
                                                value_340 = int(value_339) & ((1 << 64) - 1)
                                                if value_340 < 0 or value_340 >= len(value_337.cells):
                                                    raise PortableFault(1, None)
                                                value_341 = value_337.cells[value_340].get()
                                                value_342 = value_341 >= 48.0
                                                value_335 = value_342
                                            value_343 = value_335
                                            if value_335:
                                                value_344 = local_t2p_l9146_c52f336163_266
                                                if value_344 is None:
                                                    raise PortableFault(1, None)
                                                value_345 = value_344.get()
                                                value_346 = local_t2p_l9147_e0e6aae0d7_281
                                                value_347 = value_346
                                                if math.isnan(value_347):
                                                    value_347 = 0
                                                elif math.isinf(value_347):
                                                    value_347 = ((1 << 64) - 1) if value_347 > 0 else 0
                                                else:
                                                    value_347 = int(value_347)
                                                value_348 = int(value_347) & ((1 << 64) - 1)
                                                if value_348 < 0 or value_348 >= len(value_345.cells):
                                                    raise PortableFault(1, None)
                                                value_349 = value_345.cells[value_348].get()
                                                value_350 = value_349 <= 57.0
                                                value_343 = value_350
                                            value_351 = value_343
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_351:
                                            break
                                        try:
                                            def value_352():
                                                nonlocal local_t2p_l9144_51c61b8c83_19, local_t2p_l9147_e0e6aae0d7_281, local_t2p_l9148_eceb0b5464_283
                                                try:
                                                    value_353 = local_t2p_l9147_e0e6aae0d7_281
                                                    value_354 = value_353 + 1.0
                                                    local_t2p_l9147_e0e6aae0d7_281 = value_354
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_352()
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
                            value_355 = local_t2p_l9147_e0e6aae0d7_281
                            value_356 = local_t2p_l9148_eceb0b5464_283
                            value_357 = value_355 > value_356
                            value_358 = value_357
                            if value_357:
                                value_359 = local_t2p_l9146_c52f336163_266
                                if value_359 is None:
                                    raise PortableFault(1, None)
                                value_360 = value_359.get()
                                _stmt_stack[-1].append(value_360)
                                value_361 = local_t2p_l9147_e0e6aae0d7_281
                                value_362 = value_361 - 1.0
                                value_363 = value_362
                                if math.isnan(value_363):
                                    value_363 = 0
                                elif math.isinf(value_363):
                                    value_363 = ((1 << 64) - 1) if value_363 > 0 else 0
                                else:
                                    value_363 = int(value_363)
                                value_364 = int(value_363) & ((1 << 64) - 1)
                                if value_364 < 0 or value_364 >= len(value_360.cells):
                                    raise PortableFault(1, None)
                                value_365 = value_360.cells[value_364].get()
                                value_366 = value_365 != 46.0
                                value_358 = value_366
                            if value_358:
                                _stmt_stack.append([])
                                try:
                                    value_367 = local_t2p_l9146_c52f336163_266
                                    if value_367 is None:
                                        raise PortableFault(1, None)
                                    value_368 = value_367.get()
                                    _stmt_stack[-1].append(value_368)
                                    value_369 = local_t2p_l9147_e0e6aae0d7_281
                                    value_370 = value_369
                                    if math.isnan(value_370):
                                        value_370 = 0
                                    elif math.isinf(value_370):
                                        value_370 = ((1 << 64) - 1) if value_370 > 0 else 0
                                    else:
                                        value_370 = int(value_370)
                                    value_371 = int(value_370) & ((1 << 64) - 1)
                                    value_372 = local_t2p_l9146_c52f336163_266
                                    if value_372 is None:
                                        raise PortableFault(1, None)
                                    value_373 = value_372.get()
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = len(value_373.cells)
                                    value_375 = int(value_374) & ((1 << 64) - 1)
                                    value_376 = float(value_375)
                                    value_377 = value_376
                                    if math.isnan(value_377):
                                        value_377 = 0
                                    elif math.isinf(value_377):
                                        value_377 = ((1 << 64) - 1) if value_377 > 0 else 0
                                    else:
                                        value_377 = int(value_377)
                                    value_378 = int(value_377) & ((1 << 64) - 1)
                                    if value_371 < 0 or value_378 < value_371 or value_378 > len(value_368.cells):
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_379 = _roots.keep(bytearray())
                                    for value_380 in range(value_371, value_378):
                                        value_381 = _roots.keep(value_368.cells[value_380].get())
                                        if not (0 <= value_381 <= 65535) or int(value_381) != value_381:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_382 = int(value_381)
                                        value_379.append(value_382 & 255)
                                        value_379.append(value_382 >> 8)
                                    try:
                                        value_383 = value_379.decode('utf-16-le')
                                    except UnicodeDecodeError:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    local_t2p_l9149_0a864b561b_383 = value_383
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_385 = local_t2p_l9149_0a864b561b_383
                                    value_386 = value_385 == "px"
                                    value_387 = value_386
                                    if not value_386:
                                        value_388 = local_t2p_l9149_0a864b561b_383
                                        value_389 = value_388 == "%"
                                        value_387 = value_389
                                    if value_387:
                                        def value_390():
                                            nonlocal local_t2p_l9144_51c61b8c83_19, local_t2p_l9147_e0e6aae0d7_281, local_t2p_l9148_eceb0b5464_283, local_t2p_l9149_0a864b561b_383
                                            with _roots.heap.statement_context:
                                                value_391 = local_t2p_l9144_51c61b8c83_19
                                                return (value_391,)
                                        _forwarded = value_390()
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
                value_392 = local_t2p_l9142_ccbac68904_0.get()
                value_393 = "t2p: nonempty inline CSS declaration mutation needs its parser and activation owner: " + value_392
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_394)
                _stmt_stack[-1].append(value_395)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a = False
def fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a(state) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a"
    global _linked_fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: inline CSS declaration mutation needs its parser and activation owner")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
                _stmt_stack[-1].append(value_2)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6(state, local_t2p_l9609_aaec7a472a_0, local_t2p_l9610_d38d0c3ff0_1, local_t2p_l9611_bb662f658c_2):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6 = True
    with state._heap.frame(state, (local_t2p_l9609_aaec7a472a_0, local_t2p_l9610_d38d0c3ff0_1, local_t2p_l9611_bb662f658c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9609_aaec7a472a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l9610_d38d0c3ff0_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l9612_c6e149142f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l9612_c6e149142f_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l9611_bb662f658c_2.get()
                if value_10:
                    value_12 = local_t2p_l9609_aaec7a472a_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                    _stmt_stack[-1].append(value_14)
                    value_11 = value_14
                else:
                    value_15 = local_t2p_l9609_aaec7a472a_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                    _stmt_stack[-1].append(value_17)
                    value_11 = value_17
                local_t2p_l9613_0199ed4b1b_17 = value_11
                _roots.scopes[-1].append(local_t2p_l9613_0199ed4b1b_17)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = _Vector([], 0)
                        local_t2p_l9614_753bbb1d1f_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l9614_753bbb1d1f_19)
                    value_22 = value_21
                local_t2p_l9615_ffe7761819_22 = value_22
                _roots.scopes[-1].append(local_t2p_l9615_ffe7761819_22)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l9616_09dcd09e8b_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_25 = local_t2p_l9616_09dcd09e8b_23
                            value_26 = local_t2p_l9612_c6e149142f_8
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
                            value_32 = value_31
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l9615_ffe7761819_22
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = local_t2p_l9616_09dcd09e8b_23
                                        local_t2p_l9617_f809325e2a_35 = value_35
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = local_t2p_l9617_f809325e2a_35
                                    value_38 = value_37 == 0.0
                                    if value_38:
                                        value_39 = "0"
                                    else:
                                        value_40 = local_t2p_l9617_f809325e2a_35
                                        value_41 = _roots.keep(_t2p_float_text(value_40, 64, "Decimal"))
                                        value_39 = value_41
                                    value_42 = _roots.keep(value_39)
                                value_43 = "" + value_42
                                value_44 = value_34.capacity
                                try:
                                    value_34.cells.append(_Cell(value_43))
                                    value_45 = len(value_34.cells)
                                    value_34.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                                    if value_34.capacity != value_44:
                                        value_34.owner = object()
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
                                value_46 = local_t2p_l9616_09dcd09e8b_23
                                value_47 = value_46 + 1.0
                                local_t2p_l9616_09dcd09e8b_23 = value_47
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
                    local_t2p_l9618_48aeb9fa21_47 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_49 = local_t2p_l9618_48aeb9fa21_47
                            value_50 = local_t2p_l9613_0199ed4b1b_17
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = len(value_51.cells)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            value_54 = float(value_53)
                            value_55 = value_49 < value_54
                            value_56 = value_55
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_56:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l9615_ffe7761819_22
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l9613_0199ed4b1b_17
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = local_t2p_l9618_48aeb9fa21_47
                                value_62 = value_61
                                if math.isnan(value_62):
                                    value_62 = 0
                                elif math.isinf(value_62):
                                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                else:
                                    value_62 = int(value_62)
                                value_63 = int(value_62) & ((1 << 64) - 1)
                                if value_63 < 0 or value_63 >= len(value_60.cells):
                                    raise PortableFault(1, None)
                                value_64 = value_60.cells[value_63].get()
                                value_65 = value_58.capacity
                                try:
                                    value_58.cells.append(_Cell(value_64))
                                    value_66 = len(value_58.cells)
                                    value_58.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                                    if value_58.capacity != value_65:
                                        value_58.owner = object()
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
                                value_67 = local_t2p_l9618_48aeb9fa21_47
                                value_68 = value_67 + 1.0
                                local_t2p_l9618_48aeb9fa21_47 = value_68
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
                value_69 = local_t2p_l9615_ffe7761819_22
                _roots.operands[0].append(value_69)
                return value_69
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
