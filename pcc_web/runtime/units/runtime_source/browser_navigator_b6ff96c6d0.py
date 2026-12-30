# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda = False
def fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda(state, local_t2p_l8908_c8c0b35b0a_0):
    "Generated function: fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda"
    global _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda, unit_1b146fe98089, unit_557cc4ea44b0, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_navigator_ts_jsBrowserNav_33d10e1dda = True
    with state._heap.frame(state, (local_t2p_l8908_c8c0b35b0a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8908_c8c0b35b0a_0.get()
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
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l8909_ec032a2af1_8 = value_8
                _roots.scopes[-1].append(local_t2p_l8909_ec032a2af1_8)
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
                value_10 = local_t2p_l8909_ec032a2af1_8
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l8910_176c488e7c_17 = _roots.bind(_Cell(value_17))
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
                value_19 = local_t2p_l8908_c8c0b35b0a_0.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                local_t2p_l8911_9c675bc20a_22 = _roots.bind(_Cell(value_22))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l8910_176c488e7c_17.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                value_26 = value_25 == 7
                if value_26:
                    try:
                        value_27 = None
                        try:
                            value_29 = local_t2p_l8910_176c488e7c_17.get()
                            if value_29.tag != 7:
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
                        value_28._cell(10).value = True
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
                value_33 = local_t2p_l8908_c8c0b35b0a_0.get()
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("Scheduling")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l8912_2a58d3321d_39 = value_39
                _roots.scopes[-1].append(local_t2p_l8912_2a58d3321d_39)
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
                value_41 = local_t2p_l8912_2a58d3321d_39
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_43, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l8913_812451319c_48 = value_48
                _roots.scopes[-1].append(local_t2p_l8913_812451319c_48)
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
                value_50 = local_t2p_l8913_812451319c_48
                value_51 = _storage._read_tag_722c8d56560652(value_50, _roots.operands[-1])
                value_52 = value_51 == 7
                if value_52:
                    try:
                        value_53 = None
                        try:
                            value_55 = local_t2p_l8913_812451319c_48
                            if value_55.tag != 7:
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
                        value_54._cell(10).value = True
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
                value_59 = local_t2p_l8909_ec032a2af1_8
                value_60 = _storage._copy_722c8d56560652(value_59, False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("Navigator.prototype")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("scheduling")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("get")
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l8910_176c488e7c_17.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _storage._copy_722c8d56560652(value_65, False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l8913_812451319c_48
                value_69 = _storage._copy_722c8d56560652(value_68, False)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                def value_71(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_72 = capture0.get()
                        value_73 = _storage._copy_722c8d56560652(value_72, True)
                        value_74 = _Cell(value_73)
                        value_75 = capture1.get()
                        value_76 = _storage._copy_722c8d56560652(value_75, True)
                        value_77 = _Cell(value_76)
                        return value_71(value_74, value_77)
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097), (state, capture0, capture1,))
                value_78 = _roots.keep(value_71(value_67, value_70))
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_61, value_62, value_63, value_64, value_79)
                _stmt_stack[-1].append(value_80)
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
                value_81 = local_t2p_l8912_2a58d3321d_39
                value_82 = _storage._copy_722c8d56560652(value_81, False)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("Scheduling.prototype")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("isInputPending")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("value")
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l8913_812451319c_48
                value_88 = _storage._copy_722c8d56560652(value_87, False)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                def value_90(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_91 = capture0.get()
                        value_92 = _storage._copy_722c8d56560652(value_91, True)
                        value_93 = _Cell(value_92)
                        return value_90(value_93)
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09), (state, capture0,))
                value_94 = _roots.keep(value_90(value_89))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_83, value_84, value_85, value_86, value_95)
                _stmt_stack[-1].append(value_96)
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
                value_97 = local_t2p_l8909_ec032a2af1_8
                value_98 = _storage._copy_722c8d56560652(value_97, False)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("Navigator.prototype")
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("userAgent")
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell("get")
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l8910_176c488e7c_17.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _storage._copy_722c8d56560652(value_103, False)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                def value_106(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_107 = capture0.get()
                        value_108 = _storage._copy_722c8d56560652(value_107, True)
                        value_109 = _Cell(value_108)
                        return value_106(value_109)
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f), (state, capture0,))
                value_110 = _roots.keep(value_106(value_105))
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_99, value_100, value_101, value_102, value_111)
                _stmt_stack[-1].append(value_112)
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
                def value_113():
                    def invoke():
                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640(state)
                    def clone():
                        return value_113()
                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640), (state, ))
                value_114 = _roots.keep(value_113())
                local_t2p_l8914_2fa843f554_114 = value_114
                _roots.scopes[-1].append(local_t2p_l8914_2fa843f554_114)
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
                value_116 = local_t2p_l8914_2fa843f554_114
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.invoke()
                _stmt_stack[-1].append(value_117)
                local_t2p_l8915_4367186418_117 = value_117
                _roots.scopes[-1].append(local_t2p_l8915_4367186418_117)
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
                        value_119 = [_Cell(item) for item in ("platform", "language", "languages", "onLine", "maxTouchPoints",)]
                        value_120 = _Vector(value_119, 5)
                        local_t2p_l8916_5d24e50c84_120 = _roots.bind(_Cell(value_120))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l8916_5d24e50c84_120)
                    value_123 = value_122
                local_t2p_l8917_b15abe6ca4_123 = value_123
                _roots.scopes[-1].append(local_t2p_l8917_b15abe6ca4_123)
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
                    local_t2p_l8918_dd96bd43fa_124 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_126 = local_t2p_l8918_dd96bd43fa_124
                            value_127 = local_t2p_l8917_b15abe6ca4_123
                            if value_127 is None:
                                raise PortableFault(1, None)
                            value_128 = value_127.get()
                            value_129 = len(value_128.cells)
                            value_130 = int(value_129) & ((1 << 64) - 1)
                            value_131 = float(value_130)
                            value_132 = value_126 < value_131
                            value_133 = value_132
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_133:
                            break
                        try:
                            try:
                                value_134 = local_t2p_l8917_b15abe6ca4_123
                                if value_134 is None:
                                    raise PortableFault(1, None)
                                value_135 = value_134.get()
                                value_136 = local_t2p_l8918_dd96bd43fa_124
                                value_137 = value_136
                                if math.isnan(value_137):
                                    value_137 = 0
                                elif math.isinf(value_137):
                                    value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                                else:
                                    value_137 = int(value_137)
                                value_138 = int(value_137) & ((1 << 64) - 1)
                                if value_138 < 0 or value_138 >= len(value_135.cells):
                                    raise PortableFault(1, None)
                                value_139 = value_135.cells[value_138].get()
                                local_t2p_l8919_3f4ba38eb8_139 = value_139
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_141 = local_t2p_l8909_ec032a2af1_8
                                value_142 = _storage._copy_722c8d56560652(value_141, False)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("Navigator.prototype")
                                _stmt_stack[-1].append(value_144)
                                value_145 = local_t2p_l8919_3f4ba38eb8_139
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell("get")
                                _stmt_stack[-1].append(value_147)
                                value_148 = local_t2p_l8910_176c488e7c_17.get()
                                _stmt_stack[-1].append(value_148)
                                value_149 = _storage._copy_722c8d56560652(value_148, False)
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = local_t2p_l8914_2fa843f554_114
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = local_t2p_l8915_4367186418_117
                                value_154 = _storage._copy_722c8d56560652(value_153, False)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = local_t2p_l8919_3f4ba38eb8_139
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                def value_158(capture0, capture1, capture2, capture3):
                                    def invoke(argument4, argument5):
                                        return fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_159 = capture0.get()
                                        value_160 = _storage._copy_722c8d56560652(value_159, True)
                                        value_161 = _Cell(value_160)
                                        value_162 = capture1.get()
                                        value_163 = value_162.clone() if value_162 is not None else None
                                        value_164 = _Cell(value_163)
                                        value_165 = capture2.get()
                                        value_166 = _storage._copy_722c8d56560652(value_165, True)
                                        value_167 = _Cell(value_166)
                                        value_168 = capture3.get()
                                        value_169 = _Cell(value_168)
                                        return value_158(value_161, value_164, value_167, value_169)
                                    return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed), (state, capture0, capture1, capture2, capture3,))
                                value_170 = _roots.keep(value_158(value_150, value_152, value_155, value_157))
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_143, value_144, value_146, value_147, value_171)
                                _stmt_stack[-1].append(value_172)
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
                                value_173 = local_t2p_l8918_dd96bd43fa_124
                                value_174 = value_173 + 1.0
                                local_t2p_l8918_dd96bd43fa_124 = value_174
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
                value_175 = _Cell("Window.global")
                _stmt_stack[-1].append(value_175)
                value_176 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_175)
                _stmt_stack[-1].append(value_176)
                local_t2p_l8920_3bfe4c911d_176 = _roots.bind(_Cell(value_176))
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
                value_178 = local_t2p_l8911_9c675bc20a_22.get()
                _stmt_stack[-1].append(value_178)
                value_179 = _storage._read_tag_722c8d56560652(value_178, _roots.operands[-1])
                value_180 = value_179 == 7
                if value_180:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l8921_9780b84d28_180 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_182 = local_t2p_l8921_9780b84d28_180
                                    value_183 = local_t2p_l8920_3bfe4c911d_176.get()
                                    if value_183 is None:
                                        raise PortableFault(1, None)
                                    value_184 = value_183.get()
                                    value_185 = len(value_184.cells)
                                    value_186 = int(value_185) & ((1 << 64) - 1)
                                    value_187 = float(value_186)
                                    value_188 = value_182 < value_187
                                    value_189 = value_188
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_189:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_190 = local_t2p_l8920_3bfe4c911d_176.get()
                                        _stmt_stack[-1].append(value_190)
                                        if value_190 is None:
                                            raise PortableFault(1, None)
                                        value_191 = value_190.get()
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = local_t2p_l8921_9780b84d28_180
                                        value_193 = value_192
                                        if math.isnan(value_193):
                                            value_193 = 0
                                        elif math.isinf(value_193):
                                            value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                                        else:
                                            value_193 = int(value_193)
                                        value_194 = int(value_193) & ((1 << 64) - 1)
                                        if value_194 < 0 or value_194 >= len(value_191.cells):
                                            raise PortableFault(1, None)
                                        value_195 = value_191.cells[value_194].get()
                                        _stmt_stack[-1].append(value_195)
                                        if value_195 is None:
                                            raise PortableFault(1, None)
                                        value_196 = value_195.get()
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = (value_196._fields[0].get() if value_196._addressed & (1 << 0) else value_196._fields[0])
                                        value_198 = value_197 == "navigator"
                                        if value_198:
                                            def value_199():
                                                nonlocal local_t2p_l8921_9780b84d28_180
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_200 = local_t2p_l8920_3bfe4c911d_176.get()
                                                        if value_200 is None:
                                                            raise PortableFault(1, None)
                                                        value_201 = value_200.get()
                                                        value_202 = local_t2p_l8921_9780b84d28_180
                                                        value_203 = value_202
                                                        if math.isnan(value_203):
                                                            value_203 = 0
                                                        elif math.isinf(value_203):
                                                            value_203 = ((1 << 64) - 1) if value_203 > 0 else 0
                                                        else:
                                                            value_203 = int(value_203)
                                                        value_204 = int(value_203) & ((1 << 64) - 1)
                                                        if value_204 < 0 or value_204 >= len(value_201.cells):
                                                            raise PortableFault(1, None)
                                                        value_205 = value_201.cells[value_204].get()
                                                        local_t2p_l8922_7eba133253_205 = value_205
                                                        _roots.scopes[-1].append(local_t2p_l8922_7eba133253_205)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l8923_0df9e52ff4_206 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_208 = local_t2p_l8923_0df9e52ff4_206
                                                                    value_209 = local_t2p_l8911_9c675bc20a_22.get()
                                                                    if value_209.tag != 7:
                                                                        raise PortableFault(1, None)
                                                                    value_210 = value_209._read(0)
                                                                    if value_210 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_211 = value_210.get()
                                                                    value_212 = (value_211._fields[3].get() if value_211._addressed & (1 << 3) else value_211._fields[3])
                                                                    if value_212 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_213 = value_212.get()
                                                                    value_214 = len(value_213.cells)
                                                                    value_215 = int(value_214) & ((1 << 64) - 1)
                                                                    value_216 = float(value_215)
                                                                    value_217 = value_208 < value_216
                                                                    value_218 = value_217
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_218:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_219 = local_t2p_l8911_9c675bc20a_22.get()
                                                                            if value_219.tag != 7:
                                                                                raise PortableFault(1, None)
                                                                            value_220 = value_219._read(0)
                                                                            if value_220 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_221 = value_220.get()
                                                                            value_222 = (value_221._fields[3].get() if value_221._addressed & (1 << 3) else value_221._fields[3])
                                                                            if value_222 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_223 = value_222.get()
                                                                            value_224 = local_t2p_l8923_0df9e52ff4_206
                                                                            value_225 = value_224
                                                                            if math.isnan(value_225):
                                                                                value_225 = 0
                                                                            elif math.isinf(value_225):
                                                                                value_225 = ((1 << 64) - 1) if value_225 > 0 else 0
                                                                            else:
                                                                                value_225 = int(value_225)
                                                                            value_226 = int(value_225) & ((1 << 64) - 1)
                                                                            if value_226 < 0 or value_226 >= len(value_223.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_227 = value_223.cells[value_226].get()
                                                                            local_t2p_l8924_92e45c30b9_227 = value_227
                                                                            _roots.scopes[-1].append(local_t2p_l8924_92e45c30b9_227)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_229 = local_t2p_l8924_92e45c30b9_227
                                                                            if value_229 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_230 = value_229.get()
                                                                            _stmt_stack[-1].append(value_230)
                                                                            value_231 = (value_230._fields[0].get() if value_230._addressed & (1 << 0) else value_230._fields[0])
                                                                            _stmt_stack[-1].append(value_231)
                                                                            value_232 = _storage._read_tag_722c8d56560652(value_231, _roots.operands[-1])
                                                                            value_233 = value_232 == 4
                                                                            value_234 = value_233
                                                                            if value_233:
                                                                                value_235 = local_t2p_l8924_92e45c30b9_227
                                                                                if value_235 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_236 = value_235.get()
                                                                                _stmt_stack[-1].append(value_236)
                                                                                value_237 = (value_236._fields[0].get() if value_236._addressed & (1 << 0) else value_236._fields[0])
                                                                                _stmt_stack[-1].append(value_237)
                                                                                if value_237.tag != 4:
                                                                                    raise PortableFault(1, None)
                                                                                value_238 = value_237._read(0)
                                                                                value_239 = value_238 == "navigator"
                                                                                value_234 = value_239
                                                                            if value_234:
                                                                                with _roots.heap.statement_context:
                                                                                    value_240 = None
                                                                                    try:
                                                                                        value_242 = local_t2p_l8924_92e45c30b9_227
                                                                                        if value_242 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_243 = value_242.get()
                                                                                        _stmt_stack[-1].append(value_243)
                                                                                        value_241 = value_243
                                                                                    except PortableFault as value_244:
                                                                                        value_240 = value_244
                                                                                        value_241 = None
                                                                                    value_245 = local_t2p_l8922_7eba133253_205
                                                                                    if value_245 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_246 = value_245.get()
                                                                                    _stmt_stack[-1].append(value_246)
                                                                                    value_247 = (value_246._fields[8].get() if value_246._addressed & (1 << 8) else value_246._fields[8])
                                                                                    value_248 = _Cell(value_247)
                                                                                    _stmt_stack[-1].append(value_248)
                                                                                    value_249 = local_t2p_l8922_7eba133253_205
                                                                                    if value_249 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_250 = value_249.get()
                                                                                    _stmt_stack[-1].append(value_250)
                                                                                    value_251 = (value_250._fields[9].get() if value_250._addressed & (1 << 9) else value_250._fields[9])
                                                                                    value_252 = _Cell(value_251)
                                                                                    _stmt_stack[-1].append(value_252)
                                                                                    value_253 = local_t2p_l8922_7eba133253_205
                                                                                    if value_253 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_254 = value_253.get()
                                                                                    _stmt_stack[-1].append(value_254)
                                                                                    value_255 = (value_254._fields[10].get() if value_254._addressed & (1 << 10) else value_254._fields[10])
                                                                                    value_256 = _Cell(value_255)
                                                                                    _stmt_stack[-1].append(value_256)
                                                                                    value_257 = _Cell(False)
                                                                                    _stmt_stack[-1].append(value_257)
                                                                                    value_258 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_258)
                                                                                    value_259 = local_t2p_l8910_176c488e7c_17.get()
                                                                                    _stmt_stack[-1].append(value_259)
                                                                                    value_260 = _storage._copy_722c8d56560652(value_259, False)
                                                                                    _stmt_stack[-1].append(value_260)
                                                                                    value_261 = _Cell(value_260)
                                                                                    _stmt_stack[-1].append(value_261)
                                                                                    value_262 = local_t2p_l8911_9c675bc20a_22.get()
                                                                                    _stmt_stack[-1].append(value_262)
                                                                                    value_263 = _storage._copy_722c8d56560652(value_262, False)
                                                                                    _stmt_stack[-1].append(value_263)
                                                                                    value_264 = _Cell(value_263)
                                                                                    _stmt_stack[-1].append(value_264)
                                                                                    def value_265(capture0, capture1):
                                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                                            return fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                        def clone():
                                                                                            value_266 = capture0.get()
                                                                                            value_267 = _storage._copy_722c8d56560652(value_266, True)
                                                                                            value_268 = _Cell(value_267)
                                                                                            value_269 = capture1.get()
                                                                                            value_270 = _storage._copy_722c8d56560652(value_269, True)
                                                                                            value_271 = _Cell(value_270)
                                                                                            return value_265(value_268, value_271)
                                                                                        return _Function(fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18, invoke, clone, state._function_code(fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18), (state, capture0, capture1,))
                                                                                    value_272 = _roots.keep(value_265(value_261, value_264))
                                                                                    value_273 = _Cell(value_272)
                                                                                    _stmt_stack[-1].append(value_273)
                                                                                    value_274 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_248, value_252, value_256, value_257, value_258, value_273)
                                                                                    _stmt_stack[-1].append(value_274)
                                                                                    if value_240 is not None:
                                                                                        raise value_240
                                                                                    value_241._cell(2).value = _storage._store_722c8d56560652(value_241._cell(2).value, value_274)
                                                                                try:
                                                                                    value_275 = None
                                                                                    try:
                                                                                        value_277 = local_t2p_l8924_92e45c30b9_227
                                                                                        if value_277 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_278 = value_277.get()
                                                                                        value_276 = value_278
                                                                                    except PortableFault as value_279:
                                                                                        value_275 = value_279
                                                                                        value_276 = None
                                                                                    if value_275 is not None:
                                                                                        raise value_275
                                                                                    value_276._cell(8).value = ""
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_280 = local_t2p_l8910_176c488e7c_17.get()
                                                                                    _stmt_stack[-1].append(value_280)
                                                                                    value_281 = _storage._copy_722c8d56560652(value_280, False)
                                                                                    _stmt_stack[-1].append(value_281)
                                                                                    raise _Return(value_281)
                                                                            else:
                                                                                pass
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_282 = local_t2p_l8923_0df9e52ff4_206
                                                                        value_283 = value_282 + 1.0
                                                                        local_t2p_l8923_0df9e52ff4_206 = value_283
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                            value_199()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_284 = local_t2p_l8921_9780b84d28_180
                                        value_285 = value_284 + 1.0
                                        local_t2p_l8921_9780b84d28_180 = value_285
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
                value_286 = _Cell("t2p: original browser navigator descriptor missing")
                _stmt_stack[-1].append(value_286)
                value_287 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_286)
                _stmt_stack[-1].append(value_287)
                _roots.operands[0].append(value_287)
                return value_287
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
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097(state, local_t2p_l8925_74c0b66180_0, local_t2p_l8926_78c1af619a_1, local_t2p_l8927_e51144f187_2, local_t2p_l8928_d7a5cbbf29_3):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_dcade41097 = True
    with state._heap.frame(state, (local_t2p_l8925_74c0b66180_0, local_t2p_l8926_78c1af619a_1, local_t2p_l8927_e51144f187_2, local_t2p_l8928_d7a5cbbf29_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l8927_e51144f187_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l8925_74c0b66180_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_13)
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
            try:
                value_15 = local_t2p_l8926_78c1af619a_1.get()
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _roots.operands[0].append(value_16)
                return value_16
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
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09(state, local_t2p_l8929_367ca70519_0, local_t2p_l8930_a5f039ebb3_1, local_t2p_l8931_f6523da090_2):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b15a35ad09 = True
    with state._heap.frame(state, (local_t2p_l8929_367ca70519_0, local_t2p_l8930_a5f039ebb3_1, local_t2p_l8931_f6523da090_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l8930_a5f039ebb3_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l8929_367ca70519_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_6, value_9)
                value_11 = not (value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_12)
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
                value_14 = _Cell("t2p: browser pending-input query needs its native input owner")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_14)
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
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
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f(state, local_t2p_l8932_f812c07552_0, local_t2p_l8933_bb3eca512f_1, local_t2p_l8934_91b5444b68_2):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f, unit_3e8550d7330a, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_136d3a8e0f = True
    with state._heap.frame(state, (local_t2p_l8932_f812c07552_0, local_t2p_l8933_bb3eca512f_1, local_t2p_l8934_91b5444b68_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l8933_bb3eca512f_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l8932_f812c07552_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_6, value_9)
                value_11 = not (value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_12)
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
                value_14 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_89796dcaa1(state)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640, unit_3e8550d7330a, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_38708e5640 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_6de1bff782(state)
                _stmt_stack[-1].append(value_1)
                local_t2p_l8935_9d5276783a_1 = value_1
                _roots.scopes[-1].append(local_t2p_l8935_9d5276783a_1)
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
                        local_t2p_l8936_8f807380cb_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l8936_8f807380cb_3)
                    value_6 = value_5
                local_t2p_l8937_130860f6b1_6 = value_6
                _roots.scopes[-1].append(local_t2p_l8937_130860f6b1_6)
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
                    local_t2p_l8938_67d3990bc4_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l8938_67d3990bc4_7
                            value_10 = local_t2p_l8935_9d5276783a_1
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
                                value_17 = local_t2p_l8937_130860f6b1_6
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l8935_9d5276783a_1
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l8938_67d3990bc4_7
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
                                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_25)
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
                                value_29 = local_t2p_l8938_67d3990bc4_7
                                value_30 = value_29 + 1.0
                                local_t2p_l8938_67d3990bc4_7 = value_30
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
                value_31 = local_t2p_l8937_130860f6b1_6
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l8939_c84f4e3231_33 = value_33
                _roots.scopes[-1].append(local_t2p_l8939_c84f4e3231_33)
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
                value_35 = local_t2p_l8939_c84f4e3231_33
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca(state, value_37)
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
                value_39 = local_t2p_l8939_c84f4e3231_33
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _roots.operands[0].append(value_40)
                return value_40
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
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed(state, local_t2p_l8940_29e0e75bcc_0, local_t2p_l8941_417f528acf_1, local_t2p_l8942_b697470162_2, local_t2p_l8943_4ab5f43c68_3, local_t2p_l8944_8170c3cea9_4, local_t2p_l8945_01e6c15649_5):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed, unit_3e8550d7330a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_b9ade62eed = True
    with state._heap.frame(state, (local_t2p_l8940_29e0e75bcc_0, local_t2p_l8941_417f528acf_1, local_t2p_l8942_b697470162_2, local_t2p_l8943_4ab5f43c68_3, local_t2p_l8944_8170c3cea9_4, local_t2p_l8945_01e6c15649_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8944_8170c3cea9_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8940_29e0e75bcc_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_9, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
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
                value_17 = local_t2p_l8943_4ab5f43c68_3.get()
                value_18 = value_17 == "maxTouchPoints"
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_9649767b83(state)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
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
                value_22 = local_t2p_l8943_4ab5f43c68_3.get()
                value_23 = value_22 == "platform"
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_7d4a92f408(state)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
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
                value_27 = local_t2p_l8943_4ab5f43c68_3.get()
                value_28 = value_27 == "language"
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_6de1bff782(state)
                        _stmt_stack[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = 0.0
                        if math.isnan(value_31):
                            value_31 = 0
                        elif math.isinf(value_31):
                            value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                        else:
                            value_31 = int(value_31)
                        value_32 = int(value_31) & ((1 << 64) - 1)
                        if value_32 < 0 or value_32 >= len(value_30.cells):
                            raise PortableFault(1, None)
                        value_33 = value_30.cells[value_32].get()
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_34)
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
                value_36 = local_t2p_l8943_4ab5f43c68_3.get()
                value_37 = value_36 == "languages"
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_9fdfcb2ce6(state)
                        if value_38:
                            value_40 = local_t2p_l8942_b697470162_2.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _storage._copy_722c8d56560652(value_40, False)
                            _stmt_stack[-1].append(value_41)
                            value_39 = value_41
                        else:
                            value_42 = local_t2p_l8941_417f528acf_1.get()
                            _stmt_stack[-1].append(value_42)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.invoke()
                            _stmt_stack[-1].append(value_43)
                            value_39 = value_43
                        _roots.operands[0].append(value_39)
                        return value_39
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
                value_44 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domNaviga_5758b6f2e1(state)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_45)
                _stmt_stack[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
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
def fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18(state, local_t2p_l8946_a6466ffc96_0, local_t2p_l8947_7ee59fbd4b_1, local_t2p_l8948_a8dcb6f6e1_2, local_t2p_l8949_b6d6d37dfc_3, local_t2p_l8950_9ede8c398f_4, local_t2p_l8951_d4384e1f25_5):
    "Generated function: fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18"
    global _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_navigator_ts_t2p_static_f_086a147a18 = True
    with state._heap.frame(state, (local_t2p_l8946_a6466ffc96_0, local_t2p_l8947_7ee59fbd4b_1, local_t2p_l8948_a8dcb6f6e1_2, local_t2p_l8949_b6d6d37dfc_3, local_t2p_l8950_9ede8c398f_4, local_t2p_l8951_d4384e1f25_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8950_9ede8c398f_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l8950_9ede8c398f_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l8950_9ede8c398f_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l8947_7ee59fbd4b_1.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_20)
                    value_22 = not (value_21)
                    value_14 = value_22
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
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
            try:
                value_25 = local_t2p_l8946_a6466ffc96_0.get()
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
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
