# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_c41202ad48 = False
def fn_t2p_rt_browser_navigator_ts_jsBrowserNav_c41202ad48(state, local_t2p_l6022_3c17caae3e_0):
    "Generated function: fn_t2p_rt_browser_navigator_ts_jsBrowserNav_c41202ad48"
    global _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_c41202ad48, unit_1b146fe98089, unit_232313f05355, unit_557cc4ea44b0, unit_73e301235121, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_e5097580a892, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_c41202ad48:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_c41202ad48 = True
    with state._heap.frame(state, (local_t2p_l6022_3c17caae3e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6022_3c17caae3e_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("Navigator")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_5, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l6023_4d53262a2f_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l6023_4d53262a2f_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_12, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l6024_2c5261851f_17 = _roots.bind(_Cell(value_17))
            try:
                value_19 = local_t2p_l6022_3c17caae3e_0.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                local_t2p_l6025_cda4f357e6_22 = _roots.bind(_Cell(value_22))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_24 = local_t2p_l6024_2c5261851f_17.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                value_26 = value_25 == 6
                if value_26:
                    try:
                        value_27 = None
                        try:
                            value_29 = local_t2p_l6024_2c5261851f_17.get()
                            if value_29.tag != 6:
                                raise PortableFault(1, None)
                            value_30 = value_29._read(0)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_28 = value_31
                        except PortableFault as value_32:
                            value_27 = value_32
                            value_28 = None
                        if value_27 is not None:
                            raise value_27
                        value_28._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_33 = local_t2p_l6022_3c17caae3e_0.get()
                _roots.operands[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _roots.operands[-1].append(value_34)
                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("Scheduling")
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(True)
                _roots.operands[-1].append(value_38)
                value_39 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_36, value_37, value_38)
                _roots.operands[-1].append(value_39)
                local_t2p_l6026_3ed998871c_39 = _roots.bind(_Cell(value_39))
            with _roots.heap.statement_context:
                value_41 = local_t2p_l6026_3ed998871c_39.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_43, value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_47)
                _roots.operands[-1].append(value_48)
                local_t2p_l6027_215d7b55d4_48 = _roots.bind(_Cell(value_48))
            with _roots.heap.statement_context:
                value_50 = local_t2p_l6027_215d7b55d4_48.get()
                _roots.operands[-1].append(value_50)
                value_51 = _storage._read_tag_37f69ecb266d05(value_50, _roots.operands[-1])
                value_52 = value_51 == 6
                if value_52:
                    try:
                        value_53 = None
                        try:
                            value_55 = local_t2p_l6027_215d7b55d4_48.get()
                            if value_55.tag != 6:
                                raise PortableFault(1, None)
                            value_56 = value_55._read(0)
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            value_54 = value_57
                        except PortableFault as value_58:
                            value_53 = value_58
                            value_54 = None
                        if value_53 is not None:
                            raise value_53
                        value_54._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_59 = local_t2p_l6023_4d53262a2f_8.get()
                _roots.operands[-1].append(value_59)
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell("Navigator.prototype")
                _roots.operands[-1].append(value_62)
                value_63 = _Cell("scheduling")
                _roots.operands[-1].append(value_63)
                value_64 = _Cell("get")
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l6024_2c5261851f_17.get()
                _roots.operands[-1].append(value_65)
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l6027_215d7b55d4_48.get()
                _roots.operands[-1].append(value_68)
                value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                def value_71(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_eb79441aec(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_72 = capture0.get()
                        value_73 = _storage._copy_37f69ecb266d05(value_72, True)
                        value_74 = _Cell(value_73)
                        value_75 = capture1.get()
                        value_76 = _storage._copy_37f69ecb266d05(value_75, True)
                        value_77 = _Cell(value_76)
                        return value_71(value_74, value_77)
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_eb79441aec, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_eb79441aec), (state, capture0, capture1,))
                value_78 = _roots.keep(value_71(value_67, value_70))
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_61, value_62, value_63, value_64, value_79)
                _roots.operands[-1].append(value_80)
            with _roots.heap.statement_context:
                value_81 = local_t2p_l6026_3ed998871c_39.get()
                _roots.operands[-1].append(value_81)
                value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = _Cell("Scheduling.prototype")
                _roots.operands[-1].append(value_84)
                value_85 = _Cell("isInputPending")
                _roots.operands[-1].append(value_85)
                value_86 = _Cell("value")
                _roots.operands[-1].append(value_86)
                value_87 = local_t2p_l6027_215d7b55d4_48.get()
                _roots.operands[-1].append(value_87)
                value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                def value_90(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_e47807991a(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_91 = capture0.get()
                        value_92 = _storage._copy_37f69ecb266d05(value_91, True)
                        value_93 = _Cell(value_92)
                        return value_90(value_93)
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_e47807991a, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_e47807991a), (state, capture0,))
                value_94 = _roots.keep(value_90(value_89))
                value_95 = _Cell(value_94)
                _roots.operands[-1].append(value_95)
                value_96 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_83, value_84, value_85, value_86, value_95)
                _roots.operands[-1].append(value_96)
            with _roots.heap.statement_context:
                value_97 = local_t2p_l6023_4d53262a2f_8.get()
                _roots.operands[-1].append(value_97)
                value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = _Cell("Navigator.prototype")
                _roots.operands[-1].append(value_100)
                value_101 = _Cell("userAgent")
                _roots.operands[-1].append(value_101)
                value_102 = _Cell("get")
                _roots.operands[-1].append(value_102)
                value_103 = local_t2p_l6024_2c5261851f_17.get()
                _roots.operands[-1].append(value_103)
                value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                def value_106(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_36ec5563b4(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_107 = capture0.get()
                        value_108 = _storage._copy_37f69ecb266d05(value_107, True)
                        value_109 = _Cell(value_108)
                        return value_106(value_109)
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_36ec5563b4, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_36ec5563b4), (state, capture0,))
                value_110 = _roots.keep(value_106(value_105))
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_99, value_100, value_101, value_102, value_111)
                _roots.operands[-1].append(value_112)
            with _roots.heap.statement_context:
                value_113 = _Cell("Window.global")
                _roots.operands[-1].append(value_113)
                value_114 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_113)
                _roots.operands[-1].append(value_114)
                local_t2p_l6028_e91cc4b31b_114 = _roots.bind(_Cell(value_114))
            with _roots.heap.statement_context:
                value_116 = local_t2p_l6025_cda4f357e6_22.get()
                _roots.operands[-1].append(value_116)
                value_117 = _storage._read_tag_37f69ecb266d05(value_116, _roots.operands[-1])
                value_118 = value_117 == 6
                if value_118:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l6029_0ad33225ae_118 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_120 = local_t2p_l6029_0ad33225ae_118
                                    value_121 = local_t2p_l6028_e91cc4b31b_114.get()
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    value_123 = len(value_122.cells)
                                    value_124 = int(value_123) & ((1 << 64) - 1)
                                    value_125 = float(value_124)
                                    value_126 = value_120 < value_125
                                    value_127 = value_126
                                finally:
                                    _roots.heap.poll()
                                if not value_127:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_128 = local_t2p_l6028_e91cc4b31b_114.get()
                                        _roots.operands[-1].append(value_128)
                                        if value_128 is None:
                                            raise PortableFault(1, None)
                                        value_129 = value_128.get()
                                        _roots.operands[-1].append(value_129)
                                        value_130 = local_t2p_l6029_0ad33225ae_118
                                        value_131 = _roots.keep(value_130)
                                        if math.isnan(value_131):
                                            value_131 = 0
                                        elif math.isinf(value_131):
                                            value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                                        else:
                                            value_131 = int(value_131)
                                        value_132 = int(value_131) & ((1 << 64) - 1)
                                        if value_132 < 0 or value_132 >= len(value_129.cells):
                                            raise PortableFault(1, None)
                                        value_133 = value_129.cells[value_132].get()
                                        _roots.operands[-1].append(value_133)
                                        if value_133 is None:
                                            raise PortableFault(1, None)
                                        value_134 = value_133.get()
                                        _roots.operands[-1].append(value_134)
                                        value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                                        value_136 = value_135 == "navigator"
                                        if value_136:
                                            def value_137():
                                                nonlocal local_t2p_l6029_0ad33225ae_118
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_138 = local_t2p_l6028_e91cc4b31b_114.get()
                                                        if value_138 is None:
                                                            raise PortableFault(1, None)
                                                        value_139 = value_138.get()
                                                        value_140 = local_t2p_l6029_0ad33225ae_118
                                                        value_141 = value_140
                                                        if math.isnan(value_141):
                                                            value_141 = 0
                                                        elif math.isinf(value_141):
                                                            value_141 = ((1 << 64) - 1) if value_141 > 0 else 0
                                                        else:
                                                            value_141 = int(value_141)
                                                        value_142 = int(value_141) & ((1 << 64) - 1)
                                                        if value_142 < 0 or value_142 >= len(value_139.cells):
                                                            raise PortableFault(1, None)
                                                        value_143 = value_139.cells[value_142].get()
                                                        local_t2p_l6030_af92ac0fac_143 = _roots.bind(_Cell(value_143))
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l6031_f937c749e4_144 = 0.0
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_146 = local_t2p_l6031_f937c749e4_144
                                                                    value_147 = local_t2p_l6025_cda4f357e6_22.get()
                                                                    if value_147.tag != 6:
                                                                        raise PortableFault(1, None)
                                                                    value_148 = value_147._read(0)
                                                                    if value_148 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_149 = value_148.get()
                                                                    value_150 = (value_149._fields[3].get() if value_149._addressed & (1 << 3) else value_149._fields[3])
                                                                    if value_150 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_151 = value_150.get()
                                                                    value_152 = len(value_151.cells)
                                                                    value_153 = int(value_152) & ((1 << 64) - 1)
                                                                    value_154 = float(value_153)
                                                                    value_155 = value_146 < value_154
                                                                    value_156 = value_155
                                                                finally:
                                                                    _roots.heap.poll()
                                                                if not value_156:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_157 = local_t2p_l6025_cda4f357e6_22.get()
                                                                            if value_157.tag != 6:
                                                                                raise PortableFault(1, None)
                                                                            value_158 = value_157._read(0)
                                                                            if value_158 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_159 = value_158.get()
                                                                            value_160 = (value_159._fields[3].get() if value_159._addressed & (1 << 3) else value_159._fields[3])
                                                                            if value_160 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_161 = value_160.get()
                                                                            value_162 = local_t2p_l6031_f937c749e4_144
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
                                                                            value_165 = value_161.cells[value_164].get()
                                                                            local_t2p_l6032_392143a743_165 = _roots.bind(_Cell(value_165))
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        with _roots.heap.statement_context:
                                                                            value_167 = local_t2p_l6032_392143a743_165.get()
                                                                            _roots.operands[-1].append(value_167)
                                                                            if value_167 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_168 = value_167.get()
                                                                            _roots.operands[-1].append(value_168)
                                                                            value_169 = (value_168._fields[0].get() if value_168._addressed & (1 << 0) else value_168._fields[0])
                                                                            _roots.operands[-1].append(value_169)
                                                                            value_170 = _storage._read_tag_37f69ecb266d05(value_169, _roots.operands[-1])
                                                                            value_171 = value_170 == 4
                                                                            value_172 = value_171
                                                                            if value_171:
                                                                                value_173 = local_t2p_l6032_392143a743_165.get()
                                                                                _roots.operands[-1].append(value_173)
                                                                                if value_173 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_174 = value_173.get()
                                                                                _roots.operands[-1].append(value_174)
                                                                                value_175 = (value_174._fields[0].get() if value_174._addressed & (1 << 0) else value_174._fields[0])
                                                                                _roots.operands[-1].append(value_175)
                                                                                if value_175.tag != 4:
                                                                                    raise PortableFault(1, None)
                                                                                value_176 = value_175._read(0)
                                                                                value_177 = value_176 == "navigator"
                                                                                value_172 = value_177
                                                                            if value_172:
                                                                                with _roots.heap.statement_context:
                                                                                    value_178 = _roots.keep(None)
                                                                                    try:
                                                                                        value_180 = local_t2p_l6032_392143a743_165.get()
                                                                                        _roots.operands[-1].append(value_180)
                                                                                        if value_180 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_181 = value_180.get()
                                                                                        _roots.operands[-1].append(value_181)
                                                                                        value_179 = value_181
                                                                                    except PortableFault as value_182:
                                                                                        value_178 = value_182
                                                                                        value_179 = None
                                                                                    value_183 = local_t2p_l6030_af92ac0fac_143.get()
                                                                                    _roots.operands[-1].append(value_183)
                                                                                    if value_183 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_184 = value_183.get()
                                                                                    _roots.operands[-1].append(value_184)
                                                                                    value_185 = (value_184._fields[8].get() if value_184._addressed & (1 << 8) else value_184._fields[8])
                                                                                    value_186 = _Cell(value_185)
                                                                                    _roots.operands[-1].append(value_186)
                                                                                    value_187 = local_t2p_l6030_af92ac0fac_143.get()
                                                                                    _roots.operands[-1].append(value_187)
                                                                                    if value_187 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_188 = value_187.get()
                                                                                    _roots.operands[-1].append(value_188)
                                                                                    value_189 = (value_188._fields[9].get() if value_188._addressed & (1 << 9) else value_188._fields[9])
                                                                                    value_190 = _Cell(value_189)
                                                                                    _roots.operands[-1].append(value_190)
                                                                                    value_191 = local_t2p_l6030_af92ac0fac_143.get()
                                                                                    _roots.operands[-1].append(value_191)
                                                                                    if value_191 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_192 = value_191.get()
                                                                                    _roots.operands[-1].append(value_192)
                                                                                    value_193 = (value_192._fields[10].get() if value_192._addressed & (1 << 10) else value_192._fields[10])
                                                                                    value_194 = _Cell(value_193)
                                                                                    _roots.operands[-1].append(value_194)
                                                                                    value_195 = _Cell(False)
                                                                                    _roots.operands[-1].append(value_195)
                                                                                    value_196 = _Cell(True)
                                                                                    _roots.operands[-1].append(value_196)
                                                                                    value_197 = local_t2p_l6024_2c5261851f_17.get()
                                                                                    _roots.operands[-1].append(value_197)
                                                                                    value_198 = _storage._copy_37f69ecb266d05(value_197, False)
                                                                                    _roots.operands[-1].append(value_198)
                                                                                    value_199 = _Cell(value_198)
                                                                                    _roots.operands[-1].append(value_199)
                                                                                    value_200 = local_t2p_l6025_cda4f357e6_22.get()
                                                                                    _roots.operands[-1].append(value_200)
                                                                                    value_201 = _storage._copy_37f69ecb266d05(value_200, False)
                                                                                    _roots.operands[-1].append(value_201)
                                                                                    value_202 = _Cell(value_201)
                                                                                    _roots.operands[-1].append(value_202)
                                                                                    def value_203(capture0, capture1):
                                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                                            return fn_t2p_rt_browser_navigator_ts_t2p_static_f_b4f3cf23f2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                        def clone():
                                                                                            value_204 = capture0.get()
                                                                                            value_205 = _storage._copy_37f69ecb266d05(value_204, True)
                                                                                            value_206 = _Cell(value_205)
                                                                                            value_207 = capture1.get()
                                                                                            value_208 = _storage._copy_37f69ecb266d05(value_207, True)
                                                                                            value_209 = _Cell(value_208)
                                                                                            return value_203(value_206, value_209)
                                                                                        return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b4f3cf23f2, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b4f3cf23f2), (state, capture0, capture1,))
                                                                                    value_210 = _roots.keep(value_203(value_199, value_202))
                                                                                    value_211 = _Cell(value_210)
                                                                                    _roots.operands[-1].append(value_211)
                                                                                    value_212 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_186, value_190, value_194, value_195, value_196, value_211)
                                                                                    _roots.operands[-1].append(value_212)
                                                                                    if value_178 is not None:
                                                                                        raise value_178
                                                                                    value_179._cell(2).value = _storage._store_37f69ecb266d05(value_179._cell(2).value, value_212)
                                                                                try:
                                                                                    value_213 = None
                                                                                    try:
                                                                                        value_215 = local_t2p_l6032_392143a743_165.get()
                                                                                        if value_215 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_216 = value_215.get()
                                                                                        value_214 = value_216
                                                                                    except PortableFault as value_217:
                                                                                        value_213 = value_217
                                                                                        value_214 = None
                                                                                    if value_213 is not None:
                                                                                        raise value_213
                                                                                    value_214._cell(8).value = ""
                                                                                finally:
                                                                                    _roots.heap.poll()
                                                                                with _roots.heap.statement_context:
                                                                                    value_218 = local_t2p_l6024_2c5261851f_17.get()
                                                                                    _roots.operands[-1].append(value_218)
                                                                                    value_219 = _storage._copy_37f69ecb266d05(value_218, False)
                                                                                    _roots.operands[-1].append(value_219)
                                                                                    raise _Return(value_219)
                                                                            else:
                                                                                pass
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_220 = local_t2p_l6031_f937c749e4_144
                                                                        value_221 = value_220 + 1.0
                                                                        local_t2p_l6031_f937c749e4_144 = value_221
                                                                    finally:
                                                                        _roots.heap.poll()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                            value_137()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_222 = local_t2p_l6029_0ad33225ae_118
                                        value_223 = value_222 + 1.0
                                        local_t2p_l6029_0ad33225ae_118 = value_223
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_224 = _Cell("t2p: original browser navigator descriptor missing")
                _roots.operands[-1].append(value_224)
                value_225 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_224)
                _roots.operands[-1].append(value_225)
                _roots.operands[0].append(value_225)
                return value_225
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_eb79441aec = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_eb79441aec(state, local_t2p_l6033_d3d4feccfe_0, local_t2p_l6034_8a60659975_1, local_t2p_l6035_2f5a8918e3_2, local_t2p_l6036_fe3e1793cf_3):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_eb79441aec"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_eb79441aec, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_eb79441aec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_eb79441aec = True
    with state._heap.frame(state, (local_t2p_l6033_d3d4feccfe_0, local_t2p_l6034_8a60659975_1, local_t2p_l6035_2f5a8918e3_2, local_t2p_l6036_fe3e1793cf_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6035_2f5a8918e3_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l6033_d3d4feccfe_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_7, value_10)
                value_12 = _roots.keep(not (value_11))
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            try:
                value_15 = local_t2p_l6034_8a60659975_1.get()
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[0].append(value_16)
                return value_16
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_e47807991a = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_e47807991a(state, local_t2p_l6037_31f25d20f3_0, local_t2p_l6038_b1aa795170_1, local_t2p_l6039_2b0d17b5c0_2):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_e47807991a"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_e47807991a, unit_232313f05355, unit_73e301235121, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_e47807991a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_e47807991a = True
    with state._heap.frame(state, (local_t2p_l6037_31f25d20f3_0, local_t2p_l6038_b1aa795170_1, local_t2p_l6039_2b0d17b5c0_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6038_b1aa795170_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6037_31f25d20f3_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_6, value_9)
                value_11 = _roots.keep(not (value_10))
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_12)
                        _roots.operands[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = _Cell("t2p: browser pending-input query needs its native input owner")
                _roots.operands[-1].append(value_14)
                value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_36ec5563b4 = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_36ec5563b4(state, local_t2p_l6040_5b1d069aed_0, local_t2p_l6041_7e7b364420_1, local_t2p_l6042_eb916d41a5_2):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_36ec5563b4"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_36ec5563b4, unit_232313f05355, unit_3e8550d7330a, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_36ec5563b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_36ec5563b4 = True
    with state._heap.frame(state, (local_t2p_l6040_5b1d069aed_0, local_t2p_l6041_7e7b364420_1, local_t2p_l6042_eb916d41a5_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6041_7e7b364420_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6040_5b1d069aed_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_6, value_9)
                value_11 = _roots.keep(not (value_10))
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_12)
                        _roots.operands[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_e769d04ca6(state)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b4f3cf23f2 = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_b4f3cf23f2(state, local_t2p_l6043_f9f05d9176_0, local_t2p_l6044_1503857eee_1, local_t2p_l6045_a1665afebd_2, local_t2p_l6046_04b42af016_3, local_t2p_l6047_6058ace34a_4, local_t2p_l6048_163a5f30d1_5):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_b4f3cf23f2"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b4f3cf23f2, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b4f3cf23f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b4f3cf23f2 = True
    with state._heap.frame(state, (local_t2p_l6043_f9f05d9176_0, local_t2p_l6044_1503857eee_1, local_t2p_l6045_a1665afebd_2, local_t2p_l6046_04b42af016_3, local_t2p_l6047_6058ace34a_4, local_t2p_l6048_163a5f30d1_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l6047_6058ace34a_4.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l6047_6058ace34a_4.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l6047_6058ace34a_4.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l6044_1503857eee_1.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_17, value_20)
                    value_22 = _roots.keep(not (value_21))
                    value_14 = value_22
                if value_14:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_23)
                        _roots.operands[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                else:
                    pass
            try:
                value_25 = local_t2p_l6043_f9f05d9176_0.get()
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
