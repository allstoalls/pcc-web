# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda = False
def fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda(state, local_t2p_l0_f2d30b3280_0):
    "Generated function: fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda"
    global _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda, unit_1b146fe98089, unit_232313f05355, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Navigator")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1_135d58562b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1_135d58562b_8)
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
                value_10 = local_t2p_l1_135d58562b_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2_2f5406a576_16 = _roots.bind(_Cell(value_16))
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
                value_18 = local_t2p_l0_f2d30b3280_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                local_t2p_l3_4724bf89c3_20 = _roots.bind(_Cell(value_20))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2_2f5406a576_16.get()
                _stmt_stack[-1].append(value_22)
                value_23 = value_22.tag
                value_24 = value_23 == 7
                if value_24:
                    try:
                        value_25 = None
                        try:
                            value_27 = local_t2p_l2_2f5406a576_16.get()
                            if value_27.tag != 7:
                                raise PortableFault(1, None)
                            value_28 = value_27._read(0)
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_26 = value_29
                        except PortableFault as value_30:
                            value_25 = value_30
                            value_26 = None
                        if value_25 is not None:
                            raise value_25
                        value_26._cell(9).value = True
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
                value_31 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("Scheduling")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l4_683efe3e44_37 = value_37
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_37)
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
                value_39 = local_t2p_l4_683efe3e44_37
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_40, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l5_b0cb50bf84_45 = value_45
                _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_45)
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
                value_47 = local_t2p_l5_b0cb50bf84_45
                value_48 = value_47.tag
                value_49 = value_48 == 7
                if value_49:
                    try:
                        value_50 = None
                        try:
                            value_52 = local_t2p_l5_b0cb50bf84_45
                            if value_52.tag != 7:
                                raise PortableFault(1, None)
                            value_53 = value_52._read(0)
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            value_51 = value_54
                        except PortableFault as value_55:
                            value_50 = value_55
                            value_51 = None
                        if value_50 is not None:
                            raise value_50
                        value_51._cell(9).value = True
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
                value_56 = local_t2p_l1_135d58562b_8
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("Navigator.prototype")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("scheduling")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("get")
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l2_2f5406a576_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l5_b0cb50bf84_45
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _storage._copy_e18b50ad06c684(value_66, True)
                        value_68 = _Cell(value_67)
                        value_69 = capture1.get()
                        value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                        value_71 = _Cell(value_70)
                        return value_65(value_68, value_71)
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097), (state, capture0, capture1,))
                value_72 = _roots.keep(value_65(value_62, value_64))
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_57, value_58, value_59, value_60, value_73)
                _stmt_stack[-1].append(value_74)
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
                value_75 = local_t2p_l4_683efe3e44_37
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("Scheduling.prototype")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("isInputPending")
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("value")
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l5_b0cb50bf84_45
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                def value_82(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_83 = capture0.get()
                        value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                        value_85 = _Cell(value_84)
                        return value_82(value_85)
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09), (state, capture0,))
                value_86 = _roots.keep(value_82(value_81))
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_76, value_77, value_78, value_79, value_87)
                _stmt_stack[-1].append(value_88)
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
                value_89 = local_t2p_l1_135d58562b_8
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("Navigator.prototype")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("userAgent")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("get")
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l2_2f5406a576_16.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                def value_96(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_97 = capture0.get()
                        value_98 = _storage._copy_e18b50ad06c684(value_97, True)
                        value_99 = _Cell(value_98)
                        return value_96(value_99)
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f), (state, capture0,))
                value_100 = _roots.keep(value_96(value_95))
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_90, value_91, value_92, value_93, value_101)
                _stmt_stack[-1].append(value_102)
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
                def value_103():
                    def invoke():
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640(state)
                    def clone():
                        return value_103()
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640), (state, ))
                value_104 = _roots.keep(value_103())
                local_t2p_l6_67104717c4_104 = value_104
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_104)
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
                value_106 = local_t2p_l6_67104717c4_104
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106.invoke()
                _stmt_stack[-1].append(value_107)
                local_t2p_l7_cf2c831fd4_107 = value_107
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_107)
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
                        value_109 = [_Cell(item) for item in ("platform", "language", "languages", "onLine", "maxTouchPoints",)]
                        value_110 = _Vector(value_109, 5)
                        local_t2p_l8_73d7c64049_110 = _roots.bind(_Cell(value_110))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = _roots.keep(local_t2p_l8_73d7c64049_110)
                    value_113 = value_112
                local_t2p_l9_48b1474cb7_113 = value_113
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_113)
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
                    local_t2p_l10_bfb1783f2d_114 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_116 = local_t2p_l10_bfb1783f2d_114
                            value_117 = local_t2p_l9_48b1474cb7_113
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117.get()
                            value_119 = len(value_118.cells)
                            value_120 = int(value_119) & ((1 << 64) - 1)
                            value_121 = float(value_120)
                            value_122 = value_116 < value_121
                            value_123 = value_122
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_123:
                            break
                        try:
                            try:
                                value_124 = local_t2p_l9_48b1474cb7_113
                                if value_124 is None:
                                    raise PortableFault(1, None)
                                value_125 = value_124.get()
                                value_126 = local_t2p_l10_bfb1783f2d_114
                                value_127 = value_126
                                if math.isnan(value_127):
                                    value_127 = 0
                                elif math.isinf(value_127):
                                    value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                else:
                                    value_127 = int(value_127)
                                value_128 = int(value_127) & ((1 << 64) - 1)
                                if value_128 < 0 or value_128 >= len(value_125.cells):
                                    raise PortableFault(1, None)
                                value_129 = value_125.cells[value_128].get()
                                local_t2p_l11_3de17e38ad_129 = value_129
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_131 = local_t2p_l1_135d58562b_8
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = _Cell("Navigator.prototype")
                                _stmt_stack[-1].append(value_133)
                                value_134 = local_t2p_l11_3de17e38ad_129
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell("get")
                                _stmt_stack[-1].append(value_136)
                                value_137 = local_t2p_l2_2f5406a576_16.get()
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l6_67104717c4_104
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = local_t2p_l7_cf2c831fd4_107
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = local_t2p_l11_3de17e38ad_129
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                def value_145(capture0, capture1, capture2, capture3):
                                    def invoke(argument4, argument5):
                                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_146 = capture0.get()
                                        value_147 = _storage._copy_e18b50ad06c684(value_146, True)
                                        value_148 = _Cell(value_147)
                                        value_149 = capture1.get()
                                        value_150 = value_149.clone() if value_149 is not None else None
                                        value_151 = _Cell(value_150)
                                        value_152 = capture2.get()
                                        value_153 = _storage._copy_e18b50ad06c684(value_152, True)
                                        value_154 = _Cell(value_153)
                                        value_155 = capture3.get()
                                        value_156 = _Cell(value_155)
                                        return value_145(value_148, value_151, value_154, value_156)
                                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed), (state, capture0, capture1, capture2, capture3,))
                                value_157 = _roots.keep(value_145(value_138, value_140, value_142, value_144))
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_132, value_133, value_135, value_136, value_158)
                                _stmt_stack[-1].append(value_159)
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
                                value_160 = local_t2p_l10_bfb1783f2d_114
                                value_161 = value_160 + 1.0
                                local_t2p_l10_bfb1783f2d_114 = value_161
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
                value_162 = _Cell("Window.global")
                _stmt_stack[-1].append(value_162)
                value_163 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_162)
                _stmt_stack[-1].append(value_163)
                local_t2p_l12_ce5cecb714_163 = _roots.bind(_Cell(value_163))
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
                value_165 = local_t2p_l3_4724bf89c3_20.get()
                _stmt_stack[-1].append(value_165)
                value_166 = value_165.tag
                value_167 = value_166 == 7
                if value_167:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l13_7c5e0b83ce_167 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_169 = local_t2p_l13_7c5e0b83ce_167
                                    value_170 = local_t2p_l12_ce5cecb714_163.get()
                                    if value_170 is None:
                                        raise PortableFault(1, None)
                                    value_171 = value_170.get()
                                    value_172 = len(value_171.cells)
                                    value_173 = int(value_172) & ((1 << 64) - 1)
                                    value_174 = float(value_173)
                                    value_175 = value_169 < value_174
                                    value_176 = value_175
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_176:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_177 = local_t2p_l12_ce5cecb714_163.get()
                                        _stmt_stack[-1].append(value_177)
                                        if value_177 is None:
                                            raise PortableFault(1, None)
                                        value_178 = value_177.get()
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = local_t2p_l13_7c5e0b83ce_167
                                        value_180 = value_179
                                        if math.isnan(value_180):
                                            value_180 = 0
                                        elif math.isinf(value_180):
                                            value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                                        else:
                                            value_180 = int(value_180)
                                        value_181 = int(value_180) & ((1 << 64) - 1)
                                        if value_181 < 0 or value_181 >= len(value_178.cells):
                                            raise PortableFault(1, None)
                                        value_182 = value_178.cells[value_181].get()
                                        _stmt_stack[-1].append(value_182)
                                        if value_182 is None:
                                            raise PortableFault(1, None)
                                        value_183 = value_182.get()
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = (value_183._fields[0].get() if value_183._addressed & (1 << 0) else value_183._fields[0])
                                        value_185 = value_184 == "navigator"
                                        if value_185:
                                            def value_186():
                                                nonlocal local_t2p_l13_7c5e0b83ce_167
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_187 = local_t2p_l12_ce5cecb714_163.get()
                                                        if value_187 is None:
                                                            raise PortableFault(1, None)
                                                        value_188 = value_187.get()
                                                        value_189 = local_t2p_l13_7c5e0b83ce_167
                                                        value_190 = value_189
                                                        if math.isnan(value_190):
                                                            value_190 = 0
                                                        elif math.isinf(value_190):
                                                            value_190 = ((1 << 64) - 1) if value_190 > 0 else 0
                                                        else:
                                                            value_190 = int(value_190)
                                                        value_191 = int(value_190) & ((1 << 64) - 1)
                                                        if value_191 < 0 or value_191 >= len(value_188.cells):
                                                            raise PortableFault(1, None)
                                                        value_192 = value_188.cells[value_191].get()
                                                        local_t2p_l14_1e0578a88a_192 = value_192
                                                        _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_192)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l15_c11a0aeb31_193 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_195 = local_t2p_l15_c11a0aeb31_193
                                                                    value_196 = local_t2p_l3_4724bf89c3_20.get()
                                                                    if value_196.tag != 7:
                                                                        raise PortableFault(1, None)
                                                                    value_197 = value_196._read(0)
                                                                    if value_197 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_198 = value_197.get()
                                                                    value_199 = (value_198._fields[3].get() if value_198._addressed & (1 << 3) else value_198._fields[3])
                                                                    if value_199 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_200 = value_199.get()
                                                                    value_201 = len(value_200.cells)
                                                                    value_202 = int(value_201) & ((1 << 64) - 1)
                                                                    value_203 = float(value_202)
                                                                    value_204 = value_195 < value_203
                                                                    value_205 = value_204
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_205:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_206 = local_t2p_l3_4724bf89c3_20.get()
                                                                            if value_206.tag != 7:
                                                                                raise PortableFault(1, None)
                                                                            value_207 = value_206._read(0)
                                                                            if value_207 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_208 = value_207.get()
                                                                            value_209 = (value_208._fields[3].get() if value_208._addressed & (1 << 3) else value_208._fields[3])
                                                                            if value_209 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_210 = value_209.get()
                                                                            value_211 = local_t2p_l15_c11a0aeb31_193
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
                                                                            value_214 = value_210.cells[value_213].get()
                                                                            local_t2p_l16_0ee134e0ea_214 = value_214
                                                                            _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_214)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_216 = local_t2p_l16_0ee134e0ea_214
                                                                            if value_216 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_217 = value_216.get()
                                                                            _stmt_stack[-1].append(value_217)
                                                                            value_218 = (value_217._fields[0].get() if value_217._addressed & (1 << 0) else value_217._fields[0])
                                                                            _stmt_stack[-1].append(value_218)
                                                                            value_219 = value_218.tag
                                                                            value_220 = value_219 == 4
                                                                            value_221 = value_220
                                                                            if value_220:
                                                                                value_222 = local_t2p_l16_0ee134e0ea_214
                                                                                if value_222 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_223 = value_222.get()
                                                                                _stmt_stack[-1].append(value_223)
                                                                                value_224 = (value_223._fields[0].get() if value_223._addressed & (1 << 0) else value_223._fields[0])
                                                                                _stmt_stack[-1].append(value_224)
                                                                                if value_224.tag != 4:
                                                                                    raise PortableFault(1, None)
                                                                                value_225 = value_224._read(0)
                                                                                value_226 = value_225 == "navigator"
                                                                                value_221 = value_226
                                                                            if value_221:
                                                                                with _roots.heap.statement_context:
                                                                                    value_227 = None
                                                                                    try:
                                                                                        value_229 = local_t2p_l16_0ee134e0ea_214
                                                                                        if value_229 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_230 = value_229.get()
                                                                                        _stmt_stack[-1].append(value_230)
                                                                                        value_228 = value_230
                                                                                    except PortableFault as value_231:
                                                                                        value_227 = value_231
                                                                                        value_228 = None
                                                                                    value_232 = local_t2p_l14_1e0578a88a_192
                                                                                    if value_232 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_233 = value_232.get()
                                                                                    _stmt_stack[-1].append(value_233)
                                                                                    value_234 = (value_233._fields[8].get() if value_233._addressed & (1 << 8) else value_233._fields[8])
                                                                                    value_235 = _Cell(value_234)
                                                                                    _stmt_stack[-1].append(value_235)
                                                                                    value_236 = local_t2p_l14_1e0578a88a_192
                                                                                    if value_236 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_237 = value_236.get()
                                                                                    _stmt_stack[-1].append(value_237)
                                                                                    value_238 = (value_237._fields[9].get() if value_237._addressed & (1 << 9) else value_237._fields[9])
                                                                                    value_239 = _Cell(value_238)
                                                                                    _stmt_stack[-1].append(value_239)
                                                                                    value_240 = local_t2p_l14_1e0578a88a_192
                                                                                    if value_240 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_241 = value_240.get()
                                                                                    _stmt_stack[-1].append(value_241)
                                                                                    value_242 = (value_241._fields[10].get() if value_241._addressed & (1 << 10) else value_241._fields[10])
                                                                                    value_243 = _Cell(value_242)
                                                                                    _stmt_stack[-1].append(value_243)
                                                                                    value_244 = _Cell(False)
                                                                                    _stmt_stack[-1].append(value_244)
                                                                                    value_245 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_245)
                                                                                    value_246 = local_t2p_l2_2f5406a576_16.get()
                                                                                    _stmt_stack[-1].append(value_246)
                                                                                    value_247 = _Cell(value_246)
                                                                                    _stmt_stack[-1].append(value_247)
                                                                                    value_248 = local_t2p_l3_4724bf89c3_20.get()
                                                                                    _stmt_stack[-1].append(value_248)
                                                                                    value_249 = _Cell(value_248)
                                                                                    _stmt_stack[-1].append(value_249)
                                                                                    def value_250(capture0, capture1):
                                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                                            return fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                        def clone():
                                                                                            value_251 = capture0.get()
                                                                                            value_252 = _storage._copy_e18b50ad06c684(value_251, True)
                                                                                            value_253 = _Cell(value_252)
                                                                                            value_254 = capture1.get()
                                                                                            value_255 = _storage._copy_e18b50ad06c684(value_254, True)
                                                                                            value_256 = _Cell(value_255)
                                                                                            return value_250(value_253, value_256)
                                                                                        return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18), (state, capture0, capture1,))
                                                                                    value_257 = _roots.keep(value_250(value_247, value_249))
                                                                                    value_258 = _Cell(value_257)
                                                                                    _stmt_stack[-1].append(value_258)
                                                                                    value_259 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_235, value_239, value_243, value_244, value_245, value_258)
                                                                                    _stmt_stack[-1].append(value_259)
                                                                                    if value_227 is not None:
                                                                                        raise value_227
                                                                                    value_228._cell(2).value = value_259
                                                                                try:
                                                                                    value_260 = None
                                                                                    try:
                                                                                        value_262 = local_t2p_l16_0ee134e0ea_214
                                                                                        if value_262 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_263 = value_262.get()
                                                                                        value_261 = value_263
                                                                                    except PortableFault as value_264:
                                                                                        value_260 = value_264
                                                                                        value_261 = None
                                                                                    if value_260 is not None:
                                                                                        raise value_260
                                                                                    value_261._cell(8).value = ""
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_265 = local_t2p_l2_2f5406a576_16.get()
                                                                                    _stmt_stack[-1].append(value_265)
                                                                                    raise _Return(value_265)
                                                                            else:
                                                                                pass
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_266 = local_t2p_l15_c11a0aeb31_193
                                                                        value_267 = value_266 + 1.0
                                                                        local_t2p_l15_c11a0aeb31_193 = value_267
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                            value_186()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_268 = local_t2p_l13_7c5e0b83ce_167
                                        value_269 = value_268 + 1.0
                                        local_t2p_l13_7c5e0b83ce_167 = value_269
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
                value_270 = _Cell("t2p: original browser navigator descriptor missing")
                _stmt_stack[-1].append(value_270)
                value_271 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_270)
                _stmt_stack[-1].append(value_271)
                _roots.operands[0].append(value_271)
                return value_271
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

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097 = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097 = True
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l19_4c1a73dcb3_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_6, value_8)
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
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
                value_13 = local_t2p_l18_8601e4b9fd_1.get()
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09 = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09, unit_232313f05355, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09 = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l22_ac72df1520_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l21_5df930dc86_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_5, value_7)
                value_9 = not (value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_10)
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
                value_12 = _Cell("t2p: browser pending-input query needs its native input owner")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_12)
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

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f, unit_232313f05355, unit_3e8550d7330a, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l25_e68f9c066f_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24_80c640f929_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_5, value_7)
                value_9 = not (value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_10)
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
                value_12 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_e57f78f2a4(state)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640 = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640(state):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640, unit_232313f05355, unit_3e8550d7330a, unit_51fda80c043a, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_9945504e2d(state)
                _stmt_stack[-1].append(value_1)
                local_t2p_l27_bbe1d21ecf_1 = value_1
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_1)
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
                        value_3 = _Vector([], 0)
                        local_t2p_l28_fa5f01525c_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l28_fa5f01525c_3)
                    value_6 = value_5
                local_t2p_l29_4c5d1997b2_6 = value_6
                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_6)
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
                    local_t2p_l30_f4b3324412_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l30_f4b3324412_7
                            value_10 = local_t2p_l27_bbe1d21ecf_1
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l29_4c5d1997b2_6
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l27_bbe1d21ecf_1
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l30_f4b3324412_7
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
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = value_18.capacity
                                try:
                                    value_18.cells.append(_Cell(value_26))
                                    value_28 = len(value_18.cells)
                                    value_18.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                                    if value_18.capacity != value_27:
                                        value_18.owner = object()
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
                                value_29 = local_t2p_l30_f4b3324412_7
                                value_30 = value_29 + 1.0
                                local_t2p_l30_f4b3324412_7 = value_30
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
                value_31 = local_t2p_l29_4c5d1997b2_6
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l31_c45a39a612_33 = value_33
                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_33)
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
                value_35 = local_t2p_l31_c45a39a612_33
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsArrayFreeze_62734____27703d89c4(state, value_36)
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
                value_38 = local_t2p_l31_c45a39a612_33
                _roots.operands[0].append(value_38)
                return value_38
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

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3, local_t2p_l36_817f2a98e4_4, local_t2p_l37_91a9f6584d_5):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed, unit_232313f05355, unit_3e8550d7330a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed = True
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3, local_t2p_l36_817f2a98e4_4, local_t2p_l37_91a9f6584d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l36_817f2a98e4_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l32_adacdc6612_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_8, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = local_t2p_l35_b2aa569bbd_3.get()
                value_16 = value_15 == "maxTouchPoints"
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_e336f7698d(state)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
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
                value_20 = local_t2p_l35_b2aa569bbd_3.get()
                value_21 = value_20 == "platform"
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_2439347a3a(state)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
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
                value_25 = local_t2p_l35_b2aa569bbd_3.get()
                value_26 = value_25 == "language"
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_9945504e2d(state)
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = 0.0
                        if math.isnan(value_29):
                            value_29 = 0
                        elif math.isinf(value_29):
                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                        else:
                            value_29 = int(value_29)
                        value_30 = int(value_29) & ((1 << 64) - 1)
                        if value_30 < 0 or value_30 >= len(value_28.cells):
                            raise PortableFault(1, None)
                        value_31 = value_28.cells[value_30].get()
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        _roots.operands[0].append(value_33)
                        return value_33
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
                value_34 = local_t2p_l35_b2aa569bbd_3.get()
                value_35 = value_34 == "languages"
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_e4abe28ba7(state)
                        if value_36:
                            value_38 = local_t2p_l34_ff37ecc8ca_2.get()
                            _stmt_stack[-1].append(value_38)
                            value_37 = value_38
                        else:
                            value_39 = local_t2p_l33_2273933e52_1.get()
                            _stmt_stack[-1].append(value_39)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.invoke()
                            _stmt_stack[-1].append(value_40)
                            value_37 = value_40
                        _roots.operands[0].append(value_37)
                        return value_37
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
                value_41 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_b258d7af7f(state)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_42)
                _stmt_stack[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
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

_linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18 = False
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18 = True
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l42_cf6373f4d7_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l42_cf6373f4d7_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l42_cf6373f4d7_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l39_f5e4bdac94_1.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_16, value_18)
                    value_20 = not (value_19)
                    value_14 = value_20
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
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
                value_23 = local_t2p_l38_1ba6fabe56_0.get()
                _roots.operands[0].append(value_23)
                return value_23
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
