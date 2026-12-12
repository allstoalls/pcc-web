# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c = False
def fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c(state, local_t2p_l5984_6572706a56_0):
    "Generated function: fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c"
    global _linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c, unit_1b146fe98089, unit_232313f05355, unit_302496467c1c, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_73e301235121, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_e5097580a892, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c = True
    with state._heap.frame(state, (local_t2p_l5984_6572706a56_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l5984_6572706a56_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                local_t2p_l5985_e6df553854_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = local_t2p_l5984_6572706a56_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("Performance")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(True)
                _roots.operands[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_10, value_11, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l5986_d85da8b072_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                value_15 = local_t2p_l5986_d85da8b072_13.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_17, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_21)
                _roots.operands[-1].append(value_22)
                local_t2p_l5987_34322b72c6_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                local_t2p_l5988_da93ab3b43_24 = value_24
            with _roots.heap.statement_context:
                value_26 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostOriginMilliseco_b9165a510b(state)
                value_27 = local_t2p_l5988_da93ab3b43_24
                value_28 = value_26 + value_27
                local_t2p_l5989_9b14e0ae60_28 = value_28
            with _roots.heap.statement_context:
                value_30 = local_t2p_l5984_6572706a56_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l5987_34322b72c6_22.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_31, value_34)
                _roots.operands[-1].append(value_35)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l5987_34322b72c6_22.get()
                _roots.operands[-1].append(value_36)
                value_37 = _storage._read_tag_37f69ecb266d05(value_36, _roots.operands[-1])
                value_38 = value_37 == 6
                if value_38:
                    try:
                        value_39 = None
                        try:
                            value_41 = local_t2p_l5987_34322b72c6_22.get()
                            if value_41.tag != 6:
                                raise PortableFault(1, None)
                            value_42 = value_41._read(0)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            value_40 = value_43
                        except PortableFault as value_44:
                            value_39 = value_44
                            value_40 = None
                        if value_39 is not None:
                            raise value_39
                        value_40._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_45 = local_t2p_l5987_34322b72c6_22.get()
                _roots.operands[-1].append(value_45)
                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8(state, capture0, _Cell(argument1))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_37f69ecb266d05(value_49, True)
                        value_51 = _Cell(value_50)
                        return value_48(value_51)
                    return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8), (state, capture0,))
                value_52 = _roots.keep(value_48(value_47))
                local_t2p_l5990_6864455e70_52 = _roots.bind(_Cell(value_52))
            with _roots.heap.statement_context:
                value_54 = local_t2p_l5986_d85da8b072_13.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell("Performance.prototype")
                _roots.operands[-1].append(value_57)
                value_58 = _Cell("now")
                _roots.operands[-1].append(value_58)
                value_59 = _Cell("value")
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l5988_da93ab3b43_24
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l5990_6864455e70_52.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                def value_64(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_65 = capture0.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture1.get()
                        value_68 = value_67.clone() if value_67 is not None else None
                        value_69 = _Cell(value_68)
                        return value_64(value_66, value_69)
                    return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6), (state, capture0, capture1,))
                value_70 = _roots.keep(value_64(value_61, value_63))
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_56, value_57, value_58, value_59, value_71)
                _roots.operands[-1].append(value_72)
            with _roots.heap.statement_context:
                value_73 = local_t2p_l5986_d85da8b072_13.get()
                _roots.operands[-1].append(value_73)
                value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell("Performance.prototype")
                _roots.operands[-1].append(value_76)
                value_77 = _Cell("timeOrigin")
                _roots.operands[-1].append(value_77)
                value_78 = _Cell("get")
                _roots.operands[-1].append(value_78)
                value_79 = local_t2p_l5989_9b14e0ae60_28
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = local_t2p_l5990_6864455e70_52.get()
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                def value_83(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_84 = capture0.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture1.get()
                        value_87 = value_86.clone() if value_86 is not None else None
                        value_88 = _Cell(value_87)
                        return value_83(value_85, value_88)
                    return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc), (state, capture0, capture1,))
                value_89 = _roots.keep(value_83(value_80, value_82))
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_75, value_76, value_77, value_78, value_90)
                _roots.operands[-1].append(value_91)
            with _roots.heap.statement_context:
                value_92 = _Cell("Window.global")
                _roots.operands[-1].append(value_92)
                value_93 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_92)
                _roots.operands[-1].append(value_93)
                local_t2p_l5991_ba1745a247_93 = _roots.bind(_Cell(value_93))
            with _roots.heap.statement_context:
                value_95 = local_t2p_l5985_e6df553854_5.get()
                _roots.operands[-1].append(value_95)
                value_96 = _storage._read_tag_37f69ecb266d05(value_95, _roots.operands[-1])
                value_97 = value_96 == 6
                if value_97:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l5992_682d954376_97 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_99 = local_t2p_l5992_682d954376_97
                                    value_100 = local_t2p_l5991_ba1745a247_93.get()
                                    if value_100 is None:
                                        raise PortableFault(1, None)
                                    value_101 = value_100.get()
                                    value_102 = len(value_101.cells)
                                    value_103 = int(value_102) & ((1 << 64) - 1)
                                    value_104 = float(value_103)
                                    value_105 = value_99 < value_104
                                    value_106 = value_105
                                finally:
                                    _roots.heap.poll()
                                if not value_106:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_107 = local_t2p_l5991_ba1745a247_93.get()
                                        _roots.operands[-1].append(value_107)
                                        if value_107 is None:
                                            raise PortableFault(1, None)
                                        value_108 = value_107.get()
                                        _roots.operands[-1].append(value_108)
                                        value_109 = local_t2p_l5992_682d954376_97
                                        value_110 = _roots.keep(value_109)
                                        if math.isnan(value_110):
                                            value_110 = 0
                                        elif math.isinf(value_110):
                                            value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                                        else:
                                            value_110 = int(value_110)
                                        value_111 = int(value_110) & ((1 << 64) - 1)
                                        if value_111 < 0 or value_111 >= len(value_108.cells):
                                            raise PortableFault(1, None)
                                        value_112 = value_108.cells[value_111].get()
                                        _roots.operands[-1].append(value_112)
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_113 = value_112.get()
                                        _roots.operands[-1].append(value_113)
                                        value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                                        value_115 = value_114 == "performance"
                                        if value_115:
                                            def value_116():
                                                nonlocal local_t2p_l5988_da93ab3b43_24, local_t2p_l5989_9b14e0ae60_28, local_t2p_l5992_682d954376_97
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_117 = local_t2p_l5991_ba1745a247_93.get()
                                                        if value_117 is None:
                                                            raise PortableFault(1, None)
                                                        value_118 = value_117.get()
                                                        value_119 = local_t2p_l5992_682d954376_97
                                                        value_120 = value_119
                                                        if math.isnan(value_120):
                                                            value_120 = 0
                                                        elif math.isinf(value_120):
                                                            value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                                                        else:
                                                            value_120 = int(value_120)
                                                        value_121 = int(value_120) & ((1 << 64) - 1)
                                                        if value_121 < 0 or value_121 >= len(value_118.cells):
                                                            raise PortableFault(1, None)
                                                        value_122 = value_118.cells[value_121].get()
                                                        local_t2p_l5993_170a2c99cc_122 = _roots.bind(_Cell(value_122))
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l5994_4779b21388_123 = 0.0
                                                        finally:
                                                            _roots.heap.poll()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_125 = local_t2p_l5994_4779b21388_123
                                                                    value_126 = local_t2p_l5985_e6df553854_5.get()
                                                                    if value_126.tag != 6:
                                                                        raise PortableFault(1, None)
                                                                    value_127 = value_126._read(0)
                                                                    if value_127 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_128 = value_127.get()
                                                                    value_129 = (value_128._fields[3].get() if value_128._addressed & (1 << 3) else value_128._fields[3])
                                                                    if value_129 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_130 = value_129.get()
                                                                    value_131 = len(value_130.cells)
                                                                    value_132 = int(value_131) & ((1 << 64) - 1)
                                                                    value_133 = float(value_132)
                                                                    value_134 = value_125 < value_133
                                                                    value_135 = value_134
                                                                finally:
                                                                    _roots.heap.poll()
                                                                if not value_135:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_136 = local_t2p_l5985_e6df553854_5.get()
                                                                            if value_136.tag != 6:
                                                                                raise PortableFault(1, None)
                                                                            value_137 = value_136._read(0)
                                                                            if value_137 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_138 = value_137.get()
                                                                            value_139 = (value_138._fields[3].get() if value_138._addressed & (1 << 3) else value_138._fields[3])
                                                                            if value_139 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_140 = value_139.get()
                                                                            value_141 = local_t2p_l5994_4779b21388_123
                                                                            value_142 = value_141
                                                                            if math.isnan(value_142):
                                                                                value_142 = 0
                                                                            elif math.isinf(value_142):
                                                                                value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                                                            else:
                                                                                value_142 = int(value_142)
                                                                            value_143 = int(value_142) & ((1 << 64) - 1)
                                                                            if value_143 < 0 or value_143 >= len(value_140.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_144 = value_140.cells[value_143].get()
                                                                            local_t2p_l5995_0b4805409e_144 = _roots.bind(_Cell(value_144))
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                        with _roots.heap.statement_context:
                                                                            value_146 = local_t2p_l5995_0b4805409e_144.get()
                                                                            _roots.operands[-1].append(value_146)
                                                                            if value_146 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_147 = value_146.get()
                                                                            _roots.operands[-1].append(value_147)
                                                                            value_148 = (value_147._fields[0].get() if value_147._addressed & (1 << 0) else value_147._fields[0])
                                                                            _roots.operands[-1].append(value_148)
                                                                            value_149 = _storage._read_tag_37f69ecb266d05(value_148, _roots.operands[-1])
                                                                            value_150 = value_149 == 4
                                                                            value_151 = value_150
                                                                            if value_150:
                                                                                value_152 = local_t2p_l5995_0b4805409e_144.get()
                                                                                _roots.operands[-1].append(value_152)
                                                                                if value_152 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_153 = value_152.get()
                                                                                _roots.operands[-1].append(value_153)
                                                                                value_154 = (value_153._fields[0].get() if value_153._addressed & (1 << 0) else value_153._fields[0])
                                                                                _roots.operands[-1].append(value_154)
                                                                                if value_154.tag != 4:
                                                                                    raise PortableFault(1, None)
                                                                                value_155 = value_154._read(0)
                                                                                value_156 = value_155 == "performance"
                                                                                value_151 = value_156
                                                                            if value_151:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_157 = local_t2p_l5985_e6df553854_5.get()
                                                                                        _roots.operands[-1].append(value_157)
                                                                                        value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                                                                                        _roots.operands[-1].append(value_158)
                                                                                        value_159 = _Cell(value_158)
                                                                                        _roots.operands[-1].append(value_159)
                                                                                        def value_160(capture0):
                                                                                            def invoke(argument1):
                                                                                                return fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba(state, capture0, _Cell(argument1))
                                                                                            def clone():
                                                                                                value_161 = capture0.get()
                                                                                                value_162 = _storage._copy_37f69ecb266d05(value_161, True)
                                                                                                value_163 = _Cell(value_162)
                                                                                                return value_160(value_163)
                                                                                            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba), (state, capture0,))
                                                                                        value_164 = _roots.keep(value_160(value_159))
                                                                                        local_t2p_l5996_f062c9b08c_164 = _roots.bind(_Cell(value_164))
                                                                                    with _roots.heap.statement_context:
                                                                                        value_166 = _roots.keep(None)
                                                                                        try:
                                                                                            value_168 = local_t2p_l5995_0b4805409e_144.get()
                                                                                            _roots.operands[-1].append(value_168)
                                                                                            if value_168 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_169 = value_168.get()
                                                                                            _roots.operands[-1].append(value_169)
                                                                                            value_167 = value_169
                                                                                        except PortableFault as value_170:
                                                                                            value_166 = value_170
                                                                                            value_167 = None
                                                                                        value_171 = local_t2p_l5993_170a2c99cc_122.get()
                                                                                        _roots.operands[-1].append(value_171)
                                                                                        if value_171 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_172 = value_171.get()
                                                                                        _roots.operands[-1].append(value_172)
                                                                                        value_173 = (value_172._fields[8].get() if value_172._addressed & (1 << 8) else value_172._fields[8])
                                                                                        value_174 = _Cell(value_173)
                                                                                        _roots.operands[-1].append(value_174)
                                                                                        value_175 = local_t2p_l5993_170a2c99cc_122.get()
                                                                                        _roots.operands[-1].append(value_175)
                                                                                        if value_175 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_176 = value_175.get()
                                                                                        _roots.operands[-1].append(value_176)
                                                                                        value_177 = (value_176._fields[9].get() if value_176._addressed & (1 << 9) else value_176._fields[9])
                                                                                        value_178 = _Cell(value_177)
                                                                                        _roots.operands[-1].append(value_178)
                                                                                        value_179 = local_t2p_l5993_170a2c99cc_122.get()
                                                                                        _roots.operands[-1].append(value_179)
                                                                                        if value_179 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_180 = value_179.get()
                                                                                        _roots.operands[-1].append(value_180)
                                                                                        value_181 = (value_180._fields[10].get() if value_180._addressed & (1 << 10) else value_180._fields[10])
                                                                                        value_182 = _Cell(value_181)
                                                                                        _roots.operands[-1].append(value_182)
                                                                                        value_183 = _Cell(False)
                                                                                        _roots.operands[-1].append(value_183)
                                                                                        value_184 = _Cell(True)
                                                                                        _roots.operands[-1].append(value_184)
                                                                                        value_185 = local_t2p_l5987_34322b72c6_22.get()
                                                                                        _roots.operands[-1].append(value_185)
                                                                                        value_186 = _storage._copy_37f69ecb266d05(value_185, False)
                                                                                        _roots.operands[-1].append(value_186)
                                                                                        value_187 = _Cell(value_186)
                                                                                        _roots.operands[-1].append(value_187)
                                                                                        value_188 = local_t2p_l5996_f062c9b08c_164.get()
                                                                                        _roots.operands[-1].append(value_188)
                                                                                        value_189 = _Cell(value_188)
                                                                                        _roots.operands[-1].append(value_189)
                                                                                        def value_190(capture0, capture1):
                                                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                                                return fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                            def clone():
                                                                                                value_191 = capture0.get()
                                                                                                value_192 = _storage._copy_37f69ecb266d05(value_191, True)
                                                                                                value_193 = _Cell(value_192)
                                                                                                value_194 = capture1.get()
                                                                                                value_195 = value_194.clone() if value_194 is not None else None
                                                                                                value_196 = _Cell(value_195)
                                                                                                return value_190(value_193, value_196)
                                                                                            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c), (state, capture0, capture1,))
                                                                                        value_197 = _roots.keep(value_190(value_187, value_189))
                                                                                        value_198 = _Cell(value_197)
                                                                                        _roots.operands[-1].append(value_198)
                                                                                        value_199 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_174, value_178, value_182, value_183, value_184, value_198)
                                                                                        _roots.operands[-1].append(value_199)
                                                                                        if value_166 is not None:
                                                                                            raise value_166
                                                                                        value_167._cell(2).value = _storage._store_37f69ecb266d05(value_167._cell(2).value, value_199)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_200 = local_t2p_l5993_170a2c99cc_122.get()
                                                                                        _roots.operands[-1].append(value_200)
                                                                                        if value_200 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_201 = value_200.get()
                                                                                        _roots.operands[-1].append(value_201)
                                                                                        value_202 = (value_201._fields[13].get() if value_201._addressed & (1 << 13) else value_201._fields[13])
                                                                                        value_203 = value_202 != ""
                                                                                        if value_203:
                                                                                            def value_204():
                                                                                                nonlocal local_t2p_l5988_da93ab3b43_24, local_t2p_l5989_9b14e0ae60_28, local_t2p_l5992_682d954376_97, local_t2p_l5994_4779b21388_123
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_205 = _roots.keep(None)
                                                                                                    try:
                                                                                                        value_207 = local_t2p_l5995_0b4805409e_144.get()
                                                                                                        _roots.operands[-1].append(value_207)
                                                                                                        if value_207 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_208 = value_207.get()
                                                                                                        _roots.operands[-1].append(value_208)
                                                                                                        value_206 = value_208
                                                                                                    except PortableFault as value_209:
                                                                                                        value_205 = value_209
                                                                                                        value_206 = None
                                                                                                    value_210 = local_t2p_l5993_170a2c99cc_122.get()
                                                                                                    _roots.operands[-1].append(value_210)
                                                                                                    if value_210 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_211 = value_210.get()
                                                                                                    _roots.operands[-1].append(value_211)
                                                                                                    value_212 = (value_211._fields[11].get() if value_211._addressed & (1 << 11) else value_211._fields[11])
                                                                                                    value_213 = _Cell(value_212)
                                                                                                    _roots.operands[-1].append(value_213)
                                                                                                    value_214 = local_t2p_l5993_170a2c99cc_122.get()
                                                                                                    _roots.operands[-1].append(value_214)
                                                                                                    if value_214 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_215 = value_214.get()
                                                                                                    _roots.operands[-1].append(value_215)
                                                                                                    value_216 = (value_215._fields[12].get() if value_215._addressed & (1 << 12) else value_215._fields[12])
                                                                                                    value_217 = _Cell(value_216)
                                                                                                    _roots.operands[-1].append(value_217)
                                                                                                    value_218 = local_t2p_l5993_170a2c99cc_122.get()
                                                                                                    _roots.operands[-1].append(value_218)
                                                                                                    if value_218 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_219 = value_218.get()
                                                                                                    _roots.operands[-1].append(value_219)
                                                                                                    value_220 = (value_219._fields[13].get() if value_219._addressed & (1 << 13) else value_219._fields[13])
                                                                                                    value_221 = _Cell(value_220)
                                                                                                    _roots.operands[-1].append(value_221)
                                                                                                    value_222 = _Cell(False)
                                                                                                    _roots.operands[-1].append(value_222)
                                                                                                    value_223 = _Cell(True)
                                                                                                    _roots.operands[-1].append(value_223)
                                                                                                    value_224 = local_t2p_l5985_e6df553854_5.get()
                                                                                                    _roots.operands[-1].append(value_224)
                                                                                                    value_225 = _storage._copy_37f69ecb266d05(value_224, False)
                                                                                                    _roots.operands[-1].append(value_225)
                                                                                                    value_226 = _Cell(value_225)
                                                                                                    _roots.operands[-1].append(value_226)
                                                                                                    value_227 = local_t2p_l5993_170a2c99cc_122.get()
                                                                                                    _roots.operands[-1].append(value_227)
                                                                                                    value_228 = _Cell(value_227)
                                                                                                    _roots.operands[-1].append(value_228)
                                                                                                    value_229 = local_t2p_l5996_f062c9b08c_164.get()
                                                                                                    _roots.operands[-1].append(value_229)
                                                                                                    value_230 = _Cell(value_229)
                                                                                                    _roots.operands[-1].append(value_230)
                                                                                                    def value_231(capture0, capture1, capture2):
                                                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                                                            return fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                                                        def clone():
                                                                                                            value_232 = capture0.get()
                                                                                                            value_233 = _storage._copy_37f69ecb266d05(value_232, True)
                                                                                                            value_234 = _Cell(value_233)
                                                                                                            value_235 = capture1.get()
                                                                                                            value_236 = _Cell(value_235)
                                                                                                            value_237 = capture2.get()
                                                                                                            value_238 = value_237.clone() if value_237 is not None else None
                                                                                                            value_239 = _Cell(value_238)
                                                                                                            return value_231(value_234, value_236, value_239)
                                                                                                        return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531), (state, capture0, capture1, capture2,))
                                                                                                    value_240 = _roots.keep(value_231(value_226, value_228, value_230))
                                                                                                    value_241 = _Cell(value_240)
                                                                                                    _roots.operands[-1].append(value_241)
                                                                                                    value_242 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_213, value_217, value_221, value_222, value_223, value_241)
                                                                                                    _roots.operands[-1].append(value_242)
                                                                                                    if value_205 is not None:
                                                                                                        raise value_205
                                                                                                    value_206._cell(3).value = _storage._store_37f69ecb266d05(value_206._cell(3).value, value_242)
                                                                                            value_204()
                                                                                        else:
                                                                                            pass
                                                                                    try:
                                                                                        value_243 = None
                                                                                        try:
                                                                                            value_245 = local_t2p_l5995_0b4805409e_144.get()
                                                                                            if value_245 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_246 = value_245.get()
                                                                                            value_244 = value_246
                                                                                        except PortableFault as value_247:
                                                                                            value_243 = value_247
                                                                                            value_244 = None
                                                                                        if value_243 is not None:
                                                                                            raise value_243
                                                                                        value_244._cell(8).value = ""
                                                                                    finally:
                                                                                        _roots.heap.poll()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_248 = local_t2p_l5987_34322b72c6_22.get()
                                                                                        _roots.operands[-1].append(value_248)
                                                                                        value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                                                                                        _roots.operands[-1].append(value_249)
                                                                                        raise _Return(value_249)
                                                                            else:
                                                                                pass
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_250 = local_t2p_l5994_4779b21388_123
                                                                        value_251 = value_250 + 1.0
                                                                        local_t2p_l5994_4779b21388_123 = value_251
                                                                    finally:
                                                                        _roots.heap.poll()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                            value_116()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_252 = local_t2p_l5992_682d954376_97
                                        value_253 = value_252 + 1.0
                                        local_t2p_l5992_682d954376_97 = value_253
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                value_254 = _Cell("t2p: original browser performance descriptor missing")
                _roots.operands[-1].append(value_254)
                value_255 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_254)
                _roots.operands[-1].append(value_255)
                _roots.operands[0].append(value_255)
                return value_255
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8 = False
def fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8(state, local_t2p_l5997_1a80ab9b49_0, local_t2p_l5998_2e41904fb1_1) -> None:
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8 = True
    with state._heap.frame(state, (local_t2p_l5997_1a80ab9b49_0, local_t2p_l5998_2e41904fb1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5998_2e41904fb1_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l5997_1a80ab9b49_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_5, value_8)
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
                        _roots.operands[-1].append(value_12)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6 = False
def fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6(state, local_t2p_l5999_c18e8be443_0, local_t2p_l6000_387b0aad9f_1, local_t2p_l6001_2b2b2005b1_2, local_t2p_l6002_05903301f3_3):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6, unit_232313f05355, unit_302496467c1c
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6 = True
    with state._heap.frame(state, (local_t2p_l5999_c18e8be443_0, local_t2p_l6000_387b0aad9f_1, local_t2p_l6001_2b2b2005b1_2, local_t2p_l6002_05903301f3_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6000_387b0aad9f_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6001_2b2b2005b1_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
            with _roots.heap.statement_context:
                value_9 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                value_10 = local_t2p_l5999_c18e8be443_0.get()
                value_11 = value_9 - value_10
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc = False
def fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc(state, local_t2p_l6003_af1e89a6e5_0, local_t2p_l6004_b6e5ba4ec0_1, local_t2p_l6005_6e8985bb74_2, local_t2p_l6006_895f9a9fa4_3):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc = True
    with state._heap.frame(state, (local_t2p_l6003_af1e89a6e5_0, local_t2p_l6004_b6e5ba4ec0_1, local_t2p_l6005_6e8985bb74_2, local_t2p_l6006_895f9a9fa4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6004_b6e5ba4ec0_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6005_6e8985bb74_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l6003_af1e89a6e5_0.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba = False
def fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba(state, local_t2p_l6007_a80bbbd98f_0, local_t2p_l6008_2d3cdf84aa_1) -> None:
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba = True
    with state._heap.frame(state, (local_t2p_l6007_a80bbbd98f_0, local_t2p_l6008_2d3cdf84aa_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6008_2d3cdf84aa_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l6008_2d3cdf84aa_1.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 != 1
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l6008_2d3cdf84aa_1.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = local_t2p_l6007_a80bbbd98f_0.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_13, value_16)
                    value_18 = _roots.keep(not (value_17))
                    value_10 = value_18
                if value_10:
                    with _roots.heap.statement_context:
                        value_19 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_19)
                        _roots.operands[-1].append(value_20)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c(state, local_t2p_l6009_91e220ed4b_0, local_t2p_l6010_f7ad24fd0c_1, local_t2p_l6011_69649efa08_2, local_t2p_l6012_fef4d60d7a_3, local_t2p_l6013_1305f189bb_4, local_t2p_l6014_4f5f0eb867_5):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c"
    with state._heap.frame(state, (local_t2p_l6009_91e220ed4b_0, local_t2p_l6010_f7ad24fd0c_1, local_t2p_l6011_69649efa08_2, local_t2p_l6012_fef4d60d7a_3, local_t2p_l6013_1305f189bb_4, local_t2p_l6014_4f5f0eb867_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l6010_f7ad24fd0c_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l6013_1305f189bb_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_10 = value_7.invoke(value_9)
            try:
                value_11 = local_t2p_l6009_91e220ed4b_0.get()
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531 = False
def fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531(state, local_t2p_l6015_8a6eda2197_0, local_t2p_l6016_aeeb1a098b_1, local_t2p_l6017_6f22bd771a_2, local_t2p_l6018_2e15e523ca_3, local_t2p_l6019_13d88af7e0_4, local_t2p_l6020_b7742e6d12_5, local_t2p_l6021_f8e8a29c1d_6):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531 = True
    with state._heap.frame(state, (local_t2p_l6015_8a6eda2197_0, local_t2p_l6016_aeeb1a098b_1, local_t2p_l6017_6f22bd771a_2, local_t2p_l6018_2e15e523ca_3, local_t2p_l6019_13d88af7e0_4, local_t2p_l6020_b7742e6d12_5, local_t2p_l6021_f8e8a29c1d_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l6017_6f22bd771a_2.get()
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l6020_b7742e6d12_5.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_11 = value_8.invoke(value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6015_8a6eda2197_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 == 6
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l6015_8a6eda2197_0.get()
                        _roots.operands[-1].append(value_15)
                        if value_15.tag != 6:
                            raise PortableFault(1, None)
                        value_16 = value_15._read(0)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell("performance")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l6021_f8e8a29c1d_6.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(0.0)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_22, value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = local_t2p_l6016_aeeb1a098b_1.get()
                        _roots.operands[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(True)
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l6016_aeeb1a098b_1.get()
                        _roots.operands[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_17, value_20, value_25, value_29, value_30, value_34)
                else:
                    pass
            with _roots.heap.statement_context:
                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
