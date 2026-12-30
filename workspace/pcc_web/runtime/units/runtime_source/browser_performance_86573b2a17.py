# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c = False
def fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c(state, local_t2p_l0_f2d30b3280_0):
    "Generated function: fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c"
    global _linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c, unit_1b146fe98089, unit_232313f05355, unit_302496467c1c, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_performance_ts_jsBrowserP_5295387e4c = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                local_t2p_l1_135d58562b_4 = _roots.bind(_Cell(value_4))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Performance")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2_2f5406a576_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2_2f5406a576_12)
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
                value_14 = local_t2p_l2_2f5406a576_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l3_4724bf89c3_20 = _roots.bind(_Cell(value_20))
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
                value_22 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                local_t2p_l4_683efe3e44_22 = value_22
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
                value_24 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostOriginMilliseco_b9165a510b(state)
                value_25 = local_t2p_l4_683efe3e44_22
                value_26 = value_24 + value_25
                local_t2p_l5_b0cb50bf84_26 = value_26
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
                value_28 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3_4724bf89c3_20.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_29, value_31)
                _stmt_stack[-1].append(value_32)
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
                value_33 = local_t2p_l3_4724bf89c3_20.get()
                _stmt_stack[-1].append(value_33)
                value_34 = value_33.tag
                value_35 = value_34 == 7
                if value_35:
                    try:
                        value_36 = None
                        try:
                            value_38 = local_t2p_l3_4724bf89c3_20.get()
                            if value_38.tag != 7:
                                raise PortableFault(1, None)
                            value_39 = value_38._read(0)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            value_37 = value_40
                        except PortableFault as value_41:
                            value_36 = value_41
                            value_37 = None
                        if value_36 is not None:
                            raise value_36
                        value_37._cell(9).value = True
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
                value_42 = local_t2p_l3_4724bf89c3_20.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8(state, capture0, _Cell(argument1))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                        value_47 = _Cell(value_46)
                        return value_44(value_47)
                    return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8), (state, capture0,))
                value_48 = _roots.keep(value_44(value_43))
                local_t2p_l6_67104717c4_48 = value_48
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_48)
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
                value_50 = local_t2p_l2_2f5406a576_12
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("Performance.prototype")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("now")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("value")
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l4_683efe3e44_22
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6_67104717c4_48
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = value_62.clone() if value_62 is not None else None
                        value_64 = _Cell(value_63)
                        return value_59(value_61, value_64)
                    return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6), (state, capture0, capture1,))
                value_65 = _roots.keep(value_59(value_56, value_58))
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_51, value_52, value_53, value_54, value_66)
                _stmt_stack[-1].append(value_67)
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
                value_68 = local_t2p_l2_2f5406a576_12
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("Performance.prototype")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("timeOrigin")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("get")
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l5_b0cb50bf84_26
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l6_67104717c4_48
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                def value_77(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_78 = capture0.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture1.get()
                        value_81 = value_80.clone() if value_80 is not None else None
                        value_82 = _Cell(value_81)
                        return value_77(value_79, value_82)
                    return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc), (state, capture0, capture1,))
                value_83 = _roots.keep(value_77(value_74, value_76))
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_69, value_70, value_71, value_72, value_84)
                _stmt_stack[-1].append(value_85)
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
                value_86 = _Cell("Window.global")
                _stmt_stack[-1].append(value_86)
                value_87 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_86)
                _stmt_stack[-1].append(value_87)
                local_t2p_l7_cf2c831fd4_87 = _roots.bind(_Cell(value_87))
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
                value_89 = local_t2p_l1_135d58562b_4.get()
                _stmt_stack[-1].append(value_89)
                value_90 = value_89.tag
                value_91 = value_90 == 7
                if value_91:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l8_73d7c64049_91 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_93 = local_t2p_l8_73d7c64049_91
                                    value_94 = local_t2p_l7_cf2c831fd4_87.get()
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    value_96 = len(value_95.cells)
                                    value_97 = int(value_96) & ((1 << 64) - 1)
                                    value_98 = float(value_97)
                                    value_99 = value_93 < value_98
                                    value_100 = value_99
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_100:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_101 = local_t2p_l7_cf2c831fd4_87.get()
                                        _stmt_stack[-1].append(value_101)
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = local_t2p_l8_73d7c64049_91
                                        value_104 = value_103
                                        if math.isnan(value_104):
                                            value_104 = 0
                                        elif math.isinf(value_104):
                                            value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                        else:
                                            value_104 = int(value_104)
                                        value_105 = int(value_104) & ((1 << 64) - 1)
                                        if value_105 < 0 or value_105 >= len(value_102.cells):
                                            raise PortableFault(1, None)
                                        value_106 = value_102.cells[value_105].get()
                                        _stmt_stack[-1].append(value_106)
                                        if value_106 is None:
                                            raise PortableFault(1, None)
                                        value_107 = value_106.get()
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = (value_107._fields[0].get() if value_107._addressed & (1 << 0) else value_107._fields[0])
                                        value_109 = value_108 == "performance"
                                        if value_109:
                                            def value_110():
                                                nonlocal local_t2p_l4_683efe3e44_22, local_t2p_l5_b0cb50bf84_26, local_t2p_l8_73d7c64049_91
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_111 = local_t2p_l7_cf2c831fd4_87.get()
                                                        if value_111 is None:
                                                            raise PortableFault(1, None)
                                                        value_112 = value_111.get()
                                                        value_113 = local_t2p_l8_73d7c64049_91
                                                        value_114 = value_113
                                                        if math.isnan(value_114):
                                                            value_114 = 0
                                                        elif math.isinf(value_114):
                                                            value_114 = ((1 << 64) - 1) if value_114 > 0 else 0
                                                        else:
                                                            value_114 = int(value_114)
                                                        value_115 = int(value_114) & ((1 << 64) - 1)
                                                        if value_115 < 0 or value_115 >= len(value_112.cells):
                                                            raise PortableFault(1, None)
                                                        value_116 = value_112.cells[value_115].get()
                                                        local_t2p_l9_48b1474cb7_116 = _roots.bind(_Cell(value_116))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l10_bfb1783f2d_117 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_119 = local_t2p_l10_bfb1783f2d_117
                                                                    value_120 = local_t2p_l1_135d58562b_4.get()
                                                                    if value_120.tag != 7:
                                                                        raise PortableFault(1, None)
                                                                    value_121 = value_120._read(0)
                                                                    if value_121 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_122 = value_121.get()
                                                                    value_123 = (value_122._fields[3].get() if value_122._addressed & (1 << 3) else value_122._fields[3])
                                                                    if value_123 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_124 = value_123.get()
                                                                    value_125 = len(value_124.cells)
                                                                    value_126 = int(value_125) & ((1 << 64) - 1)
                                                                    value_127 = float(value_126)
                                                                    value_128 = value_119 < value_127
                                                                    value_129 = value_128
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_129:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_130 = local_t2p_l1_135d58562b_4.get()
                                                                            if value_130.tag != 7:
                                                                                raise PortableFault(1, None)
                                                                            value_131 = value_130._read(0)
                                                                            if value_131 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_132 = value_131.get()
                                                                            value_133 = (value_132._fields[3].get() if value_132._addressed & (1 << 3) else value_132._fields[3])
                                                                            if value_133 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_134 = value_133.get()
                                                                            value_135 = local_t2p_l10_bfb1783f2d_117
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
                                                                            local_t2p_l11_3de17e38ad_138 = _roots.bind(_Cell(value_138))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_140 = local_t2p_l11_3de17e38ad_138.get()
                                                                            _stmt_stack[-1].append(value_140)
                                                                            if value_140 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_141 = value_140.get()
                                                                            _stmt_stack[-1].append(value_141)
                                                                            value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                                                                            _stmt_stack[-1].append(value_142)
                                                                            value_143 = value_142.tag
                                                                            value_144 = value_143 == 4
                                                                            value_145 = value_144
                                                                            if value_144:
                                                                                value_146 = local_t2p_l11_3de17e38ad_138.get()
                                                                                _stmt_stack[-1].append(value_146)
                                                                                if value_146 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_147 = value_146.get()
                                                                                _stmt_stack[-1].append(value_147)
                                                                                value_148 = (value_147._fields[0].get() if value_147._addressed & (1 << 0) else value_147._fields[0])
                                                                                _stmt_stack[-1].append(value_148)
                                                                                if value_148.tag != 4:
                                                                                    raise PortableFault(1, None)
                                                                                value_149 = value_148._read(0)
                                                                                value_150 = value_149 == "performance"
                                                                                value_145 = value_150
                                                                            if value_145:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_151 = local_t2p_l1_135d58562b_4.get()
                                                                                        _stmt_stack[-1].append(value_151)
                                                                                        value_152 = _Cell(value_151)
                                                                                        _stmt_stack[-1].append(value_152)
                                                                                        def value_153(capture0):
                                                                                            def invoke(argument1):
                                                                                                return fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba(state, capture0, _Cell(argument1))
                                                                                            def clone():
                                                                                                value_154 = capture0.get()
                                                                                                value_155 = _storage._copy_e18b50ad06c684(value_154, True)
                                                                                                value_156 = _Cell(value_155)
                                                                                                return value_153(value_156)
                                                                                            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba), (state, capture0,))
                                                                                        value_157 = _roots.keep(value_153(value_152))
                                                                                        local_t2p_l12_ce5cecb714_157 = _roots.bind(_Cell(value_157))
                                                                                    with _roots.heap.statement_context:
                                                                                        value_159 = None
                                                                                        try:
                                                                                            value_161 = local_t2p_l11_3de17e38ad_138.get()
                                                                                            _stmt_stack[-1].append(value_161)
                                                                                            if value_161 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_162 = value_161.get()
                                                                                            _stmt_stack[-1].append(value_162)
                                                                                            value_160 = value_162
                                                                                        except PortableFault as value_163:
                                                                                            value_159 = value_163
                                                                                            value_160 = None
                                                                                        value_164 = local_t2p_l9_48b1474cb7_116.get()
                                                                                        _stmt_stack[-1].append(value_164)
                                                                                        if value_164 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_165 = value_164.get()
                                                                                        _stmt_stack[-1].append(value_165)
                                                                                        value_166 = (value_165._fields[8].get() if value_165._addressed & (1 << 8) else value_165._fields[8])
                                                                                        value_167 = _Cell(value_166)
                                                                                        _stmt_stack[-1].append(value_167)
                                                                                        value_168 = local_t2p_l9_48b1474cb7_116.get()
                                                                                        _stmt_stack[-1].append(value_168)
                                                                                        if value_168 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_169 = value_168.get()
                                                                                        _stmt_stack[-1].append(value_169)
                                                                                        value_170 = (value_169._fields[9].get() if value_169._addressed & (1 << 9) else value_169._fields[9])
                                                                                        value_171 = _Cell(value_170)
                                                                                        _stmt_stack[-1].append(value_171)
                                                                                        value_172 = local_t2p_l9_48b1474cb7_116.get()
                                                                                        _stmt_stack[-1].append(value_172)
                                                                                        if value_172 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_173 = value_172.get()
                                                                                        _stmt_stack[-1].append(value_173)
                                                                                        value_174 = (value_173._fields[10].get() if value_173._addressed & (1 << 10) else value_173._fields[10])
                                                                                        value_175 = _Cell(value_174)
                                                                                        _stmt_stack[-1].append(value_175)
                                                                                        value_176 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_176)
                                                                                        value_177 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_177)
                                                                                        value_178 = local_t2p_l3_4724bf89c3_20.get()
                                                                                        _stmt_stack[-1].append(value_178)
                                                                                        value_179 = _Cell(value_178)
                                                                                        _stmt_stack[-1].append(value_179)
                                                                                        value_180 = local_t2p_l12_ce5cecb714_157.get()
                                                                                        _stmt_stack[-1].append(value_180)
                                                                                        value_181 = _Cell(value_180)
                                                                                        _stmt_stack[-1].append(value_181)
                                                                                        def value_182(capture0, capture1):
                                                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                                                return fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                            def clone():
                                                                                                value_183 = capture0.get()
                                                                                                value_184 = _storage._copy_e18b50ad06c684(value_183, True)
                                                                                                value_185 = _Cell(value_184)
                                                                                                value_186 = capture1.get()
                                                                                                value_187 = value_186.clone() if value_186 is not None else None
                                                                                                value_188 = _Cell(value_187)
                                                                                                return value_182(value_185, value_188)
                                                                                            return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c), (state, capture0, capture1,))
                                                                                        value_189 = _roots.keep(value_182(value_179, value_181))
                                                                                        value_190 = _Cell(value_189)
                                                                                        _stmt_stack[-1].append(value_190)
                                                                                        value_191 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_167, value_171, value_175, value_176, value_177, value_190)
                                                                                        _stmt_stack[-1].append(value_191)
                                                                                        if value_159 is not None:
                                                                                            raise value_159
                                                                                        value_160._cell(2).value = value_191
                                                                                    with _roots.heap.statement_context:
                                                                                        value_192 = local_t2p_l9_48b1474cb7_116.get()
                                                                                        _stmt_stack[-1].append(value_192)
                                                                                        if value_192 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_193 = value_192.get()
                                                                                        _stmt_stack[-1].append(value_193)
                                                                                        value_194 = (value_193._fields[13].get() if value_193._addressed & (1 << 13) else value_193._fields[13])
                                                                                        value_195 = value_194 != ""
                                                                                        if value_195:
                                                                                            def value_196():
                                                                                                nonlocal local_t2p_l10_bfb1783f2d_117, local_t2p_l4_683efe3e44_22, local_t2p_l5_b0cb50bf84_26, local_t2p_l8_73d7c64049_91
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_197 = None
                                                                                                    try:
                                                                                                        value_199 = local_t2p_l11_3de17e38ad_138.get()
                                                                                                        _stmt_stack[-1].append(value_199)
                                                                                                        if value_199 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_200 = value_199.get()
                                                                                                        _stmt_stack[-1].append(value_200)
                                                                                                        value_198 = value_200
                                                                                                    except PortableFault as value_201:
                                                                                                        value_197 = value_201
                                                                                                        value_198 = None
                                                                                                    value_202 = local_t2p_l9_48b1474cb7_116.get()
                                                                                                    _stmt_stack[-1].append(value_202)
                                                                                                    if value_202 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_203 = value_202.get()
                                                                                                    _stmt_stack[-1].append(value_203)
                                                                                                    value_204 = (value_203._fields[11].get() if value_203._addressed & (1 << 11) else value_203._fields[11])
                                                                                                    value_205 = _Cell(value_204)
                                                                                                    _stmt_stack[-1].append(value_205)
                                                                                                    value_206 = local_t2p_l9_48b1474cb7_116.get()
                                                                                                    _stmt_stack[-1].append(value_206)
                                                                                                    if value_206 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_207 = value_206.get()
                                                                                                    _stmt_stack[-1].append(value_207)
                                                                                                    value_208 = (value_207._fields[12].get() if value_207._addressed & (1 << 12) else value_207._fields[12])
                                                                                                    value_209 = _Cell(value_208)
                                                                                                    _stmt_stack[-1].append(value_209)
                                                                                                    value_210 = local_t2p_l9_48b1474cb7_116.get()
                                                                                                    _stmt_stack[-1].append(value_210)
                                                                                                    if value_210 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_211 = value_210.get()
                                                                                                    _stmt_stack[-1].append(value_211)
                                                                                                    value_212 = (value_211._fields[13].get() if value_211._addressed & (1 << 13) else value_211._fields[13])
                                                                                                    value_213 = _Cell(value_212)
                                                                                                    _stmt_stack[-1].append(value_213)
                                                                                                    value_214 = _Cell(False)
                                                                                                    _stmt_stack[-1].append(value_214)
                                                                                                    value_215 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_215)
                                                                                                    value_216 = local_t2p_l1_135d58562b_4.get()
                                                                                                    _stmt_stack[-1].append(value_216)
                                                                                                    value_217 = _Cell(value_216)
                                                                                                    _stmt_stack[-1].append(value_217)
                                                                                                    value_218 = local_t2p_l9_48b1474cb7_116.get()
                                                                                                    _stmt_stack[-1].append(value_218)
                                                                                                    value_219 = _Cell(value_218)
                                                                                                    _stmt_stack[-1].append(value_219)
                                                                                                    value_220 = local_t2p_l12_ce5cecb714_157.get()
                                                                                                    _stmt_stack[-1].append(value_220)
                                                                                                    value_221 = _Cell(value_220)
                                                                                                    _stmt_stack[-1].append(value_221)
                                                                                                    def value_222(capture0, capture1, capture2):
                                                                                                        def invoke(argument3, argument4, argument5, argument6):
                                                                                                            return fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                                                                        def clone():
                                                                                                            value_223 = capture0.get()
                                                                                                            value_224 = _storage._copy_e18b50ad06c684(value_223, True)
                                                                                                            value_225 = _Cell(value_224)
                                                                                                            value_226 = capture1.get()
                                                                                                            value_227 = _Cell(value_226)
                                                                                                            value_228 = capture2.get()
                                                                                                            value_229 = value_228.clone() if value_228 is not None else None
                                                                                                            value_230 = _Cell(value_229)
                                                                                                            return value_222(value_225, value_227, value_230)
                                                                                                        return _Function(fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531, invoke, clone, state._function_code(fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531), (state, capture0, capture1, capture2,))
                                                                                                    value_231 = _roots.keep(value_222(value_217, value_219, value_221))
                                                                                                    value_232 = _Cell(value_231)
                                                                                                    _stmt_stack[-1].append(value_232)
                                                                                                    value_233 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_205, value_209, value_213, value_214, value_215, value_232)
                                                                                                    _stmt_stack[-1].append(value_233)
                                                                                                    if value_197 is not None:
                                                                                                        raise value_197
                                                                                                    value_198._cell(3).value = value_233
                                                                                            value_196()
                                                                                        else:
                                                                                            pass
                                                                                    try:
                                                                                        value_234 = None
                                                                                        try:
                                                                                            value_236 = local_t2p_l11_3de17e38ad_138.get()
                                                                                            if value_236 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_237 = value_236.get()
                                                                                            value_235 = value_237
                                                                                        except PortableFault as value_238:
                                                                                            value_234 = value_238
                                                                                            value_235 = None
                                                                                        if value_234 is not None:
                                                                                            raise value_234
                                                                                        value_235._cell(8).value = ""
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_239 = local_t2p_l3_4724bf89c3_20.get()
                                                                                        _stmt_stack[-1].append(value_239)
                                                                                        raise _Return(value_239)
                                                                            else:
                                                                                pass
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_240 = local_t2p_l10_bfb1783f2d_117
                                                                        value_241 = value_240 + 1.0
                                                                        local_t2p_l10_bfb1783f2d_117 = value_241
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                            value_110()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_242 = local_t2p_l8_73d7c64049_91
                                        value_243 = value_242 + 1.0
                                        local_t2p_l8_73d7c64049_91 = value_243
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
                value_244 = _Cell("t2p: original browser performance descriptor missing")
                _stmt_stack[-1].append(value_244)
                value_245 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_244)
                _stmt_stack[-1].append(value_245)
                _roots.operands[0].append(value_245)
                return value_245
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
def fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1) -> None:
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_a0237c15e8 = True
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14_1e0578a88a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_4, value_6)
                value_8 = not (value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_9)
                        _stmt_stack[-1].append(value_10)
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
def fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6, unit_302496467c1c, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8de9e176c6 = True
    with state._heap.frame(state, (local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l16_0ee134e0ea_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l17_abcbcd630c_2.get()
                _stmt_stack[-1].append(value_6)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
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
                value_8 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                value_9 = local_t2p_l15_c11a0aeb31_0.get()
                value_10 = value_8 - value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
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
def fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_8d8de894fc = True
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l20_414de710bd_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l21_5df930dc86_2.get()
                _stmt_stack[-1].append(value_6)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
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
                value_8 = local_t2p_l19_4c1a73dcb3_0.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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
def fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1) -> None:
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_252e169dba = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24_80c640f929_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l24_80c640f929_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 != 1
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l24_80c640f929_1.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l23_70c7383ef8_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_12, value_14)
                    value_16 = not (value_15)
                    value_10 = value_16
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_17)
                        _stmt_stack[-1].append(value_18)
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

def fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, local_t2p_l30_f4b3324412_5):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_0e4a2b5b3c"
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, local_t2p_l30_f4b3324412_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l26_3953cfda15_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l29_4c5d1997b2_4.get()
                _stmt_stack[-1].append(value_8)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_9 = value_7.invoke(value_8)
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
                value_10 = local_t2p_l25_e68f9c066f_0.get()
                _roots.operands[0].append(value_10)
                return value_10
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
def fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, local_t2p_l36_817f2a98e4_5, local_t2p_l37_91a9f6584d_6):
    "Generated function: fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531"
    global _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_performance_ts_t2p_static_f97f17d531 = True
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, local_t2p_l36_817f2a98e4_5, local_t2p_l37_91a9f6584d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l33_2273933e52_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l36_817f2a98e4_5.get()
                _stmt_stack[-1].append(value_9)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_10 = value_8.invoke(value_9)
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
                value_11 = local_t2p_l31_c45a39a612_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 == 7
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l31_c45a39a612_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14.tag != 7:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("performance")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l37_91a9f6584d_6.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(0.0)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l32_adacdc6612_1.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(True)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l32_adacdc6612_1.get()
                        _stmt_stack[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_16, value_19, value_24, value_28, value_29, value_33)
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
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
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
