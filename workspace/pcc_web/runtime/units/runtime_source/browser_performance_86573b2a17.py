# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c = False
def fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c, unit_1b146fe98089, unit_302496467c1c, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        local_t2p_l1_135d58562b_4 = value_4
        value_6 = local_t2p_l0_f2d30b3280_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_8, "Performance", True, True)
        local_t2p_l2_2f5406a576_9 = value_9
        value_11 = local_t2p_l2_2f5406a576_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_11, value_12, True)
        value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_13, True)
        local_t2p_l3_4724bf89c3_14 = value_14
        value_16 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
        local_t2p_l4_683efe3e44_16 = value_16
        value_18 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostOriginMilliseco_b9165a510b(state)
        value_19 = local_t2p_l4_683efe3e44_16
        value_20 = value_18 + value_19
        local_t2p_l5_b0cb50bf84_20 = value_20
        value_22 = local_t2p_l0_f2d30b3280_0
        value_23 = local_t2p_l3_4724bf89c3_14
        value_24 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_22, value_23, True)
        value_25 = local_t2p_l3_4724bf89c3_14
        value_26 = value_25.tag
        value_27 = value_26 == 7
        if value_27:
            value_28 = None
            try:
                value_30 = local_t2p_l3_4724bf89c3_14
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_29 = value_32
            except PortableFault as value_33:
                value_28 = value_33
                value_29 = None
            if value_28 is not None:
                raise value_28
            value_29._cell(10).value = True
        else:
            pass
        value_34 = local_t2p_l3_4724bf89c3_14
        value_35 = _Cell(value_34)
        def value_36(capture0):
            def invoke(argument1):
                return fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8(state, capture0, _Cell(argument1))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                value_39 = _Cell(value_38)
                return value_36(value_39)
            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8), (state, capture0,))
        value_40 = value_36(value_35)
        local_t2p_l6_67104717c4_40 = value_40
        value_42 = local_t2p_l2_2f5406a576_9
        value_43 = local_t2p_l4_683efe3e44_16
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l6_67104717c4_40
        value_46 = _Cell(value_45)
        def value_47(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_48 = capture0._value if not capture0._state else capture0.get()
                value_49 = _Cell(value_48)
                value_50 = capture1._value if not capture1._state else capture1.get()
                value_51 = value_50.clone() if value_50 is not None else None
                value_52 = _Cell(value_51)
                return value_47(value_49, value_52)
            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6), (state, capture0, capture1,))
        value_53 = value_47(value_44, value_46)
        value_54 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_42, "Performance.prototype", "now", "value", value_53, True)
        value_55 = local_t2p_l2_2f5406a576_9
        value_56 = local_t2p_l5_b0cb50bf84_20
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l6_67104717c4_40
        value_59 = _Cell(value_58)
        def value_60(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_61 = capture0._value if not capture0._state else capture0.get()
                value_62 = _Cell(value_61)
                value_63 = capture1._value if not capture1._state else capture1.get()
                value_64 = value_63.clone() if value_63 is not None else None
                value_65 = _Cell(value_64)
                return value_60(value_62, value_65)
            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc), (state, capture0, capture1,))
        value_66 = value_60(value_57, value_59)
        value_67 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_55, "Performance.prototype", "timeOrigin", "get", value_66, True)
        value_68 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, "Window.global", True)
        local_t2p_l7_cf2c831fd4_68 = value_68
        value_70 = local_t2p_l1_135d58562b_4
        value_71 = value_70.tag
        value_72 = value_71 == 7
        if value_72:
            local_t2p_l8_73d7c64049_72 = 0.0
            while True:
                value_74 = local_t2p_l8_73d7c64049_72
                value_75 = local_t2p_l7_cf2c831fd4_68
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = len(value_76.cells)
                value_78 = int(value_77) & ((1 << 64) - 1)
                value_79 = float(value_78)
                value_80 = value_74 < value_79
                value_81 = value_80
                if not value_81:
                    break
                try:
                    value_82 = local_t2p_l7_cf2c831fd4_68
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_84 = local_t2p_l8_73d7c64049_72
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
                    value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                    value_90 = value_89 == "performance"
                    if value_90:
                        value_91 = local_t2p_l7_cf2c831fd4_68
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91._value if not value_91._state else value_91.get()
                        value_93 = local_t2p_l8_73d7c64049_72
                        value_94 = value_93
                        if math.isnan(value_94):
                            value_94 = 0
                        elif math.isinf(value_94):
                            value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                        else:
                            value_94 = int(value_94)
                        value_95 = int(value_94) & ((1 << 64) - 1)
                        if value_95 < 0 or value_95 >= len(value_92.cells):
                            raise PortableFault(1, None)
                        value_96 = value_92.cells[value_95]
                        value_96 = value_96._value if not value_96._state else value_96.get()
                        local_t2p_l9_48b1474cb7_96 = value_96
                        local_t2p_l10_bfb1783f2d_97 = 0.0
                        while True:
                            value_99 = local_t2p_l10_bfb1783f2d_97
                            value_100 = local_t2p_l1_135d58562b_4
                            if value_100.tag != 7:
                                raise PortableFault(1, None)
                            value_101 = (value_100._payload[0] if type(value_100._payload) is tuple else value_100._payload[0].get())
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101._value if not value_101._state else value_101.get()
                            value_103 = (value_102._fields[3].get() if value_102._addressed & (1 << 3) else value_102._fields[3])
                            if value_103 is None:
                                raise PortableFault(1, None)
                            value_104 = value_103._value if not value_103._state else value_103.get()
                            value_105 = len(value_104.cells)
                            value_106 = int(value_105) & ((1 << 64) - 1)
                            value_107 = float(value_106)
                            value_108 = value_99 < value_107
                            value_109 = value_108
                            if not value_109:
                                break
                            try:
                                def value_110():
                                    nonlocal local_t2p_l0_f2d30b3280_0, local_t2p_l10_bfb1783f2d_97, local_t2p_l4_683efe3e44_16, local_t2p_l5_b0cb50bf84_20, local_t2p_l8_73d7c64049_72
                                    value_111 = local_t2p_l1_135d58562b_4
                                    if value_111.tag != 7:
                                        raise PortableFault(1, None)
                                    value_112 = (value_111._payload[0] if type(value_111._payload) is tuple else value_111._payload[0].get())
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112._value if not value_112._state else value_112.get()
                                    value_114 = (value_113._fields[3].get() if value_113._addressed & (1 << 3) else value_113._fields[3])
                                    if value_114 is None:
                                        raise PortableFault(1, None)
                                    value_115 = value_114._value if not value_114._state else value_114.get()
                                    value_116 = local_t2p_l10_bfb1783f2d_97
                                    value_117 = value_116
                                    if math.isnan(value_117):
                                        value_117 = 0
                                    elif math.isinf(value_117):
                                        value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                                    else:
                                        value_117 = int(value_117)
                                    value_118 = int(value_117) & ((1 << 64) - 1)
                                    if value_118 < 0 or value_118 >= len(value_115.cells):
                                        raise PortableFault(1, None)
                                    value_119 = value_115.cells[value_118]
                                    value_119 = value_119._value if not value_119._state else value_119.get()
                                    local_t2p_l11_3de17e38ad_119 = value_119
                                    value_121 = local_t2p_l11_3de17e38ad_119
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121._value if not value_121._state else value_121.get()
                                    value_123 = (value_122._fields[0].get() if value_122._addressed & (1 << 0) else value_122._fields[0])
                                    value_124 = value_123.tag
                                    value_125 = value_124 == 4
                                    value_126 = value_125
                                    if value_125:
                                        value_127 = local_t2p_l11_3de17e38ad_119
                                        if value_127 is None:
                                            raise PortableFault(1, None)
                                        value_128 = value_127._value if not value_127._state else value_127.get()
                                        value_129 = (value_128._fields[0].get() if value_128._addressed & (1 << 0) else value_128._fields[0])
                                        if value_129.tag != 4:
                                            raise PortableFault(1, None)
                                        value_130 = (value_129._payload[0] if type(value_129._payload) is tuple else value_129._payload[0].get())
                                        value_131 = value_130 == "performance"
                                        value_126 = value_131
                                    if value_126:
                                        value_132 = local_t2p_l1_135d58562b_4
                                        value_133 = _Cell(value_132)
                                        def value_134(capture0):
                                            def invoke(argument1):
                                                return fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba(state, capture0, _Cell(argument1))
                                            def clone():
                                                value_135 = capture0._value if not capture0._state else capture0.get()
                                                value_136 = _storage._copy_e18b50ad06c684(value_135, True)
                                                value_137 = _Cell(value_136)
                                                return value_134(value_137)
                                            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba), (state, capture0,))
                                        value_138 = value_134(value_133)
                                        local_t2p_l12_ce5cecb714_138 = value_138
                                        value_140 = None
                                        try:
                                            value_142 = local_t2p_l11_3de17e38ad_119
                                            if value_142 is None:
                                                raise PortableFault(1, None)
                                            value_143 = value_142._value if not value_142._state else value_142.get()
                                            value_141 = value_143
                                        except PortableFault as value_144:
                                            value_140 = value_144
                                            value_141 = None
                                        value_145 = local_t2p_l9_48b1474cb7_96
                                        if value_145 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_145._value if not value_145._state else value_145.get()
                                        value_147 = (value_146._fields[8].get() if value_146._addressed & (1 << 8) else value_146._fields[8])
                                        value_148 = local_t2p_l9_48b1474cb7_96
                                        if value_148 is None:
                                            raise PortableFault(1, None)
                                        value_149 = value_148._value if not value_148._state else value_148.get()
                                        value_150 = (value_149._fields[9].get() if value_149._addressed & (1 << 9) else value_149._fields[9])
                                        value_151 = local_t2p_l9_48b1474cb7_96
                                        if value_151 is None:
                                            raise PortableFault(1, None)
                                        value_152 = value_151._value if not value_151._state else value_151.get()
                                        value_153 = (value_152._fields[10].get() if value_152._addressed & (1 << 10) else value_152._fields[10])
                                        value_154 = local_t2p_l3_4724bf89c3_14
                                        value_155 = _Cell(value_154)
                                        value_156 = local_t2p_l12_ce5cecb714_138
                                        value_157 = _Cell(value_156)
                                        def value_158(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_159 = capture0._value if not capture0._state else capture0.get()
                                                value_160 = _storage._copy_e18b50ad06c684(value_159, True)
                                                value_161 = _Cell(value_160)
                                                value_162 = capture1._value if not capture1._state else capture1.get()
                                                value_163 = value_162.clone() if value_162 is not None else None
                                                value_164 = _Cell(value_163)
                                                return value_158(value_161, value_164)
                                            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c), (state, capture0, capture1,))
                                        value_165 = value_158(value_155, value_157)
                                        value_166 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_147, value_150, value_153, False, True, value_165, True)
                                        if value_140 is not None:
                                            raise value_140
                                        value_141._cell(2).value = value_166
                                        value_167 = local_t2p_l9_48b1474cb7_96
                                        if value_167 is None:
                                            raise PortableFault(1, None)
                                        value_168 = value_167._value if not value_167._state else value_167.get()
                                        value_169 = (value_168._fields[13].get() if value_168._addressed & (1 << 13) else value_168._fields[13])
                                        value_170 = value_169 != ""
                                        if value_170:
                                            value_171 = None
                                            try:
                                                value_173 = local_t2p_l11_3de17e38ad_119
                                                if value_173 is None:
                                                    raise PortableFault(1, None)
                                                value_174 = value_173._value if not value_173._state else value_173.get()
                                                value_172 = value_174
                                            except PortableFault as value_175:
                                                value_171 = value_175
                                                value_172 = None
                                            value_176 = local_t2p_l9_48b1474cb7_96
                                            if value_176 is None:
                                                raise PortableFault(1, None)
                                            value_177 = value_176._value if not value_176._state else value_176.get()
                                            value_178 = (value_177._fields[11].get() if value_177._addressed & (1 << 11) else value_177._fields[11])
                                            value_179 = local_t2p_l9_48b1474cb7_96
                                            if value_179 is None:
                                                raise PortableFault(1, None)
                                            value_180 = value_179._value if not value_179._state else value_179.get()
                                            value_181 = (value_180._fields[12].get() if value_180._addressed & (1 << 12) else value_180._fields[12])
                                            value_182 = local_t2p_l9_48b1474cb7_96
                                            if value_182 is None:
                                                raise PortableFault(1, None)
                                            value_183 = value_182._value if not value_182._state else value_182.get()
                                            value_184 = (value_183._fields[13].get() if value_183._addressed & (1 << 13) else value_183._fields[13])
                                            value_185 = local_t2p_l1_135d58562b_4
                                            value_186 = _Cell(value_185)
                                            value_187 = local_t2p_l9_48b1474cb7_96
                                            value_188 = _Cell(value_187)
                                            value_189 = local_t2p_l12_ce5cecb714_138
                                            value_190 = _Cell(value_189)
                                            def value_191(capture0, capture1, capture2):
                                                def invoke(argument3, argument4, argument5, argument6):
                                                    return fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                def clone():
                                                    value_192 = capture0._value if not capture0._state else capture0.get()
                                                    value_193 = _storage._copy_e18b50ad06c684(value_192, True)
                                                    value_194 = _Cell(value_193)
                                                    value_195 = capture1._value if not capture1._state else capture1.get()
                                                    value_196 = _Cell(value_195)
                                                    value_197 = capture2._value if not capture2._state else capture2.get()
                                                    value_198 = value_197.clone() if value_197 is not None else None
                                                    value_199 = _Cell(value_198)
                                                    return value_191(value_194, value_196, value_199)
                                                return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531), (state, capture0, capture1, capture2,))
                                            value_200 = value_191(value_186, value_188, value_190)
                                            value_201 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_178, value_181, value_184, False, True, value_200, True)
                                            if value_171 is not None:
                                                raise value_171
                                            value_172._cell(3).value = value_201
                                        else:
                                            pass
                                        value_202 = None
                                        try:
                                            value_204 = local_t2p_l11_3de17e38ad_119
                                            if value_204 is None:
                                                raise PortableFault(1, None)
                                            value_205 = value_204._value if not value_204._state else value_204.get()
                                            value_203 = value_205
                                        except PortableFault as value_206:
                                            value_202 = value_206
                                            value_203 = None
                                        if value_202 is not None:
                                            raise value_202
                                        value_203._cell(8).value = ""
                                        value_207 = local_t2p_l3_4724bf89c3_14
                                        raise _Return(value_207)
                                    else:
                                        pass
                                value_110()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_208():
                                    nonlocal local_t2p_l0_f2d30b3280_0, local_t2p_l10_bfb1783f2d_97, local_t2p_l4_683efe3e44_16, local_t2p_l5_b0cb50bf84_20, local_t2p_l8_73d7c64049_72
                                    value_209 = local_t2p_l10_bfb1783f2d_97
                                    value_210 = value_209 + 1.0
                                    local_t2p_l10_bfb1783f2d_97 = value_210
                                value_208()
                            except _Continue:
                                continue
                            except _Break:
                                break
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_211 = local_t2p_l8_73d7c64049_72
                    value_212 = value_211 + 1.0
                    local_t2p_l8_73d7c64049_72 = value_212
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original browser performance descriptor missing", True)
        return value_213
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8 = False
def fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8 = True
    try:
        value_3 = local_t2p_l14_1e0578a88a_1
        value_4 = local_t2p_l13_7c5e0b83ce_0
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_3, value_4, True)
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6 = False
def fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
        local_t2p_l17_abcbcd630c_2 = local_t2p_l17_abcbcd630c_2._value if not local_t2p_l17_abcbcd630c_2._state else local_t2p_l17_abcbcd630c_2.get()
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6, unit_302496467c1c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6 = True
    try:
        value_5 = local_t2p_l16_0ee134e0ea_1
        value_6 = local_t2p_l17_abcbcd630c_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        value_8 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
        value_9 = local_t2p_l15_c11a0aeb31_0
        value_10 = value_8 - value_9
        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_10, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc = False
def fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc"
    if not _by_value:
        local_t2p_l19_4c1a73dcb3_0 = local_t2p_l19_4c1a73dcb3_0._value if not local_t2p_l19_4c1a73dcb3_0._state else local_t2p_l19_4c1a73dcb3_0.get()
        local_t2p_l20_414de710bd_1 = local_t2p_l20_414de710bd_1._value if not local_t2p_l20_414de710bd_1._state else local_t2p_l20_414de710bd_1.get()
        local_t2p_l21_5df930dc86_2 = local_t2p_l21_5df930dc86_2._value if not local_t2p_l21_5df930dc86_2._state else local_t2p_l21_5df930dc86_2.get()
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc = True
    try:
        value_5 = local_t2p_l20_414de710bd_1
        value_6 = local_t2p_l21_5df930dc86_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_7 = value_5.invoke(value_6)
        value_8 = local_t2p_l19_4c1a73dcb3_0
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba = False
def fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba = True
    try:
        value_3 = local_t2p_l24_80c640f929_1
        value_4 = value_3.tag
        value_5 = value_4 != 0
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l24_80c640f929_1
            value_8 = value_7.tag
            value_9 = value_8 != 1
            value_6 = value_9
        value_10 = value_6
        if value_6:
            value_11 = local_t2p_l24_80c640f929_1
            value_12 = local_t2p_l23_70c7383ef8_0
            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_11, value_12, True)
            value_14 = not (value_13)
            value_10 = value_14
        if value_10:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, local_t2p_l30_f4b3324412_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
        local_t2p_l29_4c5d1997b2_4 = local_t2p_l29_4c5d1997b2_4._value if not local_t2p_l29_4c5d1997b2_4._state else local_t2p_l29_4c5d1997b2_4.get()
    try:
        value_7 = local_t2p_l26_3953cfda15_1
        value_8 = local_t2p_l29_4c5d1997b2_4
        if value_7 is None:
            raise PortableFault(1, None)
        value_9 = value_7.invoke(value_8)
        value_10 = local_t2p_l25_e68f9c066f_0
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531 = False
def fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, local_t2p_l36_817f2a98e4_5, local_t2p_l37_91a9f6584d_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
        local_t2p_l33_2273933e52_2 = local_t2p_l33_2273933e52_2._value if not local_t2p_l33_2273933e52_2._state else local_t2p_l33_2273933e52_2.get()
        local_t2p_l36_817f2a98e4_5 = local_t2p_l36_817f2a98e4_5._value if not local_t2p_l36_817f2a98e4_5._state else local_t2p_l36_817f2a98e4_5.get()
        local_t2p_l37_91a9f6584d_6 = local_t2p_l37_91a9f6584d_6._value if not local_t2p_l37_91a9f6584d_6._state else local_t2p_l37_91a9f6584d_6.get()
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531 = True
    try:
        value_8 = local_t2p_l33_2273933e52_2
        value_9 = local_t2p_l36_817f2a98e4_5
        if value_8 is None:
            raise PortableFault(1, None)
        value_10 = value_8.invoke(value_9)
        value_11 = local_t2p_l31_c45a39a612_0
        value_12 = value_11.tag
        value_13 = value_12 == 7
        if value_13:
            value_14 = local_t2p_l31_c45a39a612_0
            if value_14.tag != 7:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "performance", True)
            value_17 = local_t2p_l37_91a9f6584d_6
            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
            value_19 = local_t2p_l32_adacdc6612_1
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
            value_22 = local_t2p_l32_adacdc6612_1
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[4].get() if value_23._addressed & (1 << 4) else value_23._fields[4])
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_15, value_16, value_18, value_21, True, value_24, True)
        else:
            pass
        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
