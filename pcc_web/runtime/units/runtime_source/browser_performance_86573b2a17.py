# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c = False
def fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c(state, local_t2p_l8870_5c32695e91_0):
    "Generated function: fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c"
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
    with state._heap.frame(state, (local_t2p_l8870_5c32695e91_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l8870_5c32695e91_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                local_t2p_l8871_f98436e6e1_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8870_5c32695e91_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("Performance")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_10, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l8872_27c61a065b_13 = value_13
                _roots.scopes[-1].append(local_t2p_l8872_27c61a065b_13)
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
                value_15 = local_t2p_l8872_27c61a065b_13
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l8873_a7e19231b0_22 = _roots.bind(_Cell(value_22))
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
                value_24 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                local_t2p_l8874_8db943d525_24 = value_24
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
                value_26 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostOriginMilliseco_b9165a510b(state)
                value_27 = local_t2p_l8874_8db943d525_24
                value_28 = value_26 + value_27
                local_t2p_l8875_dd158a3dc7_28 = value_28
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
                value_30 = local_t2p_l8870_5c32695e91_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l8873_a7e19231b0_22.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _storage._copy_722c8d56560652(value_32, False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_31, value_34)
                _stmt_stack[-1].append(value_35)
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
                value_36 = local_t2p_l8873_a7e19231b0_22.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._read_tag_722c8d56560652(value_36, _roots.operands[-1])
                value_38 = value_37 == 7
                if value_38:
                    try:
                        value_39 = None
                        try:
                            value_41 = local_t2p_l8873_a7e19231b0_22.get()
                            if value_41.tag != 7:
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
                        value_40._cell(10).value = True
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
                value_45 = local_t2p_l8873_a7e19231b0_22.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _storage._copy_722c8d56560652(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8(state, capture0, _Cell(argument1))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_722c8d56560652(value_49, True)
                        value_51 = _Cell(value_50)
                        return value_48(value_51)
                    return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8), (state, capture0,))
                value_52 = _roots.keep(value_48(value_47))
                local_t2p_l8876_9726f81576_52 = value_52
                _roots.scopes[-1].append(local_t2p_l8876_9726f81576_52)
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
                value_54 = local_t2p_l8872_27c61a065b_13
                value_55 = _storage._copy_722c8d56560652(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("Performance.prototype")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("now")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("value")
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l8874_8db943d525_24
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l8876_9726f81576_52
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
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
                _stmt_stack[-1].append(value_71)
                value_72 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_56, value_57, value_58, value_59, value_71)
                _stmt_stack[-1].append(value_72)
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
                value_73 = local_t2p_l8872_27c61a065b_13
                value_74 = _storage._copy_722c8d56560652(value_73, False)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("Performance.prototype")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("timeOrigin")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("get")
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l8875_dd158a3dc7_28
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l8876_9726f81576_52
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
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
                _stmt_stack[-1].append(value_90)
                value_91 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_75, value_76, value_77, value_78, value_90)
                _stmt_stack[-1].append(value_91)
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
                value_92 = _Cell("Window.global")
                _stmt_stack[-1].append(value_92)
                value_93 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_92)
                _stmt_stack[-1].append(value_93)
                local_t2p_l8877_1f2e182d56_93 = _roots.bind(_Cell(value_93))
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
                value_95 = local_t2p_l8871_f98436e6e1_5.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _storage._read_tag_722c8d56560652(value_95, _roots.operands[-1])
                value_97 = value_96 == 7
                if value_97:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l8878_badc95354f_97 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_99 = local_t2p_l8878_badc95354f_97
                                    value_100 = local_t2p_l8877_1f2e182d56_93.get()
                                    if value_100 is None:
                                        raise PortableFault(1, None)
                                    value_101 = value_100.get()
                                    value_102 = len(value_101.cells)
                                    value_103 = int(value_102) & ((1 << 64) - 1)
                                    value_104 = float(value_103)
                                    value_105 = value_99 < value_104
                                    value_106 = value_105
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_106:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_107 = local_t2p_l8877_1f2e182d56_93.get()
                                        _stmt_stack[-1].append(value_107)
                                        if value_107 is None:
                                            raise PortableFault(1, None)
                                        value_108 = value_107.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = local_t2p_l8878_badc95354f_97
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
                                        value_112 = value_108.cells[value_111].get()
                                        _stmt_stack[-1].append(value_112)
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_113 = value_112.get()
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                                        value_115 = value_114 == "performance"
                                        if value_115:
                                            def value_116():
                                                nonlocal local_t2p_l8874_8db943d525_24, local_t2p_l8875_dd158a3dc7_28, local_t2p_l8878_badc95354f_97
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_117 = local_t2p_l8877_1f2e182d56_93.get()
                                                        if value_117 is None:
                                                            raise PortableFault(1, None)
                                                        value_118 = value_117.get()
                                                        value_119 = local_t2p_l8878_badc95354f_97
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
                                                        local_t2p_l8879_ca41693f34_122 = _roots.bind(_Cell(value_122))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l8880_ea963a0e60_123 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_125 = local_t2p_l8880_ea963a0e60_123
                                                                    value_126 = local_t2p_l8871_f98436e6e1_5.get()
                                                                    if value_126.tag != 7:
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
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_135:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_136 = local_t2p_l8871_f98436e6e1_5.get()
                                                                            if value_136.tag != 7:
                                                                                raise PortableFault(1, None)
                                                                            value_137 = value_136._read(0)
                                                                            if value_137 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_138 = value_137.get()
                                                                            value_139 = (value_138._fields[3].get() if value_138._addressed & (1 << 3) else value_138._fields[3])
                                                                            if value_139 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_140 = value_139.get()
                                                                            value_141 = local_t2p_l8880_ea963a0e60_123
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
                                                                            local_t2p_l8881_1885c36386_144 = _roots.bind(_Cell(value_144))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_146 = local_t2p_l8881_1885c36386_144.get()
                                                                            _stmt_stack[-1].append(value_146)
                                                                            if value_146 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_147 = value_146.get()
                                                                            _stmt_stack[-1].append(value_147)
                                                                            value_148 = (value_147._fields[0].get() if value_147._addressed & (1 << 0) else value_147._fields[0])
                                                                            _stmt_stack[-1].append(value_148)
                                                                            value_149 = _storage._read_tag_722c8d56560652(value_148, _roots.operands[-1])
                                                                            value_150 = value_149 == 4
                                                                            value_151 = value_150
                                                                            if value_150:
                                                                                value_152 = local_t2p_l8881_1885c36386_144.get()
                                                                                _stmt_stack[-1].append(value_152)
                                                                                if value_152 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_153 = value_152.get()
                                                                                _stmt_stack[-1].append(value_153)
                                                                                value_154 = (value_153._fields[0].get() if value_153._addressed & (1 << 0) else value_153._fields[0])
                                                                                _stmt_stack[-1].append(value_154)
                                                                                if value_154.tag != 4:
                                                                                    raise PortableFault(1, None)
                                                                                value_155 = value_154._read(0)
                                                                                value_156 = value_155 == "performance"
                                                                                value_151 = value_156
                                                                            if value_151:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_157 = local_t2p_l8871_f98436e6e1_5.get()
                                                                                        _stmt_stack[-1].append(value_157)
                                                                                        value_158 = _storage._copy_722c8d56560652(value_157, False)
                                                                                        _stmt_stack[-1].append(value_158)
                                                                                        value_159 = _Cell(value_158)
                                                                                        _stmt_stack[-1].append(value_159)
                                                                                        def value_160(capture0):
                                                                                            def invoke(argument1):
                                                                                                return fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba(state, capture0, _Cell(argument1))
                                                                                            def clone():
                                                                                                value_161 = capture0.get()
                                                                                                value_162 = _storage._copy_722c8d56560652(value_161, True)
                                                                                                value_163 = _Cell(value_162)
                                                                                                return value_160(value_163)
                                                                                            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba), (state, capture0,))
                                                                                        value_164 = _roots.keep(value_160(value_159))
                                                                                        local_t2p_l8882_14f9d17991_164 = _roots.bind(_Cell(value_164))
                                                                                    with _roots.heap.statement_context:
                                                                                        value_166 = None
                                                                                        try:
                                                                                            value_168 = local_t2p_l8881_1885c36386_144.get()
                                                                                            _stmt_stack[-1].append(value_168)
                                                                                            if value_168 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_169 = value_168.get()
                                                                                            _stmt_stack[-1].append(value_169)
                                                                                            value_167 = value_169
                                                                                        except PortableFault as value_170:
                                                                                            value_166 = value_170
                                                                                            value_167 = None
                                                                                        value_171 = local_t2p_l8879_ca41693f34_122.get()
                                                                                        _stmt_stack[-1].append(value_171)
                                                                                        if value_171 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_172 = value_171.get()
                                                                                        _stmt_stack[-1].append(value_172)
                                                                                        value_173 = (value_172._fields[8].get() if value_172._addressed & (1 << 8) else value_172._fields[8])
                                                                                        value_174 = _Cell(value_173)
                                                                                        _stmt_stack[-1].append(value_174)
                                                                                        value_175 = local_t2p_l8879_ca41693f34_122.get()
                                                                                        _stmt_stack[-1].append(value_175)
                                                                                        if value_175 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_176 = value_175.get()
                                                                                        _stmt_stack[-1].append(value_176)
                                                                                        value_177 = (value_176._fields[9].get() if value_176._addressed & (1 << 9) else value_176._fields[9])
                                                                                        value_178 = _Cell(value_177)
                                                                                        _stmt_stack[-1].append(value_178)
                                                                                        value_179 = local_t2p_l8879_ca41693f34_122.get()
                                                                                        _stmt_stack[-1].append(value_179)
                                                                                        if value_179 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_180 = value_179.get()
                                                                                        _stmt_stack[-1].append(value_180)
                                                                                        value_181 = (value_180._fields[10].get() if value_180._addressed & (1 << 10) else value_180._fields[10])
                                                                                        value_182 = _Cell(value_181)
                                                                                        _stmt_stack[-1].append(value_182)
                                                                                        value_183 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_183)
                                                                                        value_184 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_184)
                                                                                        value_185 = local_t2p_l8873_a7e19231b0_22.get()
                                                                                        _stmt_stack[-1].append(value_185)
                                                                                        value_186 = _storage._copy_722c8d56560652(value_185, False)
                                                                                        _stmt_stack[-1].append(value_186)
                                                                                        value_187 = _Cell(value_186)
                                                                                        _stmt_stack[-1].append(value_187)
                                                                                        value_188 = local_t2p_l8882_14f9d17991_164.get()
                                                                                        _stmt_stack[-1].append(value_188)
                                                                                        value_189 = _Cell(value_188)
                                                                                        _stmt_stack[-1].append(value_189)
                                                                                        def value_190(capture0, capture1):
                                                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                                                return fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                            def clone():
                                                                                                value_191 = capture0.get()
                                                                                                value_192 = _storage._copy_722c8d56560652(value_191, True)
                                                                                                value_193 = _Cell(value_192)
                                                                                                value_194 = capture1.get()
                                                                                                value_195 = value_194.clone() if value_194 is not None else None
                                                                                                value_196 = _Cell(value_195)
                                                                                                return value_190(value_193, value_196)
                                                                                            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c), (state, capture0, capture1,))
                                                                                        value_197 = _roots.keep(value_190(value_187, value_189))
                                                                                        value_198 = _Cell(value_197)
                                                                                        _stmt_stack[-1].append(value_198)
                                                                                        value_199 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_174, value_178, value_182, value_183, value_184, value_198)
                                                                                        _stmt_stack[-1].append(value_199)
                                                                                        if value_166 is not None:
                                                                                            raise value_166
                                                                                        value_167._cell(2).value = _storage._store_722c8d56560652(value_167._cell(2).value, value_199)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_200 = local_t2p_l8879_ca41693f34_122.get()
                                                                                        _stmt_stack[-1].append(value_200)
                                                                                        if value_200 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_201 = value_200.get()
                                                                                        _stmt_stack[-1].append(value_201)
                                                                                        value_202 = (value_201._fields[13].get() if value_201._addressed & (1 << 13) else value_201._fields[13])
                                                                                        value_203 = value_202 != ""
                                                                                        if value_203:
                                                                                            def value_204():
                                                                                                nonlocal local_t2p_l8874_8db943d525_24, local_t2p_l8875_dd158a3dc7_28, local_t2p_l8878_badc95354f_97, local_t2p_l8880_ea963a0e60_123
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_205 = None
                                                                                                    try:
                                                                                                        value_207 = local_t2p_l8881_1885c36386_144.get()
                                                                                                        _stmt_stack[-1].append(value_207)
                                                                                                        if value_207 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_208 = value_207.get()
                                                                                                        _stmt_stack[-1].append(value_208)
                                                                                                        value_206 = value_208
                                                                                                    except PortableFault as value_209:
                                                                                                        value_205 = value_209
                                                                                                        value_206 = None
                                                                                                    value_210 = local_t2p_l8879_ca41693f34_122.get()
                                                                                                    _stmt_stack[-1].append(value_210)
                                                                                                    if value_210 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_211 = value_210.get()
                                                                                                    _stmt_stack[-1].append(value_211)
                                                                                                    value_212 = (value_211._fields[11].get() if value_211._addressed & (1 << 11) else value_211._fields[11])
                                                                                                    value_213 = _Cell(value_212)
                                                                                                    _stmt_stack[-1].append(value_213)
                                                                                                    value_214 = local_t2p_l8879_ca41693f34_122.get()
                                                                                                    _stmt_stack[-1].append(value_214)
                                                                                                    if value_214 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_215 = value_214.get()
                                                                                                    _stmt_stack[-1].append(value_215)
                                                                                                    value_216 = (value_215._fields[12].get() if value_215._addressed & (1 << 12) else value_215._fields[12])
                                                                                                    value_217 = _Cell(value_216)
                                                                                                    _stmt_stack[-1].append(value_217)
                                                                                                    value_218 = local_t2p_l8879_ca41693f34_122.get()
                                                                                                    _stmt_stack[-1].append(value_218)
                                                                                                    if value_218 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_219 = value_218.get()
                                                                                                    _stmt_stack[-1].append(value_219)
                                                                                                    value_220 = (value_219._fields[13].get() if value_219._addressed & (1 << 13) else value_219._fields[13])
                                                                                                    value_221 = _Cell(value_220)
                                                                                                    _stmt_stack[-1].append(value_221)
                                                                                                    value_222 = _Cell(False)
                                                                                                    _stmt_stack[-1].append(value_222)
                                                                                                    value_223 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_223)
                                                                                                    value_224 = local_t2p_l8871_f98436e6e1_5.get()
                                                                                                    _stmt_stack[-1].append(value_224)
                                                                                                    value_225 = _storage._copy_722c8d56560652(value_224, False)
                                                                                                    _stmt_stack[-1].append(value_225)
                                                                                                    value_226 = _Cell(value_225)
                                                                                                    _stmt_stack[-1].append(value_226)
                                                                                                    value_227 = local_t2p_l8879_ca41693f34_122.get()
                                                                                                    _stmt_stack[-1].append(value_227)
                                                                                                    value_228 = _Cell(value_227)
                                                                                                    _stmt_stack[-1].append(value_228)
                                                                                                    value_229 = local_t2p_l8882_14f9d17991_164.get()
                                                                                                    _stmt_stack[-1].append(value_229)
                                                                                                    value_230 = _Cell(value_229)
                                                                                                    _stmt_stack[-1].append(value_230)
                                                                                                    def value_231(capture0, capture1, capture2):
                                                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                                                            return fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                                                        def clone():
                                                                                                            value_232 = capture0.get()
                                                                                                            value_233 = _storage._copy_722c8d56560652(value_232, True)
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
                                                                                                    _stmt_stack[-1].append(value_241)
                                                                                                    value_242 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_213, value_217, value_221, value_222, value_223, value_241)
                                                                                                    _stmt_stack[-1].append(value_242)
                                                                                                    if value_205 is not None:
                                                                                                        raise value_205
                                                                                                    value_206._cell(3).value = _storage._store_722c8d56560652(value_206._cell(3).value, value_242)
                                                                                            value_204()
                                                                                        else:
                                                                                            pass
                                                                                    try:
                                                                                        value_243 = None
                                                                                        try:
                                                                                            value_245 = local_t2p_l8881_1885c36386_144.get()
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
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_248 = local_t2p_l8873_a7e19231b0_22.get()
                                                                                        _stmt_stack[-1].append(value_248)
                                                                                        value_249 = _storage._copy_722c8d56560652(value_248, False)
                                                                                        _stmt_stack[-1].append(value_249)
                                                                                        raise _Return(value_249)
                                                                            else:
                                                                                pass
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_250 = local_t2p_l8880_ea963a0e60_123
                                                                        value_251 = value_250 + 1.0
                                                                        local_t2p_l8880_ea963a0e60_123 = value_251
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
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
                                        value_252 = local_t2p_l8878_badc95354f_97
                                        value_253 = value_252 + 1.0
                                        local_t2p_l8878_badc95354f_97 = value_253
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
                value_254 = _Cell("t2p: original browser performance descriptor missing")
                _stmt_stack[-1].append(value_254)
                value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_254)
                _stmt_stack[-1].append(value_255)
                _roots.operands[0].append(value_255)
                return value_255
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

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8 = False
def fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8(state, local_t2p_l8883_74a1e500bb_0, local_t2p_l8884_b8af41915b_1) -> None:
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8 = True
    with state._heap.frame(state, (local_t2p_l8883_74a1e500bb_0, local_t2p_l8884_b8af41915b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8884_b8af41915b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l8883_74a1e500bb_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_5, value_8)
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11)
                        _stmt_stack[-1].append(value_12)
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

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6 = False
def fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6(state, local_t2p_l8885_6e8aada529_0, local_t2p_l8886_59e1544c9d_1, local_t2p_l8887_63fdb81bfa_2, local_t2p_l8888_f2d3748432_3):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6, unit_302496467c1c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6 = True
    with state._heap.frame(state, (local_t2p_l8885_6e8aada529_0, local_t2p_l8886_59e1544c9d_1, local_t2p_l8887_63fdb81bfa_2, local_t2p_l8888_f2d3748432_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l8886_59e1544c9d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l8887_63fdb81bfa_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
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
                value_9 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                value_10 = local_t2p_l8885_6e8aada529_0.get()
                value_11 = value_9 - value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc = False
def fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc(state, local_t2p_l8889_8d813e7197_0, local_t2p_l8890_6319db8229_1, local_t2p_l8891_130fcde5c5_2, local_t2p_l8892_fa05dc91c4_3):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc = True
    with state._heap.frame(state, (local_t2p_l8889_8d813e7197_0, local_t2p_l8890_6319db8229_1, local_t2p_l8891_130fcde5c5_2, local_t2p_l8892_fa05dc91c4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l8890_6319db8229_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l8891_130fcde5c5_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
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
                value_9 = local_t2p_l8889_8d813e7197_0.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba = False
def fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba(state, local_t2p_l8893_68314537d8_0, local_t2p_l8894_25190d01f6_1) -> None:
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba = True
    with state._heap.frame(state, (local_t2p_l8893_68314537d8_0, local_t2p_l8894_25190d01f6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8894_25190d01f6_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l8894_25190d01f6_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 != 1
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l8894_25190d01f6_1.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l8893_68314537d8_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_13, value_16)
                    value_18 = not (value_17)
                    value_10 = value_18
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
                        _stmt_stack[-1].append(value_20)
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

def fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c(state, local_t2p_l8895_e4c728bab7_0, local_t2p_l8896_aa2cf224a9_1, local_t2p_l8897_8c075ef31e_2, local_t2p_l8898_33f18257d8_3, local_t2p_l8899_de41aaf2aa_4, local_t2p_l8900_94be0b969d_5):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c"
    with state._heap.frame(state, (local_t2p_l8895_e4c728bab7_0, local_t2p_l8896_aa2cf224a9_1, local_t2p_l8897_8c075ef31e_2, local_t2p_l8898_33f18257d8_3, local_t2p_l8899_de41aaf2aa_4, local_t2p_l8900_94be0b969d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8896_aa2cf224a9_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l8899_de41aaf2aa_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_10 = value_7.invoke(value_9)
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
                value_11 = local_t2p_l8895_e4c728bab7_0.get()
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531 = False
def fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531(state, local_t2p_l8901_0fb8254ee9_0, local_t2p_l8902_9b0ea80b4d_1, local_t2p_l8903_06f12fe5ba_2, local_t2p_l8904_04a5055f09_3, local_t2p_l8905_5afab71789_4, local_t2p_l8906_7e79684c93_5, local_t2p_l8907_143d3f5041_6):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531 = True
    with state._heap.frame(state, (local_t2p_l8901_0fb8254ee9_0, local_t2p_l8902_9b0ea80b4d_1, local_t2p_l8903_06f12fe5ba_2, local_t2p_l8904_04a5055f09_3, local_t2p_l8905_5afab71789_4, local_t2p_l8906_7e79684c93_5, local_t2p_l8907_143d3f5041_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8903_06f12fe5ba_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l8906_7e79684c93_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_11 = value_8.invoke(value_10)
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
                value_12 = local_t2p_l8901_0fb8254ee9_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 == 7
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l8901_0fb8254ee9_0.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15.tag != 7:
                            raise PortableFault(1, None)
                        value_16 = value_15._read(0)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("performance")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l8907_143d3f5041_6.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(0.0)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l8902_9b0ea80b4d_1.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(True)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l8902_9b0ea80b4d_1.get()
                        _stmt_stack[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_17, value_20, value_25, value_29, value_30, value_34)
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
                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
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
