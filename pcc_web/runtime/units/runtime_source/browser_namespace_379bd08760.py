# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_namespace_ts_JsQualifiedN_d2bc58b519(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663665363136643635373337303631363336353566373437335f733461373335313735363136633639363636393635363434653631366436353566333233313331"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_prefix_e7a2e8b216(self):
        return self._cell(0)

    @property
    def _slot_local_25bf8e1a23(self):
        return self._cell(1)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(2)

_linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_a133206cc7 = False
def fn_t2p_rt_browser_namespace_ts_jsBrowserQua_a133206cc7(state, local_t2p_l3957_33d20604dc_0):
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsBrowserQua_a133206cc7"
    global _linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_a133206cc7, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_a133206cc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_a133206cc7 = True
    with state._heap.frame(state, (local_t2p_l3957_33d20604dc_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l3957_33d20604dc_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l3958_6094eb2180_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l3958_6094eb2180_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l3959_19b7942f9d_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l3959_19b7942f9d_8.get()
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = _roots.keep(len(value_11.cells))
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 0.0
                if value_15:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_d2bc58b519("", "", "The qualified name provided is empty.")
                                local_t2p_l3960_972edace4e_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l3960_972edace4e_16)
                            value_19 = _roots.keep(value_18)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            try:
                value_20 = -(1.0)
                local_t2p_l3961_f2dc350e73_20 = value_20
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3962_492dc2e43c_21 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l3962_492dc2e43c_21
                            value_24 = local_t2p_l3959_19b7942f9d_8.get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_23 < value_28
                            value_30 = value_29
                        finally:
                            _roots.heap.poll()
                        if not value_30:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_31 = local_t2p_l3959_19b7942f9d_8.get()
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = local_t2p_l3962_492dc2e43c_21
                                value_34 = _roots.keep(value_33)
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_32.cells[value_35].get()
                                value_37 = value_36 > 127.0
                                if value_37:
                                    with _roots.heap.statement_context:
                                        value_38 = _Cell("t2p: non-ASCII qualified-name validation needs its native profile")
                                        _roots.operands[-1].append(value_38)
                                        value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
                                        _roots.operands[-1].append(value_39)
                                    with _roots.heap.statement_context:
                                        def value_40():
                                            nonlocal local_t2p_l3961_f2dc350e73_20, local_t2p_l3962_492dc2e43c_21
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_41 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_d2bc58b519("", "", "")
                                                    local_t2p_l3963_092daa4553_41 = _roots.bind(_Cell(value_41))
                                                finally:
                                                    _roots.heap.poll()
                                                value_43 = _roots.keep(local_t2p_l3963_092daa4553_41)
                                                value_44 = _roots.keep(value_43)
                                            return value_44
                                        value_45 = _roots.keep(value_40())
                                        _roots.operands[0].append(value_45)
                                        return value_45
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_46 = local_t2p_l3959_19b7942f9d_8.get()
                                _roots.operands[-1].append(value_46)
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _roots.operands[-1].append(value_47)
                                value_48 = local_t2p_l3962_492dc2e43c_21
                                value_49 = _roots.keep(value_48)
                                if math.isnan(value_49):
                                    value_49 = 0
                                elif math.isinf(value_49):
                                    value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                else:
                                    value_49 = int(value_49)
                                value_50 = int(value_49) & ((1 << 64) - 1)
                                if value_50 < 0 or value_50 >= len(value_47.cells):
                                    raise PortableFault(1, None)
                                value_51 = value_47.cells[value_50].get()
                                value_52 = value_51 == 58.0
                                if value_52:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l3961_f2dc350e73_20
                                        value_54 = value_53 >= 0.0
                                        if value_54:
                                            def value_55():
                                                nonlocal local_t2p_l3961_f2dc350e73_20, local_t2p_l3962_492dc2e43c_21
                                                with _roots.heap.statement_context:
                                                    value_56 = _Cell("t2p: multiple-colon qualified names need the original provider protocol")
                                                    _roots.operands[-1].append(value_56)
                                                    value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_56)
                                                    _roots.operands[-1].append(value_57)
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_58 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_d2bc58b519("", "", "")
                                                            local_t2p_l3964_990294b1eb_58 = _roots.bind(_Cell(value_58))
                                                        finally:
                                                            _roots.heap.poll()
                                                        value_60 = _roots.keep(local_t2p_l3964_990294b1eb_58)
                                                        value_61 = _roots.keep(value_60)
                                                    raise _Return(value_61)
                                            value_55()
                                        else:
                                            pass
                                    try:
                                        value_62 = local_t2p_l3962_492dc2e43c_21
                                        local_t2p_l3961_f2dc350e73_20 = value_62
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_63 = local_t2p_l3962_492dc2e43c_21
                                value_64 = value_63 + 1.0
                                local_t2p_l3962_492dc2e43c_21 = value_64
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_65 = local_t2p_l3961_f2dc350e73_20
                value_66 = value_65 == 0.0
                if value_66:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_67 = local_t2p_l3957_33d20604dc_0.get()
                                value_68 = "The qualified name provided ('" + value_67
                                value_69 = value_68 + "') has an empty namespace prefix."
                                value_70 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_d2bc58b519("", "", value_69)
                                local_t2p_l3965_c874aba7df_70 = _roots.bind(_Cell(value_70))
                            finally:
                                _roots.heap.poll()
                            value_72 = _roots.keep(local_t2p_l3965_c874aba7df_70)
                            value_73 = _roots.keep(value_72)
                        _roots.operands[0].append(value_73)
                        return value_73
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = local_t2p_l3961_f2dc350e73_20
                value_75 = local_t2p_l3959_19b7942f9d_8.get()
                _roots.operands[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _roots.operands[-1].append(value_76)
                value_77 = _roots.keep(len(value_76.cells))
                value_78 = int(value_77) & ((1 << 64) - 1)
                value_79 = float(value_78)
                value_80 = value_79 - 1.0
                value_81 = value_74 == value_80
                if value_81:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_82 = local_t2p_l3957_33d20604dc_0.get()
                                value_83 = "The qualified name provided ('" + value_82
                                value_84 = value_83 + "') has an empty local name."
                                value_85 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_d2bc58b519("", "", value_84)
                                local_t2p_l3966_f57b819e72_85 = _roots.bind(_Cell(value_85))
                            finally:
                                _roots.heap.poll()
                            value_87 = _roots.keep(local_t2p_l3966_f57b819e72_85)
                            value_88 = _roots.keep(value_87)
                        _roots.operands[0].append(value_88)
                        return value_88
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3967_1706607112_88 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_90 = local_t2p_l3967_1706607112_88
                            value_91 = local_t2p_l3959_19b7942f9d_8.get()
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            value_93 = len(value_92.cells)
                            value_94 = int(value_93) & ((1 << 64) - 1)
                            value_95 = float(value_94)
                            value_96 = value_90 < value_95
                            value_97 = value_96
                        finally:
                            _roots.heap.poll()
                        if not value_97:
                            break
                        try:
                            try:
                                value_98 = local_t2p_l3959_19b7942f9d_8.get()
                                if value_98 is None:
                                    raise PortableFault(1, None)
                                value_99 = value_98.get()
                                value_100 = local_t2p_l3967_1706607112_88
                                value_101 = value_100
                                if math.isnan(value_101):
                                    value_101 = 0
                                elif math.isinf(value_101):
                                    value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                                else:
                                    value_101 = int(value_101)
                                value_102 = int(value_101) & ((1 << 64) - 1)
                                if value_102 < 0 or value_102 >= len(value_99.cells):
                                    raise PortableFault(1, None)
                                value_103 = value_99.cells[value_102].get()
                                local_t2p_l3968_2f17905c87_103 = value_103
                            finally:
                                _roots.heap.poll()
                            try:
                                value_105 = local_t2p_l3967_1706607112_88
                                value_106 = value_105 == 0.0
                                value_107 = value_106
                                if not value_106:
                                    value_108 = local_t2p_l3967_1706607112_88
                                    value_109 = local_t2p_l3961_f2dc350e73_20
                                    value_110 = value_109 + 1.0
                                    value_111 = value_108 == value_110
                                    value_107 = value_111
                                local_t2p_l3969_46a3f15e86_111 = value_107
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_113 = local_t2p_l3968_2f17905c87_103
                                value_114 = value_113 == 58.0
                                if value_114:
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_115 = local_t2p_l3968_2f17905c87_103
                                value_116 = value_115 == 95.0
                                value_117 = value_116
                                if not value_116:
                                    value_118 = local_t2p_l3968_2f17905c87_103
                                    value_119 = value_118 >= 65.0
                                    value_120 = value_119
                                    if value_119:
                                        value_121 = local_t2p_l3968_2f17905c87_103
                                        value_122 = value_121 <= 90.0
                                        value_120 = value_122
                                    value_117 = value_120
                                value_123 = value_117
                                if not value_117:
                                    value_124 = local_t2p_l3968_2f17905c87_103
                                    value_125 = value_124 >= 97.0
                                    value_126 = value_125
                                    if value_125:
                                        value_127 = local_t2p_l3968_2f17905c87_103
                                        value_128 = value_127 <= 122.0
                                        value_126 = value_128
                                    value_123 = value_126
                                if value_123:
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_129 = local_t2p_l3969_46a3f15e86_111
                                value_130 = _roots.keep(not (value_129))
                                value_131 = value_130
                                if value_130:
                                    value_132 = local_t2p_l3968_2f17905c87_103
                                    value_133 = value_132 == 45.0
                                    value_134 = value_133
                                    if not value_133:
                                        value_135 = local_t2p_l3968_2f17905c87_103
                                        value_136 = value_135 == 46.0
                                        value_134 = value_136
                                    value_137 = value_134
                                    if not value_134:
                                        value_138 = local_t2p_l3968_2f17905c87_103
                                        value_139 = value_138 >= 48.0
                                        value_140 = value_139
                                        if value_139:
                                            value_141 = local_t2p_l3968_2f17905c87_103
                                            value_142 = value_141 <= 57.0
                                            value_140 = value_142
                                        value_137 = value_140
                                    value_131 = value_137
                                if value_131:
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_143 = local_t2p_l3957_33d20604dc_0.get()
                                        value_144 = "The qualified name provided ('" + value_143
                                        value_145 = value_144 + "') contains the invalid character '"
                                        value_146 = local_t2p_l3959_19b7942f9d_8.get()
                                        _roots.operands[-1].append(value_146)
                                        if value_146 is None:
                                            raise PortableFault(1, None)
                                        value_147 = value_146.get()
                                        _roots.operands[-1].append(value_147)
                                        value_148 = local_t2p_l3967_1706607112_88
                                        value_149 = _roots.keep(value_148)
                                        if math.isnan(value_149):
                                            value_149 = 0
                                        elif math.isinf(value_149):
                                            value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                        else:
                                            value_149 = int(value_149)
                                        value_150 = int(value_149) & ((1 << 64) - 1)
                                        value_151 = local_t2p_l3967_1706607112_88
                                        value_152 = value_151 + 1.0
                                        value_153 = _roots.keep(value_152)
                                        if math.isnan(value_153):
                                            value_153 = 0
                                        elif math.isinf(value_153):
                                            value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                        else:
                                            value_153 = int(value_153)
                                        value_154 = int(value_153) & ((1 << 64) - 1)
                                        if value_150 < 0 or value_154 < value_150 or value_154 > len(value_147.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_155 = _roots.keep(bytearray())
                                        for value_156 in range(value_150, value_154):
                                            value_157 = _roots.keep(value_147.cells[value_156].get())
                                            if not (0 <= value_157 <= 65535) or int(value_157) != value_157:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_158 = _roots.keep(int(value_157))
                                            value_155.append(value_158 & 255)
                                            value_155.append(value_158 >> 8)
                                        try:
                                            value_159 = value_155.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_160 = value_145 + value_159
                                        value_161 = value_160 + "'."
                                        value_162 = _roots.keep(Type_t2p_rt_browser_namespace_ts_JsQualifiedN_d2bc58b519("", "", value_161))
                                        local_t2p_l3970_61cc114561_162 = _roots.bind(_Cell(value_162))
                                    value_164 = _roots.keep(local_t2p_l3970_61cc114561_162)
                                    value_165 = _roots.keep(value_164)
                                _roots.operands[0].append(value_165)
                                return value_165
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_166 = local_t2p_l3967_1706607112_88
                                value_167 = value_166 + 1.0
                                local_t2p_l3967_1706607112_88 = value_167
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_168 = local_t2p_l3961_f2dc350e73_20
                        value_169 = value_168 < 0.0
                        if value_169:
                            value_170 = ""
                        else:
                            value_171 = local_t2p_l3959_19b7942f9d_8.get()
                            _roots.operands[-1].append(value_171)
                            if value_171 is None:
                                raise PortableFault(1, None)
                            value_172 = value_171.get()
                            _roots.operands[-1].append(value_172)
                            value_173 = _roots.keep(0.0)
                            if math.isnan(value_173):
                                value_173 = 0
                            elif math.isinf(value_173):
                                value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                            else:
                                value_173 = int(value_173)
                            value_174 = int(value_173) & ((1 << 64) - 1)
                            value_175 = local_t2p_l3961_f2dc350e73_20
                            value_176 = _roots.keep(value_175)
                            if math.isnan(value_176):
                                value_176 = 0
                            elif math.isinf(value_176):
                                value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                            else:
                                value_176 = int(value_176)
                            value_177 = int(value_176) & ((1 << 64) - 1)
                            if value_174 < 0 or value_177 < value_174 or value_177 > len(value_172.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_178 = _roots.keep(bytearray())
                            for value_179 in range(value_174, value_177):
                                value_180 = _roots.keep(value_172.cells[value_179].get())
                                if not (0 <= value_180 <= 65535) or int(value_180) != value_180:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_181 = _roots.keep(int(value_180))
                                value_178.append(value_181 & 255)
                                value_178.append(value_181 >> 8)
                            try:
                                value_182 = value_178.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_170 = value_182
                        value_183 = local_t2p_l3959_19b7942f9d_8.get()
                        _roots.operands[-1].append(value_183)
                        if value_183 is None:
                            raise PortableFault(1, None)
                        value_184 = value_183.get()
                        _roots.operands[-1].append(value_184)
                        value_185 = local_t2p_l3961_f2dc350e73_20
                        value_186 = value_185 + 1.0
                        value_187 = _roots.keep(value_186)
                        if math.isnan(value_187):
                            value_187 = 0
                        elif math.isinf(value_187):
                            value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                        else:
                            value_187 = int(value_187)
                        value_188 = int(value_187) & ((1 << 64) - 1)
                        value_189 = local_t2p_l3959_19b7942f9d_8.get()
                        _roots.operands[-1].append(value_189)
                        if value_189 is None:
                            raise PortableFault(1, None)
                        value_190 = value_189.get()
                        _roots.operands[-1].append(value_190)
                        value_191 = _roots.keep(len(value_190.cells))
                        value_192 = int(value_191) & ((1 << 64) - 1)
                        value_193 = float(value_192)
                        value_194 = _roots.keep(value_193)
                        if math.isnan(value_194):
                            value_194 = 0
                        elif math.isinf(value_194):
                            value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                        else:
                            value_194 = int(value_194)
                        value_195 = int(value_194) & ((1 << 64) - 1)
                        if value_188 < 0 or value_195 < value_188 or value_195 > len(value_184.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_196 = _roots.keep(bytearray())
                        for value_197 in range(value_188, value_195):
                            value_198 = _roots.keep(value_184.cells[value_197].get())
                            if not (0 <= value_198 <= 65535) or int(value_198) != value_198:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_199 = _roots.keep(int(value_198))
                            value_196.append(value_199 & 255)
                            value_196.append(value_199 >> 8)
                        try:
                            value_200 = value_196.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_201 = _roots.keep(Type_t2p_rt_browser_namespace_ts_JsQualifiedN_d2bc58b519(value_170, value_200, ""))
                        local_t2p_l3971_c2edeb8537_201 = _roots.bind(_Cell(value_201))
                    value_203 = _roots.keep(local_t2p_l3971_c2edeb8537_201)
                    value_204 = _roots.keep(value_203)
                _roots.operands[0].append(value_204)
                return value_204
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_namespace_ts_jsBrowserNam_152490b49f(state, local_t2p_l3972_7f885f5225_0, local_t2p_l3973_1c11759685_1, local_t2p_l3974_feccb46f36_2) -> bool:
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsBrowserNam_152490b49f"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l3973_1c11759685_1.get()
            value_5 = value_4 != ""
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l3972_7f885f5225_0.get()
                value_8 = value_7 == ""
                value_6 = value_8
            value_9 = value_6
            if not value_6:
                value_10 = local_t2p_l3973_1c11759685_1.get()
                value_11 = value_10 == "xml"
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l3972_7f885f5225_0.get()
                    value_14 = value_13 != "http://www.w3.org/XML/1998/namespace"
                    value_12 = value_14
                value_9 = value_12
            value_15 = value_9
            if not value_9:
                value_16 = local_t2p_l3973_1c11759685_1.get()
                value_17 = value_16 == "xmlns"
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l3974_feccb46f36_2.get()
                    value_20 = value_19 == "xmlns"
                    value_18 = value_20
                value_21 = value_18
                if value_18:
                    value_22 = local_t2p_l3972_7f885f5225_0.get()
                    value_23 = value_22 != "http://www.w3.org/2000/xmlns/"
                    value_21 = value_23
                value_15 = value_21
            value_24 = value_15
            if not value_15:
                value_25 = local_t2p_l3972_7f885f5225_0.get()
                value_26 = value_25 == "http://www.w3.org/2000/xmlns/"
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l3973_1c11759685_1.get()
                    value_29 = value_28 != "xmlns"
                    value_27 = value_29
                value_30 = value_27
                if value_27:
                    value_31 = local_t2p_l3974_feccb46f36_2.get()
                    value_32 = value_31 != "xmlns"
                    value_30 = value_32
                value_24 = value_30
            value_33 = not (value_24)
            _leaf_result = value_33
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3972_7f885f5225_0, local_t2p_l3973_1c11759685_1, local_t2p_l3974_feccb46f36_2, _leaf_result))

def fn_t2p_rt_browser_namespace_ts_jsBrowserPre_83c9dcd86f(state, local_t2p_l3975_583f97c7e8_0, local_t2p_l3976_eb1f63db46_1) -> str:
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsBrowserPre_83c9dcd86f"
    with state._heap.frame(state, (local_t2p_l3975_583f97c7e8_0, local_t2p_l3976_eb1f63db46_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l3975_583f97c7e8_0.get()
                value_4 = local_t2p_l3976_eb1f63db46_1.get()
                value_5 = value_3 == value_4
                if value_5:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l3975_583f97c7e8_0.get()
                        value_7 = value_6.encode('utf-16-le')
                        def value_8(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_9 = value_8(value_7)
                        local_t2p_l3977_61a4bd5ac0_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l3977_61a4bd5ac0_9)
                    value_12 = _roots.keep(value_11)
                local_t2p_l3978_27a17abb03_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l3976_eb1f63db46_1.get()
                        value_15 = value_14.encode('utf-16-le')
                        def value_16(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_17 = value_16(value_15)
                        local_t2p_l3979_09aa3d56b4_17 = _roots.bind(_Cell(value_17))
                    finally:
                        _roots.heap.poll()
                    value_19 = _roots.keep(local_t2p_l3979_09aa3d56b4_17)
                    value_20 = _roots.keep(value_19)
                local_t2p_l3980_581f2bddc1_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l3978_27a17abb03_12.get()
                _roots.operands[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _roots.operands[-1].append(value_23)
                value_24 = _roots.keep(0.0)
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = local_t2p_l3978_27a17abb03_12.get()
                _roots.operands[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _roots.operands[-1].append(value_27)
                value_28 = _roots.keep(len(value_27.cells))
                value_29 = int(value_28) & ((1 << 64) - 1)
                value_30 = float(value_29)
                value_31 = local_t2p_l3980_581f2bddc1_20.get()
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = _roots.keep(len(value_32.cells))
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_30 - value_35
                value_37 = value_36 - 1.0
                value_38 = _roots.keep(value_37)
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                if value_25 < 0 or value_39 < value_25 or value_39 > len(value_23.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_40 = _roots.keep(bytearray())
                for value_41 in range(value_25, value_39):
                    value_42 = _roots.keep(value_23.cells[value_41].get())
                    if not (0 <= value_42 <= 65535) or int(value_42) != value_42:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_43 = _roots.keep(int(value_42))
                    value_40.append(value_43 & 255)
                    value_40.append(value_43 >> 8)
                try:
                    value_44 = value_40.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_44
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
