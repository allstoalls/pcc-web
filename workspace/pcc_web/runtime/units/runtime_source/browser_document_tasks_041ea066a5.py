# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_document_tasks_ts_IdleReq_2df845c45b(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f7461736b735f7473_s49646c65526571756573745f383433"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_id_a56145270c(self):
        return self._cell(0)

    @property
    def _slot_expires_ab8a2845f1(self):
        return self._cell(1)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(2)

class Type_t2p_rt_browser_document_tasks_ts_FrameRe_c701bfcabd(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f7461736b735f7473_s4672616d65526571756573745f393237"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_id_a56145270c(self):
        return self._cell(0)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(1)

class Type_t2p_rt_browser_document_tasks_ts_JsBrows_252c6eedb4(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f7461736b735f7473_s4a7342726f77736572446f63756d656e745461736b735f393935"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_idleId_f6ad7f8816(self):
        return self._cell(0)

    @property
    def _slot_idle_4fb6234885(self):
        return self._cell(1)

    @property
    def _slot_frameId_f68c2bb40f(self):
        return self._cell(2)

    @property
    def _slot_frames_594cfd2607(self):
        return self._cell(3)

    @property
    def _slot_window_44ff7b02c8(self):
        return self._cell(4)

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(5)

    @property
    def _slot_active_9687961165(self):
        return self._cell(6)

    @property
    def _slot_retired_5b720147b6(self):
        return self._cell(7)

_linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39 = False
def fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39 = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
        if value_4:
            value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original document task owner has retired", True)
        else:
            pass
        value_6 = local_t2p_l0_f2d30b3280_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        value_9 = not (value_8)
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document scheduling requires original CSP/activity and session ownership", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5 = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5, unit_978244ecfe9e, unit_ac2a4879f67a, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c57f4204f5 = True
    try:
        value_3 = local_t2p_l1_135d58562b_0
        value_4 = local_t2p_l2_2f5406a576_1
        value_5 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_5 = _Cell(value_5)
        value_7 = local_t2p_l3_4724bf89c3_5
        value_8 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l4_683efe3e44_9 = _Cell(value_9)
        value_11 = local_t2p_l4_683efe3e44_9
        value_12 = value_11
        value_13 = Type_t2p_rt_browser_document_tasks_ts_JsBrows_252c6eedb4(0.0, value_8, 0.0, value_12, value_3, value_4, False, False)
        local_t2p_l5_b0cb50bf84_13 = _Cell(value_13)
        value_15 = local_t2p_l5_b0cb50bf84_13
        value_16 = value_15
        local_t2p_l6_67104717c4_16 = value_16
        value_18 = local_t2p_l1_135d58562b_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
        local_t2p_l7_cf2c831fd4_20 = value_20
        value_22 = local_t2p_l1_135d58562b_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[4].get() if value_23._addressed & (1 << 4) else value_23._fields[4])
        local_t2p_l8_73d7c64049_24 = value_24
        value_26 = local_t2p_l7_cf2c831fd4_20
        value_27 = value_26.tag
        value_28 = value_27 != 7
        if value_28:
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document task owner requires its original Window", True)
            value_30 = local_t2p_l6_67104717c4_16
            return value_30
        else:
            pass
        local_t2p_l9_48b1474cb7_30 = 0.0
        while True:
            value_32 = local_t2p_l9_48b1474cb7_30
            value_33 = local_t2p_l7_cf2c831fd4_20
            if value_33.tag != 7:
                raise PortableFault(1, None)
            value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = len(value_37.cells)
            value_39 = int(value_38) & ((1 << 64) - 1)
            value_40 = float(value_39)
            value_41 = value_32 < value_40
            value_42 = value_41
            if not value_42:
                break
            try:
                value_43 = local_t2p_l7_cf2c831fd4_20
                if value_43.tag != 7:
                    raise PortableFault(1, None)
                value_44 = (value_43._payload[0] if type(value_43._payload) is tuple else value_43._payload[0].get())
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = (value_45._fields[3].get() if value_45._addressed & (1 << 3) else value_45._fields[3])
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = local_t2p_l9_48b1474cb7_30
                value_49 = value_48
                if math.isnan(value_49):
                    value_49 = 0
                elif math.isinf(value_49):
                    value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                else:
                    value_49 = int(value_49)
                value_50 = int(value_49) & ((1 << 64) - 1)
                if value_50 < 0 or value_50 >= len(value_47.cells):
                    raise PortableFault(1, None)
                value_51 = value_47.cells[value_50]
                value_51 = value_51._value if not value_51._state else value_51.get()
                local_t2p_l10_bfb1783f2d_51 = value_51
                value_53 = local_t2p_l10_bfb1783f2d_51
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                value_56 = value_55.tag
                value_57 = value_56 == 4
                if value_57:
                    value_58 = local_t2p_l10_bfb1783f2d_51
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58._value if not value_58._state else value_58.get()
                    value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                    if value_60.tag != 4:
                        raise PortableFault(1, None)
                    value_61 = (value_60._payload[0] if type(value_60._payload) is tuple else value_60._payload[0].get())
                    local_t2p_l11_3de17e38ad_61 = value_61
                    value_63 = local_t2p_l11_3de17e38ad_61
                    value_64 = value_63 == "setTimeout"
                    value_65 = value_64
                    if not value_64:
                        value_66 = local_t2p_l11_3de17e38ad_61
                        value_67 = value_66 == "setInterval"
                        value_65 = value_67
                    value_68 = value_65
                    if not value_65:
                        value_69 = local_t2p_l11_3de17e38ad_61
                        value_70 = value_69 == "queueMicrotask"
                        value_68 = value_70
                    if value_68:
                        value_71 = local_t2p_l11_3de17e38ad_61
                        value_72 = value_71 == "setTimeout"
                        if value_72:
                            value_74 = local_t2p_l8_73d7c64049_24
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74._value if not value_74._state else value_74.get()
                            value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
                            value_73 = value_76
                        else:
                            value_77 = local_t2p_l11_3de17e38ad_61
                            value_78 = value_77 == "setInterval"
                            if value_78:
                                value_80 = local_t2p_l8_73d7c64049_24
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80._value if not value_80._state else value_80.get()
                                value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                                value_79 = value_82
                            else:
                                value_83 = local_t2p_l8_73d7c64049_24
                                if value_83 is None:
                                    raise PortableFault(1, None)
                                value_84 = value_83._value if not value_83._state else value_83.get()
                                value_85 = (value_84._fields[6].get() if value_84._addressed & (1 << 6) else value_84._fields[6])
                                value_79 = value_85
                            value_73 = value_79
                        local_t2p_l12_ce5cecb714_85 = value_73
                        value_87 = None
                        try:
                            value_89 = local_t2p_l10_bfb1783f2d_51
                            if value_89 is None:
                                raise PortableFault(1, None)
                            value_90 = value_89._value if not value_89._state else value_89.get()
                            value_88 = value_90
                        except PortableFault as value_91:
                            value_87 = value_91
                            value_88 = None
                        value_92 = local_t2p_l11_3de17e38ad_61
                        value_93 = local_t2p_l11_3de17e38ad_61
                        value_94 = "function " + value_93
                        value_95 = value_94 + "() { [native code] }"
                        value_96 = local_t2p_l6_67104717c4_16
                        value_97 = _Cell(value_96)
                        value_98 = local_t2p_l12_ce5cecb714_85
                        value_99 = _Cell(value_98)
                        def value_100(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_101 = capture0._value if not capture0._state else capture0.get()
                                value_102 = _Cell(value_101)
                                value_103 = capture1._value if not capture1._state else capture1.get()
                                value_104 = _storage._copy_e18b50ad06c684(value_103, True)
                                value_105 = _Cell(value_104)
                                return value_100(value_102, value_105)
                            return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf), (state, capture0, capture1,))
                        value_106 = value_100(value_97, value_99)
                        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_92, 1.0, value_95, False, True, value_106, True)
                        if value_87 is not None:
                            raise value_87
                        value_88._cell(1).value = value_107
                        value_108 = None
                        try:
                            value_110 = local_t2p_l10_bfb1783f2d_51
                            if value_110 is None:
                                raise PortableFault(1, None)
                            value_111 = value_110._value if not value_110._state else value_110.get()
                            value_109 = value_111
                        except PortableFault as value_112:
                            value_108 = value_112
                            value_109 = None
                        if value_108 is not None:
                            raise value_108
                        value_109._cell(8).value = ""
                    else:
                        value_113 = local_t2p_l11_3de17e38ad_61
                        value_114 = value_113 == "requestAnimationFrame"
                        value_115 = value_114
                        if not value_114:
                            value_116 = local_t2p_l11_3de17e38ad_61
                            value_117 = value_116 == "cancelAnimationFrame"
                            value_115 = value_117
                        value_118 = value_115
                        if not value_115:
                            value_119 = local_t2p_l11_3de17e38ad_61
                            value_120 = value_119 == "reportError"
                            value_118 = value_120
                        value_121 = value_118
                        if not value_118:
                            value_122 = local_t2p_l11_3de17e38ad_61
                            value_123 = value_122 == "requestIdleCallback"
                            value_121 = value_123
                        value_124 = value_121
                        if not value_121:
                            value_125 = local_t2p_l11_3de17e38ad_61
                            value_126 = value_125 == "cancelIdleCallback"
                            value_124 = value_126
                        if value_124:
                            value_127 = None
                            try:
                                value_129 = local_t2p_l10_bfb1783f2d_51
                                if value_129 is None:
                                    raise PortableFault(1, None)
                                value_130 = value_129._value if not value_129._state else value_129.get()
                                value_128 = value_130
                            except PortableFault as value_131:
                                value_127 = value_131
                                value_128 = None
                            value_132 = local_t2p_l11_3de17e38ad_61
                            value_133 = local_t2p_l11_3de17e38ad_61
                            value_134 = "function " + value_133
                            value_135 = value_134 + "() { [native code] }"
                            value_136 = local_t2p_l2_2f5406a576_1
                            value_137 = _Cell(value_136)
                            value_138 = local_t2p_l6_67104717c4_16
                            value_139 = _Cell(value_138)
                            value_140 = local_t2p_l7_cf2c831fd4_20
                            value_141 = _Cell(value_140)
                            value_142 = local_t2p_l11_3de17e38ad_61
                            value_143 = _Cell(value_142)
                            def value_144(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_145 = capture0._value if not capture0._state else capture0.get()
                                    value_146 = _Cell(value_145)
                                    value_147 = capture1._value if not capture1._state else capture1.get()
                                    value_148 = _Cell(value_147)
                                    value_149 = capture2._value if not capture2._state else capture2.get()
                                    value_150 = _storage._copy_e18b50ad06c684(value_149, True)
                                    value_151 = _Cell(value_150)
                                    value_152 = capture3._value if not capture3._state else capture3.get()
                                    value_153 = _Cell(value_152)
                                    return value_144(value_146, value_148, value_151, value_153)
                                return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff), (state, capture0, capture1, capture2, capture3,))
                            value_154 = value_144(value_137, value_139, value_141, value_143)
                            value_155 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_132, 1.0, value_135, False, True, value_154, True)
                            if value_127 is not None:
                                raise value_127
                            value_128._cell(1).value = value_155
                            value_156 = None
                            try:
                                value_158 = local_t2p_l10_bfb1783f2d_51
                                if value_158 is None:
                                    raise PortableFault(1, None)
                                value_159 = value_158._value if not value_158._state else value_158.get()
                                value_157 = value_159
                            except PortableFault as value_160:
                                value_156 = value_160
                                value_157 = None
                            if value_156 is not None:
                                raise value_156
                            value_157._cell(8).value = ""
                        else:
                            value_161 = local_t2p_l11_3de17e38ad_61
                            value_162 = value_161 == "closed"
                            if value_162:
                                def value_163():
                                    nonlocal local_t2p_l11_3de17e38ad_61, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l9_48b1474cb7_30
                                    value_164 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, "Window.global", True)
                                    local_t2p_l13_7c5e0b83ce_164 = value_164
                                    local_t2p_l14_1e0578a88a_165 = 0.0
                                    while True:
                                        value_167 = local_t2p_l14_1e0578a88a_165
                                        value_168 = local_t2p_l13_7c5e0b83ce_164
                                        if value_168 is None:
                                            raise PortableFault(1, None)
                                        value_169 = value_168._value if not value_168._state else value_168.get()
                                        value_170 = len(value_169.cells)
                                        value_171 = int(value_170) & ((1 << 64) - 1)
                                        value_172 = float(value_171)
                                        value_173 = value_167 < value_172
                                        value_174 = value_173
                                        if not value_174:
                                            break
                                        try:
                                            value_175 = local_t2p_l13_7c5e0b83ce_164
                                            if value_175 is None:
                                                raise PortableFault(1, None)
                                            value_176 = value_175._value if not value_175._state else value_175.get()
                                            value_177 = local_t2p_l14_1e0578a88a_165
                                            value_178 = value_177
                                            if math.isnan(value_178):
                                                value_178 = 0
                                            elif math.isinf(value_178):
                                                value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                                            else:
                                                value_178 = int(value_178)
                                            value_179 = int(value_178) & ((1 << 64) - 1)
                                            if value_179 < 0 or value_179 >= len(value_176.cells):
                                                raise PortableFault(1, None)
                                            value_180 = value_176.cells[value_179]
                                            value_180 = value_180._value if not value_180._state else value_180.get()
                                            if value_180 is None:
                                                raise PortableFault(1, None)
                                            value_181 = value_180._value if not value_180._state else value_180.get()
                                            value_182 = (value_181._fields[0].get() if value_181._addressed & (1 << 0) else value_181._fields[0])
                                            value_183 = local_t2p_l11_3de17e38ad_61
                                            value_184 = value_182 == value_183
                                            if value_184:
                                                value_185 = local_t2p_l13_7c5e0b83ce_164
                                                if value_185 is None:
                                                    raise PortableFault(1, None)
                                                value_186 = value_185._value if not value_185._state else value_185.get()
                                                value_187 = local_t2p_l14_1e0578a88a_165
                                                value_188 = value_187
                                                if math.isnan(value_188):
                                                    value_188 = 0
                                                elif math.isinf(value_188):
                                                    value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                                                else:
                                                    value_188 = int(value_188)
                                                value_189 = int(value_188) & ((1 << 64) - 1)
                                                if value_189 < 0 or value_189 >= len(value_186.cells):
                                                    raise PortableFault(1, None)
                                                value_190 = value_186.cells[value_189]
                                                value_190 = value_190._value if not value_190._state else value_190.get()
                                                local_t2p_l15_c11a0aeb31_190 = value_190
                                                value_192 = local_t2p_l15_c11a0aeb31_190
                                                if value_192 is None:
                                                    raise PortableFault(1, None)
                                                value_193 = value_192._value if not value_192._state else value_192.get()
                                                value_194 = (value_193._fields[5].get() if value_193._addressed & (1 << 5) else value_193._fields[5])
                                                value_195 = not (value_194)
                                                value_196 = value_195
                                                if not value_195:
                                                    value_197 = local_t2p_l15_c11a0aeb31_190
                                                    if value_197 is None:
                                                        raise PortableFault(1, None)
                                                    value_198 = value_197._value if not value_197._state else value_197.get()
                                                    value_199 = (value_198._fields[10].get() if value_198._addressed & (1 << 10) else value_198._fields[10])
                                                    value_200 = value_199 == ""
                                                    value_196 = value_200
                                                if value_196:
                                                    value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original closed descriptor is missing", True)
                                                    value_202 = local_t2p_l6_67104717c4_16
                                                    raise _Return(value_202)
                                                else:
                                                    pass
                                                value_203 = None
                                                try:
                                                    value_205 = local_t2p_l10_bfb1783f2d_51
                                                    if value_205 is None:
                                                        raise PortableFault(1, None)
                                                    value_206 = value_205._value if not value_205._state else value_205.get()
                                                    value_204 = value_206
                                                except PortableFault as value_207:
                                                    value_203 = value_207
                                                    value_204 = None
                                                value_208 = local_t2p_l15_c11a0aeb31_190
                                                if value_208 is None:
                                                    raise PortableFault(1, None)
                                                value_209 = value_208._value if not value_208._state else value_208.get()
                                                value_210 = (value_209._fields[8].get() if value_209._addressed & (1 << 8) else value_209._fields[8])
                                                value_211 = local_t2p_l15_c11a0aeb31_190
                                                if value_211 is None:
                                                    raise PortableFault(1, None)
                                                value_212 = value_211._value if not value_211._state else value_211.get()
                                                value_213 = (value_212._fields[9].get() if value_212._addressed & (1 << 9) else value_212._fields[9])
                                                value_214 = local_t2p_l15_c11a0aeb31_190
                                                if value_214 is None:
                                                    raise PortableFault(1, None)
                                                value_215 = value_214._value if not value_214._state else value_214.get()
                                                value_216 = (value_215._fields[10].get() if value_215._addressed & (1 << 10) else value_215._fields[10])
                                                value_217 = local_t2p_l6_67104717c4_16
                                                value_218 = _Cell(value_217)
                                                value_219 = local_t2p_l7_cf2c831fd4_20
                                                value_220 = _Cell(value_219)
                                                def value_221(capture0, capture1):
                                                    def invoke(argument2, argument3, argument4, argument5):
                                                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                    def clone():
                                                        value_222 = capture0._value if not capture0._state else capture0.get()
                                                        value_223 = _Cell(value_222)
                                                        value_224 = capture1._value if not capture1._state else capture1.get()
                                                        value_225 = _storage._copy_e18b50ad06c684(value_224, True)
                                                        value_226 = _Cell(value_225)
                                                        return value_221(value_223, value_226)
                                                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f), (state, capture0, capture1,))
                                                value_227 = value_221(value_218, value_220)
                                                value_228 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_210, value_213, value_216, False, True, value_227, True)
                                                if value_203 is not None:
                                                    raise value_203
                                                value_204._cell(2).value = value_228
                                                value_229 = None
                                                try:
                                                    value_231 = local_t2p_l10_bfb1783f2d_51
                                                    if value_231 is None:
                                                        raise PortableFault(1, None)
                                                    value_232 = value_231._value if not value_231._state else value_231.get()
                                                    value_230 = value_232
                                                except PortableFault as value_233:
                                                    value_229 = value_233
                                                    value_230 = None
                                                if value_229 is not None:
                                                    raise value_229
                                                value_230._cell(8).value = ""
                                            else:
                                                pass
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_234 = local_t2p_l14_1e0578a88a_165
                                            value_235 = value_234 + 1.0
                                            local_t2p_l14_1e0578a88a_165 = value_235
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                value_163()
                            else:
                                pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_236 = local_t2p_l9_48b1474cb7_30
                value_237 = value_236 + 1.0
                local_t2p_l9_48b1474cb7_30 = value_237
            except _Continue:
                continue
            except _Break:
                break
        value_238 = local_t2p_l6_67104717c4_16
        return value_238
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d(state, local_t2p_l16_0ee134e0ea_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d = True
    try:
        value_2 = local_t2p_l16_0ee134e0ea_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l16_0ee134e0ea_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[7].get() if value_7._addressed & (1 << 7) else value_7._fields[7])
            value_5 = value_8
        if value_5:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document task activation requires a fresh live owner", True)
            return None
        else:
            pass
        value_10 = None
        try:
            value_12 = local_t2p_l16_0ee134e0ea_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_11 = value_19
        except PortableFault as value_20:
            value_10 = value_20
            value_11 = None
        value_21 = local_t2p_l16_0ee134e0ea_0
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09(state, capture0, _Cell(argument1))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09), (state, capture0,))
        value_26 = value_23(value_22)
        if value_10 is not None:
            raise value_10
        value_11._cell(0).value = value_26
        value_27 = None
        try:
            value_29 = local_t2p_l16_0ee134e0ea_0
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_28 = value_30
        except PortableFault as value_31:
            value_27 = value_31
            value_28 = None
        if value_27 is not None:
            raise value_27
        value_28._cell(6).value = True
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, local_t2p_l17_abcbcd630c_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
    try:
        value_2 = local_t2p_l17_abcbcd630c_0
        value_3 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_2, True)
        value_4 = local_t2p_l17_abcbcd630c_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        value_9 = local_t2p_l17_abcbcd630c_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke():
                return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208(state, capture0)
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208), (state, capture0,))
        value_14 = value_11(value_10)
        if value_8 is None:
            raise PortableFault(1, None)
        value_15 = value_8.invoke(value_14)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_31040d44e5(state, local_t2p_l18_8601e4b9fd_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_31040d44e5"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
    try:
        value_2 = local_t2p_l18_8601e4b9fd_0
        value_3 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_2, True)
        local_t2p_l19_4c1a73dcb3_3 = _Cell(False)
        value_5 = local_t2p_l18_8601e4b9fd_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
        value_10 = local_t2p_l18_8601e4b9fd_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l19_4c1a73dcb3_3
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1):
            def invoke():
                return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885(state, capture0, capture1)
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_14(value_16, value_18)
            return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885), (state, capture0, capture1,))
        value_19 = value_14(value_11, value_13)
        if value_9 is None:
            raise PortableFault(1, None)
        value_20 = value_9.invoke(value_19)
        value_21 = local_t2p_l19_4c1a73dcb3_3._value if not local_t2p_l19_4c1a73dcb3_3._state else local_t2p_l19_4c1a73dcb3_3.get()
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_e89b73076f(state, local_t2p_l20_414de710bd_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_e89b73076f"
    if not _by_value:
        local_t2p_l20_414de710bd_0 = local_t2p_l20_414de710bd_0._value if not local_t2p_l20_414de710bd_0._state else local_t2p_l20_414de710bd_0.get()
    try:
        value_2 = local_t2p_l20_414de710bd_0
        value_3 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_2, True)
        value_4 = local_t2p_l20_414de710bd_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        value_9 = local_t2p_l20_414de710bd_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke():
                return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e(state, capture0)
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e), (state, capture0,))
        value_14 = value_11(value_10)
        if value_8 is None:
            raise PortableFault(1, None)
        value_15 = value_8.invoke(value_14)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d = True
    try:
        value_3 = local_t2p_l21_5df930dc86_0
        value_4 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_3, True)
        value_5 = local_t2p_l21_5df930dc86_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = len(value_8.cells)
        value_10 = int(value_9) & ((1 << 64) - 1)
        value_11 = float(value_10)
        local_t2p_l23_70c7383ef8_11 = value_11
        local_t2p_l24_80c640f929_12 = 0.0
        while True:
            value_14 = local_t2p_l24_80c640f929_12
            value_15 = local_t2p_l23_70c7383ef8_11
            value_16 = value_14 < value_15
            value_17 = value_16
            if value_16:
                value_18 = local_t2p_l21_5df930dc86_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                value_21 = not (value_20)
                value_17 = value_21
            value_22 = value_17
            if not value_22:
                break
            try:
                value_23 = local_t2p_l21_5df930dc86_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l24_80c640f929_12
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
                value_30 = value_26.cells[value_29]
                value_30 = value_30._value if not value_30._state else value_30.get()
                local_t2p_l25_e68f9c066f_30 = value_30
                value_32 = local_t2p_l25_e68f9c066f_30
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                local_t2p_l26_3953cfda15_34 = value_34
                value_36 = None
                try:
                    value_38 = local_t2p_l25_e68f9c066f_30
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_37 = value_39
                except PortableFault as value_40:
                    value_36 = value_40
                    value_37 = None
                value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                if value_36 is not None:
                    raise value_36
                value_37._cell(1).value = value_41
                value_42 = local_t2p_l26_3953cfda15_34
                value_43 = value_42.tag
                value_44 = value_43 == 0
                if value_44:
                    raise _Continue()
                else:
                    pass
                value_45 = local_t2p_l21_5df930dc86_0
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[5].get() if value_46._addressed & (1 << 5) else value_46._fields[5])
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
                value_50 = local_t2p_l21_5df930dc86_0
                value_51 = _Cell(value_50)
                value_52 = local_t2p_l22_ac72df1520_1
                value_53 = _Cell(value_52)
                value_54 = local_t2p_l26_3953cfda15_34
                value_55 = _Cell(value_54)
                def value_56(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420(state, capture0, capture1, capture2)
                    def clone():
                        value_57 = capture0._value if not capture0._state else capture0.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture1._value if not capture1._state else capture1.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture2._value if not capture2._state else capture2.get()
                        value_62 = _storage._copy_e18b50ad06c684(value_61, True)
                        value_63 = _Cell(value_62)
                        return value_56(value_58, value_60, value_63)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420), (state, capture0, capture1, capture2,))
                value_64 = value_56(value_51, value_53, value_55)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_65 = value_49.invoke(value_64)
                value_66 = local_t2p_l21_5df930dc86_0
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = (value_67._fields[7].get() if value_67._addressed & (1 << 7) else value_67._fields[7])
                value_69 = not (value_68)
                if value_69:
                    value_70 = local_t2p_l21_5df930dc86_0
                    value_71 = fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_70, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_72 = local_t2p_l24_80c640f929_12
                value_73 = value_72 + 1.0
                local_t2p_l24_80c640f929_12 = value_73
            except _Continue:
                continue
            except _Break:
                break
        value_74 = _Vector([], 0)
        local_t2p_l27_bbe1d21ecf_74 = _Cell(value_74)
        value_76 = local_t2p_l27_bbe1d21ecf_74
        value_77 = value_76
        local_t2p_l28_fa5f01525c_77 = value_77
        value_79 = local_t2p_l23_70c7383ef8_11
        local_t2p_l29_4c5d1997b2_79 = value_79
        while True:
            value_81 = local_t2p_l29_4c5d1997b2_79
            value_82 = local_t2p_l21_5df930dc86_0
            if value_82 is None:
                raise PortableFault(1, None)
            value_83 = value_82._value if not value_82._state else value_82.get()
            value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
            if value_84 is None:
                raise PortableFault(1, None)
            value_85 = value_84._value if not value_84._state else value_84.get()
            value_86 = len(value_85.cells)
            value_87 = int(value_86) & ((1 << 64) - 1)
            value_88 = float(value_87)
            value_89 = value_81 < value_88
            value_90 = value_89
            if not value_90:
                break
            try:
                value_91 = local_t2p_l21_5df930dc86_0
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91._value if not value_91._state else value_91.get()
                value_93 = (value_92._fields[3].get() if value_92._addressed & (1 << 3) else value_92._fields[3])
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93._value if not value_93._state else value_93.get()
                value_95 = local_t2p_l29_4c5d1997b2_79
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
                value_98 = value_94.cells[value_97]
                value_98 = value_98._value if not value_98._state else value_98.get()
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98._value if not value_98._state else value_98.get()
                value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
                value_101 = value_100.tag
                value_102 = value_101 != 0
                if value_102:
                    value_103 = local_t2p_l28_fa5f01525c_77
                    if value_103 is None:
                        raise PortableFault(1, None)
                    value_104 = value_103._value if not value_103._state else value_103.get()
                    value_105 = local_t2p_l21_5df930dc86_0
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105._value if not value_105._state else value_105.get()
                    value_107 = (value_106._fields[3].get() if value_106._addressed & (1 << 3) else value_106._fields[3])
                    if value_107 is None:
                        raise PortableFault(1, None)
                    value_108 = value_107._value if not value_107._state else value_107.get()
                    value_109 = local_t2p_l29_4c5d1997b2_79
                    value_110 = value_109
                    if math.isnan(value_110):
                        value_110 = 0
                    elif math.isinf(value_110):
                        value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                    else:
                        value_110 = int(value_110)
                    value_111 = int(value_110) & ((1 << 64) - 1)
                    if value_111 < 0 or value_111 >= len(value_108.cells):
                        raise PortableFault(1, None)
                    value_112 = value_108.cells[value_111]
                    value_112 = value_112._value if not value_112._state else value_112.get()
                    value_113 = value_104.capacity
                    try:
                        value_104.cells.append(_Cell(value_112))
                        value_114 = len(value_104.cells)
                        value_104.capacity = value_113 if value_114 <= value_113 else max(value_114, max(1, value_113 * 2))
                        if value_104.capacity != value_113:
                            value_104.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_115 = local_t2p_l29_4c5d1997b2_79
                value_116 = value_115 + 1.0
                local_t2p_l29_4c5d1997b2_79 = value_116
            except _Continue:
                continue
            except _Break:
                break
        value_117 = None
        try:
            value_119 = local_t2p_l21_5df930dc86_0
            if value_119 is None:
                raise PortableFault(1, None)
            value_120 = value_119._value if not value_119._state else value_119.get()
            value_118 = value_120
        except PortableFault as value_121:
            value_117 = value_121
            value_118 = None
        value_122 = local_t2p_l28_fa5f01525c_77
        if value_117 is not None:
            raise value_117
        value_118._cell(3).value = value_122
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694 = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694, unit_232313f05355, unit_302496467c1c, unit_51fda80c043a, unit_73e301235121, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694 = True
    try:
        value_3 = local_t2p_l30_f4b3324412_0
        value_4 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_3, True)
        value_5 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
        local_t2p_l32_adacdc6612_5 = value_5
        value_7 = local_t2p_l32_adacdc6612_5
        value_8 = local_t2p_l31_c45a39a612_1
        value_9 = value_8 > 50.0
        if value_9:
            value_10 = 50.0
        else:
            value_11 = local_t2p_l31_c45a39a612_1
            value_10 = value_11
        value_12 = value_7 + value_10
        local_t2p_l33_2273933e52_12 = value_12
        value_14 = local_t2p_l30_f4b3324412_0
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        local_t2p_l34_ff37ecc8ca_20 = value_20
        local_t2p_l35_b2aa569bbd_21 = 0.0
        while True:
            value_23 = local_t2p_l35_b2aa569bbd_21
            value_24 = local_t2p_l34_ff37ecc8ca_20
            value_25 = value_23 < value_24
            value_26 = value_25
            if value_25:
                value_27 = local_t2p_l30_f4b3324412_0
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[7].get() if value_28._addressed & (1 << 7) else value_28._fields[7])
                value_30 = not (value_29)
                value_26 = value_30
            value_31 = value_26
            if not value_31:
                break
            try:
                value_32 = local_t2p_l30_f4b3324412_0
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = local_t2p_l35_b2aa569bbd_21
                value_37 = value_36
                if math.isnan(value_37):
                    value_37 = 0
                elif math.isinf(value_37):
                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                else:
                    value_37 = int(value_37)
                value_38 = int(value_37) & ((1 << 64) - 1)
                if value_38 < 0 or value_38 >= len(value_35.cells):
                    raise PortableFault(1, None)
                value_39 = value_35.cells[value_38]
                value_39 = value_39._value if not value_39._state else value_39.get()
                local_t2p_l36_817f2a98e4_39 = value_39
                value_41 = local_t2p_l36_817f2a98e4_39
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                local_t2p_l37_91a9f6584d_43 = value_43
                value_45 = local_t2p_l37_91a9f6584d_43
                value_46 = value_45.tag
                value_47 = value_46 == 0
                if value_47:
                    raise _Continue()
                else:
                    pass
                value_48 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                local_t2p_l38_1ba6fabe56_48 = value_48
                value_50 = local_t2p_l36_817f2a98e4_39
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                value_53 = value_52 >= 0.0
                value_54 = value_53
                if value_53:
                    value_55 = local_t2p_l38_1ba6fabe56_48
                    value_56 = local_t2p_l36_817f2a98e4_39
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56._value if not value_56._state else value_56.get()
                    value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                    value_59 = value_55 >= value_58
                    value_54 = value_59
                local_t2p_l39_f5e4bdac94_59 = value_54
                value_61 = local_t2p_l39_f5e4bdac94_59
                value_62 = not (value_61)
                value_63 = value_62
                if value_62:
                    value_64 = local_t2p_l38_1ba6fabe56_48
                    value_65 = local_t2p_l33_2273933e52_12
                    value_66 = value_64 >= value_65
                    value_63 = value_66
                if value_63:
                    raise _Continue()
                else:
                    pass
                value_67 = None
                try:
                    value_69 = local_t2p_l36_817f2a98e4_39
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69._value if not value_69._state else value_69.get()
                    value_68 = value_70
                except PortableFault as value_71:
                    value_67 = value_71
                    value_68 = None
                value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                if value_67 is not None:
                    raise value_67
                value_68._cell(2).value = value_72
                value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l40_8779ef86a9_73 = value_73
                value_75 = local_t2p_l40_8779ef86a9_73
                value_76 = local_t2p_l39_f5e4bdac94_59
                value_77 = _Cell(value_76)
                value_78 = local_t2p_l40_8779ef86a9_73
                value_79 = _Cell(value_78)
                def value_80(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_81 = capture0._value if not capture0._state else capture0.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture1._value if not capture1._state else capture1.get()
                        value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                        value_85 = _Cell(value_84)
                        return value_80(value_82, value_85)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e), (state, capture0, capture1,))
                value_86 = value_80(value_77, value_79)
                value_87 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get didTimeout", 0.0, value_86, True)
                value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_75, "didTimeout", value_87, value_88, True, True)
                value_90 = local_t2p_l40_8779ef86a9_73
                value_91 = local_t2p_l30_f4b3324412_0
                value_92 = _Cell(value_91)
                value_93 = local_t2p_l33_2273933e52_12
                value_94 = _Cell(value_93)
                value_95 = local_t2p_l39_f5e4bdac94_59
                value_96 = _Cell(value_95)
                value_97 = local_t2p_l40_8779ef86a9_73
                value_98 = _Cell(value_97)
                def value_99(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_100 = capture0._value if not capture0._state else capture0.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture1._value if not capture1._state else capture1.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture2._value if not capture2._state else capture2.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture3._value if not capture3._state else capture3.get()
                        value_107 = _storage._copy_e18b50ad06c684(value_106, True)
                        value_108 = _Cell(value_107)
                        return value_99(value_101, value_103, value_105, value_108)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11), (state, capture0, capture1, capture2, capture3,))
                value_109 = value_99(value_92, value_94, value_96, value_98)
                value_110 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "timeRemaining", 0.0, value_109, True)
                value_111 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_90, "timeRemaining", value_110, True)
                value_112 = local_t2p_l30_f4b3324412_0
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112._value if not value_112._state else value_112.get()
                value_114 = (value_113._fields[5].get() if value_113._addressed & (1 << 5) else value_113._fields[5])
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = (value_115._fields[6].get() if value_115._addressed & (1 << 6) else value_115._fields[6])
                value_117 = local_t2p_l30_f4b3324412_0
                value_118 = _Cell(value_117)
                value_119 = local_t2p_l37_91a9f6584d_43
                value_120 = _Cell(value_119)
                value_121 = local_t2p_l40_8779ef86a9_73
                value_122 = _Cell(value_121)
                def value_123(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6(state, capture0, capture1, capture2)
                    def clone():
                        value_124 = capture0._value if not capture0._state else capture0.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture1._value if not capture1._state else capture1.get()
                        value_127 = _storage._copy_e18b50ad06c684(value_126, True)
                        value_128 = _Cell(value_127)
                        value_129 = capture2._value if not capture2._state else capture2.get()
                        value_130 = _storage._copy_e18b50ad06c684(value_129, True)
                        value_131 = _Cell(value_130)
                        return value_123(value_125, value_128, value_131)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6), (state, capture0, capture1, capture2,))
                value_132 = value_123(value_118, value_120, value_122)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_133 = value_116.invoke(value_132)
                value_134 = local_t2p_l30_f4b3324412_0
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134._value if not value_134._state else value_134.get()
                value_136 = (value_135._fields[7].get() if value_135._addressed & (1 << 7) else value_135._fields[7])
                value_137 = not (value_136)
                if value_137:
                    value_138 = local_t2p_l30_f4b3324412_0
                    value_139 = fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_138, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_140 = local_t2p_l35_b2aa569bbd_21
                value_141 = value_140 + 1.0
                local_t2p_l35_b2aa569bbd_21 = value_141
            except _Continue:
                continue
            except _Break:
                break
        value_142 = _Vector([], 0)
        local_t2p_l41_2e65edf862_142 = _Cell(value_142)
        value_144 = local_t2p_l41_2e65edf862_142
        value_145 = value_144
        local_t2p_l42_cf6373f4d7_145 = value_145
        local_t2p_l43_afdf41e8b9_146 = 0.0
        while True:
            value_148 = local_t2p_l43_afdf41e8b9_146
            value_149 = local_t2p_l30_f4b3324412_0
            if value_149 is None:
                raise PortableFault(1, None)
            value_150 = value_149._value if not value_149._state else value_149.get()
            value_151 = (value_150._fields[1].get() if value_150._addressed & (1 << 1) else value_150._fields[1])
            if value_151 is None:
                raise PortableFault(1, None)
            value_152 = value_151._value if not value_151._state else value_151.get()
            value_153 = len(value_152.cells)
            value_154 = int(value_153) & ((1 << 64) - 1)
            value_155 = float(value_154)
            value_156 = value_148 < value_155
            value_157 = value_156
            if not value_157:
                break
            try:
                value_158 = local_t2p_l30_f4b3324412_0
                if value_158 is None:
                    raise PortableFault(1, None)
                value_159 = value_158._value if not value_158._state else value_158.get()
                value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160._value if not value_160._state else value_160.get()
                value_162 = local_t2p_l43_afdf41e8b9_146
                value_163 = value_162
                if math.isnan(value_163):
                    value_163 = 0
                elif math.isinf(value_163):
                    value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                else:
                    value_163 = int(value_163)
                value_164 = int(value_163) & ((1 << 64) - 1)
                if value_164 < 0 or value_164 >= len(value_161.cells):
                    raise PortableFault(1, None)
                value_165 = value_161.cells[value_164]
                value_165 = value_165._value if not value_165._state else value_165.get()
                if value_165 is None:
                    raise PortableFault(1, None)
                value_166 = value_165._value if not value_165._state else value_165.get()
                value_167 = (value_166._fields[2].get() if value_166._addressed & (1 << 2) else value_166._fields[2])
                value_168 = value_167.tag
                value_169 = value_168 != 0
                if value_169:
                    value_170 = local_t2p_l42_cf6373f4d7_145
                    if value_170 is None:
                        raise PortableFault(1, None)
                    value_171 = value_170._value if not value_170._state else value_170.get()
                    value_172 = local_t2p_l30_f4b3324412_0
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172._value if not value_172._state else value_172.get()
                    value_174 = (value_173._fields[1].get() if value_173._addressed & (1 << 1) else value_173._fields[1])
                    if value_174 is None:
                        raise PortableFault(1, None)
                    value_175 = value_174._value if not value_174._state else value_174.get()
                    value_176 = local_t2p_l43_afdf41e8b9_146
                    value_177 = value_176
                    if math.isnan(value_177):
                        value_177 = 0
                    elif math.isinf(value_177):
                        value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                    else:
                        value_177 = int(value_177)
                    value_178 = int(value_177) & ((1 << 64) - 1)
                    if value_178 < 0 or value_178 >= len(value_175.cells):
                        raise PortableFault(1, None)
                    value_179 = value_175.cells[value_178]
                    value_179 = value_179._value if not value_179._state else value_179.get()
                    value_180 = value_171.capacity
                    try:
                        value_171.cells.append(_Cell(value_179))
                        value_181 = len(value_171.cells)
                        value_171.capacity = value_180 if value_181 <= value_180 else max(value_181, max(1, value_180 * 2))
                        if value_171.capacity != value_180:
                            value_171.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_182 = local_t2p_l43_afdf41e8b9_146
                value_183 = value_182 + 1.0
                local_t2p_l43_afdf41e8b9_146 = value_183
            except _Continue:
                continue
            except _Break:
                break
        value_184 = None
        try:
            value_186 = local_t2p_l30_f4b3324412_0
            if value_186 is None:
                raise PortableFault(1, None)
            value_187 = value_186._value if not value_186._state else value_186.get()
            value_185 = value_187
        except PortableFault as value_188:
            value_184 = value_188
            value_185 = None
        value_189 = local_t2p_l42_cf6373f4d7_145
        if value_184 is not None:
            raise value_184
        value_185._cell(1).value = value_189
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b(state, local_t2p_l44_98e87f3811_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b, unit_c5781308b4b8
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b:
        from pcc_web.runtime.units.runtime_source import browser_timers_d7ba4cf44c as unit_c5781308b4b8
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_1a8eec580b = True
    try:
        value_2 = local_t2p_l44_98e87f3811_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
        if value_4:
            return None
        else:
            pass
        value_5 = None
        try:
            value_7 = local_t2p_l44_98e87f3811_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = _Vector([], 0)
        local_t2p_l45_43479e4ff3_10 = _Cell(value_10)
        value_12 = local_t2p_l45_43479e4ff3_10
        value_13 = value_12
        if value_5 is not None:
            raise value_5
        value_6._cell(3).value = value_13
        value_14 = None
        try:
            value_16 = local_t2p_l44_98e87f3811_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_15 = value_17
        except PortableFault as value_18:
            value_14 = value_18
            value_15 = None
        value_19 = _Vector([], 0)
        local_t2p_l46_1d7e83e9bb_19 = _Cell(value_19)
        value_21 = local_t2p_l46_1d7e83e9bb_19
        value_22 = value_21
        if value_14 is not None:
            raise value_14
        value_15._cell(1).value = value_22
        value_23 = None
        try:
            value_25 = local_t2p_l44_98e87f3811_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_24 = value_26
        except PortableFault as value_27:
            value_23 = value_27
            value_24 = None
        if value_23 is not None:
            raise value_23
        value_24._cell(7).value = True
        value_28 = None
        try:
            value_30 = local_t2p_l44_98e87f3811_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_29 = value_31
        except PortableFault as value_32:
            value_28 = value_32
            value_29 = None
        if value_28 is not None:
            raise value_28
        value_29._cell(6).value = False
        value_33 = local_t2p_l44_98e87f3811_0
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
        value_38 = unit_c5781308b4b8.fn_t2p_rt_browser_timers_ts_jsBrowserTimers_dc248a899b(state, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3, local_t2p_l51_495981ac44_4, local_t2p_l52_4223434bf1_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
        local_t2p_l51_495981ac44_4 = local_t2p_l51_495981ac44_4._value if not local_t2p_l51_495981ac44_4._state else local_t2p_l51_495981ac44_4.get()
        local_t2p_l52_4223434bf1_5 = local_t2p_l52_4223434bf1_5._value if not local_t2p_l52_4223434bf1_5._state else local_t2p_l52_4223434bf1_5.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_65b702fcbf = True
    try:
        value_7 = local_t2p_l47_e24738c294_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
        value_10 = not (value_9)
        if value_10:
            value_11 = local_t2p_l47_e24738c294_0
            value_12 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_11, True)
        else:
            pass
        value_13 = local_t2p_l48_6e13c3f6c3_1
        value_14 = local_t2p_l51_495981ac44_4
        value_15 = local_t2p_l52_4223434bf1_5
        value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_13, value_14, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l58_6c79e4146d_5, local_t2p_l59_1390630493_6, local_t2p_l60_9f8a8b22eb_7, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_0 = local_t2p_l53_5fc9cb59f5_0._value if not local_t2p_l53_5fc9cb59f5_0._state else local_t2p_l53_5fc9cb59f5_0.get()
        local_t2p_l54_0591951947_1 = local_t2p_l54_0591951947_1._value if not local_t2p_l54_0591951947_1._state else local_t2p_l54_0591951947_1.get()
        local_t2p_l55_88de113ff7_2 = local_t2p_l55_88de113ff7_2._value if not local_t2p_l55_88de113ff7_2._state else local_t2p_l55_88de113ff7_2.get()
        local_t2p_l56_3eec12e389_3 = local_t2p_l56_3eec12e389_3._value if not local_t2p_l56_3eec12e389_3._state else local_t2p_l56_3eec12e389_3.get()
        local_t2p_l59_1390630493_6 = local_t2p_l59_1390630493_6._value if not local_t2p_l59_1390630493_6._state else local_t2p_l59_1390630493_6.get()
        local_t2p_l60_9f8a8b22eb_7 = local_t2p_l60_9f8a8b22eb_7._value if not local_t2p_l60_9f8a8b22eb_7._state else local_t2p_l60_9f8a8b22eb_7.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff, unit_302496467c1c, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_a7985727ff = True
    try:
        value_9 = local_t2p_l59_1390630493_6
        value_10 = value_9.tag
        value_11 = value_10 != 0
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l59_1390630493_6
            value_14 = value_13.tag
            value_15 = value_14 != 1
            value_12 = value_15
        value_16 = value_12
        if value_12:
            value_17 = local_t2p_l59_1390630493_6
            value_18 = local_t2p_l55_88de113ff7_2
            value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_18, True)
            value_20 = not (value_19)
            value_16 = value_20
        if value_16:
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_21
        else:
            pass
        value_22 = local_t2p_l60_9f8a8b22eb_7
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = len(value_23.cells)
        value_25 = int(value_24) & ((1 << 64) - 1)
        value_26 = float(value_25)
        value_27 = value_26 == 0.0
        if value_27:
            value_28 = local_t2p_l56_3eec12e389_3
            value_29 = "Failed to execute '" + value_28
            value_30 = value_29 + "' on 'Window': 1 argument required, but only 0 present."
            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_30, True)
            return value_31
        else:
            pass
        value_32 = local_t2p_l54_0591951947_1
        value_33 = fn_t2p_rt_browser_document_tasks_ts_active__0a71589f39(state, value_32, True)
        value_34 = local_t2p_l56_3eec12e389_3
        value_35 = value_34 == "reportError"
        if value_35:
            value_36 = local_t2p_l53_5fc9cb59f5_0
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
            value_39 = local_t2p_l60_9f8a8b22eb_7
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = 0.0
            if math.isnan(value_41):
                value_41 = 0
            elif math.isinf(value_41):
                value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
            else:
                value_41 = int(value_41)
            value_42 = int(value_41) & ((1 << 64) - 1)
            if value_42 < 0 or value_42 >= len(value_40.cells):
                raise PortableFault(1, None)
            value_43 = value_40.cells[value_42]
            value_43 = value_43._value if not value_43._state else value_43.get()
            if value_38 is None:
                raise PortableFault(1, None)
            value_44 = value_38.invoke(value_43)
            value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_45
        else:
            pass
        value_46 = local_t2p_l56_3eec12e389_3
        value_47 = value_46 == "cancelIdleCallback"
        if value_47:
            value_48 = local_t2p_l60_9f8a8b22eb_7
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = 0.0
            if math.isnan(value_50):
                value_50 = 0
            elif math.isinf(value_50):
                value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
            else:
                value_50 = int(value_50)
            value_51 = int(value_50) & ((1 << 64) - 1)
            if value_51 < 0 or value_51 >= len(value_49.cells):
                raise PortableFault(1, None)
            value_52 = value_49.cells[value_51]
            value_52 = value_52._value if not value_52._state else value_52.get()
            value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_52, True)
            local_t2p_l61_2f58a2b6a6_53 = value_53
            local_t2p_l62_b3013a9588_54 = 0.0
            while True:
                value_56 = local_t2p_l62_b3013a9588_54
                value_57 = local_t2p_l54_0591951947_1
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = len(value_60.cells)
                value_62 = int(value_61) & ((1 << 64) - 1)
                value_63 = float(value_62)
                value_64 = value_56 < value_63
                value_65 = value_64
                if not value_65:
                    break
                try:
                    value_66 = local_t2p_l54_0591951947_1
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_70 = local_t2p_l62_b3013a9588_54
                    value_71 = value_70
                    if math.isnan(value_71):
                        value_71 = 0
                    elif math.isinf(value_71):
                        value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                    else:
                        value_71 = int(value_71)
                    value_72 = int(value_71) & ((1 << 64) - 1)
                    if value_72 < 0 or value_72 >= len(value_69.cells):
                        raise PortableFault(1, None)
                    value_73 = value_69.cells[value_72]
                    value_73 = value_73._value if not value_73._state else value_73.get()
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                    value_76 = local_t2p_l61_2f58a2b6a6_53
                    value_77 = value_75 == value_76
                    if value_77:
                        value_78 = None
                        try:
                            value_80 = local_t2p_l54_0591951947_1
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80._value if not value_80._state else value_80.get()
                            value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82._value if not value_82._state else value_82.get()
                            value_84 = local_t2p_l62_b3013a9588_54
                            value_85 = value_84
                            if math.isnan(value_85):
                                value_85 = 0
                            elif math.isinf(value_85):
                                value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                            else:
                                value_85 = int(value_85)
                            value_86 = int(value_85) & ((1 << 64) - 1)
                            if value_86 < 0 or value_86 >= len(value_83.cells):
                                raise PortableFault(1, None)
                            value_87 = value_83.cells[value_86]
                            value_87 = value_87._value if not value_87._state else value_87.get()
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87._value if not value_87._state else value_87.get()
                            value_79 = value_88
                        except PortableFault as value_89:
                            value_78 = value_89
                            value_79 = None
                        value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        if value_78 is not None:
                            raise value_78
                        value_79._cell(2).value = value_90
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_91 = local_t2p_l62_b3013a9588_54
                    value_92 = value_91 + 1.0
                    local_t2p_l62_b3013a9588_54 = value_92
                except _Continue:
                    continue
                except _Break:
                    break
            value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_93
        else:
            pass
        value_94 = local_t2p_l56_3eec12e389_3
        value_95 = value_94 == "requestIdleCallback"
        if value_95:
            value_96 = local_t2p_l60_9f8a8b22eb_7
            if value_96 is None:
                raise PortableFault(1, None)
            value_97 = value_96._value if not value_96._state else value_96.get()
            value_98 = 0.0
            if math.isnan(value_98):
                value_98 = 0
            elif math.isinf(value_98):
                value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
            else:
                value_98 = int(value_98)
            value_99 = int(value_98) & ((1 << 64) - 1)
            if value_99 < 0 or value_99 >= len(value_97.cells):
                raise PortableFault(1, None)
            value_100 = value_97.cells[value_99]
            value_100 = value_100._value if not value_100._state else value_100.get()
            value_101 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_100, True)
            value_102 = not (value_101)
            if value_102:
                value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to execute 'requestIdleCallback' on 'Window': The callback provided as parameter 1 is not a function.", True)
                return value_103
            else:
                pass
            local_t2p_l63_db453540ac_103 = 0.0
            value_105 = local_t2p_l60_9f8a8b22eb_7
            if value_105 is None:
                raise PortableFault(1, None)
            value_106 = value_105._value if not value_105._state else value_105.get()
            value_107 = len(value_106.cells)
            value_108 = int(value_107) & ((1 << 64) - 1)
            value_109 = float(value_108)
            value_110 = value_109 > 1.0
            value_111 = value_110
            if value_110:
                value_112 = local_t2p_l60_9f8a8b22eb_7
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112._value if not value_112._state else value_112.get()
                value_114 = 1.0
                if math.isnan(value_114):
                    value_114 = 0
                elif math.isinf(value_114):
                    value_114 = ((1 << 64) - 1) if value_114 > 0 else 0
                else:
                    value_114 = int(value_114)
                value_115 = int(value_114) & ((1 << 64) - 1)
                if value_115 < 0 or value_115 >= len(value_113.cells):
                    raise PortableFault(1, None)
                value_116 = value_113.cells[value_115]
                value_116 = value_116._value if not value_116._state else value_116.get()
                value_117 = value_116.tag
                value_118 = value_117 != 0
                value_111 = value_118
            value_119 = value_111
            if value_111:
                value_120 = local_t2p_l60_9f8a8b22eb_7
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = 1.0
                if math.isnan(value_122):
                    value_122 = 0
                elif math.isinf(value_122):
                    value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                else:
                    value_122 = int(value_122)
                value_123 = int(value_122) & ((1 << 64) - 1)
                if value_123 < 0 or value_123 >= len(value_121.cells):
                    raise PortableFault(1, None)
                value_124 = value_121.cells[value_123]
                value_124 = value_124._value if not value_124._state else value_124.get()
                value_125 = value_124.tag
                value_126 = value_125 != 1
                value_119 = value_126
            if value_119:
                value_127 = local_t2p_l60_9f8a8b22eb_7
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127._value if not value_127._state else value_127.get()
                value_129 = 1.0
                if math.isnan(value_129):
                    value_129 = 0
                elif math.isinf(value_129):
                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                else:
                    value_129 = int(value_129)
                value_130 = int(value_129) & ((1 << 64) - 1)
                if value_130 < 0 or value_130 >= len(value_128.cells):
                    raise PortableFault(1, None)
                value_131 = value_128.cells[value_130]
                value_131 = value_131._value if not value_131._state else value_131.get()
                value_132 = value_131.tag
                value_133 = value_132 != 7
                if value_133:
                    value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to execute 'requestIdleCallback' on 'Window': The provided value is not of type 'IdleRequestOptions'.", True)
                    return value_134
                else:
                    pass
                value_135 = local_t2p_l60_9f8a8b22eb_7
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135._value if not value_135._state else value_135.get()
                value_137 = 1.0
                if math.isnan(value_137):
                    value_137 = 0
                elif math.isinf(value_137):
                    value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                else:
                    value_137 = int(value_137)
                value_138 = int(value_137) & ((1 << 64) - 1)
                if value_138 < 0 or value_138 >= len(value_136.cells):
                    raise PortableFault(1, None)
                value_139 = value_136.cells[value_138]
                value_139 = value_139._value if not value_139._state else value_139.get()
                value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "timeout", True)
                local_t2p_l64_adcd6ff785_140 = value_140
                value_142 = local_t2p_l64_adcd6ff785_140
                value_143 = value_142.tag
                value_144 = value_143 != 0
                if value_144:
                    value_145 = local_t2p_l64_adcd6ff785_140
                    value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_145, True)
                    local_t2p_l63_db453540ac_103 = value_146
                else:
                    pass
            else:
                pass
            value_147 = local_t2p_l54_0591951947_1
            if value_147 is None:
                raise PortableFault(1, None)
            value_148 = value_147._value if not value_147._state else value_147.get()
            value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
            value_150 = value_149 + 1.0
            local_t2p_l65_f9c133897b_150 = value_150
            value_152 = None
            try:
                value_154 = local_t2p_l54_0591951947_1
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154._value if not value_154._state else value_154.get()
                value_153 = value_155
            except PortableFault as value_156:
                value_152 = value_156
                value_153 = None
            value_157 = local_t2p_l65_f9c133897b_150
            if value_152 is not None:
                raise value_152
            value_153._cell(0).value = value_157
            value_158 = local_t2p_l54_0591951947_1
            if value_158 is None:
                raise PortableFault(1, None)
            value_159 = value_158._value if not value_158._state else value_158.get()
            value_160 = (value_159._fields[7].get() if value_159._addressed & (1 << 7) else value_159._fields[7])
            value_161 = not (value_160)
            if value_161:
                value_162 = local_t2p_l54_0591951947_1
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162._value if not value_162._state else value_162.get()
                value_164 = (value_163._fields[1].get() if value_163._addressed & (1 << 1) else value_163._fields[1])
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164._value if not value_164._state else value_164.get()
                value_166 = local_t2p_l65_f9c133897b_150
                value_167 = local_t2p_l60_9f8a8b22eb_7
                if value_167 is None:
                    raise PortableFault(1, None)
                value_168 = value_167._value if not value_167._state else value_167.get()
                value_169 = 0.0
                if math.isnan(value_169):
                    value_169 = 0
                elif math.isinf(value_169):
                    value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                else:
                    value_169 = int(value_169)
                value_170 = int(value_169) & ((1 << 64) - 1)
                if value_170 < 0 or value_170 >= len(value_168.cells):
                    raise PortableFault(1, None)
                value_171 = value_168.cells[value_170]
                value_171 = value_171._value if not value_171._state else value_171.get()
                value_172 = local_t2p_l63_db453540ac_103
                value_173 = value_172 == 0.0
                if value_173:
                    value_175 = -(1.0)
                    value_174 = value_175
                else:
                    value_176 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                    value_177 = local_t2p_l63_db453540ac_103
                    value_178 = value_176 + value_177
                    value_174 = value_178
                value_179 = Type_t2p_rt_browser_document_tasks_ts_IdleReq_2df845c45b(value_166, value_174, value_171)
                local_t2p_l66_5e235f308e_179 = _Cell(value_179)
                value_181 = local_t2p_l66_5e235f308e_179
                value_182 = value_181
                value_183 = value_165.capacity
                try:
                    value_165.cells.append(_Cell(value_182))
                    value_184 = len(value_165.cells)
                    value_165.capacity = value_183 if value_184 <= value_183 else max(value_184, max(1, value_183 * 2))
                    if value_165.capacity != value_183:
                        value_165.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            else:
                pass
            value_185 = local_t2p_l65_f9c133897b_150
            value_186 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_185, True)
            return value_186
        else:
            pass
        value_187 = local_t2p_l56_3eec12e389_3
        value_188 = value_187 == "cancelAnimationFrame"
        if value_188:
            value_189 = local_t2p_l60_9f8a8b22eb_7
            if value_189 is None:
                raise PortableFault(1, None)
            value_190 = value_189._value if not value_189._state else value_189.get()
            value_191 = 0.0
            if math.isnan(value_191):
                value_191 = 0
            elif math.isinf(value_191):
                value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
            else:
                value_191 = int(value_191)
            value_192 = int(value_191) & ((1 << 64) - 1)
            if value_192 < 0 or value_192 >= len(value_190.cells):
                raise PortableFault(1, None)
            value_193 = value_190.cells[value_192]
            value_193 = value_193._value if not value_193._state else value_193.get()
            value_194 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_193, True)
            local_t2p_l67_c324e1f797_194 = value_194
            local_t2p_l68_7c1e8a52bd_195 = 0.0
            while True:
                value_197 = local_t2p_l68_7c1e8a52bd_195
                value_198 = local_t2p_l54_0591951947_1
                if value_198 is None:
                    raise PortableFault(1, None)
                value_199 = value_198._value if not value_198._state else value_198.get()
                value_200 = (value_199._fields[3].get() if value_199._addressed & (1 << 3) else value_199._fields[3])
                if value_200 is None:
                    raise PortableFault(1, None)
                value_201 = value_200._value if not value_200._state else value_200.get()
                value_202 = len(value_201.cells)
                value_203 = int(value_202) & ((1 << 64) - 1)
                value_204 = float(value_203)
                value_205 = value_197 < value_204
                value_206 = value_205
                if not value_206:
                    break
                try:
                    value_207 = local_t2p_l54_0591951947_1
                    if value_207 is None:
                        raise PortableFault(1, None)
                    value_208 = value_207._value if not value_207._state else value_207.get()
                    value_209 = (value_208._fields[3].get() if value_208._addressed & (1 << 3) else value_208._fields[3])
                    if value_209 is None:
                        raise PortableFault(1, None)
                    value_210 = value_209._value if not value_209._state else value_209.get()
                    value_211 = local_t2p_l68_7c1e8a52bd_195
                    value_212 = value_211
                    if math.isnan(value_212):
                        value_212 = 0
                    elif math.isinf(value_212):
                        value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                    else:
                        value_212 = int(value_212)
                    value_213 = int(value_212) & ((1 << 64) - 1)
                    if value_213 < 0 or value_213 >= len(value_210.cells):
                        raise PortableFault(1, None)
                    value_214 = value_210.cells[value_213]
                    value_214 = value_214._value if not value_214._state else value_214.get()
                    if value_214 is None:
                        raise PortableFault(1, None)
                    value_215 = value_214._value if not value_214._state else value_214.get()
                    value_216 = (value_215._fields[0].get() if value_215._addressed & (1 << 0) else value_215._fields[0])
                    value_217 = local_t2p_l67_c324e1f797_194
                    value_218 = value_216 == value_217
                    if value_218:
                        value_219 = None
                        try:
                            value_221 = local_t2p_l54_0591951947_1
                            if value_221 is None:
                                raise PortableFault(1, None)
                            value_222 = value_221._value if not value_221._state else value_221.get()
                            value_223 = (value_222._fields[3].get() if value_222._addressed & (1 << 3) else value_222._fields[3])
                            if value_223 is None:
                                raise PortableFault(1, None)
                            value_224 = value_223._value if not value_223._state else value_223.get()
                            value_225 = local_t2p_l68_7c1e8a52bd_195
                            value_226 = value_225
                            if math.isnan(value_226):
                                value_226 = 0
                            elif math.isinf(value_226):
                                value_226 = ((1 << 64) - 1) if value_226 > 0 else 0
                            else:
                                value_226 = int(value_226)
                            value_227 = int(value_226) & ((1 << 64) - 1)
                            if value_227 < 0 or value_227 >= len(value_224.cells):
                                raise PortableFault(1, None)
                            value_228 = value_224.cells[value_227]
                            value_228 = value_228._value if not value_228._state else value_228.get()
                            if value_228 is None:
                                raise PortableFault(1, None)
                            value_229 = value_228._value if not value_228._state else value_228.get()
                            value_220 = value_229
                        except PortableFault as value_230:
                            value_219 = value_230
                            value_220 = None
                        value_231 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        if value_219 is not None:
                            raise value_219
                        value_220._cell(1).value = value_231
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_232 = local_t2p_l68_7c1e8a52bd_195
                    value_233 = value_232 + 1.0
                    local_t2p_l68_7c1e8a52bd_195 = value_233
                except _Continue:
                    continue
                except _Break:
                    break
            value_234 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_234
        else:
            pass
        value_235 = local_t2p_l60_9f8a8b22eb_7
        if value_235 is None:
            raise PortableFault(1, None)
        value_236 = value_235._value if not value_235._state else value_235.get()
        value_237 = 0.0
        if math.isnan(value_237):
            value_237 = 0
        elif math.isinf(value_237):
            value_237 = ((1 << 64) - 1) if value_237 > 0 else 0
        else:
            value_237 = int(value_237)
        value_238 = int(value_237) & ((1 << 64) - 1)
        if value_238 < 0 or value_238 >= len(value_236.cells):
            raise PortableFault(1, None)
        value_239 = value_236.cells[value_238]
        value_239 = value_239._value if not value_239._state else value_239.get()
        value_240 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_239, True)
        value_241 = not (value_240)
        if value_241:
            value_242 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to execute 'requestAnimationFrame' on 'Window': The callback provided as parameter 1 is not a function.", True)
            return value_242
        else:
            pass
        value_243 = local_t2p_l54_0591951947_1
        if value_243 is None:
            raise PortableFault(1, None)
        value_244 = value_243._value if not value_243._state else value_243.get()
        value_245 = (value_244._fields[2].get() if value_244._addressed & (1 << 2) else value_244._fields[2])
        value_246 = value_245 + 1.0
        local_t2p_l69_b7c6e616fa_246 = value_246
        value_248 = None
        try:
            value_250 = local_t2p_l54_0591951947_1
            if value_250 is None:
                raise PortableFault(1, None)
            value_251 = value_250._value if not value_250._state else value_250.get()
            value_249 = value_251
        except PortableFault as value_252:
            value_248 = value_252
            value_249 = None
        value_253 = local_t2p_l69_b7c6e616fa_246
        if value_248 is not None:
            raise value_248
        value_249._cell(2).value = value_253
        value_254 = local_t2p_l54_0591951947_1
        if value_254 is None:
            raise PortableFault(1, None)
        value_255 = value_254._value if not value_254._state else value_254.get()
        value_256 = (value_255._fields[3].get() if value_255._addressed & (1 << 3) else value_255._fields[3])
        if value_256 is None:
            raise PortableFault(1, None)
        value_257 = value_256._value if not value_256._state else value_256.get()
        value_258 = local_t2p_l69_b7c6e616fa_246
        value_259 = local_t2p_l60_9f8a8b22eb_7
        if value_259 is None:
            raise PortableFault(1, None)
        value_260 = value_259._value if not value_259._state else value_259.get()
        value_261 = 0.0
        if math.isnan(value_261):
            value_261 = 0
        elif math.isinf(value_261):
            value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
        else:
            value_261 = int(value_261)
        value_262 = int(value_261) & ((1 << 64) - 1)
        if value_262 < 0 or value_262 >= len(value_260.cells):
            raise PortableFault(1, None)
        value_263 = value_260.cells[value_262]
        value_263 = value_263._value if not value_263._state else value_263.get()
        value_264 = Type_t2p_rt_browser_document_tasks_ts_FrameRe_c701bfcabd(value_258, value_263)
        local_t2p_l70_df915044d4_264 = _Cell(value_264)
        value_266 = local_t2p_l70_df915044d4_264
        value_267 = value_266
        value_268 = value_257.capacity
        try:
            value_257.cells.append(_Cell(value_267))
            value_269 = len(value_257.cells)
            value_257.capacity = value_268 if value_269 <= value_268 else max(value_269, max(1, value_268 * 2))
            if value_257.capacity != value_268:
                value_257.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_270 = local_t2p_l69_b7c6e616fa_246
        value_271 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_270, True)
        return value_271
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, local_t2p_l73_0c46b7f83c_2, local_t2p_l74_dfd2936577_3, local_t2p_l75_8904cfc5f1_4, local_t2p_l76_7abea40ec6_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f"
    if not _by_value:
        local_t2p_l71_410ee583b3_0 = local_t2p_l71_410ee583b3_0._value if not local_t2p_l71_410ee583b3_0._state else local_t2p_l71_410ee583b3_0.get()
        local_t2p_l72_8a8b358134_1 = local_t2p_l72_8a8b358134_1._value if not local_t2p_l72_8a8b358134_1._state else local_t2p_l72_8a8b358134_1.get()
        local_t2p_l75_8904cfc5f1_4 = local_t2p_l75_8904cfc5f1_4._value if not local_t2p_l75_8904cfc5f1_4._state else local_t2p_l75_8904cfc5f1_4.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_8e325ad04f = True
    try:
        value_7 = local_t2p_l75_8904cfc5f1_4
        value_8 = value_7.tag
        value_9 = value_8 != 0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l75_8904cfc5f1_4
            value_12 = value_11.tag
            value_13 = value_12 != 1
            value_10 = value_13
        value_14 = value_10
        if value_10:
            value_15 = local_t2p_l75_8904cfc5f1_4
            value_16 = local_t2p_l72_8a8b358134_1
            value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_15, value_16, True)
            value_18 = not (value_17)
            value_14 = value_18
        if value_14:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l71_410ee583b3_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[7].get() if value_21._addressed & (1 << 7) else value_21._fields[7])
        value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_22, True)
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
        local_t2p_l78_74f2c69a00_1 = local_t2p_l78_74f2c69a00_1._value if not local_t2p_l78_74f2c69a00_1._state else local_t2p_l78_74f2c69a00_1.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_4909ce7d09 = True
    try:
        value_3 = local_t2p_l77_93acd82ba8_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[7].get() if value_4._addressed & (1 << 7) else value_4._fields[7])
        if value_5:
            value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_6
        else:
            pass
        value_7 = local_t2p_l77_93acd82ba8_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
        value_12 = local_t2p_l78_74f2c69a00_1
        if value_11 is None:
            raise PortableFault(1, None)
        value_13 = value_11.invoke(value_12)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208(state, local_t2p_l79_e582939d8a_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208, unit_84ec445782d0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_35810ac208 = True
    try:
        value_2 = local_t2p_l79_e582939d8a_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4(state, value_8, True)
        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885"
    if not _by_value:
        local_t2p_l80_57d75c6e32_0 = local_t2p_l80_57d75c6e32_0._value if not local_t2p_l80_57d75c6e32_0._state else local_t2p_l80_57d75c6e32_0.get()
        local_t2p_l81_ac80d6242e_1 = local_t2p_l81_ac80d6242e_1._value if not local_t2p_l81_ac80d6242e_1._state else local_t2p_l81_ac80d6242e_1.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885, unit_84ec445782d0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_6eb4295885 = True
    try:
        value_3 = local_t2p_l81_ac80d6242e_1
        value_4 = local_t2p_l80_57d75c6e32_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17(state, value_10, True)
        if value_3 is None:
            raise PortableFault(1, None)
        value_3._value = value_11
        value_3._state = 0
        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e(state, local_t2p_l82_620cd159b2_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e, unit_84ec445782d0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_f5bce5ee2e = True
    try:
        value_2 = local_t2p_l82_620cd159b2_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478(state, value_8, True)
        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
        local_t2p_l85_d19e62c43f_2 = local_t2p_l85_d19e62c43f_2._value if not local_t2p_l85_d19e62c43f_2._state else local_t2p_l85_d19e62c43f_2.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_060d1c0420 = True
    try:
        value_4 = None
        try:
            try:
                value_6 = local_t2p_l85_d19e62c43f_2
                value_7 = local_t2p_l83_8862fa430a_0
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7._value if not value_7._state else value_7.get()
                value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9._value if not value_9._state else value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = local_t2p_l84_b80febd6a6_1
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_12, True)
                value_14 = _Cell(value_13)
                value_15 = _Vector([value_14], 1)
                local_t2p_l86_e42fdd540d_15 = _Cell(value_15)
                value_17 = local_t2p_l86_e42fdd540d_15
                value_18 = value_17
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_6, value_11, value_18, True)
            except _Thrown as value_5:
                if value_5.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l87_b8501ed3b0_19 = _Cell(value_5.value)
                    value_21 = local_t2p_l83_8862fa430a_0
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21._value if not value_21._state else value_21.get()
                    value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23._value if not value_23._state else value_23.get()
                    value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                    value_26 = local_t2p_l87_b8501ed3b0_19._value if not local_t2p_l87_b8501ed3b0_19._state else local_t2p_l87_b8501ed3b0_19.get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_27 = value_25.invoke(value_26)
                else:
                    raise
        except BaseException as value_5:
            value_4 = value_5
        if not isinstance(value_4, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_4):
                    pass
            except BaseException as value_5:
                value_4 = value_5
        if value_4 is not None:
            raise value_4
        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_28)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2, local_t2p_l91_73f9084c56_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e"
    if not _by_value:
        local_t2p_l88_53a4f681e3_0 = local_t2p_l88_53a4f681e3_0._value if not local_t2p_l88_53a4f681e3_0._state else local_t2p_l88_53a4f681e3_0.get()
        local_t2p_l89_8ab40717a2_1 = local_t2p_l89_8ab40717a2_1._value if not local_t2p_l89_8ab40717a2_1._state else local_t2p_l89_8ab40717a2_1.get()
        local_t2p_l90_7eadb0def4_2 = local_t2p_l90_7eadb0def4_2._value if not local_t2p_l90_7eadb0def4_2._state else local_t2p_l90_7eadb0def4_2.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_e09f2d607e = True
    try:
        value_5 = local_t2p_l90_7eadb0def4_2
        value_6 = local_t2p_l89_8ab40717a2_1
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_5, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l88_53a4f681e3_0
        value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_10, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11(state, local_t2p_l92_887e886a3b_0, local_t2p_l93_bae8f70828_1, local_t2p_l94_457d2acd90_2, local_t2p_l95_83189293b8_3, local_t2p_l96_15cb31a92e_4, local_t2p_l97_710aa6b62f_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11"
    if not _by_value:
        local_t2p_l92_887e886a3b_0 = local_t2p_l92_887e886a3b_0._value if not local_t2p_l92_887e886a3b_0._state else local_t2p_l92_887e886a3b_0.get()
        local_t2p_l93_bae8f70828_1 = local_t2p_l93_bae8f70828_1._value if not local_t2p_l93_bae8f70828_1._state else local_t2p_l93_bae8f70828_1.get()
        local_t2p_l94_457d2acd90_2 = local_t2p_l94_457d2acd90_2._value if not local_t2p_l94_457d2acd90_2._state else local_t2p_l94_457d2acd90_2.get()
        local_t2p_l95_83189293b8_3 = local_t2p_l95_83189293b8_3._value if not local_t2p_l95_83189293b8_3._state else local_t2p_l95_83189293b8_3.get()
        local_t2p_l96_15cb31a92e_4 = local_t2p_l96_15cb31a92e_4._value if not local_t2p_l96_15cb31a92e_4._state else local_t2p_l96_15cb31a92e_4.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11, unit_302496467c1c, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_d2817efc11 = True
    try:
        value_7 = local_t2p_l96_15cb31a92e_4
        value_8 = local_t2p_l95_83189293b8_3
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l93_bae8f70828_1
        value_13 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
        value_14 = value_12 - value_13
        local_t2p_l98_fb80d8a83a_14 = value_14
        value_16 = local_t2p_l94_457d2acd90_2
        value_17 = value_16
        if not value_16:
            value_18 = local_t2p_l92_887e886a3b_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
            value_17 = value_20
        value_21 = value_17
        if not value_17:
            value_22 = local_t2p_l98_fb80d8a83a_14
            value_23 = value_22 <= 0.0
            value_21 = value_23
        if value_21:
            value_24 = 0.0
        else:
            value_25 = local_t2p_l98_fb80d8a83a_14
            value_24 = value_25
        value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_24, True)
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6"
    if not _by_value:
        local_t2p_l99_92f082e013_0 = local_t2p_l99_92f082e013_0._value if not local_t2p_l99_92f082e013_0._state else local_t2p_l99_92f082e013_0.get()
        local_t2p_l100_b145b592de_1 = local_t2p_l100_b145b592de_1._value if not local_t2p_l100_b145b592de_1._state else local_t2p_l100_b145b592de_1.get()
        local_t2p_l101_11840e347f_2 = local_t2p_l101_11840e347f_2._value if not local_t2p_l101_11840e347f_2._state else local_t2p_l101_11840e347f_2.get()
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_b3465c98d6 = True
    try:
        value_4 = None
        try:
            try:
                value_6 = local_t2p_l100_b145b592de_1
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_8 = local_t2p_l101_11840e347f_2
                value_9 = _Cell(value_8)
                value_10 = _Vector([value_9], 1)
                local_t2p_l102_cfdbf1cea5_10 = _Cell(value_10)
                value_12 = local_t2p_l102_cfdbf1cea5_10
                value_13 = value_12
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_6, value_7, value_13, True)
            except _Thrown as value_5:
                if value_5.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l103_c6600a5705_14 = _Cell(value_5.value)
                    value_16 = local_t2p_l99_92f082e013_0
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16._value if not value_16._state else value_16.get()
                    value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                    value_21 = local_t2p_l103_c6600a5705_14._value if not local_t2p_l103_c6600a5705_14._state else local_t2p_l103_c6600a5705_14.get()
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_22 = value_20.invoke(value_21)
                else:
                    raise
        except BaseException as value_5:
            value_4 = value_5
        if not isinstance(value_4, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_4):
                    pass
            except BaseException as value_5:
                value_4 = value_5
        if value_4 is not None:
            raise value_4
        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_23)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
